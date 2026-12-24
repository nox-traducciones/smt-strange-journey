# Herramientas

Python 3, sin dependencias (`release.py` usa `xdelta3` y el compilador de .NET Framework 4 de Windows, desde WSL). Se corren desde la raíz del proyecto; los archivos del juego van en `../local/smt-strange-journey/`.

| Script | Qué hace |
|---|---|
| `nds.py` | Lee la ROM, extrae sus archivos y la arma con otros |
| `mtbl.py` | Lee y escribe los mensajes. `roundtrip` comprueba la ida y vuelta |
| `adapter.py` | `export` pasa el inglés al formato del kit; `build` arma la ROM con `translation/`, o la de prueba con `--pseudo` |
| `terms.py` | Cruza los nombres del juego con las traducciones oficiales de la serie y saca los candidatos del glosario |
| `layout.py` | Mide los renglones en píxeles y los parte |
| `letters.py` | Las letras de la fuente y su código |
| `font.py` | El ancho de cada letra |
| `blz.py` | Descomprime el ejecutable (arm9), para comprobar los anchos |
| `release.py` | Arma el paquete de una versión: parche, instalador de Windows (`release/patcher.cs`) y `LEEME.txt`, y los comprueba |
| `hooks.py` | Los controles propios de este juego para `loc.py check` |

```sh
python3 tools/nds.py extract JUEGO.nds ../local/smt-strange-journey
python3 tools/mtbl.py roundtrip ../local/smt-strange-journey/files
python3 tools/adapter.py export
python3 tools/adapter.py build JUEGO.nds SALIDA.nds
python3 tools/release.py VERSIÓN JUEGO.nds
```
