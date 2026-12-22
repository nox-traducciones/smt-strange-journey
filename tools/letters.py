"""Las letras del juego: cada byte del texto es la posición del glifo en la fuente, más uno.

Font11x13_00 y Font9x9_00 traen los mismos glifos y en el mismo orden: el ASCII, los símbolos
de Windows-1252 y las letras acentuadas. Las españolas ya están: no hay que dibujar ninguna.
Lo que no está en esta tabla se escribe {#XX} (el byte en hexadecimal).
"""
ASCII = "".join(map(chr, range(0x20, 0x7F)))                       # bytes 0x01 a 0x5F
HIGH = ("€‚„…ˆŒ‘’“”•˜™›œ¡¢£¨©®°±´·¿"                              # desde 0x60
        "ÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖ×ØÙÚÛÜÝß"
        "àáâãäåæçèéêëìíîïðñòóôõö÷øùúûüý→←↑↓«»ªº")
CHARS = ASCII + HIGH
BY_BYTE = {i + 1: c for i, c in enumerate(CHARS)}
BY_CHAR = {c: i for i, c in BY_BYTE.items()}
SPANISH = "áéíóúüñÁÉÍÓÚÜÑ¿¡"
assert BY_CHAR["~"] == 0x5F and BY_CHAR["’"] == 0x67 and BY_CHAR["¿"] == 0x79
assert BY_CHAR["×"] == 0x91 and BY_CHAR["÷"] == 0xB0 and BY_CHAR["º"] == 0xBE
assert all(c in BY_CHAR for c in SPANISH)
