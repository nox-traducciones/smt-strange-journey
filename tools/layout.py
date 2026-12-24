"""Renglones y páginas de los mensajes, medidos en píxeles.

El juego no parte el texto solo: cada renglón termina en {8001}, y {8001}{8002} espera un botón
y abre una página nueva. En el inglés hay dos clases de salto:
  fijo    separa opciones, títulos o renglones en blanco: se conserva;
  suelto  solo sirve para que el párrafo quepa en la caja.
El traductor ve la «forma de lectura»: los saltos sueltos son un espacio, y solo escribe los
fijos. Al importar, wrap() parte cada párrafo por palabras. En los diálogos, si una página pasa
de los renglones de la caja, el sobrante sigue en una página nueva.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from font import LARGE, advance  # noqa: E402
from letters import BY_CHAR  # noqa: E402

BR, PAGE, OPTION = "{8001}", "{8002}", "{8005}"
CODE = re.compile(r"\{[^{}]*\}")
UNIT = re.compile(r"\{[^{}]*?(?:\+(\d+))?\}|(.)", re.S)
COLOR = re.compile(r"\{8003:([0-9A-F]{4})\}")
SENTENCE_END = tuple(".!?:”\"’)…")
GAP = 1                                  # el juego deja un píxel entre letra y letra (medido en pantalla)
PLAIN = ("0000", "0001")                 # colores de base: no hace falta repetirlos en otra página


def width(line, gap=GAP):
    """Ancho en píxeles de un renglón. Un nombre insertado cuenta como su hueco, con letras medias."""
    n = 0
    for m in UNIT.finditer(line):
        if m[2]:
            n += (advance(BY_CHAR[m[2]]) if m[2] in BY_CHAR else 6) + gap
        elif m[1]:
            n += int(m[1]) * 5
    return n


def visible(s):
    return CODE.sub(lambda m: "X" if "+" in m[0] and not m[0].endswith("+0}") else "", s)


def pages(text):
    """[[renglón, ...], ...]; el {8001} final de cada página no abre un renglón."""
    out = []
    for page in text.split(PAGE):
        lines = page.split(BR)
        if not visible(lines[-1]).strip():
            lines = lines[:-1]
        out.append(lines)
    return out if out[-1] else out[:-1]


def limits(texts, gap=GAP):
    """(ancho, renglones por página) más grandes del inglés de un bloque."""
    w = r = 0
    for t in texts:
        for page in pages(t):
            r = max(r, len(page))
            w = max([w] + [width(x, gap) for x in page])
    return w, r


def reading_form(text, max_width):
    """max_width y las medidas van sin GAP: así se exportó el texto que ya está traducido, y con otra
    medida cambiarían los saltos fijos de source.jsonl."""
    lines = text.split(BR)
    prose = bool(re.search(r"[.!?,]", visible(text)))
    out = [lines[0]]
    for line, nxt in zip(lines, lines[1:]):
        a, b = visible(line), visible(nxt)
        soft = False
        if (a.strip() and b.strip() and not nxt.startswith((PAGE, OPTION, "{8075"))
                and OPTION not in line and not (PAGE in nxt and not visible(nxt.split(PAGE)[0]).strip())):
            word = re.split(r"\s", nxt.strip(), maxsplit=1)[0]
            full = width(line, 0) + width(" ", 0) + width(word, 0) > 0.92 * max_width
            soft = b.lstrip()[:1].islower() or (prose and (full or not a.rstrip().endswith(SENTENCE_END)))
        if soft:
            out.append(("" if line.endswith(" ") else " ") + nxt)
        else:
            out.append(BR + nxt)
    return "".join(out)


def wrap_line(line, max_width):
    if width(line) <= max_width:
        return [line]
    out, cur = [], ""
    for word in re.split(r" (?![^{]*\})", line):
        trial = word if not cur else cur + " " + word
        if visible(cur).strip() and width(trial) > max_width:
            out.append(cur)
            cur = word
        else:
            cur = trial
    return out + [cur]


def wrap(text, max_width, max_rows=None):
    """La forma de lectura con los saltos del juego. Con max_rows (diálogos), agrega páginas."""
    done = []
    for page in text.split(PAGE):
        lines = page.split(BR)
        rows = [r for line in lines for r in wrap_line(line, max_width)]
        tail = rows.pop() if len(lines) > 1 and not visible(rows[-1]).strip() else None
        if max_rows and len(rows) > max_rows and tail is not None and OPTION not in page:
            color, sized = None, []
            for i, row in enumerate(rows):
                if i and i % max_rows == 0:
                    sized[-1] += BR + PAGE
                    if color and color not in PLAIN:
                        row = "{8003:%s}" % color + row
                    sized[-1] += row
                else:
                    sized.append(row)
                for m in COLOR.finditer(rows[i]):
                    color = m[1]
            rows = sized
        done.append(BR.join(rows + ([tail] if tail is not None else [])))
    return PAGE.join(done)
