#!/usr/bin/env python3
"""Mensajes de Strange Journey: contenedores TBB1/MTBL, paquetes FBIN y compresión RLE.

    python3 tools/mtbl.py roundtrip FILES     lee y reescribe todos los mensajes, sin cambios, y compara

Formato (deducido del juego):
  FBIN   "FBIN", u32 cantidad, u32 inicio de los datos, u32 × cantidad (tamaño de cada parte).
         Cada parte va comprimida con el RLE de la DS (0x30, tamaño en 24 bits).
  .cmp   un TBB1 comprimido entero: los objetos en LZ (0x10, tamaño en 24 bits) y Event/Common en RLE.
  TBB1   "TBB1", u32 0x10, u32 cantidad, u32 tamaño, u32 × cantidad (posición de cada bloque).
         Bloques MTBL (mensajes) o TBL1 (datos).
  MTBL   "MTBL", u32 0x10, u32 tamaño (sin estos 16 bytes), u32 cantidad, u32 (sin
         identificar, se conserva), u32 × cantidad (posición de cada mensaje desde 0x10; 0 = no hay). Cada mensaje se rellena con ceros hasta 16 bytes.
  Mensaje: palabras de 16 bits. FFFF abre un tramo de letras de un byte (letters.py) y FEFF lo
         cierra; el tramo se rellena con 00 hasta ser par. Fuera de los tramos, 80xx son códigos.

En el texto exportado, un código es {80XX} o {80XX:ARG:...}: los argumentos son las palabras
menores que 0x8000 que lo siguen. {80XX:ARG+14} lleva detrás un hueco de 14 espacios en su propio
tramo: el juego escribe ahí un nombre. {|} separa dos tramos seguidos. Los ceros del final son
relleno y no se escriben.
"""
import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from letters import BY_BYTE, BY_CHAR  # noqa: E402

TOKEN = re.compile(r"\{([0-9A-F]{4}(?::[0-9A-F]{4})*)(?:\+(\d+))?\}|(\{\|\})|\{#([0-9A-F]{2})\}|(.)", re.S)


def unrle(b):
    if b[0] != 0x30:
        raise ValueError("no es RLE")
    size = int.from_bytes(b[1:4], "little")
    p, out = 4, bytearray()
    while len(out) < size:
        c = b[p]
        p += 1
        if c & 0x80:
            out += b[p:p + 1] * ((c & 0x7F) + 3)
            p += 1
        else:
            out += b[p:p + c + 1]
            p += c + 1
    return bytes(out[:size]), p


def rle(d):
    out = bytearray(b"\x30" + len(d).to_bytes(3, "little"))
    i = start = 0

    def literal(a, b):
        while a < b:
            n = min(128, b - a)
            out.append(n - 1)
            out.extend(d[a:a + n])
            a += n
    while i < len(d):
        n = 1
        while n < 130 and i + n < len(d) and d[i + n] == d[i]:
            n += 1
        if n >= 3:
            literal(start, i)
            out.append(0x80 | n - 3)
            out.append(d[i])
            i += n
            start = i
        else:
            i += 1
    literal(start, len(d))
    return bytes(out)


def unlz(b):
    if b[0] != 0x10:
        raise ValueError("no es LZ")
    size = int.from_bytes(b[1:4], "little")
    p, out = 4, bytearray()
    while len(out) < size:
        flags = b[p]
        p += 1
        for bit in range(8):
            if len(out) >= size:
                break
            if flags & (0x80 >> bit):
                x = b[p] << 8 | b[p + 1]
                p += 2
                for _ in range((x >> 12) + 3):
                    out.append(out[-(x & 0xFFF) - 1])
            else:
                out.append(b[p])
                p += 1
    return bytes(out[:size]), p


def lz(d, near=2):
    """Compresión LZ de la DS: la coincidencia más larga y, si hay varias, la más lejana (como el original)."""
    out = bytearray(b"\x10" + len(d).to_bytes(3, "little"))
    i = 0
    while i < len(d):
        at = len(out)
        out.append(0)
        for bit in range(8):
            if i >= len(d):
                break
            best = pos = 0
            limit = min(18, len(d) - i)
            n, lo = 3, max(0, i - 4096)
            while n <= limit:
                j = d.find(d[i:i + n], lo, i - near + n)
                if j < 0:
                    break
                while n < limit and d[j + n] == d[i + n]:
                    n += 1
                best, pos, lo = n, i - j, j
                n += 1
            if best:
                out[at] |= 0x80 >> bit
                out += bytes(((best - 3) << 4 | (pos - 1) >> 8, (pos - 1) & 0xFF))
                i += best
            else:
                out.append(d[i])
                i += 1
    return bytes(out)


def to_text(raw):
    w = len(raw)
    out, p = [], 0
    args = None
    was = False                         # lo anterior fue otro tramo de letras

    def close():
        nonlocal args
        if args is not None:
            out.append("{%s}" % ":".join("%04X" % x for x in args))
            args = None
    end = len(raw.rstrip(b"\0"))
    end += end & 1
    while p < end:
        v = struct.unpack_from("<H", raw, p)[0]
        p += 2
        if v == 0xFFFF:
            close()
            q = p
            while raw[q:q + 2] != b"\xfe\xff":
                q += 2
                if q >= w:
                    raise ValueError("tramo sin cerrar: " + raw.hex(" ", 2))
            seg = raw[p:q]
            if seg[-1:] == b"\0":
                seg = seg[:-1]
            blank = (len(seg) >= 4 or not seg) and not seg.strip(b"\x01")
            if blank and out and re.fullmatch(r"\{[0-9A-F:]+\}", out[-1]):
                out[-1] = "%s+%d}" % (out[-1][:-1], len(seg))
                p = q + 2
                was = False
                continue
            if was:
                out.append("{|}")
            was = True
            out.extend(BY_BYTE.get(c, "{#%02X}" % c) for c in seg)
            p = q + 2
        elif v >= 0x8000:
            close()
            was = False
            args = [v]
        elif args is None:
            out.append("{%04X}" % v)
        else:
            args.append(v)
    close()
    return "".join(out)


def to_raw(text):
    out, seg = bytearray(), bytearray()

    def flush():
        if seg:
            out.extend(b"\xff\xff" + seg + b"\0" * (len(seg) & 1) + b"\xfe\xff")
            seg.clear()
    for m in TOKEN.finditer(text):
        code, blank, cut, byte, char = m.groups()
        if code:
            flush()
            for x in code.split(":"):
                out.extend(int(x, 16).to_bytes(2, "little"))
            if blank == "0":
                out.extend(b"\xff\xff\xfe\xff")
            elif blank:
                seg.extend(b"\x01" * int(blank))
                flush()
        elif cut:
            flush()
        elif byte:
            seg.append(int(byte, 16))
        elif char in BY_CHAR:
            seg.append(BY_CHAR[char])
        else:
            raise ValueError("la fuente no tiene %r" % char)
    flush()
    return bytes(out)


def pad(b, n=16):
    return b + b"\0" * (-len(b) % n)


class Mtbl:
    """Un bloque de mensajes: raw[i] es el mensaje i en bytes, o None."""

    def __init__(self, b):
        magic, head, self.size, count = struct.unpack_from("<4s3I", b)
        if magic != b"MTBL" or head != 0x10:
            raise ValueError("no es MTBL")
        body = b[0x10:0x10 + self.size]
        self.extra = body[:4]
        self.offs = struct.unpack_from("<%dI" % count, body, 4)
        cuts = sorted(set(filter(None, self.offs))) + [len(body)]
        after = dict(zip(cuts, cuts[1:]))
        self.raw = [body[o:after[o]] if o else None for o in self.offs]

    def build(self, new=None):
        new = new or {}
        body = bytearray(pad(self.extra + b"\0" * (4 * len(self.raw))))
        offs = [0] * len(self.raw)
        for i in sorted(range(len(self.raw)), key=lambda i: self.offs[i]):    # el orden físico
            r = self.raw[i]
            if r is None:
                continue
            offs[i] = len(body)
            body += pad(new[i] + b"\0\0" if i in new else r)
        struct.pack_into("<%dI" % len(offs), body, 4, *offs)
        return struct.pack("<4s3I", b"MTBL", 0x10, len(body), len(offs)) + bytes(body)


class Tbb:
    def __init__(self, b):
        magic, head, count, size = struct.unpack_from("<4s3I", b)
        if magic != b"TBB1" or head != 0x10:
            raise ValueError("no es TBB1")
        self.tail = b[size:]
        offs = struct.unpack_from("<%dI" % count, b, 0x10)
        ends = list(offs[1:]) + [size]
        self.blocks = [b[o:e] for o, e in zip(offs, ends)]
        self.tables = {i: Mtbl(x) for i, x in enumerate(self.blocks) if x[:4] == b"MTBL"}

    def build(self, new=None):
        """new: {(bloque, mensaje): bytes}"""
        new = new or {}
        out = bytearray(pad(b"\0" * (0x10 + 4 * len(self.blocks))))
        offs = []
        for i, x in enumerate(self.blocks):
            offs.append(len(out))
            if i in self.tables:
                x = self.tables[i].build({m: r for (t, m), r in new.items() if t == i})
            out += pad(x)
        struct.pack_into("<4s3I%dI" % len(offs), out, 0, b"TBB1", 0x10, len(offs), len(out), *offs)
        return bytes(out) + self.tail


class File:
    """Un .mbb o un .cmp (una sola parte), o un EventMessage*.bin (FBIN con varias)."""

    def __init__(self, b):
        self.data = b
        self.packed = b[:4] == b"FBIN"
        self.pack = {b"\x10": lz, b"\x30": rle}.get(b[:1])
        if self.packed:
            count, start = struct.unpack_from("<II", b, 4)
            self.head = b[:start]
            self.parts = []
            p = start
            for size in struct.unpack_from("<%dI" % count, b, 12):
                self.parts.append(b[p:p + size])
                p += size
            self.tail = b[p:]
            self.tbbs = [self.open(x) for x in self.parts]
        else:
            if self.pack:
                b = (unlz if self.pack is lz else unrle)(b)[0]
            self.tbbs = [Tbb(b)]

    @staticmethod
    def open(part):
        if part[:1] == b"\x30":
            part = unrle(part)[0]
        return Tbb(part) if part[:4] == b"TBB1" else None

    def messages(self):
        """((parte, bloque, mensaje), bytes) en el orden del juego."""
        for p, t in enumerate(self.tbbs):
            for k, table in (t.tables.items() if t else ()):
                for i, r in enumerate(table.raw):
                    if r is not None:
                        yield (p, k, i), r

    def build(self, new=None, force=False):
        """force: reescribe todo, también lo que no cambió (para la ida y vuelta)."""
        new = new or {}
        if not self.packed:
            if not new and not force:
                return self.data
            out = self.tbbs[0].build({k[1:]: r for k, r in new.items()})
            return self.pack(out) if self.pack else out
        parts = []
        for p, t in enumerate(self.tbbs):
            mine = {k[1:]: r for k, r in new.items() if k[0] == p}
            old = self.parts[p]
            if t and (mine or force):
                old = rle(t.build(mine)) if old[:1] == b"\x30" else t.build(mine)
            parts.append(old)
        head = bytearray(self.head)
        struct.pack_into("<%dI" % len(parts), head, 12, *map(len, parts))
        return bytes(head) + b"".join(parts) + self.tail


ITEMS = ("BtlItemInfo", "ItemBtlEffect", "ItemInfo", "ItemName", "itemIllInfo")


def paths(files):
    files = Path(files)
    return (sorted(files.rglob("*.mbb")) + [files / "Data/Item" / (n + ".cmp") for n in ITEMS]
            + sorted(files.glob("Data/Event/Common/0[01]_*.cmp")) + sorted(files.glob("Data/Event/EventMessage*.bin")))


def roundtrip(files):
    bad = total = messages = 0
    for path in paths(files):
        data = path.read_bytes()
        f = File(data)
        new = {}
        for key, raw in f.messages():
            messages += 1
            try:
                back = to_raw(to_text(raw))
            except ValueError as e:
                bad += 1
                print(path.name, key, e)
                continue
            if back != raw[:len(back)] or raw[len(back):].strip(b"\0"):
                bad += 1
                if bad < 12:
                    print("mensaje distinto:", path.name, key, raw.hex(" ", 2)[:200], "|", to_text(raw)[:120])
            new[key] = back
        total += 1
        if f.build(force=True) != data:
            bad += 1
            print("archivo distinto (estructura):", path.name, len(data), len(f.build(force=True)))
        elif f.build(new) != data:
            bad += 1
            print("archivo distinto (textos):", path.name, len(data), len(f.build(new)))
    print("%d archivos, %d mensajes, %d diferencias" % (total, messages, bad))
    return not bad


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "roundtrip":
        sys.exit(__doc__)
    sys.exit(0 if roundtrip(sys.argv[2]) else 1)
