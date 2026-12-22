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
- [ ] `Enemy/Talk/TalkToneHeehaw#255`, `Enemy/Talk/TalkToneBoy#255` (perfilador): «moon surface» y «Moon Phase» parecen el mismo juego → un solo nombre.
- [ ] `Event/EventMessageDungeonGimmic05/9#41`, `Event/EventMessageControlRoom/1#77`, `Event/EventMessageDungeonGimmic04/2#301` (perfilador): la voz no suena a quien figura → comprobar en el juego quién habla.
- [ ] Estados «Strain» y «Fly»: «Fatiga» y «Mosca» no se pudieron confirmar en ningún texto → verlos en el juego.
- [ ] Fichas de las voces: las risas, los vocativos y las fórmulas marcadas «propuesta» → confirmarlas con el piloto.

## De los lotes

- [ ] `Event/EventMessageOpening/0#21`, `#23` (traductor, trato): ninguna ficha dice cómo le habla a Gore su interlocutor del Proyecto Conjunto → quedó *usted*.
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

- [ ] `Item/ItemInfo#152` (editor, T-3): la frase completa ocupa 3 renglones (el inglés, 2) → revisar en el juego. Mirar también si se entiende «regalos» como categoría en `#152` a `#154`.
- [ ] `Item/ItemInfo#155` a `#157`, `#164`, `#79`, `#82` (corrector): sentido o naturalidad dudosos → ver en el juego.
- [ ] `Enemy/NKMLoreData#51` (revisor, término): la nota sobre el nombre inglés «Harpy», cuando el jugador ve «Arpía».
- [ ] `Enemy/NKMLoreData#36` (revisor, localización): la curiosidad del plural *cherubim* se pierde en «querubines».
- [ ] `Enemy/NKMLoreData#26`, `#62` (editor, naturalidad): «su» y sujeto algo ambiguos.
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

- [ ] `interfaz-001` (traductor, T-3): quedan avisos de ancho y renglones en comandos, listas de elementos y estados, títulos de pantalla, medallas y logros → revisar en el juego.
- [ ] `ClearDataSave/CDS_StrData#0` (traductor, término): «tu hueste empezará en 12» suena literal.
- [ ] `Record/RecordMess/0#12` a `#15`, `RecordMess/2#13` a `#15` (traductor): *knight* quedó «caballero», no «Jinete».
- [ ] `Record/RecordMess/0` y `2` (traductor, género): los logros sobre el jugador van en masculino.
- [ ] `Record/RecordMess/0#128`, `Battle/BattleMess/2#6` (traductor): frase cortada y variable `{806A}` sin documentar en T-1 → ver en el juego.
- [ ] `Battle/BattleMess/1#4`, `0#9`, `Camp/CampStrData/0#200` (revisor, género): «Invocado» y «sellado» marcan masculino sin saber a quién.
- [ ] `Record/RecordMess/0#46`, `#70`, `2#21` (revisor, E-10): «Ojeador», «Recadero», «plantar cara».
- [ ] `Record/RecordMess/2#19`, `#20` (corrector, E-62): separador de millares sin regla.
- [ ] `Dungeon/FloorNameData` (traductor y revisor, formato): las plantas quedan como en inglés (`1F`, `B1F`); no hay regla.
- [ ] `Dungeon/AreaNameData#8`, `FloorNameData#49` (T-3): se pasan por poco → ver en el juego.

### Lote interfaz-002 (2026-12-22)

- [ ] `Record/RecordMess/2#36` (delicadas, referencia, E-23): «Like the bandit in the old tale, no door is barred to you» → «Como al ladrón del viejo cuento, no hay puerta que se te resista». «Ladrón» es la palabra del cuento en español (*Alí Babá y los cuarenta ladrones*) y enlaza con el título de la medalla, «Ábrete, sésamo» (`Record/RecordMess/0#36`); el cuento no se nombra, como en el original. Alternativa: «Como para el ladrón del viejo cuento, ninguna puerta está cerrada para ti», más literal.
- [ ] `Record/RecordMess/2#40` (delicadas, humor, E-23): «we like to call it "crab walking" [...] you have crab-walked for 3,000 steps» → «nos gusta llamarlo "caminar de lado como cangrejo" [...] caminaste como cangrejo durante 3000 pasos». Se dice «de lado» porque en español «caminar como el cangrejo» suele ser ir hacia atrás, y *crab walk* es ir de costado. Repite «cangrejo» como el título, «Maestro de los cangrejos» (`0#40`). Alternativa: «el paso de cangrejo [...] diste 3000 pasos de cangrejo», más corta, pero sin aclarar la dirección.
- [ ] `Record/RecordMess/2#41` (delicadas, humor y palabra cortada, E-23): «"shrimp walking" [...] You earned the title of Shrimp Mas--What? No one calls it that?» → «"caminar como camarón" [...] Te ganaste el título de Maestro de los camar--¿Qué? ¿Que nadie lo llama así?». Repite la fórmula de `#40` con un apodo que nadie usa, como el original; el corte cae en «camarones», la última palabra del título (`0#41`), y se reconoce. Por el camarón, parece ser el paso hacia atrás, pero el texto no lo dice → ver en el juego. Alternativa: «Maestro de los cama--», que corta antes, pero se lee como «cama».
- [ ] `Record/RecordMess/2#62` (delicadas, referencia musical, E-23): «Shine on, you crazy diamond» → «Sigue brillando, diamante loco». Es la traducción más reconocible del título de la canción de Pink Floyd y se entiende sin conocerla. «Loco» concuerda con «diamante», así que no marca el género del jugador. Alternativa: «Brilla, diamante loco», más corta, pero pierde el «sigue» de *shine on*.
- [ ] `SaveLoad/ConfigMess/1#3`, `1#4`, `SaveLoadMess/1#3`, `2#2` (revisor y corrector, T-3): la forma completa ocupa un renglón más que el inglés → revisar en el juego.
- [ ] `SaveLoad/ConfigMess/1#10` (traductor, término): *CONFIG* no está en el glosario → quedó «AJUSTES».
- [ ] `Record/RecordMess/2#128` (traductor, formato): no se sabe qué inserta `{806D:0002}` → ver en el juego.
- [ ] `Record/RecordMess/2#92` (traductor, término): *Fiends* quedó con el nombre de raza del glosario → confirmar que se refiere a ese grupo.

### Lote objetos-y-equipo-001 (2026-12-22)

- [ ] `objetos-y-equipo-001` (traductor, T-3): 7 nombres de `Camp/Unite/MaterialData` y 8 de `Skill/SkillStrData/0` ocupan 2 renglones (el inglés, 1) → revisar en el juego.

### Lote objetos-y-equipo-002 (2026-12-22)

- [ ] `objetos-y-equipo-002` (traductor, T-3): quedan avisos de renglones y ancho en nombres y mensajes de `Skill/SkillStrData` y en descripciones de `Item/ItemInfo` (la lista, en `checks.jsonl` del lote) → revisar en el juego, primero las de equipo que pasan de 2 a 3 renglones.
- [ ] `Skill/SkillStrData/0#385` (corrector, E-50 contra G-3): «Poten. electric.» es la forma de la fuente oficial del glosario, pero le falta la tilde. ¿Se deja o se cambia la fila a «Poten. eléctr.»?
- [ ] `Skill/SkillStrData/1` (traductor, formato): no se sabe qué insertan `{8080+7}` y `{807F+11}` → ver en el juego si concuerdan.
- [ ] `Skill/SkillStrData/1` (traductor, término): *Light / Medium / Heavy / Severe* quedó «leve / medio / fuerte / devastador»; no está en el glosario.
- [ ] `Item/ItemInfo` (traductor, término): *Strong / Weak / Null / Drain* quedó «Resiste / Débil / Anula / Absorbe».
- [ ] `Item/ItemInfo`, `Skill/SkillStrData` (corrector, E-59): elementos y «todopoderoso» quedan en minúscula a media frase, a diferencia de los estados alterados (E-66) → confirmar.
- [ ] `Skill/SkillStrData/1#247`, `#255`, `#296`, `Item/ItemInfo#246` (revisor y corrector, naturalidad): frases poco claras que siguen al inglés → ver en el juego.
- [ ] `Item/ItemInfo#315` a `#319` (traductor, género): «del usuario», masculino genérico.
- [ ] `Skill/SkillStrData/1#0`, `Item/ItemInfo#263`, `#264` (traductor): parecen relleno → confirmar si se ven.

### Lote objetos-y-equipo-003 (2026-12-22)

- [ ] `Item/ItemInfo#709` (reviewer, sin regla): «de Oscuro Alicia» → «Sin cambio hasta que el usuario decida cómo concuerda el nombre de la raza con el del demonio.». La raza del glosario va en masculino o femenino fijo ante un nombre del otro género (también #398, #399, #478, #541, #542, #638, #692, #703, entre otras): choca E-40 con G-3 y ningún documento dice cuál manda.
- [ ] `objetos-y-equipo-003` (T-3): quedan 9 avisos de renglones en `Item/ItemInfo` (3 renglones, el inglés tiene 2) → revisar en el juego.
- [ ] `Item/ItemInfo#1070` a `#1156` (traductor, formato): se supone que `{8069}` inserta la raza y `{8068}` el nombre → ver en el juego cómo se lee con «de».
- [ ] `Item/ItemInfo#360` a `#758` (corrector, naturalidad): «Datos cristalizados de X. No puede producirse…», en singular porque el sujeto es el objeto. Alternativa: «No pueden producirse».
- [ ] `Item/ItemInfo#979`, `#1034` a `#1068` (traductor, T-6): parecen relleno → confirmar si se ven.
- [ ] `Item/ItemInfo#349` (traductor, género): «al usuario», masculino genérico.

### Lote objetos-y-equipo-004 (2026-12-22)

- [ ] `Item/ItemInfo#1344` (delicadas, refrán, E-23): «Named for the proverb, "Finders keepers."» → «Le da nombre el refrán "Quien lo encuentra se lo queda"». Es lo que se dice en español en el mismo caso, y «encuentra» explica el nombre del objeto, «Encontrita», como *find* explica *Findite*. Cabe en 2 renglones, como el inglés. Alternativa: «Debe su nombre al refrán "Quien lo encuentra se lo queda"», que ocupa 3.
- [ ] `Item/ItemInfo#1375` (delicadas, acertijo, E-23, T-6): «ELELOHIMELOHOELOHIMSEBAOTH-AMEN» → igual. Es una contraseña del Compendio: está entera, letra por letra, en `Camp/PswdData` (mensaje 3), que el juego compara con lo que escribe el jugador. Si se cambia solo aquí, deja de funcionar. Son nombres hebreos de Dios y un amén, que en español se reconocen igual. Alternativa: ninguna sin cambiar también la contraseña.
- [ ] `Item/ItemInfo#1376` a `#1380` (delicadas, acertijo, E-23, T-6): «DNESTH», «TUESWE», «URSFRIS», «ATURDAY», «SUNMON» → iguales. Contesta la duda de «Del glosario y las fichas»: sí, el jugador escribe la respuesta. Los cinco trozos juntos son una contraseña de `Camp/PswdData` (mensaje 4), así que pasarlos al español solo aquí deja el acertijo sin solución. Además, los nombres de las páginas (dioses y la Luna) son los que dan nombre a los días en inglés, no en español. Alternativa: «ERCJU», «MARTMI», «EVVIERS», «ABADO», «DOMLUN», con los días en español; obliga a cambiar también la contraseña del juego (y T-6), a probarla en la ROM, y las guías en inglés dejarían de servir.

- **Contraseñas en lotes futuros (T-6):** el texto resaltado de `Event/EventMessageDungeonGimmic03/1#127` y `#128`, y «Tutorial» en `Event/Mission/MissionLog#73`, coinciden con `Data/Camp/PswdData.mbb`; al traducirlos, se dejan en inglés.

- [ ] `objetos-y-equipo-004` (T-3): quedan 11 avisos de renglones (`Item/ItemInfo#1395` y 10 nombres de `Item/ItemName`) → revisar en el juego.
- [ ] `Item/ItemInfo#1238` (traductor, E-42): «Obtienes {8001}», sin dos puntos; el original no trae objeto → ver en el juego.
- [ ] `Item/ItemInfo#1289`, `#1313`, `#1348`, `#1381` y `#1385` (traductor, T-6): parecen relleno → confirmar si se ven.
- [ ] Sin fuente en el glosario (traductor, `objetos-y-equipo-004`): «magatama», sin artículo en `#1334` a `#1338`; «rockbridgeíta» en `#1343`; «Célula de demonio» en `#1289`.
- [ ] `Item/ItemInfo#1396` (revisor y corrector): «Contador de madera» puede leerse como un medidor; el objeto se llama «Ábaco» en el glosario.

### Lote objetos-y-equipo-005 (2026-12-22)

- [ ] `Item/ItemName` (T-3): 24 nombres ocupan 2 renglones y `#207` se pasa de ancho (la lista, en `checks.jsonl` del lote) → revisar en el juego.
- [ ] `Item/ItemName#79` (revisor): «Alerta cercana» se lee como que la alerta está cerca; el original es «Proximity Alert». Alternativa: «Alerta de proximidad».
- [ ] `Item/ItemName#355` (revisor y corrector): «Anillo de nornas» → «Anillo de las nornas».
- [ ] `Item/ItemName#114` (revisor): «Icono» en el nombre e «ícono» en la descripción → unificar.
- [ ] `Item/ItemName#46` y `#126` a `#131` (revisor): el nombre y la descripción difieren («metralla» o «fragmentación»; la raza en minúscula o mayúscula, E-59).

### Lote objetos-y-equipo-006 (2026-12-22)

- [ ] `Item/ItemName` (T-3): 45 nombres ocupan 2 renglones (la lista, en `checks.jsonl` del lote) → revisar en el juego.
- [ ] `Item/ItemName#1290` (revisor): «Motor Tokamak»; «tokamak» es nombre común (E-50), pero el glosario lo fija con mayúscula (E-61).
- [ ] `Item/ItemName#1172` (revisor): «Perno de jaki»; *bolt* podría ser también una descarga → ver en el juego.
- [ ] `Item/ItemInfo` (revisor): conviven «búsqueda tipo» y «búsqueda de tipo» → unificar.

### Lote objetos-y-equipo-007 (2026-12-22)

- [ ] `Item/ItemName` (T-3): 14 nombres ocupan 2 renglones (la lista, en `checks.jsonl` del lote) → revisar en el juego.
- [ ] `Item/ItemName#1399` (revisor): «Archivos secretos» puede sonar a expedientes modernos; la descripción habla de un escrito antiguo. Lo fija el glosario (E-61).
- [ ] Sin fuente en el glosario (traductor): `Item/ItemName#1361`, `#1363`, `#1368` a `#1371` y `#1374`.

### Lote criaturas-001 (2026-12-22)

- [ ] `Enemy/NKMBaseData` (T-3): 15 razas pasan de 35 px, `1#68` se pasa de ancho y `1#280`, `#344` y `#456` ocupan 2 renglones → revisar en el juego.
- [ ] Sin fuente en el glosario (traductor): los nombres de `Enemy/NKMLoreData#75`, `#86`, `#103`, `#105` y `#120`.
- [ ] `Enemy/NKMLoreData#92` (traductor, E-65): el inglés escribe mal un nombre alemán; en español va la forma correcta → confirmar.
- [ ] `Enemy/NKMLoreData#122` (editor): el original dice «cow» con pronombres masculinos; quedó «buey».
- [ ] `Enemy/NKMLoreData#82` (revisor): «scored» parece errata de «scorched»; se tradujo como «abrasaron».
- [ ] `Enemy/NKMLoreData#78`, `#88`, `#89`, `#106` y `#118` (revisor y corrector): frases ambiguas o poco naturales, sin regla.

### Lote criaturas-002 (2026-12-22)

- [ ] `Enemy/NKMLoreData#183` (delicadas, etimología, E-23): «It is said her name is where the English term "Hell" originates. [...] Brunhilde, which means "burning Hel."» → «Se dice que de su nombre proviene la palabra inglesa "Hell" ("infierno"). [...] Brunilda, que significa "Hela ardiente"». El jugador ve «Hela», y el parecido con «Hell» se nota igual; «infierno» entre paréntesis dice lo que quien juega en inglés ya sabe, con el mismo formato que los significados de `#51`. «Hela» se repite en la segunda cita, como *Hel* en el original (E-61). Alternativa: «proviene el término inglés "Hell"», sin el significado, más pegada al original, pero quien no sepa inglés pierde la relación.
- [ ] Sin fuente en el glosario (traductor): los nombres propios de `Enemy/NKMLoreData#137`, `#139` («Lancelot» o «Lanzarote»), `#142` y `#181`, y varios nombres mitológicos de las demás fichas.
- [ ] `Enemy/NKMLoreData#124`, `#129`, `#131`, `#143`, `#146`, `#161`, `#167`, `#176` y `#181` (revisor, corrector y editor): repeticiones o frases poco naturales, sin regla.

### Lote criaturas-003 (2026-12-22)

- [ ] `Enemy/NKMLoreData#307` (delicadas, referencia bíblica, E-23): «The spirit who said, "For we are many," in ancient scriptures.» → «El espíritu que, en las antiguas escrituras, dijo: "Porque somos muchos".» Son las palabras de Marcos 5:9 en la Reina-Valera, así que la cita se reconoce, y al ir al final suena a cita. Alternativa: «El espíritu que dijo "somos muchos" en las antiguas escrituras», más fluida, pero con la cita recortada.
- [ ] `Enemy/NKMLoreData#315` (delicadas, etimología, E-23): «The name comes from the German phrase "double goer."» → «Su nombre viene de la expresión alemana "doble andante".» Es la traducción habitual del término en español y explica las dos partes de la palabra; el formato es el mismo de `#337`. Alternativa: «de la expresión alemana para "el doble que camina"», más clara, pero menos literal.
- [ ] `Enemy/NKMLoreData#359` (delicadas, fórmula, E-23): «if you recite the words "Kanbari Nyudo hototogisu" in the toilet on New Year's Eve» → «si recitas las palabras "Kanbari Nyudo hototogisu" en el retrete la víspera de Año Nuevo». La fórmula se recita tal cual y el inglés tampoco la explica, así que queda en japonés (E-3). «Víspera de Año Nuevo» es más neutro que «Nochevieja» (E-10). Alternativa: «"Kanbari Nyudo, cuco"», que traduce *hototogisu*, pero deja de sonar a conjuro.
- [ ] `Enemy/NKMLoreData#364` (delicadas, etimología, E-23): «Its name is "goat-sucker,"» → «Su nombre viene de "chupar" y "cabra".» En español el nombre ya se entiende, y «significa "chupacabras"» no explicaba nada; así se conserva la explicación sin repetir el nombre ni chocar con «Chupacabra», la forma del glosario (E-61). Alternativa: «Su nombre significa "chupacabras"», más pegada al original, pero redundante.
- [ ] `Enemy/NKMLoreData#213` (traductor): posible error del original en un nombre alternativo, sin comprobar (E-65); se tradujo tal cual.
- [ ] `Enemy/NKMLoreData#304` y `#365` (traductor, E-63): medidas convertidas; la de `#365` es ambigua en el original.
- [ ] `Enemy/NKMLoreData#344` (traductor y revisor): raza en masculino ante una figura femenina, mismo choque que `Item/ItemInfo#709`.
- [ ] `Enemy/NKMLoreData#395` (traductor): «Dis Pater» sin tilde; confirmar con la nota del glosario sobre «Dís».
- [ ] `Enemy/NKMLoreData#207`, `#223`, `#234`, `#255`, `#263`, `#280`, `#325`, `#335`, `#355` y `#394` (traductor, revisor, corrector y editor): frases raras, repeticiones o términos a confirmar, sin regla.
- [ ] Sin fuente en el glosario (traductor): nombres propios de las fichas de este lote.

### Lote historia-002 (2026-12-22)

- [ ] `Event/Common/01_NameTag#0`, `#16`, `#131`, `#148`, `#149`, `#150`, `#167`, `#173`, `#178` y `#181` (avisos, T-3): etiquetas con los términos completos; verlas en el juego.
- [ ] `Event/Common/00_Message` (traductor): sin fila en el glosario *heal spot* («punto de curación», `#16`, `#17`, `#61`), *portal* («puerta», `#3`, `#4`, `#9`, `#10`, `#39`, `#40`) ni *terminal* («la terminal», `#13`, `#14`, `#49`, `#50`).
- [ ] `Event/Common/00_Message#13` y `#14` (traductor): la opción *Return* quedó «Volver»; el glosario da «Retirar», que parece de otro uso.
- [ ] `Event/Common/01_NameTag#7` y `#177` (traductor): nombres sin fuente en el glosario, se dejan como en inglés.
- [ ] `Event/EventMessageControlRoom/0` (traductor): voces sin ficha en `characters/`, incluido el protagonista (masculino, como en el original); confirmar registro y trato.
- [ ] `Event/Battle/Event/BtlEvent01#1` (traductor): no se ve si habla a uno o a varios; se usó *tú*.
- [ ] `Event/Battle/Event/BtlEvent02#9` (revisor, T-6): parece un mensaje de desarrollo; confirmar si se ve.
- [ ] `Event/EventMessageControlRoom/0#16`, `#18`, `#20`, `#22`, `#24`, `#27`, `#28`, `#47`, `#82` y `Event/Battle/Event/BtlEvent03#0` (revisor y corrector): matices de naturalidad o mayúsculas, sin regla.

### Lote historia-003 (2026-12-22)

- [ ] `Event/EventMessageControlRoom/0#237` (delicadas, juego de palabras, E-23): «git yerself down to the lab and see me toot sweet!» → «que baje al laboratorio a verme ipso flauto!». *Toot sweet* es el francés *tout de suite* («enseguida») dicho mal en broma; «ipso flauto» hace lo mismo con «ipso facto», que se usa en toda América con ese sentido, y también suena a instrumento (*toot* es un bocinazo o un toque de flauta). Riesgo: quien no conozca «ipso facto» puede leerlo como errata. Alternativa: «que baje al laboratorio a verme en menos que canta un gallo», dicho de campo muy de Irving (E-21), que se entiende siempre, pero sin la palabra deformada.
- [ ] `Event/EventMessageControlRoom/0#104` a `#173`, `#177`, `#179`, `#301`, `#315`, `#319` y `#326` (traductor): trato de y hacia voces sin ficha; confirmar.
- [ ] `Event/EventMessageControlRoom/0#164`, `#199`, `#290`, `#304` y `#314` (traductor y revisor): destinatario, número o género ambiguo; verlo en el juego.
- [ ] `Event/EventMessageControlRoom/0` (traductor): sin fila en el glosario «reactor auxiliar», «reactor principal», «reactor del motor», «propulsor», dos nombres de misión y la fórmula de despedida de `#220`, `#283` y `#315`.
- [ ] `Event/EventMessageControlRoom/0#110`, `#130`, `#176`, `#207`, `#221` y `#236` (traductor, E-42): ver en el juego qué texto insertan los códigos.
- [ ] `Event/EventMessageControlRoom/0#135`, `#159`, `#219`, `#257`, `#294`, `#316` y `#347` (traductor, revisor y corrector): matices de naturalidad o intensidad, sin regla.

### Lote historia-004 (2026-12-22)

- [ ] `Event/EventMessageControlRoom/1#143` (delicadas, refrán, E-23): «literally stuck between the devil and the deep blue sea» → «están, literalmente, entre el demonio y la pared». Es «entre la espada y la pared», que dice lo mismo, con el demonio en el lugar de la espada: se reconoce el dicho, y el «literalmente» tiene la misma gracia que en el original. Alternativa: «están entre la espada y la pared», el dicho tal cual, pero sin el juego con los demonios.
- [ ] `Event/EventMessageControlRoom/2#83`, `3#54` (delicadas, muletilla, E-23): «you mean the graviton radio, yes?» / «You refer to Dr. Hammerschmidt's theory, yes?» → «se refiere a la radio de gravitones, ¿sí?» / «Se refiere a la teoría del doctor Hammerschmidt, ¿sí?». Es la marca de Zelenin según su ficha, y en español también suena propia de ella, porque lo común sería «¿no?». Vuelve a salir en otras zonas: conviene la misma forma. Alternativa: «¿verdad?», más natural, pero sin la marca.
- [ ] `Event/EventMessageControlRoom/2#147` (delicadas, muletilla, E-23): «better than wandering around here, mm?» → «mejor eso que vagar por aquí, ¿mm?». Es la misma forma de `0#332` y `0#334`, y la frase queda sin verbo, como en el original. Alternativa: «¿no?», más común, pero sin la marca.
- [ ] `Event/EventMessageControlRoom/2#141` (delicadas, muletilla y metáfora, E-23): «Eliminating the uncertain, eh? [...] a starless sky... [...] the North Star provided by the real world» → «Despejar la incertidumbre, ¿eh? [...] un cielo sin estrellas... [...] la estrella Polar que nos brinda el mundo real». «Despejar la incertidumbre» es la expresión hecha, y «despejar» va bien con el cielo de la metáfora, que funciona igual en español. Alternativa: «Eliminar lo incierto, ¿eh?», más literal.
- [ ] `Event/EventMessageControlRoom/2#93`, `#96`, `#99`, `5#161` (delicadas, muletilla, E-23): «Buga! Boo!» / «...Buga!» → «¡Buga! ¡Boo!» / «...¡Buga!». Son los trozos de su nombre, que el glosario deja en «Bugaboo»: con «¡Bu!» no se podría armar. La misma forma serviría para las demás líneas de Bugaboo y para `Enemy/EGrowLevelUp/0#41` y `1#41`. Alternativa: «¡Buga! ¡Bu!», con el «¡bu!» de asustar, pero sin el nombre.
- [ ] `Event/EventMessageControlRoom/2#152`, `#156` (delicadas, muletilla en italiano, E-23): «Buono! Buono!» → «¡Buono! ¡Buono!». Es la marca de Horkos en todo el juego, el inglés tampoco la traduce y en español se entiende por el parecido con «bueno». Alternativa: «¡Bueno! ¡Bueno!», que se lee como una palabra cualquiera y pierde el italiano.
- [ ] `Event/EventMessageControlRoom/2#159` (delicadas, juego de sílabas, E-23): «Bu! On! A! Pe! Tito! Buon appetito!» → «¡Bu! ¡On! ¡A! ¡Pe! ¡Tito! ¡Buon appetito!». Los cinco trozos ocupan el lugar del 5 al 1 en la cuenta de `#158`, que termina con el 0 en `#160`; el italiano va con su «Buono» y la frase se conoce en español. Alternativa: «¡Bu! ¡En! ¡Pro! ¡Ve! ¡Cho! ¡Buen provecho!», que también da cinco golpes, pero deja el italiano.
- [ ] `Event/EventMessageControlRoom/2#138` (delicadas, juego con la línea anterior, E-23): «survey the strike team for their "dreams" regarding future missions» → «encuestar al equipo de asalto sobre sus "sueños" para las próximas misiones». Repite entre comillas los «sueños» de `#137`, y «encuestar» guarda el tono de trámite que hace graciosa la respuesta. Alternativa: «preguntarle al equipo de asalto por sus "sueños" para las próximas misiones», más llana, pero menos cómica.
- [ ] `Event/EventMessageControlRoom/3#60` (delicadas, referencia, E-23): «the Schwarzwelt is a "spiegel," a mirror to our own world» → «el Schwarzwelt es un "spiegel", un espejo de nuestro propio mundo». La palabra alemana lleva su explicación al lado, como en el original, y enlaza con el «efecto Spiegel» del glosario. Alternativa: «un "Spiegel"», con la mayúscula del alemán, que el inglés no pone.
- [ ] `Event/EventMessageControlRoom/1#52`, `#71`, `#82`, `#101`, `#122`, `#124`, `2#86`, `#105`, `#130` y `#167` (traductor): nombres de misión y términos sin fila en el glosario.
- [ ] `Event/EventMessageControlRoom/1#75`, `#86` y `2#102` (traductor): la fórmula de despedida no coincide del todo con la de `0#220`.
- [ ] `Event/EventMessageControlRoom/1#114`, `#138`, `#141` (traductor y revisor): trato y género de voces sin ficha, o destinatario que cambia; confirmar.
- [ ] `Event/EventMessageControlRoom/2#103`, `#104` y `#135` (traductor, E-42): ver en el juego qué texto insertan los códigos.
- [ ] `Event/EventMessageControlRoom/1#100`, `#140`, `2#117`, `#119`, `#123` y `#134` (revisor y corrector): matices de naturalidad, sin regla.

### Lote historia-005 (2026-12-22)

- [ ] `Event/EventMessageControlRoom/4#59` (delicadas, juego de palabras, E-23): «You really put the "artificial" in "AI."» → «Contigo sí se nota que la "A" de "IA" es de "artificial".». «Put the X in Y» no tiene un molde igual en español; jugar con la letra de la sigla da la misma pulla, corta y sin explicarla, y sirve porque en «IA» la «A» también es la de «artificial». Alternativa: «Le haces honor a lo de "artificial" en "IA".», más cerca de la frase inglesa, pero menos natural.
- [ ] `Event/EventMessageControlRoom/4#77` (delicadas, grosería intercalada, E-23): «Halle-freakin'-lujah...» → «A-le-lu-ya, caray...». En español no se mete una grosería dentro de otra palabra: se parte en sílabas para recalcarla, y también quedan los guiones del original. «Caray» es una grosería suavizada, igual que *freakin'* (E-22). Alternativa: «Aleluya, maldita sea...», con más fuerza que el original.
- [ ] `Event/EventMessageControlRoom/4#113` (delicadas, referencia histórica, E-23): «These forty-niners know we don't give a shit about their gold» → «Estos tipos con fiebre del oro saben que su oro nos importa una mierda». Los *forty-niners* son los buscadores de la fiebre del oro de California, en 1849; en español no tienen un nombre conocido, pero «fiebre del oro» trae la misma época y sigue la metáfora de la mina. Alternativa: «Estos mineros saben que su oro nos importa una mierda», más corta, pero sin la referencia.
- [ ] `Event/EventMessageControlRoom/4#118` (delicadas, apodo y muletilla, E-23): «Miss Honor Student», «so it goes, y'know?», «a little polite heads-up» → «señorita cuadro de honor», «así son las cosas, ¿sabes?», «un avisito de cortesía». El apodo sigue el molde de «señorita teniente» (`2#137`) y se burla de lo mismo, la alumna aplicada; «así son las cosas» es la frase hecha para encogerse de hombros, y «aviso de cortesía» ya existe en español, con el diminutivo para la ironía. Alternativa para el apodo: «señorita primera de la clase», que se entiende igual en todas partes, pero es más larga.
- [ ] `Event/EventMessageControlRoom/4#177` (delicadas, expresión en latín, E-23): «the ghost cast in circuits», «The alma automata» → «al fantasma forjado en circuitos», «El ánima autómata». En inglés, *alma* suena culta y extraña; en español es una palabra de todos los días, y «automata» sin tilde parecería una errata. «Ánima» es la forma elevada de «alma», también se dice de las almas en pena, así que enlaza con el «fantasma», y va con el registro solemne (E-32). «Forjado» guarda la imagen del metal de *cast*. La expresión no vuelve a salir en el juego. Alternativa: «El alma autómata», más llana y más cerca de la palabra original.
- [ ] `Event/EventMessageControlRoom/3`, `4`, `5` (traductor): voces sin ficha; trato supuesto (usted con Arthur, tú entre tripulantes, ustedes a los grupos; `3#91` es lo menos firme) y `4#152` a `#177` en registro solemne. Confirmar.
- [ ] `Event/EventMessageControlRoom/3` a `5` (traductor): nombres de misión, «Monitoreo», «Operación: Eliminación del Schwarzwelt» y dos fórmulas de despedida sin fila en el glosario; `Event/Mission/MissionStrData` debe coincidir.
- [ ] `Event/EventMessageControlRoom/4#105` (traductor): el original es ambiguo; verlo en el juego.

### Lote historia-006 (2026-12-22)

- [ ] `Event/EventMessageControlRoom/5#174` (delicadas, referencia, E-23): «Our good neighbor policy» → «Nuestra política del buen vecino». Es uno de los dos nombres que tiene en español la *Good Neighbor Policy* de Estados Unidos, y retoma los «good neighbors» del mismo personaje en `EventMessageDungeonGimmic03/4#49`, `#57` y `#58`, aún sin traducir: conviene poner ahí «buenos vecinos» y «buen vecino» para que se note el eco. Alternativa: «Nuestra política de buena vecindad», el otro nombre, más diplomático, pero sin repetir la palabra.
- [ ] `Event/EventMessageControlRoom/5#222`, `#247` (delicadas, muletilla, E-23): «You understand him best, yes?» / «I suppose the next sector will have even more powerful demons, yes?» → «Lo entiendes mejor que nadie, ¿sí?» / «Supongo que en el siguiente sector habrá demonios todavía más poderosos, ¿sí?». Es la marca de Zelenin, con la misma forma de `2#83`, `3#54` y `4#136`; si se cambia, se cambia en todas. Alternativa: «¿verdad?», más natural, pero sin la marca.
- [ ] `Event/EventMessageControlRoom/5#269` (delicadas, frase hecha, E-23): «...Strange twist of fate.» → «...Qué extraño giro del destino.». Williams suele señalar las ironías del destino, y en `3#170` ya dijo «un giro cruel del destino» por *a cruel twist of fate*: la misma palabra deja ver la costumbre. Alternativa: «...Curiosa jugada del destino.», también natural, pero sin ese eco.
- [ ] `Event/EventMessageControlRoom/6#90` (delicadas, referencia e ironía, E-23): «They must have my harp and robe all picked out up in Heaven.» → «Seguro que en el Cielo ya me tienen reservadas el arpa y la túnica.». La imagen del ángel con arpa y túnica se reconoce igual en español, y «seguro que ya me tienen reservadas» suena a presumir en broma, con el remate al final. Alternativa: «Yo ya me gané el Cielo, con arpa y túnica.», que usa la frase hecha «ganarse el cielo», pero se aparta más del original.
- [ ] `Event/EventMessageControlRoom/5`, `6` (traductor): voces sin ficha, trato supuesto (tú entre ellos, ustedes a la nave); confirmar.
- [ ] `Event/EventMessageControlRoom/5#117`, `#203`, `#206` (traductor): nombres de misión y «ubicación espacio-temporal», «salto continuo», «zona de aterrizaje» y «sueño criogénico» sin fila en el glosario.
- [ ] `Event/EventMessageControlRoom/5#90`, `#91` (traductor, E-42): ver en el juego el nombre insertado sin artículo.
- [ ] `Event/EventMessageControlRoom/5#86` (editor): tras la corrección queda «Así que así...», con repetición.
