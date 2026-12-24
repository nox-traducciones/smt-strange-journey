#!/usr/bin/env python3
"""Arma el paquete de una versión: parche .xdelta, instalador .exe y LEEME.txt.

    python3 tools/release.py VERSIÓN JUEGO.nds

1. Arma la ROM traducida con adapter.py (en ../local/smt-strange-journey/dist/).
2. Crea el parche con xdelta3 (`-S none`, para que el instalador lo lea) y lo comprueba aplicándolo.
3. Llena release/patcher.cs y release/LEEME.txt, compila el instalador con el csc.exe de
   .NET Framework 4 (Windows, desde WSL) y lo prueba: la ROM que escribe tiene que ser idéntica.
4. Empaqueta smt-strange-journey-esp-VERSIÓN.zip en ../local/smt-strange-journey/dist/.

La ROM traducida queda en dist/ para las pruebas; nunca se publica. Las variables XDELTA3 y CSC
cambian la ruta de esos programas.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import zipfile
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adapter  # noqa: E402
from nds import SHA1  # noqa: E402

DIST = adapter.LOCAL / "dist"
TEMPLATES = adapter.ROOT / "tools" / "release"
XDELTA3 = os.environ.get("XDELTA3") or shutil.which("xdelta3") or "xdelta3"
CSC = os.environ.get("CSC", "/mnt/c/Windows/Microsoft.NET/Framework64/v4.0.30319/csc.exe")
EXE = "Instalar Strange Journey en español.exe"


def sums(path):
    b = Path(path).read_bytes()
    return {"size": len(b), "crc32": "%08x" % zlib.crc32(b), "md5": hashlib.md5(b).hexdigest(),
            "sha1": hashlib.sha1(b).hexdigest()}


def winpath(p):
    return subprocess.check_output(["wslpath", "-w", str(p)], text=True).strip()


def dots(n):
    return "{:,}".format(n).replace(",", ".")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    version, orig = sys.argv[1:]
    DIST.mkdir(parents=True, exist_ok=True)
    name = "smt-strange-journey-esp-" + version
    rom, patch, leeme, cs, exe = (DIST / x for x in (
        name + ".nds", name + ".xdelta", "LEEME.txt", "patcher.cs", "instalador.exe"))
    o = sums(orig)
    if o["sha1"] != SHA1:
        sys.exit("No es la ROM esperada: %s" % o)
    adapter.build(orig, rom, False)
    n = sums(rom)

    subprocess.check_call([XDELTA3, "-e", "-9", "-S", "none", "-A", "-B", str(1 << 28), "-f", "-s", orig, rom, patch])
    test = DIST / "prueba.nds"
    try:
        subprocess.check_call([XDELTA3, "-d", "-f", "-s", orig, patch, test])
        if sums(test) != n:
            sys.exit("El parche no reproduce la ROM traducida.")
        print("Parche comprobado con xdelta3")

        fill = {"VERSION": version, "PATCH": patch.name, "EXE": EXE,
                "ORIG_SIZE": dots(o["size"]), "NEW_SIZE": dots(n["size"])}
        for k in ("crc32", "md5", "sha1"):
            fill["ORIG_" + k.upper()], fill["NEW_" + k.upper()] = o[k], n[k]
        text = (TEMPLATES / "LEEME.txt").read_text(encoding="utf-8")
        for k, v in fill.items():
            text = text.replace("{%s}" % k, v)
        if "{" in text:
            sys.exit("LEEME.txt: falta llenar algo")
        leeme.write_text(text, encoding="utf-8-sig", newline="\r\n")

        src = (TEMPLATES / "patcher.cs").read_text(encoding="utf-8")
        for k, v in (("VERSION", version), ("SRC_SIZE", o["size"]), ("SRC_MD5", o["md5"]),
                     ("DST_SIZE", n["size"]), ("DST_MD5", n["md5"])):
            src = src.replace("@%s@" % k, str(v))
        if re.search(r"@[A-Z_0-9]+@", src):
            sys.exit("patcher.cs: falta llenar algo")
        cs.write_text(src, encoding="utf-8-sig")
        subprocess.check_call([CSC, "-nologo", "-optimize+", "-target:exe", "-codepage:65001", "-out:" + winpath(DIST) + "\\" + exe.name,
                               "-resource:%s,patch.xdelta" % winpath(patch), winpath(cs)])
        exe.chmod(0o755)
        test.unlink()
        subprocess.check_call([str(exe), winpath(orig), winpath(DIST) + "\\" + test.name])
        if sums(test) != n:
            sys.exit("El instalador no reproduce la ROM traducida.")
        print("Instalador comprobado")
    finally:
        test.unlink(missing_ok=True)
        cs.unlink(missing_ok=True)

    pack = DIST / (name + ".zip")
    with zipfile.ZipFile(pack, "w", zipfile.ZIP_DEFLATED) as z:
        for path, arc in ((exe, EXE), (patch, patch.name), (leeme, leeme.name)):
            z.write(path, arc)
    print("Paquete: %s (%d KB)" % (pack, pack.stat().st_size // 1024))
    print("Original: ", o)
    print("Traducida:", n)


if __name__ == "__main__":
    main()
