# Reglas técnicas

Lo que el juego necesita para que el texto no se rompa. Cada regla tiene un número para citarla, y la mayoría la controla `loc.py check` (el chequeo va entre paréntesis). Salen de cómo está hecho el juego, del adaptador y de la sección 8 del encargo: una traducción nunca puede romper el archivo.

## Códigos y saltos

- **T-1** Los códigos `{80XX}` quedan intactos y en el mismo orden que en el original. (`codigos`)
  - `{801E:ID}` y `{801F:ID}`: quién habla. El nombre sale de otra tabla y va fuera de la caja; en el lote llega como `speaker`. `{801F}{8006}` es el demonio de la negociación.
  - `{8003:N}`: color. `{8003:0003}` resalta y `{8003:0001}` vuelve al normal: el resaltado va sobre las mismas palabras que en el original.
  - `{8005}`: delante de cada opción que elige el jugador.
  - `{8065:0003+15}`, `{8066:ID+14}`, `{8068:ID+14}`, `{8067:ID+14}`, `{806C:N+6}` y parecidos: el juego escribe ahí un nombre, un objeto o un número. El `+14` es el hueco que ocupa y no se cambia. Van sin artículo ni participios con género (E-42).
  - `{8098}`: el signo que abre los mensajes del sistema. `{8004:N}`: pausa.
- **T-2** Saltos. El lote trae el texto en **forma de lectura**: sin los saltos que solo servían para que el párrafo cupiera.
  - `{8001}` es un salto fijo (opciones, títulos, renglones en blanco) y `{8002}` abre una página. Van exactamente donde están en el original, ni más ni menos. (`saltos`)
  - Los demás saltos los pone el adaptador, y en los diálogos también las páginas que hagan falta.

## Espacio

- **T-3** La caja: ningún renglón puede pasar del ancho que permite el juego. (`ancho`, `renglones`)
  - **Diálogos** (eventos y negociaciones): 3 renglones de 220 píxeles por página. El inglés llega a 228, pero roza el borde de la caja y solo pasa de 220 en uno de cada 450 renglones. Si la traducción es más larga, el sobrante sigue en otra página; no hace falta acortarla. Las opciones no se parten en páginas.
  - **Lo demás:** el ancho y los renglones más grandes del inglés en el mismo bloque. Es el límite del inglés, no el de la pantalla, así que el aviso no obliga a recortar: se permiten abreviaturas reconocibles, pero nunca se quitan palabras ni se acorta de forma que se pierda el sentido. Si la forma completa no cabe, va completa y con su aviso, y se revisa en el juego. [IVA]
- **T-4** Sin uso: los mensajes no tienen un largo máximo en bytes conocido.

## Caracteres

- **T-5** Solo se usan caracteres que tiene la fuente del juego ([tools/letters.py](tools/letters.py)). (`caracteres`)
  - Las fuentes principales ya traen á é í ó ú ü ñ, sus mayúsculas, ¿ y ¡.
  - Comillas y apóstrofo: los rectos `"` y `'`, que son los que usa el inglés. Puntos suspensivos: tres puntos.
  - No están la raya `—` ni el guion medio `–`.
  - `Font6x7_00`, la más chica, no tiene letras acentuadas: en su lugar saldría un `0`. Falta ver en el juego dónde se usa.

## Qué se traduce

- **T-6** No se traducen ni se exportan (`SKIP` en [tools/adapter.py](tools/adapter.py)): las contraseñas de `Camp/PswdData`, que el juego compara; `Item/BtlItemInfo` e `Item/itemIllInfo`, restos en japonés; las teclas del teclado; y los créditos, que usan otra fuente. Tampoco el relleno de los desarrolladores, reconocido por el texto completo (`FILLER`): «Dummy», «Not used», pruebas y menús de depuración. Si alguno aparece en el juego, se quita de esa lista y se traduce.
- **T-7** Solo se traducen los textos que ve el jugador. Los nombres internos (archivos, etiquetas de las tablas) no se exportan y no se tocan.
- **T-8** Toda línea del lote se traduce completa: ninguna queda vacía, igual al original ni con frases del original (o de la versión de apoyo) mezcladas. (`vacia`, `sin_traducir`, `ingles_mezclado`, `japones_mezclado`)

## Cómo está hecho el juego

- **Mensajes:** en `Data/**/*.mbb`, `Data/Event/EventMessage*.bin`, `Data/Item/*.cmp` y `Data/Event/Common/0[01]_*.cmp`. El formato está descrito en [tools/mtbl.py](tools/mtbl.py).
- **Letras:** un byte por letra, que es su posición en la fuente más uno. El juego amplía cada byte a 16 bits sin signo, así que las letras altas no se confunden con los códigos `80XX`.
- **Ancho:** la letra avanza el ancho de la celda menos sus dos márgenes, guardados en el ejecutable ([tools/font.py](tools/font.py)), más 1 píxel de separación (medido en pantalla el 2026-12-24, `GAP` en [tools/layout.py](tools/layout.py)).
- **ROM:** quedan unos 3,6 MB libres al final. Un archivo que crece y no cabe en su lugar se mueve ahí.
- **Imágenes:** hay texto dibujado en `Data/Tex`; falta revisarlo. En pantalla se vieron en inglés los botones del título (NEW GAME, CONFIG), el aviso legal, los rótulos de las escenas y el texto del video de introducción.

### Voz de cada demonio

`Data/Enemy/NKMBaseTable.tbb`, primera tabla (registros de 100 bytes, en el orden de `Enemy/NKMBaseData/1`), byte 98. Los nombres de las voces se dedujeron por los demonios de cada grupo; no se comprobó en el juego.

| Byte | Voz | Ejemplos |
|---:|---|---|
| 0 | Sin voz de negociación (jefes, eventos) | Mastema |
| 1 | Nakigoe | Thunderbird, Gremlin |
| 3 | Young | Oni, Loki |
| 5 | Gentle | Throne, Vishnu |
| 7 | Ijin | Shiva, Thor |
| 9 | Oldman | Thoth, Dwarf |
| 11 | Girl | Pixie, Alice |
| 13 | Gal | Nekomata, Lilim |
| 15 | Lady | Titania, Scathach |
| 17 | Oldwoman | Hel, Dakini |
| 19 | Beast | Cerberus, Orthrus |
| 21 | Heehaw | Jack Frost, Pyro Jack |
| 23 | Info | Mothman, Legion |
| 25 | Unarigoe | Fenrir, Nue |
| 27 | Unknown | Slime, Ghoul |

No se encontró qué demonios usan Boy.
