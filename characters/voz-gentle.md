# Voz: Gentle

Voz de caballero de las negociaciones. La comparten varios demonios (E-41). Los números son claves de `Enemy/Talk/TalkToneGentle`.

- **Género:** solo se marca donde lo marca el inglés (E-41). El inglés se presenta como un *gentleman* en cinco líneas y como *a man* en otra: ver «Trampas de género». El jugador sí va en masculino: *sir* (48 líneas), *a man like you* (`#6`), *a shallow man* (`#48`), *fellow* (`#59`), *fighting man* (`#169`).
- **Trato (aprobado 2026-12-22):** **usted** con el jugador, siempre, como excepción a E-30. Lo sostienen los tratamientos (*sir*, *my dear sir*, *my good sir*) y lo mucho que habla de modales y etiqueta (`#24`, `#29`, `#64`, `#268`). No pasa al *tú* cuando insulta, amenaza (`#50`, `#132`, `#237`) o suplica (`#248`, `#273`). A los humanos en general (*your lot*, *you humans*, *your kind*), *ustedes* o «los humanos» (`#74`, `#76`, `#102`).
- **Registro:** formal, elegante y conversador, de caballero inglés anticuado. Frases completas, rodeos corteses y vocabulario cuidado, pero con contracciones y giros de sobremesa: es un tertuliano, no un juez ni un notario.
  - **Cortés y condescendiente a la vez.** Da por hecho que los humanos son inferiores y lo dice con toda amabilidad (`#8`, `#135`, `#149`). Hasta sus elogios llevan esa salvedad: *Good show, for a human* (`#167`; también `#9`, `#39`).
  - **Cuando algo le gusta,** elogia con generosidad y razona por qué (`#7`, `#11`, `#97`, `#139`).
  - **Cuando algo le ofende,** se indigna por la falta de modales más que por el fondo (`#24`, `#72`, `#180`), o contesta con ironía fría (`#58`, `#100`, `#148`).
  - **Amenaza sin perder la compostura** (`#20`, `#66`, `#132`, `#154`, `#237`). La cortesía y la amenaza van juntas en la misma frase: no se quita ninguna de las dos.
  - **Al suplicar** se quiebra y tartamudea, pero sigue hablando como siempre (`#248` a `#252`, `#273`).
  - De época (E-32): poco. *I shall* (16 líneas), *Surely you jest* (`#147`), *What say you, sir?* (`#197`). Es más anticuado que solemne: español cuidado y actual, sin arcaísmos.
- **Muletillas y tics:**
  - *Sir* y *(my) dear sir* son su marca (48 líneas; *dear sir* en `#24`, `#30`, `#41`, `#42`, `#44`, `#90`, `#226`, `#268`; *my good sir* en `#143`): «señor», «estimado señor», con una forma fija para cada una. Va donde el inglés lo pone; muchas veces es el golpe de la frase (`#50`, `#122`, `#132`, `#258`).
  - Risa: *Hoh hoh* y variantes (`#43`, `#59`, `#63`, `#67`, `#105`, `#107`, `#169`, `#200`, `#224`), más larga cuando se desborda (`#66`, `#147`, `#254`, `#271`): «Jo, jo», como en *Apocalypse*. *Hahaha* (`#25`, `#147`) es otra risa: «Jajaja».
  - Para abrir: *Ah...* (unas 20 líneas), *Hm...*, *Hmm*, *Mmm...*, *Well then*, *Very well, then*, *I see...*, *Dear me* / *Oh dear* (`#32`, `#103`, `#168`, `#170`, `#265`), *I say* (`#69`, `#97`, `#266`).
  - Reconoce lo que siente como si le costara: *I confess*, *I admit*, *I must say*, *I daresay* (`#9`, `#23`, `#39`, `#43`, `#123`, `#127`, `#168`, `#227`).
  - Atenúa: *rather* (unas 20 líneas), *quite*, *a bit*, *somewhat*, *a tad*. «Bastante» o «un tanto», sin repetir siempre el mismo.
  - Remate *no?* (`#26`, `#42`, `#130`, `#136`, `#141`, `#147`, `#200`): «¿no?» o «¿no es así?».
  - Repite para subrayar: *most displeased, dear sir, most displeased* (`#42`), *the height, the very height* (`#180`), *most disappointed, sir, MOST disappointed* (`#261`, con mayúsculas: E-56), *a jest, a grand jest* (`#254`).
  - Interjecciones anticuadas: *Pshaw* (`#122`, `#203`), *Harrumph* (`#199`), *Pah* (`#245`), *What the deuce* / *Why the deuce* (`#10`, `#52`), *What cheek...!* (`#72`), *What rubbish...* (`#88`). Un equivalente suave y breve, sin regionalismos (E-13). *The deuce* es más leve que «qué demonios».
  - Tartamudea por asombro o miedo (`#97`, `#180`, `#248`, `#250`, `#252`): E-55. *Ngh...* de dolor (`#247`, `#251`, `#273`).
  - Entre paréntesis, lo que piensa (`#272`).
- **Groserías:** ninguna. Insulta con palabras de salón: *simpleton* (`#18`), *dunce* (`#60`, `#104`), *fool* (`#10`, `#170`, `#246`), *pitiful wretch* (`#132`), *feckless* (`#138`, `#261`). Lo más fuerte: *Vile, base, filthy human!* (`#180`). No se sube la intensidad (E-22).
- **Fórmulas** (una sola solución para todo el archivo):

  | Función | Original | Claves | Criterio |
  |---|---|---|---|
  | Pedir Macca | *May I have {cantidad} Macca?* | `#208`, `#210` | Pregunta cortés en *usted*, igual en las dos |
  | Pedir un objeto | *May I have a {objeto}?* | `#209`, `#211` | El mismo verbo que con Macca; objeto sin artículo (E-42) |
  | Pedir HP | *Will you share a bit of vitality?* | `#212` | Mismo marco que `#213`; «vitalidad», no las siglas |
  | Pedir MP | *Will you share a bit of energy?* | `#213` | Solo cambia la última palabra |
  | Responder | *Grant / Refuse / Hell no.* | `#208` a `#213` | Opciones del jugador, iguales en todas las voces; *Hell no*, E-24 |
  | Pedir más, darse por satisfecho | *...some ways short of being enough. / That should suffice* | `#221`, `#222` | Pareja: «no basta» y «basta», con el mismo verbo |
  | No le alcanza | *you have none / don't seem to have enough / much left* | `#216` a `#219` | `#216` y `#217` comparten la situación incómoda (*awkward*); `#218` y `#219` son idénticas |
  | Unirse | *become your demon*, *I will be your demon* | `#225`, `#261`, `#276` | «Ser su demonio»: no se cambia por «aliado». En `#23`, *ally* sí es «aliado» |
  | Contrato, acuerdo | *form a contract*, *withdraw from our agreement* | `#225`, `#238`, `#239` | Dos palabras distintas en inglés: «contrato» y «acuerdo» |
  | Presentarse | *I am {raza} {nombre}. It's a pleasure to make your acquaintance, sir.* | `#228` | Sin artículo ni adjetivos (E-42). «Es un placer», no «encantado» |
  | Grupo lleno, nivel bajo | *...Or so I'd say if...* | `#229`, `#230` | Mismo comienzo: siguen a la presentación (`#228`) |
  | Reencuentro | *a place for me*, *that spot*, *full to the brim* | `#263` a `#265` | Se responden: mismas palabras |
  | Llevarse bien o no | *get on (very) well*, *reach an understanding* | `#2`, `#231`, `#233`, `#234`, `#238`, `#259` | «Llevarse bien» y «entenderse», cada una con la suya |
  | Romper el trato | *A thousand pardons, but I must withdraw...* | `#238`, `#239` | Segunda página idéntica |
  | Regalar | *Please accept this, with my compliments*, *a humble token of my esteem* | `#240`, `#241`, `#268`, `#279`, `#280`, `#282`, `#283` | *Token of my esteem*, igual en todas |
  | Curar | *allow me to heal you*, *I shall heal you* | `#242`, `#284` | Mismo verbo; `#284` termina como `#282` |
  | Irse | *I'll be on my way*, *I shall take my leave now* | `#156`, `#226`, `#236` | «Me retiro» y variantes corteses |
  | Rendirse | *I admit defeat!* | `#248`, `#273` | Igual en las dos |

- **Trampas de género (E-41):**
  - *Gentleman* dicho de sí mismo: `#67`, `#112`, `#257`, `#270`, `#274`. La palabra pasa a la conducta: «caballerosidad», «modales», «cortesía», «digno de un caballero». No sirven «soy un caballero» ni «como caballero que soy». `#62` (opción del jugador, *not of gentlemen*) y `#67` se responden: comparten la palabra que se elija. En `#258` y `#268` el caballero es el jugador, y ahí sí va.
  - `#248`: *strike down a man without a will to fight* habla de sí mismo; «alguien» o «quien», sin «hombre».
  - *We demons* (`#20`, `#41`, `#93`, `#104`, `#149`): «los demonios» con el verbo en primera persona, sin «nosotros».
  - Estados de ánimo, que esta voz nombra sin parar: *impressed* (`#7`, `#9`, `#139`, `#167`), *flattered* (`#23`), *disappointed* (`#34`, `#168`, `#261`), *displeased* (`#42`), *surprised*, *shocked*, *taken aback* (`#53`, `#69`, `#90`, `#162`), *intrigued*, *curious* (`#19`, `#41`, `#97`, `#141`), *moved* (`#227`), *busy* (`#28`), *I'm saved* (`#250`). Con verbo o sustantivo («me impresiona», «qué decepción»), sin participio.
  - Comparaciones: *of like minds* (`#1`), *birds of a feather* (`#205`), *stronger than I* (`#167`, donde «fuerte» no marca género).
  - En `#259` a `#261`, *one of my fellows*, *a brilliant man* y *he* son un demonio del grupo del jugador, que puede ser cualquiera: sin «hombre», pronombre ni participio con género.
- **Delicadas (E-23):**
  - `#94`: *Conversation finds a way!* parece un guiño a *Jurassic Park* (*Life finds a way*). `#99` y `#100` responden a esa opción y tienen que funcionar con ella.
  - `#98`: *demonese*, idioma inventado.
  - `#102` y `#107`: *distant neighbors* se cita entre comillas; mismas palabras que la opción.
  - `#103`: *the cut direct*, negarle el saludo a alguien. `#88`: *sub rosa*, en secreto.
  - `#154`: solo viajaría con un humano llevando su ataúd. El humor negro se conserva.
  - `#174` y `#180`: la opción de ver a través de la ropa y su indignación.
  - `#256` a `#258`: vino rojo sangre o vino blanco espumoso; el gusto decide si el jugador es un caballero.
  - `#277` y `#278`: *add a spot of color to it*, sin más contexto.
  - Erratas o descuidos del inglés: `#58` (*taking* por *acting*), `#97` (*unpredecented*), `#177` (*bide your team* por *time*), `#262` (*I do allow as*). Se traduce el sentido, sin imitarlos.
- **Ejemplos:**
  - Elogio condescendiente: `#17`, *It seems you humans have quite a bit of pluck! I shall revise my opinion of you accordingly.*
  - Ofensa por los modales: `#24`, *My dear sir, it is the height of rudeness to speak to an unfamiliar demon with recruitment in mind.*
  - Amenaza cortés: `#132`, *Your soul, sir, is dead; I shall send your body to join it.*
  - Tramposo: `#246`, *...Fool! Did you honestly believe I meant it!?*
- **Al traducir:**
  - Las opciones tras `{8005}` son del jugador, no de esta voz: sin tics. El *usted* de esta ficha es el del demonio; el trato del jugador hacia él no se decide aquí.
  - Idénticas: `#218` y `#219`, `#240` y `#241`, `#277` y `#278`, `#279` a `#281`, `#282` y `#283`. En otras voces `#281` acompaña una curación (*Boy*): que *Here* no obligue a que haya un objeto. Comparten el comienzo: `#244` y `#246`, `#259` y `#260`.
  - A una misma opción le suelen corresponder una reacción buena y otra mala (`#7` y `#8`, `#139` y `#140`): la mala no se suaviza.
- **Diferencias con *Apocalypse*** (`personalidad-gentle`): se conservan el *usted* (aprobado allí), la risa «Jo, jo» y la manera de esquivar *gentleman*. Cambia el carácter: allí es sádico, de época y habla de negocios; aquí es más charlatán y curioso, usa contracciones, llama *sir* al jugador sin parar y se fija sobre todo en los modales. Aquí pide con *May I have* y no con *Could you spare me*, y pide HP y MP con una sola fórmula cada uno, sin los cuatro grados de allá.
- **Fuente:** las 254 líneas de `Enemy/Talk/TalkToneGentle`, `#0` a `#284` (248 textos distintos), leídas completas. Para el trato y las fórmulas, `personalidad-gentle.md` y DECISIONS (2026-11-10) de *Apocalypse*.
