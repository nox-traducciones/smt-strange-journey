# Voz: Beast

Voz de bestia de las negociaciones. La comparten varios demonios (E-41). Los números son claves de `Enemy/Talk/TalkToneBeast`.

- **Género:** solo se marca donde lo marca el inglés (E-41). El inglés lo insinúa en una sola conversación (`#17`, *MEN SHOULD... ME GREAT EXAMPLE!*); no se añade ninguna marca más. El jugador va en masculino: *GOOD GUY* (`#29`, `#31`), *MEN* (`#15`, `#17`, `#18`). En `#19` lo trata de mujer porque el jugador se lo dice en broma (`#14`).
- **Trato (aprobado 2026-12-22):** **tú** con el jugador, siempre (E-30). Lo llama *YOU* o *HUMAN*, sin títulos. La única cortesía es un juego: *MILADY* (`#19`). De los humanos en general habla en tercera persona.
- **Registro:** habla rota de animal, siempre en MAYÚSCULAS (E-56): *ME* por *I*, *US* por *we*, *YOU* por *your*, negación con *NO*, sin artículos y casi sin verbo *to be*.
  - **Una voz franca, impulsiva y ruidosa.** Pasa del entusiasmo a la furia de una línea a otra (`#43`, `#44`). Se burla y tiende trampas (`#33`, `#63`, `#224`, `#246`), pero reconoce el mérito ajeno y agradece (`#9`, `#47`, `#169`, `#249`).
  - **Juzga todo con la ley de lo salvaje:** fuerza, instinto, olfato, territorio, manada y comida (`#24`, `#31`, `#60`, `#79`, `#163`, `#165`). Desprecia la cobardía y a quien no respeta la comida (`#34`, `#154`).
  - **No es tonta.** Cuando habla de los humanos (`#69` a `#92`, `#114`, `#123`) va más lenta, con puntos suspensivos, y usa palabras cultas: *REGULATIONS*, *TABOO*, *SOLITARY*, *ESSENCE*. Se conservan: lo roto es la gramática, no el vocabulario.
  - De época (E-32): no.
- **Habla rota en español** (propuesta, E-23): la misma solución de *Apocalypse*, para que las dos bestias hablen igual.
  - Verbos en infinitivo, con el sujeto a la vista: «YO», «TÚ», «NOSOTROS». Negación normal, con «NO» delante.
  - Sin artículos, y sin *ser* ni *estar* cuando se entiende sin ellos. Posesivos correctos: «MI», «TU».
  - Nada de faltas de ortografía. Tildes, `¿` y `¡`, completos, también en mayúsculas: «TÚ» y «TU» se distinguen solo por la tilde.
  - El inglés a veces conjuga o dice *MY* e *I* (`#63`, `#107`, `#114`, `#116`, `#160`, `#264`). Son descuidos, no un cambio de registro: el español sigue igual de roto.
  - Si la frase no se entiende a la primera, gana la claridad: se repone la palabra que falta.
- **Muletillas y tics** (cada sonido, con una sola grafía en todo el archivo):
  - *HRR...* y *HRRH...* son la marca de la voz (45 líneas: `#0`, `#31`, `#197`, `#201`, `#270`...): resoplido, de sorpresa, de resignación o de gusto.
  - *HRMM...*, al pensar o al dudar (31 líneas: `#5`, `#37`, `#71`, `#206`...).
  - *GRRRR...*, *GRAAH...!*, *GRAAAAAAAH...!*, solo de enojo o asco (15 líneas: `#8`, `#28`, `#176`, `#235`, `#258`).
  - Aullido: *AWOOOOOO!* de entusiasmo (`#43`, `#51`) y *AWOOOOOON!* con la luna llena (`#254`, `#255`) o de pena (`#260`). En *Apocalypse* es «¡AUUUUUUUUU!».
  - *HA HA (HA)* al burlarse o alegrarse (`#23`, `#33`, `#55`, `#63`, `#147`, `#224`): «JA, JA», con las mismas risas.
  - *ALL RIGHT!* al decidirse (18 líneas: `#0`, `#11`, `#203`, `#225`, `#240`...).
  - *ME SEE...* por *I see* (`#7`, `#9`, `#41`, `#79`, `#83`, `#97`, `#115`, `#119`, `#121`): equivale a «ya veo», en habla rota y siempre igual. En `#33` y `#98` es otra cosa.
  - *KNOW YOU PLACE* (`#72`, `#112`, `#199`), *YOU PRETTY SMART* (`#57`, `#107`, `#115`), *WILD* (13 líneas: `#15`, `#24`, `#47`, `#165`...; «lo salvaje»).
  - Palabras repetidas por entusiasmo: *NO NO NO* (`#12`), *ROUND, ROUND* (`#254`), *HOT! HOT! HOT!* (`#257`).
  - Tartamudea muy poco, por susto (`#0`, `#122`, `#179`, `#248`): E-55. Aquí no hay acotaciones entre asteriscos.
- **Groserías:** ninguna. Insultos simples: *COWARD* (`#8`), *IDIOT*, *STUPID* (`#32`, `#60`, `#108`), *PUNY HUMAN* (`#72`), *SPINELESS* (`#130`), y *CHICKEN*, que es el suyo (`#34`, `#48`, `#116`, `#170`). «Gallina» sirve en las cuatro, también con el olor de `#34`. Lo más duro es la amenaza de comerse al jugador y *GET ON KNEES AND BEG!* (`#28`).
- **Fórmulas** (una sola solución para todo el archivo):

  | Función | Original | Claves | Criterio |
  |---|---|---|---|
  | Pedir Macca | *GIVE {cantidad} MACCA!* | `#208`, `#210` | «DAR» + cantidad, en las dos |
  | Pedir un objeto | *GIVE {objeto}!* | `#209`, `#211` | «DAR» + objeto, sin artículo (E-42) |
  | Pedir HP | *ME EAT YOU LIFE ENERGY!* | `#212` | Mismo marco que `#213`; se conserva *EAT*, sin siglas |
  | Pedir MP | *ME EAT YOU MIND POWER!* | `#213` | Solo cambia el final |
  | Responder | *Grant / Refuse / Hell no.* | `#208` a `#213` | Opciones del jugador, iguales en todas las voces; *Hell no*, E-24 |
  | No le alcanza | *YOU NO HAVE (ENOUGH / ANY LEFT)* | `#216` a `#219` | Mismo marco; `#218` (*HALF DEAD*) y `#219` (*EXHAUSTED*) se distinguen |
  | Pedir otra cosa, más, o darse por satisfecho | *ANOTHER THING / NOT ENOUGH YET / ME SATISFIED!* | `#220` a `#222` | Tres pasos distintos |
  | Unirse | *ME (WILL) BE YOU DEMON* | `#99`, `#179`, `#225`, `#230`, `#264`, `#276` | «SER TU DEMONIO»: no se cambia por «aliado» |
  | Acompañar | *(ME) GO WITH YOU* | `#43`, `#238`, `#239`, `#249` | Mismo verbo |
  | Presentarse | *ME {raza} {nombre}! NICE TO MEET!* | `#228` | Sin artículo ni adjetivos (E-42) |
  | Grupo lleno | *STOCK FULL*, *MAKE ROOM*, *NONE!* | `#229`, `#263`, `#265` | Las tres se responden: mismas palabras |
  | Compañeros o enemigos | *COMRADES*, *ENEMIES* | `#1`, `#3`, `#205`, `#207`, `#231`, `#233`, `#239` | «CAMARADAS», sin género, y «ENEMIGOS» |
  | Llevarse mal | *NO GET ALONG* | `#2`, `#238` | Igual en las dos |
  | Regalar | *YOU TAKE THIS!*, *ME GIVE THIS* | `#227`, `#240`, `#241`, `#252`, `#268`, `#282`, `#283` | «TOMAR» y «DAR» |
  | Curar | *ME HEAL YOU!* | `#242`, `#284` | Mismo verbo |
  | Irse | *(ME) GO HOME*, *LEAVING NOW* | `#226`, `#236`, `#245`, `#247` | *GO HOME*, igual en las tres primeras |
  | Huir | *ME RUN AWAY!* | `#250` | Distinto de *GO HOME* |
  | Rendirse | *YOU WIN!*, *ME ADMIT DEFEAT*, *LET (ME) GO* | `#248`, `#251`, `#252`, `#273` | Mismos verbos |
  | Volver al combate | *HURRY UP AND FIGHT!* | `#235`, `#253` | Igual en las dos |
  | Amenazar | *ME EAT YOU WHOLE!* | `#32`, `#33`, `#168`, `#237`; con variantes, `#12`, `#50`, `#255` | Propuesta: «DE UN BOCADO». «ENTERO», la forma de *Apocalypse*, falla en `#12`: ahí el comido es el demonio (E-41) |

- **Trampas de género (E-41):**
  - Estados y cualidades propios, con verbo, sustantivo o adjetivo invariable: *HUNGRY* (`#61`), *IMPRESSED* (`#97`), *SURPRISED* (`#105`), *STUDIOUS* (`#121`), *INTERESTED* (`#125`, `#141`), *STRONGEST* (`#147`), *PICKY* (`#125`, `#149`), *SATISFIED* (`#222`), *BORED* (`#236`), *TROUBLED* (`#243`), *TIRED* (`#253`), *GENEROUS* (`#274`). *STRONG* es «fuerte».
  - *LOSER* dicho de sí mismo (`#249`): con el verbo «perder».
  - «NOSOTROS» y los plurales incluyen al jugador: no marcan al demonio.
  - *ME FRIEND* y *HIM* (`#259`, `#260`): un demonio del grupo del jugador, que puede ser cualquiera. Sin pronombre, artículo ni participio con género. *ME FRIENDS* (`#266`), en plural, no da problema.
  - Opciones del jugador que hablan del demonio, mismo cuidado: *Shake, boy!* (`#22`).
- **Delicadas (E-23):**
  - `#22`, `#27` y `#28`: *Shake* es la orden que se da a un perro. Una respuesta la toma por un apretón de manos y la otra, por un insulto a una mascota: la opción tiene que servir para las dos.
  - `#14`, `#17` y `#18`: *cool* («genial» y «frío») contra *HOT SOUL* y *HEAT YOU UP*.
  - `#122`: intenta decir *Schwarzwelt* y se muerde la lengua (*SCHWARCH! O-OWWW!*). Depende de la forma del glosario. `#121` da además su significado, *BLACK HORIZON*.
  - `#126` y `#132`: se burla de la palabra *BON-BONS*, pero la opción dice *Sweets*. La opción y la burla tienen que coincidir en español.
  - `#24`: *MINE IS MINE! YOURS IS MINE!* y *BEAST-ISM*, lema y palabra inventada.
  - `#6` y `#11`: *To eat demons* se entiende como «comer con demonios»; `#12` lo toma al pie de la letra.
  - `#251`: *YOU DEMON!* es un insulto con gracia, porque lo dice un demonio. No es *YOU DEMON* por «tu demonio» (`#225`) ni la exclamación de E-24.
- **Ejemplos:**
  - Impulsiva: `#0`, *HRR...! YOU TALK TO ME!? WH-WHAT ME DO...?*
  - Ley de lo salvaje: `#24`, *MINE IS MINE! YOURS IS MINE! THAT RULE OF WILD!*
  - Reflexiva: `#73`, *NATURE'S LIFE FORCE... BIG. WILL GET BETTER SOME DAY...*
  - Tramposa: `#246`, *...ME LIE! SURPRISE ATTACK! YOU STILL TOO NAIVE!*
- **Al traducir:**
  - Las opciones tras `{8005}` son del jugador, no de esta voz: español normal, sin mayúsculas sostenidas ni habla rota.
  - Idénticas: `#240` y `#241`, `#277` y `#278`, `#279` a `#281`, `#282` y `#283`. Casi idénticas: `#144` y `#146`, `#175` y `#177`, `#176` y `#178`, `#238` y `#239`. Comparten una parte: `#2` y `#3`, `#201` y `#202`, `#235` y `#237`, `#244` y `#246`, `#259` y `#260`.
  - A una misma opción le suelen corresponder una reacción buena y otra mala (`#7` y `#8`, `#31` y `#32`): la mala no se suaviza.
- **Diferencias con *Apocalypse*** (`personalidad-beast`): se conservan el tuteo, las mayúsculas y el habla rota con infinitivos. Aquí es más habladora, bromista y reflexiva, y resopla (*HRR*) mucho más. Allí se alía; aquí es «tu demonio». Aquí pide HP y MP como comida, sin los cuatro grados de allá, y no hay «ADIÓS...» fijo, asteriscos ni narración.
- **Fuente:** las 246 líneas de `Enemy/Talk/TalkToneBeast`, `#0` a `#284` (241 textos distintos), leídas completas. Para las funciones, varias de `#226` a `#284` cotejadas con las mismas claves en *Young* y *Girl*. Para el habla rota, la traducción de la misma voz en *Apocalypse*.
