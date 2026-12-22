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
