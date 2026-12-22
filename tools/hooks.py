"""Ganchos del kit para Strange Journey (ver loc.json).

encode, missing_chars: los caracteres que tiene la fuente del juego (T-5).
check: la caja (T-3). Los renglones los parte el adaptador (layout.py); aquí se avisa si una
palabra no cabe en su renglón, o si el texto pide más renglones que el inglés en su bloque. En los
diálogos no hay límite de renglones: el sobrante sigue en otra página.
"""
import json
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from layout import OPTION, PAGE, CODE, pages, width, wrap  # noqa: E402
from letters import BY_CHAR  # noqa: E402
from mtbl import to_raw  # noqa: E402

DIALOG = ("Event/EventMessage", "Event/Common/00_Message", "Enemy/Talk/", "Battle/Event/", "Enemy/EGrow")


@lru_cache(maxsize=1)
def limits():
    return json.loads((ROOT.parent / "local/smt-strange-journey/limits.json").read_text())


def encode(key, es):
    return to_raw(es)


def missing_chars(key, es):
    return sorted({c for c in CODE.sub("", es) if c not in BY_CHAR})


def check(key, item, es):
    if missing_chars(key, es):
        return []
    name = key.rsplit("#", 1)[0]
    max_width, rows = limits()[name]
    dialog = name.startswith(DIALOG)
    out = []
    for page in pages(wrap(es, max_width, rows if dialog else None)):
        wide = max(map(width, page), default=0)
        if wide > max_width:
            out.append(("ancho", "T-3", "%d px, el renglón más ancho del inglés mide %d" % (wide, max_width)))
        if not dialog and len(page) > rows:
            out.append(("renglones", "T-3", "%d renglones, el inglés tiene hasta %d" % (len(page), rows)))
        if dialog and any(OPTION in x for x in page):
            before = [i for i, x in enumerate(page) if OPTION in x][0]
            if before > rows:
                out.append(("renglones", "T-3", "%d renglones antes de las opciones, la caja tiene %d" % (before, rows)))
    return out[:2]
