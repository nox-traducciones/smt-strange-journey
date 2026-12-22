#!/usr/bin/env python3
"""Candidatos del glosario: los nombres del juego contra las traducciones oficiales de la serie.

    python3 tools/terms.py      escribe ../local/smt-strange-journey/glossary-candidates.tsv

Orden de las fuentes (GLOSSARY.md, G-1): SMT V: Vengeance, Nocturne HD, RAIDOU Remastered y, si no
está en ninguna, el glosario de SMT IV: Apocalypse. El resultado queda fuera del repo, porque trae
texto de otros juegos. Columnas: tipo, inglés, veces que aparece, claves, fuente, español, y lo que
dicen las demás fuentes si no coinciden.
"""
import json
import re
import sys
from collections import Counter, OrderedDict, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT.parent / "local"
OUT = LOCAL / "smt-strange-journey" / "glossary-candidates.tsv"
GAMES = (("smt5v", "SMT V"), ("smt3hd", "Nocturne"), ("raidou", "Raidou"))
NAMES = re.compile(r"NAME|RACE|SKILL$|ITEM|DEVIL$|DEVIL_DLC|STATUS|Name$|Race$", re.I)
# prefijo de la clave → tipo
TYPES = (("Enemy/NKMBaseData/0", "raza"), ("Enemy/NKMBaseData/1", "demonio"), ("Skill/SkillStrData/0", "habilidad"),
         ("Item/ItemName", "objeto"), ("Camp/CampHelpStr", "estado o elemento"), ("Dungeon/AreaNameData", "lugar"),
         ("Event/Common/01_NameTag", "quien habla"), ("Camp/StatusStrData", "menú"), ("Battle/CommandMenu", "menú"),
         ("Camp/CampStrData", "menú"), ("Cave/CaveStrData", "menú"), ("Record/RecordMess/5", "menú"))
CODE = re.compile(r"\{[^{}]*\}")


def visible(s):
    return " ".join(CODE.sub(" ", s).split())


def norm(s):
    return visible(re.sub(r"<[^>]*>", " ", s or "")).lower()


def references():
    out = []
    for folder, label in GAMES:
        names, rest = defaultdict(Counter), defaultdict(Counter)
        for line in open(LOCAL / "references" / folder / "pairs.jsonl", encoding="utf-8"):
            r = json.loads(line)
            en = norm(r.get("en"))
            if en and len(en) <= 45 and r.get("es"):
                (names if NAMES.search(r["table"]) else rest)[en][" ".join(re.sub(r"<[^>]*>", " ", r["es"]).split())] += 1
        out.append((label, {**rest, **names}))
    own = defaultdict(Counter)
    for line in open(ROOT.parent / "smt4-apocalypse" / "GLOSSARY.md", encoding="utf-8"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(cells) >= 2 and not set(cells[0]) <= set("- :"):
            own[norm(cells[0])][cells[1]] += 1
    return out + [("IVA", own)]


def main():
    rows = [json.loads(x) for x in open(LOCAL / "smt-strange-journey" / "source.jsonl", encoding="utf-8")]
    found = OrderedDict()
    for r in rows:
        kind = next((t for p, t in TYPES if r["key"].startswith(p)), None)
        text = visible(r["en"])
        if kind and len(text) <= 32 and not re.search(r"[.?!:]$|\bSource$", text):
            found.setdefault(text, [kind, []])[1].append(r["key"])
        for m in re.finditer(r"\{8003:0003\}([^{}]{3,32})\{8003:000[0-2]\}", r["en"]):
            t = m[1].strip(" .,")
            if t[:1].isupper():
                found.setdefault(t, ["resaltado", []])[1].append(r["key"])
    uses = Counter()
    words = defaultdict(list)
    for t in found:
        words[re.findall(r"\w+", t.lower())[0] if re.search(r"\w", t) else t].append(t)
    for text in (visible(r["en"]) for r in rows):
        low = text.lower()
        for w in set(re.findall(r"\w+", low)):
            for t in words.get(w, ()):
                if t.lower() in low:
                    uses[t] += 1
    refs = references()
    count = defaultdict(Counter)
    with open(OUT, "w", encoding="utf-8") as out:
        out.write("tipo\tinglés\tusos\tclaves\tfuente\tespañol\totras fuentes\n")
        for t, (kind, keys) in found.items():
            hits = [(label, d[norm(t)].most_common(3)) for label, d in refs if norm(t) in d]
            source, es = (hits[0][0], " / ".join(x for x, _ in hits[0][1])) if hits else ("", "")
            first = hits[0][1][0][0].lower() if hits else ""
            other = "; ".join("%s: %s" % (g, v[0][0]) for g, v in hits[1:] if v[0][0].lower() != first)
            count[kind][source or "sin fuente"] += 1
            out.write("\t".join((kind, t, str(uses[t]), " ".join(keys[:3]), source, es, other)) + "\n")
    for k, c in count.items():
        print("%-18s %4d  %s" % (k, sum(c.values()), ", ".join("%s %d" % x for x in c.most_common())))
    print(sum(sum(c.values()) for c in count.values()), "candidatos en", OUT)


if __name__ == "__main__":
    sys.exit(main())
