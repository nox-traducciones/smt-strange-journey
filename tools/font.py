#!/usr/bin/env python3
"""Ancho de cada letra, en píxeles, como lo calcula el juego.

    python3 tools/font.py ARM9_DESCOMPRIMIDO    comprueba la tabla de abajo contra la del juego

El avance de una letra es el ancho de la celda menos sus dos márgenes. El juego guarda los
márgenes en el ejecutable (arm9), en pares de bytes con signo, uno por letra desde 0x01:
  fuente 0, Font9x9_00:   celda de 9 px,  0x2144B44
  fuente 1, Font11x13_00: celda de 11 px, 0x21449C4
La fuente 2 (Font6x7_00) no tiene letras acentuadas.
"""
import struct
import sys

SMALL, LARGE = 0, 1
TABLES = {SMALL: (9, 0x2144B44), LARGE: (11, 0x21449C4)}
ADVANCE = {
    SMALL: "344666624466464654555555554466657555544552454655555565666654644535555545524546555545456665554556357474466488584654884634555555565555544446655555475555655555556555554444555555567555558888776554",
    LARGE: "34486872558646466466766666446665866665566256566666656666665565463666665662453866665556666666468746748446655a584764aa464466666668655556666766666668666666666666866666444466666666866666aaaa996444",
}


def read(arm9, font):
    cell, at = TABLES[font]
    pairs = struct.unpack_from("384b", arm9, at - 0x2000000)
    return "".join("%x" % (cell - pairs[i] - pairs[i + 1]) for i in range(0, 384, 2))


def advance(byte, font=LARGE):
    return int(ADVANCE[font][byte - 1], 16)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    data = open(sys.argv[1], "rb").read()
    ok = all(read(data, f) == ADVANCE[f] for f in TABLES)
    print("anchos correctos" if ok else "los anchos no coinciden")
    sys.exit(not ok)
