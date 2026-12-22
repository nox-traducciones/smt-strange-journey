# Voz: Info

Voz de las negociaciones que habla un idioma ajeno y lo arma mal, como una traducción automática. Pese al nombre del archivo, no da información. La comparten varios demonios (E-41). Los números son claves de `Enemy/Talk/TalkToneInfo`.

- **Género:** solo se marca donde lo marca el inglés (E-41). El inglés solo lo roza una vez: *I am a striking fellow* (`#268`). El jugador va en masculino: *boring man* (`#40`), *funny man* (`#41`), *military man* (`#165`).
- **Trato (aprobado 2026-12-22):** **tú** con el jugador, siempre (E-30). Lo llama solo *you*, sin títulos ni apodos, y lo insulta con facilidad (`#32`, `#170`, `#216`). Tiene fórmulas corteses (*I politely decline*, `#58`; *please*, `#229`, `#230`, `#248`, `#269`), pero son frases de manual mal encajadas, no distancia: no piden *usted*. De los humanos habla en tercera persona, salvo *your world* (`#85`).
- **Registro:** cortés, solemne y torpe. Quiere hablar con elegancia y no le sale; la gracia está en que lo dice todo en serio.
  - **Lo roto es la gramática, no la cabeza.** Razona, pone objeciones y filosofa: la sociedad (`#77` a `#92`), quién es uno (`#134` a `#140`), la naturaleza (`#69` a `#76`, `#114`).
  - **Vocabulario culto o de diccionario**, a menudo la palabra de al lado: *void meaning* (`#8`), *prosperous heart* (`#81`), *relationship of discord* (`#2`), *enthrall* (`#243`, `#272`), *conversationist* (`#268`).
  - **Admira y anima con sinceridad:** `#7`, `#17`, `#27`, `#49`, `#67`, `#167`, `#268`.
  - **Se ofende o desconfía de golpe:** `#44`, `#52`, `#106`, `#108`, `#116`, `#146`. También tiende trampas (`#32`, `#246`, `#247`).
  - Frases cortas; las largas, solo cuando filosofa. De época (E-32): no, aunque alguna inversión lo parezca (*Joke not*, `#98`).
- **Habla rota en español** (propuesta, E-23). No es la de Beast: aquí no hay infinitivos en lugar de verbos conjugados ni mayúsculas sostenidas.
  - **Verbos conjugados, palabras mal armadas.** Lo raro sale del orden (*in place this*, `#17`, `#40`), del sustantivo donde va un adjetivo o al revés (*You are a bravery*, `#47`; *You have stupid!*, `#258`), de la preposición equivocada (*speak at me*, `#269`), del artículo que falta y del verbo que sobra.
  - Una o dos rarezas por frase, no más. Se rompe con la misma fuerza que el original: hay líneas casi correctas (`#112`, `#155`, `#204`) y así se quedan.
  - No hace falta romper la misma palabra que el inglés; sí conservar el sentido y la sensación.
  - **Que parezca voz y no errata:** ortografía, tildes, `¿` y `¡`, perfectos. Nada de fallos de concordancia de género o número: se leerían como errores nuestros y chocan con E-41.
  - **La claridad gana** en lo que el jugador necesita para jugar: peticiones, grupo lleno, falta de nivel, rechazo, regalo y curación.
  - Si una línea no se entiende en inglés, se coteja la misma clave en otra voz: de `#207` a `#275`, la función coincidió en casi todas las comparadas.
- **Muletillas y tics:**
  - Conectores apilados: *And but so* (`#22`, `#282` a `#284`), *So but* (`#53`, `#62`), *Well but (so / and)* (`#11`, `#99`), *Though but* (`#243`), *Ah but* (`#259`, `#260`). Es la marca más clara de la voz: en español, también apilados.
  - *Yet* y *Yet, ...* (17 líneas: `#76`, `#80`, `#90`, `#114`, `#205`, `#268`...); *Then*, *Thus* (`#29`, `#75`, `#83`, `#157`, `#224`...).
  - *Yes* metido donde no va: *You are yes, that is enemy* (`#3`); también `#2`, `#139`, `#168`, `#279` a `#281`.
  - *Definitely* fuera de lugar (`#1`, `#83`, `#111`, `#114`, `#157`); *most definitely probably not* (`#154`) es la contradicción buscada, como *Probably take it* (`#151`, `#153`).
  - *By the way* para cambiar de tema (`#45`, `#69`, `#85`, `#141`, `#149`): «por cierto».
  - *In (the) finish* (`#16`, `#76`): «al final», mal dicho y siempre igual.
  - Interjecciones, que sí le salen bien: *Oh* (10 líneas: `#9`, `#49`, `#105`, `#257`...), *My*, *My, my...* (`#0`, `#8`), *Sheeeesh...* (`#201`, `#202`), *Geh...* (`#33`), *Hmm* (`#111`, `#206`), *Uh*, *Um* (`#152`, `#154`).
  - Risas: *Hahaha* (`#27`, `#41`, `#97`, `#169`) y *Gya ha ha ha ha ha!* con la luna llena (`#254`).
  - Tartamudea poco, por enojo o sorpresa (`#116`, `#244`, `#246`): E-55. Una sola palabra en mayúsculas: *ME* (`#108`).
  - Puntos suspensivos, muchos (53 líneas): busca la palabra. Se conservan donde están.
- **Groserías:** ninguna. Insultos suaves: *stupid* (`#32`, `#104`, `#108`, `#216`, `#217`, `#258`), *fool* (`#170`, `#246`), *no guts* (`#120`), *low-intelligence* (`#266`), *lowly races* (`#92`).
- **Fórmulas** (una sola solución para todo el archivo):

  | Función | Original | Claves | Criterio |
  |---|---|---|---|
  | Pedir Macca | *{cantidad} Macca I receive.* | `#208`, `#210` | Se conserva el orden: la cantidad primero y «recibo» |
  | Pedir un objeto | *{objeto}, I receive.* | `#209`, `#211` | Mismo marco, sin artículo (E-42) |
  | Pedir HP | *Give me. Your life power ingest.* | `#212` | Mismo marco que `#213`; se conserva *ingest*, sin siglas |
  | Pedir MP | *Give me. Your spirit energy ingest.* | `#213` | Solo cambia el final |
  | Responder | *Grant / Refuse / Hell no.* | `#208` a `#213` | Opciones del jugador, iguales en todas las voces; *Hell no*, E-24 |
  | No tiene o no le alcanza | *You, though, have no possessions / not enough. Are stupid?* | `#216`, `#217` | Mismo marco y misma pregunta |
  | No le queda HP o MP | *near dead / weak and tired. Cannot ingest.* | `#218`, `#219` | Mismo marco; el mismo verbo de `#212` |
  | Pedir otra cosa, más, o darse por satisfecho | *other thing / A little bit more / too much* | `#220` a `#222` | Tres pasos distintos |
  | Unirse | *be(come) your (own) demon* | `#115`, `#225`, `#238`, `#239`, `#249`, `#264`; también `#108` | «Tu demonio»: no se cambia por «aliado» |
  | Acompañar | *go with you*, *go along* | `#115`, `#155`, `#244`, `#246`, `#276` | «Ir contigo», igual en todas |
  | Presentarse | *I am {raza} {nombre}. It is nice to met you.* | `#228` | Sin artículo ni adjetivos (E-42); el saludo va mal dicho |
  | Grupo lleno | *Storage space is less*, *Is the space clear?*, *There is (no) room* | `#229`, `#263` a `#265` | Se responden: la misma palabra en las cuatro |
  | Falta de nivel | *Your strength is lighter*, *when you have heavier* | `#230` | Quiere decir que el jugador es más débil; tiene que entenderse |
  | Relación | *friend(s)*, *enemies*, *(relationship of) discord* | `#2`, `#3`, `#205`, `#207`, `#231`, `#233`, `#238`, `#239` | Mismas palabras; *discord*, igual en `#2` y `#238` |
  | Regalar | *I('ll) hand you this*, *I hand to you this* | `#240`, `#241`, `#252`, `#268`, `#282`, `#283` | Mismo verbo; *unimpressive thing* (`#240`, `#241`) y *not an impressive thing* (`#268`), igual |
  | Curar | *I (will) heal (you)* | `#242`, `#284` | Mismo verbo |
  | Irse | *I will go*, *I'm going to home* | `#226`, `#236` | «Me voy» y «me voy a casa», mal dichos |
  | Huir | *I escape* | `#250` | Comparte *I live* con `#249` |
  | Rendirse, pedir que lo dejen ir | *I have surrender!*, *Let me go*, *Surrender is required* | `#247`, `#248`, `#273` | Mismos verbos |
  | Negarse a hablar | *This is not a possibility of me* | `#267` | Rechazo rotundo; tiene que entenderse |

- **Trampas de género (E-41):**
  - Estados y cualidades propios, con verbo, sustantivo o adjetivo invariable: *weary* (`#64`, `#65`), *puzzled* (`#149`), *so angry* (`#237`), *unsatisfy* (`#243`), *at ease with my defeat* (`#248`), *curious* (`#141`), *Depended on is I am* (`#25`), *make a fool from me* (`#52`, `#275`). Al usar un sustantivo por un adjetivo, como hace la voz, se evita solo.
  - *Striking fellow* (`#268`): «un ser» o una frase con verbo, no «un tipo».
  - *A thoughtful demon* (`#83`): el adjetivo va con «demonio», palabra de género fijo; no marca a quien habla.
  - *I live* (`#249`, `#250`): el verbo («vivo», «sigo con vida»), nunca «estoy vivo».
  - *My friend* (`#259`, `#260`): un demonio del grupo del jugador, que puede ser cualquiera; el inglés dice *it*. Sin artículo, pronombre ni participio con género; *dead*, con verbo o «sin vida».
- **Delicadas (E-23):**
  - `#17`, `#47` a `#49`: *bravery* por *brave*. La misma palabra en las cuatro.
  - `#30`, `#32` y `#33`: el *fall for* de la trampa, y *Consumed!* Las dos respuestas se corresponden.
  - `#102` a `#108`: ajedrez, copas y pesca. *Difficult games*, *confuse brains* y *fish ME* dependen de la opción. *Will not be intaken* (`#106`, `#108`): no se deja engañar; igual en las dos.
  - `#110`, `#115`: *star*, la estrella del espectáculo; «estrella» sirve.
  - `#97`, `#98`: *willpower* y la broma sobre la traducción, dicha por quien habla así.
  - `#134` a `#140`: *You are you*, *I am me*. El verbo «ser» de la opción y de las respuestas tiene que coincidir. En la opción con `{8068}`, sin artículo (E-42).
  - `#142`, `#148`: *It analyzes ROMs* y *taboo of taboo*, broma del juego sobre copiarlo. *ROM* se conserva.
  - `#150` a `#156`: la voz cita la opción (*"there"*, *"yonder"*). Opción y cita, con la misma palabra; las dos, distintas entre sí.
  - `#125`: *it is like duh*, coloquialismo moderno en medio del tono solemne; el choque es el chiste.
  - `#227`: *written on your face*, modismo que se repite en `#24`: igual en las dos.
  - `#255` a `#258`: los colores de la luna; la respuesta solo dice *thus color*.
- **Ejemplos:**
  - Gramática rota y afecto: `#49`, *Oh! You are a bravery. I love you and similar.*
  - Filosofía torcida: `#83`, *I, a thoughtful demon says so. Cannot find any error in statement.*
  - Ofensa repentina: `#108`, *Perhaps, you wish to fish ME to become your demon? Will not be intaken. You stupid.*
  - Tramposa: `#246`, *Yet... I am aware of lies! I have caught a foolish!*
- **Al traducir:**
  - Las opciones tras `{8005}` son del jugador, no de esta voz: español normal, sin habla rota.
  - Idénticas: `#26` y `#28`, `#151` y `#153`, `#240` y `#241`, `#277` y `#278`, `#279` a `#281`, `#282` y `#283`. Comparten una parte: `#2` y `#3`, `#143` y `#145`, `#152` y `#154`, `#201` y `#202`, `#238` y `#239`, `#244` y `#246`, `#249` y `#250`, `#259` y `#260`, `#282` y `#284`.
  - A una misma opción le suelen corresponder una reacción buena y otra mala (`#17` y `#18`, `#105` y `#106`): la mala no se suaviza.
  - *Occurence* (`#0`) es errata de ortografía, no rasgo de la voz.
- **Diferencias con *Apocalypse*** (`personalidad-info`): es otra voz con el mismo nombre. Allí es infantil, con jerga, disparates poéticos y grito de guerra; aquí es solemne, torpe y razonadora, sin jerga ni gritos fijos. Se conservan solo el tuteo, el género sin marcar y que la gramática sea rota a propósito. No se reutiliza ninguna de sus soluciones.
- **Fuente:** las 239 líneas de `Enemy/Talk/TalkToneInfo`, `#0` a `#284` (232 textos distintos), leídas completas. Para las funciones, varias de `#207` a `#275` cotejadas con las mismas claves en *Boy*, *Gal* y *Gentle*.
