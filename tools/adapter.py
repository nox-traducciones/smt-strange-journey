#!/usr/bin/env python3
"""Adaptador del kit: del juego al formato común y de vuelta.

    python3 tools/adapter.py export                 escribe source.jsonl (loc.json, «source»)
    python3 tools/adapter.py build JUEGO.nds SALIDA.nds [--pseudo]
                                                    arma la ROM con translation/ (o con la pseudolocalización)

Las claves son «carpeta/archivo/parte#mensaje». Los archivos del juego salen de
../local/smt-strange-journey/files (tools/nds.py extract).
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from layout import BR, CODE, GAP, OPTION, PAGE, limits, reading_form, visible, wrap  # noqa: E402
from mtbl import File, paths, to_raw, to_text  # noqa: E402

LOCAL = ROOT.parent / "local" / "smt-strange-journey"
FILES = LOCAL / "files"
SOURCE = LOCAL / "source.jsonl"
# no se exportan (TECH.md, T-6): las contraseñas, restos en japonés de otra fuente, las teclas del teclado y los
# créditos, que usan una fuente propia con sus propios códigos
SKIP = ("Camp/PswdData", "Item/BtlItemInfo", "Item/itemIllInfo", "StaffRoll/", "Keyboard/Keyboard/1", "Keyboard/Keyboard/2",
        "Keyboard/Keyboard/3")
DIALOG = ("Event/EventMessage", "Event/Common/00_Message", "Enemy/Talk/", "Battle/Event/", "Enemy/EGrow")
DIALOG_WIDTH, DIALOG_ROWS = 220, 3       # la caja de los diálogos (TECH.md, T-3)
READING_WIDTH = 195                     # el renglón más ancho del inglés sin el píxel entre letras (layout.reading_form)
# relleno de los desarrolladores, por el texto visible completo (TECH.md, T-6)
FILLER = re.compile("|".join((
    r"[*]?(dummy|unused|not used|currently unused)[.]?", r"dummy (source|message|\d+)", r"boss dummy \d+",
    r"(obtain|extra) unused( possesses it[.])?", r"unused (visor|line)", r"[*]no (un)?successful pattern[.]?",
    r"[*]special reaction \d+", r"[*]this message is empty[.]", r"debug: .*", r"skill \d+ dummy help",
    r"this skill id is currently a dummy[.] .*", r"descriptions for materials 202-208 are to test the font[.]",
    r"(common |jimenez |zelenin )?message test( \d+)?[.]?", r"(entering event|exiting event|s-ev) test[.]?",
    r"event when you (enter|leave|exit) a room test", r"waiting for new page test[.]?", r"test( text)?[.]?",
    r"test textttt!", r"text test!", r"for test play .*", r"dungeon test: .*", r"\[map trekking test\] .*",
    r"test[.] turning on area clear flag[.]", r"test battle gore vs wendigo", r"death event test .*",
    r"[*]this message is an empty line[.]", r"[*]separated into the labels below",
    r"(un)?successful reaction to answer \d", r"question \d+ from demon( answer \d)+",
    r"test text!", r"page break test[.]", r"this forma became unused[.]",
    r"crystallized data from \w+ dummy[.] can't be produced with current technology[.]",
    r"(no )?unsuccessful reaction", r"same as above[.]?", r"[(]deleted[)]", r"extra( frame|: uma)?", r"key item 96",
    r"for old (visor|visor x|application|map)", r"material 2(1\d|20)", r"this application has been deleted[.]",
    r"normalizer|jewel box|specialist|[em] search boost|sixth sense|mtm|g[.] dead",
    r"description for a dummy skill[.] if you see this for real, find an adult!")), re.I)
LEFT = re.compile(r"\{0[0-9A-F]{3}")     # palabras sueltas: japonés que quedó en el archivo


def unit(path):
    """Ruta sin Data/ ni extensión."""
    return re.sub(r"\.\w+$", "", path.relative_to(FILES / "Data").as_posix())


def groups():
    """(archivo, File, {(parte, bloque): nombre})"""
    for path in paths(FILES):
        f = File(path.read_bytes())
        name = unit(path)
        names = {}
        for p, t in enumerate(f.tbbs):
            for k in (t.tables if t else ()):
                bits = [name]
                if f.packed:
                    bits.append(str(p))
                if len(t.tables) > 1:
                    bits.append(str(k))
                names[p, k] = "/".join(bits)
        yield path, f, names


def filler(text):
    return FILLER.fullmatch(" ".join(CODE.sub(" ", text).split()))


def is_dialog(name):
    return name.startswith(DIALOG)


def load():
    """{nombre del bloque: {mensaje: texto}} de lo que se traduce."""
    out = {}
    for path, f, names in groups():
        for (p, k, i), raw in f.messages():
            name = names[p, k]
            if name.startswith(SKIP):
                continue
            text = to_text(raw)
            if re.search("[A-Za-z]", CODE.sub("", text)) and not LEFT.search(text) and not filler(text):
                out.setdefault(name, {})[i] = text
    return out


def block_limits(blocks, gap=GAP):
    out = {}
    for name, msgs in blocks.items():
        out[name] = (DIALOG_WIDTH if gap else READING_WIDTH, DIALOG_ROWS) if is_dialog(name) else limits(msgs.values(), gap)
    return out


def speakers():
    tags = {i: to_text(r) for (_, _, i), r in File((FILES / "Data/Event/Common/01_NameTag.cmp").read_bytes()).messages()}
    demons = {i: to_text(r) for (_, k, i), r in
              File((FILES / "Data/Enemy/NKMBaseData.mbb").read_bytes()).messages() if k == 1}

    def find(name, text):
        m = re.search(r"\{801([EF])(?::([0-9A-F]{4}))?\}", text)
        if not m:
            return None
        if m[2] is None:
            tone = re.search(r"TalkTone(\w+)", name)
            return "Demonio (%s)" % tone[1] if tone else "Demonio"
        n = int(m[2], 16)
        return None if n == 0 else tags.get(n - 0x259) if n >= 0x259 else demons.get(n)
    return find


def export():
    blocks = load()
    lim = block_limits(blocks)
    reading = block_limits(blocks, 0)
    find = speakers()
    rows = 0
    with open(SOURCE, "w", encoding="utf-8") as out:
        for name, msgs in blocks.items():
            for i, text in msgs.items():
                row = {"key": "%s#%d" % (name, i), "en": reading_form(text, reading[name][0])}
                who = find(name, text)
                if who:
                    row["speaker"] = who
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
                rows += 1
    (LOCAL / "limits.json").write_text(json.dumps(lim, indent=1))
    print(rows, "textos en", SOURCE)


def pseudo(key, text, n=[0]):
    """El inglés un 25% más largo y con las letras españolas, sin tocar los códigos."""
    marks = {"a": "á", "e": "é", "i": "í", "o": "ó", "u": "ú", "n": "ñ", "A": "Á", "E": "É", "I": "Í",
             "O": "Ó", "U": "Ú", "N": "Ñ", "?": "?¿", "!": "!¡"}
    out = []
    for bit in re.split(r"(\{[^{}]*\})", text):
        if not bit.startswith("{"):
            words = bit.split(" ")
            for j, w in enumerate(words):
                n[0] += 1
                if len(w) > 3 and n[0] % 2:
                    w += "üé"
                words[j] = "".join(marks.get(c, c) for c in w)
            bit = " ".join(words)
        out.append(bit)
    return "".join(out)


def translations():
    out = {}
    for path in sorted((ROOT / "translation").rglob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                if r.get("es"):
                    out[r["key"]] = r["es"]
    return out


def render(name, text, limit):
    """La traducción, con los saltos del juego."""
    w, rows = limit
    return wrap(text, w, rows if is_dialog(name) else None)


def changed(texts, blocks=None):
    """{ruta dentro del juego: bytes} de los archivos con traducción."""
    lim = block_limits(blocks or load())
    by = defaultdict(dict)
    for key, es in texts.items():
        name, i = key.rsplit("#", 1)
        by[name][int(i)] = es
    out, used = {}, set()
    for path, f, names in groups():
        new = {}
        for (p, k), name in names.items():
            for i, es in by.get(name, {}).items():
                new[p, k, i] = to_raw(render(name, es, lim[name]))
                used.add("%s#%d" % (name, i))
        if new:
            out[path.relative_to(FILES).as_posix()] = f.build(new)
    lost = set(texts) - used
    if lost:
        raise SystemExit("claves que no existen: %s" % sorted(lost)[:5])
    return out


def build(rom, target, use_pseudo):
    from nds import Rom, rebuild
    blocks = load()
    if use_pseudo:
        reading = block_limits(blocks, 0)
        texts = {"%s#%d" % (n, i): pseudo(n, reading_form(t, reading[n][0]))
                 for n, msgs in blocks.items() for i, t in msgs.items()}
    else:
        texts = translations()
    files = changed(texts, blocks)
    data = rebuild(Rom(rom), files)
    Path(target).write_bytes(data)
    print("%d textos en %d archivos → %s" % (len(texts), len(files), target))


def main():
    a = [x for x in sys.argv[1:] if x != "--pseudo"]
    if a[:1] == ["export"]:
        export()
    elif a[:1] == ["build"] and len(a) == 3:
        build(a[1], a[2], "--pseudo" in sys.argv)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
