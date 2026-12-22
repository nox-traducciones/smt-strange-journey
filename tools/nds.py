#!/usr/bin/env python3
"""Lee una imagen de Nintendo DS (.nds): cabecera, sistema de archivos y programa.

    python3 tools/nds.py info    JUEGO.nds
    python3 tools/nds.py extract JUEGO.nds DESTINO

DESTINO queda con files/ (los archivos del juego) y sys/ (arm9, arm7, overlays y tablas).
Solo lee la imagen; no la modifica.
"""
import hashlib
import struct
import sys
from pathlib import Path

SHA1 = "179428d69edee7b1df83e2fc6e20d0ec0cc855b7"   # NTR-BMTE-USA, revisión 0


class Rom:
    def __init__(self, path):
        self.data = d = Path(path).read_bytes()
        self.code = d[0x0C:0x10].decode("ascii", "replace")
        fnt, fnt_size, self.fat, self.fat_size = struct.unpack_from("<4I", d, 0x40)
        self.fnt = d[fnt:fnt + fnt_size]
        self.names = {}                      # número de archivo -> ruta
        self._walk(0xF000, "")
        self.ids = {n: i for i, n in self.names.items()}

    def _walk(self, folder, prefix):
        o, number, _ = struct.unpack_from("<IHH", self.fnt, (folder & 0xFFF) * 8)
        while self.fnt[o]:
            head = self.fnt[o]
            size = head & 0x7F
            name = self.fnt[o + 1:o + 1 + size].decode("latin1")
            o += 1 + size
            if head & 0x80:
                sub = struct.unpack_from("<H", self.fnt, o)[0]
                o += 2
                self._walk(sub, prefix + name + "/")
            else:
                self.names[number] = prefix + name
                number += 1

    def span(self, number):
        return struct.unpack_from("<II", self.data, self.fat + number * 8)

    def file(self, number):
        a, b = self.span(number)
        return self.data[a:b]

    def read(self, name):
        return self.file(self.ids[name])

    def system(self):
        d = self.data
        out = {"header.bin": d[:0x200]}
        for name, at in (("arm9.bin", 0x20), ("arm7.bin", 0x30)):
            off, _, _, size = struct.unpack_from("<4I", d, at)
            out[name] = d[off:off + size]
        for name, at in (("arm9_overlays.bin", 0x50), ("arm7_overlays.bin", 0x58)):
            off, size = struct.unpack_from("<II", d, at)
            out[name] = d[off:off + size]
        for n in range(self.fat_size // 8):
            if n not in self.names:
                out["overlay_%04d.bin" % n] = self.file(n)
        return out


def crc16(b):
    crc = 0xFFFF
    for x in b:
        crc ^= x
        for _ in range(8):
            crc = crc >> 1 ^ (0xA001 if crc & 1 else 0)
    return crc


def rebuild(rom, files):
    """La ROM con otros archivos {ruta: bytes}. Lo que no cabe en su lugar va al espacio libre del final."""
    out = bytearray(rom.data)
    used = struct.unpack_from("<I", out, 0x80)[0]
    starts = sorted(rom.span(i)[0] for i in range(rom.fat_size // 8)) + [used]
    after = dict(zip(starts, starts[1:]))
    end = used + 0x88                            # firma que sigue al último archivo
    for name, raw in files.items():
        number = rom.ids[name]
        at, stop = rom.span(number)
        if raw == rom.data[at:stop]:
            continue
        if len(raw) > after[at] - at:
            at = end + -end % 0x200
            end = at + len(raw)
            if end > len(out):
                raise SystemExit("no hay espacio en la ROM para %s" % name)
        out[at:at + len(raw)] = raw
        struct.pack_into("<II", out, rom.fat + number * 8, at, at + len(raw))
    if end > used + 0x88:
        struct.pack_into("<I", out, 0x80, end)
        struct.pack_into("<H", out, 0x15E, crc16(out[:0x15E]))
    return bytes(out)


def main():
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("info", "extract") or (a[0] == "extract" and len(a) < 3):
        sys.exit(__doc__)
    rom = Rom(a[1])
    ok = hashlib.sha1(rom.data).hexdigest() == SHA1
    print(rom.code, len(rom.names), "archivos;", "SHA-1 correcto" if ok else "SHA-1 distinto del esperado")
    if a[0] == "extract":
        for folder, items in (("files", ((n, rom.file(i)) for i, n in rom.names.items())),
                              ("sys", rom.system().items())):
            for name, raw in items:
                p = Path(a[2]) / folder / name
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(raw)


if __name__ == "__main__":
    main()
