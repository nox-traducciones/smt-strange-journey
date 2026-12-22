# Pendientes

La cola del usuario: lo que ninguna regla cubre, las líneas delicadas con su solución provisional, los términos por decidir y los choques entre documentos. Nada de esto cambia el texto hasta que el usuario lo decide.

Formato: `- [ ] \`clave\` (rol, motivo): «fragmento» → «propuesta». Por qué.` `loc.py findings` agrega aquí, solo, los hallazgos sin regla de cada lote. Lo decidido pasa a DECISIONS.md y se borra de aquí. En la prueba en el juego, `loc.py pending --issue` copia la lista a un issue de GitHub para tenerla al lado mientras se juega.

## Para la prueba en el juego

Se deciden al ver la pantalla.

- [ ] Fuente chica (`Font6x7_00`): en la ROM de prueba, anotar dónde sale un `0` en lugar de una letra con tilde.
- [ ] Imágenes con texto (`Data/Tex`): ver cuáles se muestran y decidir si se traducen.

- [ ] Nombres insertados: el juego podría cortarlos a 14 letras. Mirar «Ramera babilónica», «Cacería Salvaje», «Liebre de Inaba» y las fuentes largas («F. Jinete pálido»).
- [ ] Nombres anchos: objetos de más de 91 px, habilidades de más de 82 y razas de más de 35. Abreviar los que se corten.

## Del glosario y las fichas

- [ ] `Item/ItemInfo#1375` a `#1380` (terminólogo, acertijo, E-23): los días de la semana en inglés, uno por página, con nombres de dioses → rehacerlo con los días en español. Ver antes si el jugador escribe la respuesta.
- [ ] `Event/EventMessageDeck/0#15` (terminólogo, sigla, E-23): la expansión de *Demonica* resalta sus letras → dejarla en inglés.
- [ ] `Event/EventMessageDeck/0` (perfilador, término): «demon chick» (unas 40 líneas) → falta una forma fija.
- [ ] `Enemy/Talk/TalkToneHeehaw#255`, `Enemy/Talk/TalkToneBoy#255` (perfilador): «moon surface» y «Moon Phase» parecen el mismo juego → un solo nombre.
- [ ] `Event/EventMessageDungeonGimmic05/9#41`, `Event/EventMessageControlRoom/1#77`, `Event/EventMessageDungeonGimmic04/2#301` (perfilador): la voz no suena a quien figura → comprobar en el juego quién habla.
- [ ] `Item/ItemInfo#42` (terminólogo, error del original): dice «Elec» y la habilidad es de viento → «viento».
- [ ] Estados «Strain» y «Fly»: «Fatiga» y «Mosca» no se pudieron confirmar en ningún texto → verlos en el juego.
- [ ] Fichas de las voces: las risas, los vocativos y las fórmulas marcadas «propuesta» → confirmarlas con el piloto.

## De los lotes

- [ ] `Event/EventMessageOpening/0#21`, `#23` (traductor, trato): ninguna ficha dice cómo le habla a Gore su interlocutor del Proyecto Conjunto → quedó *usted*.
- [ ] `Event/EventMessageOpening/0#35`, `#36`, `#38` (traductor, término): *amphibious assault ship* → «nave de asalto anfibia»; fijarlo en el glosario.
- [ ] `Event/EventMessageOpening/0#44` (traductor, género): el protagonista quedó en masculino, como lo nombra el original; no tiene ficha.
- [ ] `Event/EventMessageOpening/0#24` (corrector, sentido): «los servicios» puede sonar ambiguo → confirmar si son las fuerzas armadas.
- [ ] `Enemy/Talk/TalkToneYoung#71` (delicadas, refrán, E-23): «wipe the whole slate clean [...] you can't make an omelet without breakin' a few eggs» → «hacer borrón y cuenta nueva [...] no se puede hacer una tortilla sin romper unos cuantos huevos». Los dos dichos existen en español con el mismo sentido; «unos cuantos» evita «romper los huevos», que en el Río de la Plata es grosero. Alternativa: «Supongo que no hay cambio sin destrozos», sin refrán.
- [ ] `Enemy/Talk/TalkToneYoung#80` (delicadas, modismos, E-23): «shouldn't there be a chip on their shoulder instead of a monkey on their back?» → «¿no deberían mirar al mundo por encima del hombro en vez de cargarlo a cuestas?». Conserva el contraste entre arrogancia y carga, y también el hombro y la espalda. Alternativa: «¿no deberían andar con los humos subidos en vez de cargar una cruz a cuestas?».
- [ ] `Enemy/Talk/TalkToneYoung#102`, `#105`, `#106` (delicadas, juego de palabras, E-23): «They're strangers.» / «You coulda just said we're "outsiders," but that sounds a lot cooler.» / «here you're calling us outsiders...?» → «Que son forasteros.» / «Podrías haber dicho que somos "extraños" y ya, pero así suena mucho más genial.» / «¿Y tú vienes a llamarnos extraños...?». «Forastero» es la palabra con estilo y «extraño», la común; además, «extraños» choca con «lo que nos une» en `#106`. La misma pareja serviría para «A stranger» y «outsider» en `TalkToneBoy` y `TalkToneHeehaw` (`#14`, `#19`, `#20`). Alternativa: «extraños» en la opción y «de afuera» en las respuestas.
- [ ] `Enemy/Talk/TalkToneYoung#102`, `#108` (delicadas, juego de palabras, E-23): «They're avengers.» / «that means a guy who gets revenge...» → «Que son vengadores.» / «así se le dice a un tipo que cobra venganza...». El demonio define la palabra y ahí cae en la cuenta, como en el original. Alternativa: «eso es alguien que busca venganza...».
- [ ] `Enemy/Talk/TalkToneYoung#19` (traductor, intensidad): *No shit?* → quedó con «carajo», porque la forma con «joder» está en E-12. Confirmar la intensidad.
- [ ] `Enemy/Talk/TalkToneYoung#62` (traductor y corrector, naturalidad): *urbane joke* frente a un chiste informal → la pareja en español suena poco natural.
- [ ] `Enemy/Talk/TalkToneYoung#19`, `#41`, `#99` (corrector, E-10): «le atiné» y «ni modo» pueden sonar mexicanos → ver si siguen en el texto y decidir.
- [ ] `Enemy/Talk/TalkToneYoung#12`, `#114` (delicadas, registro): *frickin'* quedó más fuerte de lo que pide la ficha.

### Lote item-iteminfo-001 (2026-12-22)

- [ ] `Item/ItemInfo#42` (proofreader, sin regla): «fuerte ataque eléctrico» → «fuerte ataque de viento». Garula es de la familia Garu (viento, como «Magaru» en la línea anterior), pero aquí dice «eléctrico»; puede venir del original, lo decide el usuario.
- [ ] `Item/ItemInfo#152` (editor, T-3): la frase completa ocupa 3 renglones (el inglés, 2) → revisar en el juego. Mirar también si se entiende «regalos» como categoría en `#152` a `#154`.
- [ ] `Item/ItemInfo#15` a `#23`, `#172` a `#209`, `#216`, `#221` (traductor, E-59): los estados van con mayúscula a media frase → confirmar.
- [ ] Términos sin fila en el glosario, en `Item/ItemInfo` (traductor): *locked doors* «puertas bloqueadas», *trap floors* «suelos trampa», *field* «campo», *silver/gold forma* «Formas plateadas/doradas», *Flame rounds/shells* «balas/cartuchos de llamas», *strikes* «golpes».
- [ ] `Item/ItemInfo#155` a `#157`, `#164`, `#79`, `#82` (corrector): sentido o naturalidad dudosos → ver en el juego.
- [ ] `Enemy/NKMLoreData#16` (traductor y revisor, error del original): llama «romana» a una equivalente de nombre griego → quedó fiel; decidir si se corrige.
- [ ] `Enemy/NKMLoreData#51` (revisor, término): la nota sobre el nombre inglés «Harpy», cuando el jugador ve «Arpía».
- [ ] `Enemy/NKMLoreData#36` (revisor, localización): la curiosidad del plural *cherubim* se pierde en «querubines».
- [ ] `Enemy/NKMLoreData#26`, `#62` (editor, naturalidad): «su» y sujeto algo ambiguos.
- [ ] Términos sin fila en el glosario, en `Enemy/NKMLoreData` (traductor): «Voz de Dios», «Ángel de los Contratos», «Tierra de las Sombras», «Reina del Cielo», «Cuatro Bestias Sagradas», «elfos de la luz», «Los Resplandecientes», Aelo, Ocípete, Celeno, «nueve coros de ángeles».
- [ ] Términos sin fila en el glosario, en `Event/Mission/MissionLog` (traductor y revisor): *Shibboleth*, *Horkos Buster* «Antihorkos», *Madman's Stone* «Piedra del loco», *MK Gun* «pistola MK», *Clement Bell* «Campana de clemencia», *Nuke Warhead* «ojiva nuclear», *+Control Pad* «Cruceta +», *Sidestep* «paso lateral», *Client* «cliente», *warp* «teletransporte» → fijarlos antes de traducir los nombres de objetos.
- [ ] `Event/Mission/MissionLog#35` (traductor, error del original): texto marcado como eliminado y con un «XX» sin completar → ver si aparece en el juego.
- [ ] `Event/Mission/MissionLog#8`, `#39` (traductor, término): *Dark* como alineamiento quedó «Oscuridad» y suena raro.

### Lote interfaz-001 (2026-12-22)

Los 14 títulos de medallas de esta lista (`Record/RecordMess/0`) caben en un renglón (140 px).

- [ ] `Record/RecordMess/0#3` (delicadas, frase hecha, E-23): «Mutual Admiration Society» → «Club de admiración mutua». Se entiende como la frase hecha y cabe; «Sociedad de admiración mutua» mide 148 px. Alternativa: «Sociedad de elogios mutuos», también hecha, pero el texto de la medalla habla de regalos, no de elogios.
- [ ] `Record/RecordMess/0#5` (delicadas, eslogan, E-23): «Say it with Flowers» → «Dilo con flores». Es el eslogan de las florerías, que existe en español; va de *tú* (E-30). Alternativa: «Dígalo con flores», la forma clásica del anuncio.
- [ ] `Record/RecordMess/0#9` (delicadas, juego de palabras, E-23): «Sunset Capote» → «El ocaso del capote». «Ocaso» es la puesta de sol y también el final de algo, que es lo que sugiere el título con el torero. Alternativa: «Capote del ocaso», más literal.
- [ ] `Record/RecordMess/0#10` (delicadas, referencia musical, E-23): «Dirge in G» → «Elegía en sol». Suena a título de una pieza para cuerdas. No se usa «Réquiem», que en el glosario es una habilidad. *Dirge* vuelve a salir en `Enemy/EGrowUnite#23`: conviene la misma palabra. Alternativa: «Marcha fúnebre en sol».
- [ ] `Record/RecordMess/0#11` (delicadas, referencia, E-23): «Nighty Night, Alice» → «Dulces sueños, Alicia». Es lo que se le dice a un niño al acostarlo y sirve con ironía, como el original. Alternativa: «A dormir, Alicia».
- [ ] `Record/RecordMess/0#17` (delicadas, referencia bíblica, E-23): «The Fallen Golden Goblet» → «El cáliz de oro caído». «Cáliz de oro» es la expresión de las Biblias en español y coincide con «Cáliz de Babilonia» del glosario. Alternativa: «La caída del cáliz de oro», que recuerda a «la caída de Babilonia».
- [ ] `Record/RecordMess/0#23` (delicadas, referencia, E-23): «Road Runner» → «Correcaminos». Es el ave y el nombre del dibujo animado en español; el texto de la medalla repite el título (`Record/RecordMess/2#23`). Alternativa: «El Correcaminos», si se quiere apuntar solo al personaje.
- [ ] `Record/RecordMess/0#35` (delicadas, referencia literaria, E-23): «Through the Looking Glass» → «A través del espejo». Es el título en español del libro de Carroll y sirve para la función de atravesar paredes falsas. Alternativa: «Al otro lado del espejo».
- [ ] `Record/RecordMess/0#36` (delicadas, referencia, E-23): «Open Sesame» → «Ábrete, sésamo». Es la fórmula del cuento en español. Alternativa: «¡Ábrete, sésamo!», con los signos que el inglés no pone.
- [ ] `Record/RecordMess/0#43` (delicadas, humor, E-23): «Such Tempting Pits» → «¡Qué fosos tan tentadores!». Mantiene «foso», como `#42` y `#44`; el «qué» exclamativo pide los signos (E-52). Alternativa: «Caer en la tentación», que juega con caer en el foso, pero pierde la palabra.
- [ ] `Record/RecordMess/0#44` (delicadas, referencia literaria, E-23): «O Brave New Pit!» → «¡Oh, un foso feliz!». *Brave New World* se conoce en español como *Un mundo feliz*: con «un» se reconoce el título. Si en `Record/RecordMess/2#44` *whatever makes you happy* se traduce con «feliz», el chiste se completa. Alternativa: «¡Oh, maravilloso foso nuevo!», más cerca de la frase de Shakespeare.
- [ ] `Record/RecordMess/0#55` (delicadas, posible referencia, E-23): «Wall Street Kid» → «El chico de Wall Street». Es también el título de un juego de NES sobre la bolsa; la frase se entiende sin conocerlo. Alternativa: dejar «Wall Street Kid», como título.
- [ ] `Record/RecordMess/0#60` (delicadas, dicho, E-23): «Accidents Will Happen» → «Accidentes que pasan». Juega con «cosas que pasan», el dicho equivalente, y conserva «accidente», que une `#60` con `#62`. Alternativas: «Son cosas que pasan», el dicho tal cual; «Un accidente lo tiene cualquiera», el más natural, pero mide 159 px.
- [ ] `Record/RecordMess/0#61` (delicadas, juego de palabras, E-23): «Accidentally on Purpose» → «Sin querer queriendo». Es la expresión en español con la misma contradicción, conocida en toda América. Alternativa: «Accidente a propósito», que conserva la palabra «accidente».
- [ ] `Camp/CampStrData/27#23` (delicadas, referencia al título de la serie, E-23): «Starting New Megami Tensei (tentative title)» → «Se iniciará Nuevo Megami Tensei (título provisional)». En inglés, *New* se entiende y suena a título sin terminar; traducido hace lo mismo, y el nombre de la serie queda intacto. Alternativa: «New Megami Tensei», todo como título.

### Lote interfaz-001 (2026-12-22)

- [ ] `Camp/CampStrData/14#101` (proofreader, sin regla): «Ver datos de demonios enemigos.» → «Consulta los datos de los demonios enemigos.». Las ayudas de menú usan imperativo de tú y esta usa infinitivo; lo mismo pasa en Camp/CampStrData/24#100 y Cave/CaveStrData/1#200.
- [ ] `interfaz-001` (traductor, T-3): quedan avisos de ancho y renglones en comandos, listas de elementos y estados, títulos de pantalla, medallas y logros → revisar en el juego.
- [ ] `Keyboard/`, `Camp/CampStrData/18` a `20` y `27` (traductor, término): *password* y *PWD* quedaron como «clave».
- [ ] `ClearDataSave/CDS_StrData#0` (traductor, término): *Clear Data file* «archivo de juego superado»; «tu hueste empezará en 12» suena literal.
- [ ] `Record/RecordMess/0#12` a `#15`, `RecordMess/2#13` a `#15` (traductor): *knight* quedó «caballero», no «Jinete».
- [ ] `Record/RecordMess/0` y `2` (traductor, género): los logros sobre el jugador van en masculino.
- [ ] `Record/RecordMess/0#128`, `Battle/BattleMess/2#6` (traductor): frase cortada y variable `{806A}` sin documentar en T-1 → ver en el juego.
- [ ] `Battle/BattleMess/1#4`, `0#9`, `Camp/CampStrData/0#200` (revisor, género): «Invocado» y «sellado» marcan masculino sin saber a quién.
- [ ] `Record/RecordMess/0#46`, `#70`, `2#21` (revisor, E-10): «Ojeador», «Recadero», «plantar cara».
- [ ] `Camp/CampStrData/14#101`, `24#100`, `Cave/CaveStrData/1#200` (revisor): las ayudas mezclan infinitivo e imperativo; no hay regla.
- [ ] `Record/RecordMess/2#19`, `#20` (corrector, E-62): separador de millares sin regla.
- [ ] `Dungeon/FloorNameData` (traductor y revisor, formato): las plantas quedan como en inglés (`1F`, `B1F`); no hay regla.
- [ ] `Dungeon/FloorNameData#49` (traductor, término): *TOP* quedó «CIMA», provisional.
- [ ] `Dungeon/AreaNameData#8`, `FloorNameData#49` (T-3): se pasan por poco → ver en el juego.
