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
