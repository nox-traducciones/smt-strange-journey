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

- [ ] `Event/EventMessageControlRoom/5#174` (delicadas, referencia, E-23): «Our good neighbor policy» → «Nuestra política del buen vecino». Es uno de los dos nombres que tiene en español la *Good Neighbor Policy* de Estados Unidos, y retoma los «good neighbors» del mismo personaje en `EventMessageDungeonGimmic03/4#49`, `#57` y `#58`, que van con «buenos vecinos» y «buen vecino» para que se note el eco. Alternativa: «Nuestra política de buena vecindad», el otro nombre, más diplomático, pero sin repetir la palabra.
- [ ] `Event/EventMessageControlRoom/5#222`, `#247` (delicadas, muletilla, E-23): «You understand him best, yes?» / «I suppose the next sector will have even more powerful demons, yes?» → «Lo entiendes mejor que nadie, ¿sí?» / «Supongo que en el siguiente sector habrá demonios todavía más poderosos, ¿sí?». Es la marca de Zelenin, con la misma forma de `2#83`, `3#54` y `4#136`; si se cambia, se cambia en todas. Alternativa: «¿verdad?», más natural, pero sin la marca.
- [ ] `Event/EventMessageControlRoom/5#269` (delicadas, frase hecha, E-23): «...Strange twist of fate.» → «...Qué extraño giro del destino.». Williams suele señalar las ironías del destino, y en `3#170` ya dijo «un giro cruel del destino» por *a cruel twist of fate*: la misma palabra deja ver la costumbre. Alternativa: «...Curiosa jugada del destino.», también natural, pero sin ese eco.
- [ ] `Event/EventMessageControlRoom/6#90` (delicadas, referencia e ironía, E-23): «They must have my harp and robe all picked out up in Heaven.» → «Seguro que en el Cielo ya me tienen reservadas el arpa y la túnica.». La imagen del ángel con arpa y túnica se reconoce igual en español, y «seguro que ya me tienen reservadas» suena a presumir en broma, con el remate al final. Alternativa: «Yo ya me gané el Cielo, con arpa y túnica.», que usa la frase hecha «ganarse el cielo», pero se aparta más del original.
- [ ] `Event/EventMessageControlRoom/5`, `6` (traductor): voces sin ficha, trato supuesto (tú entre ellos, ustedes a la nave); confirmar.
- [ ] `Event/EventMessageControlRoom/5#117`, `#203`, `#206` (traductor): nombres de misión y «ubicación espacio-temporal», «salto continuo», «zona de aterrizaje» y «sueño criogénico» sin fila en el glosario.
- [ ] `Event/EventMessageControlRoom/5#90`, `#91` (traductor, E-42): ver en el juego el nombre insertado sin artículo.
- [ ] `Event/EventMessageControlRoom/5#86` (editor): tras la corrección queda «Así que así...», con repetición.

### Lote historia-007 (2026-12-22)

- [ ] `Event/EventMessageControlRoom/7#122` (traductor y revisor, E-65): el original trae dos `<b>` sueltos, que parecen una errata; se quitaron. Verlo en el juego y, si se confirma, anotarlo en DECISIONS.md.
- [ ] `Event/EventMessageControlRoom/7#101`, `#131` (revisor, G-3): *Law* quedó «orden», como el alineamiento del glosario; confirmar que vale también en los diálogos.
- [ ] `Event/EventMessageControlRoom/6#193` (editor): «la tierra» en minúscula junto a «la Tierra»; decidir si es el planeta.
- [ ] `Event/EventMessageControlRoom/6#148`, `#256`, `7#53`, `#65` (revisor y corrector): número de «Tendrán», «pues ni modo», «A saber» y el sujeto de «pudiera»; matices sin hallazgo.

### Lote historia-008 (2026-12-22)

- [ ] `Event/EventMessageControlRoom/7#202` (delicadas, frase hecha y remate, E-23): «We eat problems like that for breakfast... Though actually, we were out there long past dinner.» → «Problemas como ese nos los desayunamos... Aunque, la verdad, estuvimos allá afuera hasta mucho después de la hora de la cena.». «Desayunarse» algo es la misma fanfarronada, y el remate la desinfla igual, del desayuno a la cena. «La hora de la cena» evita que parezca que sí cenaron. Alternativa: «Problemas como ese nos los comemos en el desayuno...», más clara para quien no use «desayunarse», pero menos rápida.
- [ ] `Event/EventMessageControlRoom/7#270` (delicadas, refrán, E-23): «But those who live by the sword... Well, you know.» → «Pero quien a hierro mata... Bueno, ya sabes.». «Quien a hierro mata, a hierro muere» es el mismo refrán en español, se reconoce cortado a la mitad y retoma el «matar» de la página anterior. En la primera frase, «the most attatched to life of the team» queda en «de todo el equipo, [...] quien más apego tenía a la vida», para que no se lea «la vida en el equipo». Alternativa: «Pero el que a hierro mata...», la otra forma del refrán, igual de conocida y algo más coloquial.
- [ ] `Event/EventMessageDeck/0#6` (delicadas, juego de palabras, E-23): «Just cross your fingers the brass doesn't value the inhuman resources more than the human ones.» → «Solo crucen los dedos para que los jefes no valoren más los recursos inhumanos que los humanos.». El juego funciona igual en español: «recursos humanos» es la expresión de oficina, y al darle la vuelta primero queda la pulla seca de Jimenez, sin explicarla. Alternativa: «para que a los de arriba no les importen más los recursos inhumanos que los humanos», más de calle, pero más larga.
- [ ] `Event/EventMessageDeck/0#15` (delicadas, sigla, E-23): «DEMOuntable Next Integrated Capability Armor online.» → «DEMOuntable Next Integrated Capability Armor activada.», con las mismas letras resaltadas. Coincide con `Event/Mission/MissionLog#7`, que ya da la sigla en inglés, y con lo que propuso el terminólogo (arriba, en «Del glosario y las fichas»): se decide una sola vez para las dos líneas. Ninguna palabra española con ese sentido empieza por «demo-» («desmontable» no sirve), y «activada» concuerda con «la Demonica». Alternativa: «Armadura desmontable de nueva generación con capacidades integradas activada.», que se entiende, pero ya no forma la sigla: los cinco resaltados caerían en letras sueltas.
- [ ] `Event/EventMessageDeck/0#2` (corrector): «aunque solo sea para cavar su propia tumba» sigue el original, pero puede leerse como un error; decidir si se aclara la ironía.
- [ ] `Event/EventMessageControlRoom/8#39` (traductor, E-65): se quitó un `>` sobrante del original; anotarlo en DECISIONS.md si se confirma.
- [ ] `Event/EventMessageControlRoom/7#196` (traductor): el nombre de la misión debe coincidir con `Event/Mission/MissionStrData/0#33`, aún sin traducir.
- [ ] `Event/EventMessageControlRoom/7#216` (traductor y revisor): «teletransporte» para *warp*, como fija el glosario, suena raro en esta frase.
- [ ] `Event/EventMessageControlRoom/7#220`, `#224` (traductor): «sección de transporte» y «sección de motores», sin fila en el glosario.
- [ ] `Event/EventMessageControlRoom/7#172`, `#246`, `#256`, `#261`, `8#46`, `Event/EventMessageDeck/0#8`, `#118` (revisor): trato, mayúscula de «operaciones» y matices, sin hallazgo.

### Lote historia-009 (2026-12-22)

- [ ] `Event/EventMessageDeck/0#148` (delicadas, lema militar, E-23): «You're, what, a Corps man?», «Semper fi, right?» → «¿Y tú qué, eres marine?», «Semper fi, ¿no?». El lema de los marines de Estados Unidos se conoce así también en español y traducido no se reconocería; «marine», en lugar de un «Cuerpo» a secas, deja claro de dónde sale. En la misma línea, *meat shields* pasa a «carne de cañón», la frase hecha, y *brass* a «los jefes», como en `#6`. Alternativa: «Siempre fieles, ¿no?», que se entiende sin conocer el lema, pero pierde la referencia.
- [ ] `Event/EventMessageDeck/0#198` (delicadas, cita, E-23): «"The Queen commands and we obey," and such.» → «"La reina manda y nosotros obedecemos", y esas cosas.». Parece venir de «Over the Hills and Far Away», una canción de soldados británicos («Queen Anne commands and we'll obey»; citada de memoria, sin comprobar), y va con el habla británica de Blair. No tiene, que se sepa, una versión asentada en español, así que se traduce con «mandar», el verbo de los dichos, y queda la reina, que es la pista. Alternativa: «"Donde manda capitán, no manda marinero", y esas cosas.», un refrán de verdad con la misma idea, pero sin la reina.
- [ ] `Event/EventMessageDeck/0#372`, `#375` (delicadas, juego de palabras, E-23): «Sounds good on paper...» / «What's this about paper? [...] No one uses paper in toilets anymore...» → «En el papel suena bien...» / «¿Qué es eso del papel? [...] Ya nadie usa papel en el baño...». La frase hecha existe en español con el mismo sentido, y Mia la toma al pie de la letra igual que en el original. Las dos líneas se deciden juntas. Alternativa para la opción: «El papel lo aguanta todo...», un dicho más gracioso junto a un retrete y que sirve con la misma respuesta, pero más escéptico que el original.
- [ ] `Event/EventMessageDeck/0#386` (delicadas, referencias, E-23): «The Ten Commandments, the Tao te Ching, I got nothin' against 'em... But the little things count too!» → «Contra los Diez Mandamientos y el Tao Te Ching no tengo nada... ¡Pero las pequeñas cosas también cuentan!». Las dos obras se conocen con esos nombres en español, así que el contraste entre lo sagrado y la limpieza funciona igual; el orden es el de quien habla, y «cosas» enlaza con `#390`. Alternativa: «¡Pero los pequeños detalles también cuentan!», más hecha, pero sin ese enlace.
- [ ] Blair, Dent, Terry, Mia, Gekko y Kanbari (traductor): voces sin ficha; tratan de *tú*. El original no marca el género de Blair y el español tampoco.
- [ ] `Event/EventMessageDeck/0#264`, `#268`, `#346` (traductor): nombres de los juegos y de sus cartas, sin fila en el glosario.
- [ ] `Event/EventMessageDeck/0#323` a `#329` (traductor, T-6): parecen texto de prueba; se tradujeron. Decidir si son relleno.
- [ ] `Event/EventMessageDeck/0#137` (revisor, E-42): artículo y género junto a un nombre insertado; verlo en el juego.
- [ ] `Event/EventMessageDeck/0#219`, `#302`, `#389` (corrector y revisor): matices de naturalidad y «equipo de fútbol», sin hallazgo.

### Lote historia-010 (2026-12-22)

- [ ] `Event/EventMessageDeck/0#426` (delicadas, referencia, E-23): «Your name marks you for death.» → «Con ese nombre, tienes los días contados». «Tener los días contados» es la frase hecha con el mismo sentido, y suena a burla de compañeros. A qué personaje alude no se dice aquí ni se agrega; `EventMessageDungeonGimmic04/2#192` repite la frase, con la misma forma, y habla de un juego anterior: se deciden juntas. Alternativa: «Con ese nombre, no sales vivo de aquí», más de calle, pero más lejos del original.
- [ ] `Event/EventMessageDeck/0#446` (delicadas, refrán, E-23): «There are plenty of fish-women in the sea, bro.» → «Hay muchas sirenas en el mar, hermano.». Es «hay muchos peces en el mar», que se usa igual en español, con las sirenas en el lugar de los peces: se reconoce el dicho y sigue el tema de las chicas demonio. Se repite en `EventMessageDungeonGimmic04/2#211`, con la misma forma: se deciden juntas. Alternativa: «Hay muchas mujeres pez en el mar, hermano.», más torpe a propósito, como el inglés, pero menos natural.
- [ ] `Event/EventMessageDeck/0#476` y su copia `EventMessageDungeonGimmic04/2#242` (delicadas, juego de palabras, E-23): «that's pretty cold of her... In the end, she's just another ice queen.» → «qué fría fue... Al final, no es más que otra reina de hielo.». «Fría» y «hielo» tienen en español el mismo doble sentido, y la imagen también vale al pie de la letra para quien él conoció en la ventisca (`#467`). Alternativa: «no es más que otro témpano de hielo», el dicho más común para una persona fría, pero sin la reina.
- [ ] `Event/EventMessageDeck/0#488`, `#489` (delicadas, doble sentido, E-23): «I misfire my gun dealing with demons... [...] I misfire my other gun dealing with another demon?» / «I may only be packing a pellet gun now, but one day it'll be as powerful as a howitzer!» → «me falla la pistola cuando me las veo con los demonios... [...] ¿me falla la otra pistola cuando me las veo con otro demonio?» / «Puede que ahora solo lleve una pistola de balines, ¡pero un día será tan potente como un cañón!». «Pistola» se presta al doble sentido más que «arma», se repite en las dos líneas y la frase paralela marca el chiste sin explicarlo; «cañón» se entiende al vuelo. Se deciden juntas, y con ellas `EventMessageDungeonGimmic04/2#255` y `#256`, que ya llevan la misma forma. Alternativa: «se me encasquilla el arma [...] ¿se me encasquilla la otra [...]?» y «tan potente como un obús», más técnicas y exactas, pero menos inmediatas.
- [ ] `Event/EventMessageDungeonGimmic01/1#36` (delicadas, juego de palabras, E-23): «a bunch of no-good demons. Really, those demons were... demonic!» → «una banda de demonios de lo peor. En serio, esos demonios eran... ¡unos demonios!». El chiste es que busca un insulto y solo le sale la misma palabra; «ser un demonio» es la forma natural de llamar malo a alguien, y enlaza con «¡Eres un demonio!» de `#39`. Alternativa: «eran... ¡demoníacos!», más literal, pero en el juego esa palabra ya es un término neutro («aliados demoníacos»).
- [ ] `Event/EventMessageDungeonGimmic01/1#41` (traductor y revisor): el original pega una «s» de plural al nombre insertado; se quitó. Verlo en el juego.
- [ ] `Event/EventMessageDungeonGimmic01/1#48`, `0#46` (traductor y revisor, T-6): parecen texto de desarrollo; se tradujeron. Decidir si son relleno.
- [ ] `Event/EventMessageDeck/0#466` (revisor, E-23): *cool* podría jugar con la línea siguiente; «genial» lo pierde.
- [ ] `Event/EventMessageDungeonGimmic01/0#60` a `#70` (revisor): el objeto es «Bolsa de Sandman» y el diálogo dice «saco»; unificar.
- [ ] `Event/EventMessageDungeonGimmic01/0#23`, `Event/EventMessageDeck/0#409` (corrector): «Tienes unos cojones» (¿peninsular?) y «Tú también ganas mucho»; matices sin hallazgo.

### Lote historia-011 (2026-12-22)

- [ ] `Event/EventMessageDungeonGimmic01/2#220` (delicadas, posible doble sentido, E-23): «a home where the sun can't shine» → «un hogar donde no dé el sol». En inglés roza *where the sun don't shine*, el eufemismo grosero; «donde no da el sol» tiene en español las dos lecturas, y la literal, la del hoyo, sigue siendo la primera. No está claro que el original lo busque, así que no se marca. Alternativa: «un hogar donde nunca brille el sol», sin doble sentido.
- [ ] `Event/EventMessageDungeonGimmic01/2#224`, `#225` (delicadas, juego del hee-ho, E-23): «This is a nice hee-home, ho.» / «I'm going to start building my hee-home, ho.» → «Esta es una linda ca-jii-sa, jo.» / «Voy a empezar a construir mi ca-jii-sa, jo.». Es la forma que propone la ficha de la voz Heehaw: la sílaba va dentro de la palabra y «casa» se reconoce enseguida. Se deciden juntas, y con ellas `Enemy/Talk/TalkToneHeehaw#34` y `#236`, aún sin traducir, que repiten *hee-home*. Alternativa: «jo-gar», que funde el tic con «hogar» como hace el inglés, pero usa la sílaba de *ho* y no sirve para «me voy a casa».
- [ ] `Event/EventMessageDungeonGimmic01/2#226` (delicadas, juego del hee-ho, E-23): «I'll work hee-hard» → «Voy a trabajar du-jii-ro». «Trabajar duro» es la expresión equivalente y la sílaba cae en la misma palabra que en inglés. En la misma línea, *who made friends with you* pasa a «Tú y yo nos hicimos amigos», más propio de su voz de niño y sin marcar el género de quien habla. Alternativa: «Voy a trabajar mu-jii-cho», más corriente, pero menos fiel a *hard*.
- [ ] `Event/EventMessageDungeonGimmic01/2#227` (delicadas, juego del hee-ho, E-23): «this village's hee-tour guide» → «guía de tu-jii-rismo en esta aldea». El tic cae en la palabra que corresponde a *tour*, y «guía de turismo» no marca el género de quien habla, como sí haría «guía turístico». Alternativa: «guía tu-jii-rístico», más parecida al inglés, pero en masculino.
- [ ] `Event/EventMessageDungeonGimmic01/2#143` (traductor y revisor, E-65): tratamiento femenino delante de un nombre insertado que en otras líneas es de un hombre; posible error del inglés. Se tradujo tal cual; verlo en el juego.
- [ ] `Event/EventMessageDungeonGimmic01/2#168` (traductor, revisor y corrector, T-6): parece texto de desarrollo; se tradujo. Decidir si es relleno.
- [ ] Términos sin fila en GLOSSARY.md, en `Event/EventMessageDungeonGimmic01/2` (traductor): *Faerie Village* → «Aldea de las Hadas» (`#197`, `#207`); *Mistress* → «la señora» (`#131`); *Module* → «módulo» (`#155`); *combat trainer* → «simulador de combate» (`#272`); *combat training machine* → «máquina de entrenamiento de combate» (`#271`).
- [ ] `Event/EventMessageDungeonGimmic01/2#204`, `#230`, `#233` a `#235`, `#275` a `#299` (traductor y revisor, E-30): trato de voces sin ficha en los eventos; unas de *usted*, otras de *tú*. Confirmar.
- [ ] `Event/EventMessageDungeonGimmic01/2#170` a `#201` (traductor, E-42): nombres de demonio insertados, sin artículo; verlos en el juego.
- [ ] `Event/EventMessageDungeonGimmic01/2#219`, `#223`, `#252` (corrector): «Ni modo» (¿mexicano?), «descomponerlo» y el femenino tras «Uno grande»; matices sin hallazgo.

### Lote historia-012 (2026-12-22)

- [ ] `Event/EventMessageDungeonGimmic02/0#65`, `#77` (traductor): *land of blight*, *blighted lands* → «tierra(s) de la plaga»; sin fila en GLOSSARY.md.
- [ ] `Event/EventMessageDungeonGimmic02/0#134`, `#149`, `#137` (traductor, E-41): género de las Dís y del protagonista en frases donde el inglés no lo marca.
- [ ] `Event/EventMessageDungeonGimmic01/2#341` a `#344`, `Event/EventMessageDungeonGimmic01/4#1` a `#4`, `Event/EventMessageDungeonGimmic02/0#90`, `#91`, `#117` a `#120` (traductor, T-6): parecen texto de desarrollo; se tradujeron. Decidir si son relleno.
- [ ] `Event/EventMessageDungeonGimmic02/0#14` a `#19`, `#28` a `#30` (traductor, E-42): objetos insertados sin artículo; en `#18` se quitó la «s» de plural pegada al nombre. Verlos en el juego.
- [ ] `Event/EventMessageDungeonGimmic02/0#94` a `#116`, `#134` a `#148`, `#159` a `#225` (traductor, E-30): voces sin ficha, tratan de *tú*; no se marcó el género de dos miembros del equipo. Confirmar.
- [ ] `Event/EventMessageDungeonGimmic01/2#310` (traductor, E-52): aviso `falta_apertura` falso; el `?` es parte de un nombre corrupto.
- [ ] `Event/EventMessageDungeonGimmic02/0#59` (delicadas, frase hecha alterada, E-23): «It seems there's a rat in Master [nombre]'s woodshed.» → «Parece que se coló una rata en la despensa del amo [nombre].». La frase avisa de un intruso, no habla de una leñera; «colarse» es el verbo natural para quien entra sin permiso, y la despensa es el sitio de la casa donde molestan las ratas. Alternativa: «Parece que hay una rata en la leñera del amo [nombre].», literal, pero en español no suena a frase hecha.
- [ ] `Event/EventMessageDungeonGimmic02/0#127` (delicadas, juego de palabras, E-23): «I'm not going to let Karasu Tengu shove me around.» / «Here, you can shove this right back at him.» → «No voy a dejar que Karasu Tengu me trate a empujones.» / «Toma, puedes devolverle esto de un empujón.». Repite «empujón» como el inglés repite *shove*, y conserva que el objeto se devuelve. Alternativa: «No voy a dejar que Karasu Tengu me pase por encima.» / «Toma, puedes pasarle esto por la cara.», que juega con «pasar», pero pierde la idea de devolverlo.
- [ ] `Event/EventMessageDungeonGimmic02/0#164`, `#165` (delicadas, frase hecha, E-23): «Looks like Lady Luck hasn't forgotten us yet...» / «If this is her remembering us, I think I'd rather she forgot.» → «Parece que la suerte todavía no se olvida de nosotros...» / «Si así es como se acuerda de nosotros, creo que prefiero que se olvide.». «Olvidarse» y «acordarse» ya tratan a la suerte como a una persona, así que la réplica funciona igual; se deciden juntas. En `#164`, además, *it was touch and go* pasa a «la cosa pendía de un hilo», porque «me salvé por un pelo» cambiaba el sentido. Alternativa: «la diosa Fortuna», la personificación habitual en español, pero en este juego Fortuna es un demonio y podría leerse como ella.
- [ ] `Event/EventMessageDungeonGimmic02/0#177` (delicadas, referencia, E-23): «Game over, man!» → «¡Se acabó el juego, hombre!». Parece la frase del soldado que entra en pánico en la película *Aliens* (1986), y la situación es parecida. No se comprobó cómo la dice el doblaje; esta forma se entiende sin conocerla, y «hombre», como exclamación, sirve ante todo el grupo. Alternativa: «¡Game over, viejo!», que deja la cita más a la vista, pero en inglés.
- [ ] `Event/EventMessageDungeonGimmic02/0#5`, `#6`, `#38` (revisor y corrector, E-10, E-13): «ponernos a ello» (¿peninsular?) y «¡A darle!» (¿regional?); sin hallazgo.
- [ ] `Event/EventMessageDungeonGimmic02/0#167`, `#179`, `#191`, `#204`, `#205`, `#207` (corrector y revisor): matices de naturalidad («Ahorra el aliento», «tomar la puerta», «¿mm?», «estamos fritos»); sin hallazgo.
- [ ] `Event/EventMessageDungeonGimmic02/0#23`, `#48`, `#49` (revisor): no queda claro si se habla a una persona o al grupo; verlo en el juego.
- [ ] `Event/EventMessageDungeonGimmic02/0#205`, `#210` (editor): «la puerta de enfrente» y «La puerta del frente» nombran la misma; unificar si confunde.

### Lote historia-013 (2026-12-22)

- [ ] `Event/EventMessageDungeonGimmic02/2#23` a `#37` y otras voces sin ficha del lote (traductor, E-30): tratan de *tú*, aunque la de `2#23` habla muy cortés. Confirmar.
- [ ] `Event/EventMessageDungeonGimmic02/2#23` (traductor): *Lady* delante de un nombre insertado → «la dama». Confirmar.
- [ ] `Event/EventMessageDungeonGimmic02/3#21`, `#24` (traductor): el inglés no aclara a quién o a cuántos se habla; verlo en el juego.
- [ ] `Event/EventMessageDungeonGimmic02/3#36` a `#42` (traductor): las frases de cierre siguen un mismo molde, quizá con un juego del japonés; se tradujeron al pie de la letra.
- [ ] `Event/EventMessageDungeonGimmic02/3#53`, `#54` (traductor): *blighted land* → «la tierra de la plaga», como en `Event/EventMessageDungeonGimmic02/0#65`; sin fila en GLOSSARY.md.
- [ ] `Event/EventMessageDungeonGimmic02/3#129` (traductor, T-6): «Tripulante animado 10» parece texto de desarrollo. Decidir si es relleno.
- [ ] `Event/EventMessageDungeonGimmic02/0#283` (delicadas, referencia, E-23): «I was just full of myself, I guess.» / «A braggart tengu... pretty funny stuff, huh?» → «Supongo que se me habían subido los humos.» / «Un tengu con los humos subidos... qué gracioso, ¿no?». En japonés, «volverse un tengu» es volverse engreído, y el inglés solo deja la mitad del chiste. Al repetir los humos, la segunda frase se burla de la primera y se entiende sin conocer la referencia, que no se explica. Alternativa: «Supongo que me creía la gran cosa.» / «Un tengu fanfarrón... qué gracioso, ¿no?», más cerca de *braggart*, pero sin el eco.
- [ ] `Event/EventMessageDungeonGimmic02/3#43` (delicadas, juego de palabras, E-23): «Demons and diablos!» → «¡Damas y diablos!». Es el «damas y caballeros» de un presentador con la segunda mitad cambiada: se reconoce al instante y conserva las dos «d» del inglés. «Diablos» nombra al público, no es una exclamación (E-24), y va bien con «diabólicos caballeros» de `#53`. Alternativa: «¡Diablas y caballeros!», que cambia la primera mitad y suena aún más a la fórmula, pero pierde «diablos».
- [ ] `Event/EventMessageDungeonGimmic02/3#118`, `#122` (delicadas, muletilla, E-23): «...Buga...boo...? [...] Buga! Boo! Bugaboo!» / «...Buga, boo! Bugaboo!» → «...¿Buga...boo...? [...] ¡Buga! ¡Boo! ¡Bugaboo!» / «...¡Buga, boo! ¡Bugaboo!». Va armando su nombre por trozos, y el glosario lo deja en «Bugaboo»; es la misma forma de `Event/EventMessageControlRoom/2#93`. Alternativa: «¡Buga! ¡Bu!», con el «¡bu!» de asustar, pero los trozos no suman el nombre. Se deciden juntas, y con ellas `#120`, del mismo personaje, que no es delicada y quedó en «Bu... ¿Buuu...?» → «Boo... ¿Booo...?».
- [ ] `Event/EventMessageDungeonGimmic02/2#1`, `#31`, `Event/EventMessageDungeonGimmic02/3#23` (revisor y corrector, E-40): género de quien habla o número de oyentes que el inglés no marca; verlos en el juego.
- [ ] `Event/EventMessageDungeonGimmic02/3#119`, `Event/EventMessageDungeonGimmic02/0#277` (revisor y corrector): matices de naturalidad, sin hallazgo.
- [ ] `Event/EventMessageDungeonGimmic02/3#100` a `#111` (editor y revisor): siguen con «Bu...»; `#118` a `#122` usan «Boo...». Decidir si se unifican.

### Lote historia-014 (2026-12-22)

- [ ] `Event/EventMessageDungeonGimmic03/0#84` (traductor, T-6): parece texto de desarrollo; se tradujo. Decidir si es relleno.
- [ ] `Event/EventMessageDungeonGimmic02/3#141`, `Event/EventMessageDungeonGimmic02/4#7`, `#8` (traductor): «elevador»; en `translation/` conviven «elevador» y «ascensor». Unificar.
- [ ] `Event/EventMessageDungeonGimmic02/6#6`, `#12`, `Event/EventMessageDungeonGimmic02/7#63` (traductor): *Mistress* → «la señora» y *Master* → «el amo», como en lotes anteriores; sin fila en GLOSSARY.md.
- [ ] `Event/EventMessageDungeonGimmic02/6#6`, `#11`, `Event/EventMessageDungeonGimmic02/7#2` a `#89` (traductor, E-30, E-32): voces sin ficha; tratan de *tú*, con registro solemne donde lo tiene el inglés. Confirmar.
- [ ] `Event/EventMessageDungeonGimmic03/0#28`, `#31`, `#61` (traductor, E-42): objeto insertado sin artículo; verlo en el juego.
- [ ] `Event/EventMessageDungeonGimmic02/7#51`, `Event/EventMessageDungeonGimmic03/0#63`, `#83` (traductor): género o referencia que el inglés no aclara; verlos en el juego.
- [ ] `Event/EventMessageDungeonGimmic03/0#1`, `#3`, `#7`, `#23`, `#30`, `#51` (delicadas, muletilla en italiano, E-23): «BUONO! BUONO!» → «¡BUONO! ¡BUONO!». Es la misma forma de `Event/EventMessageControlRoom/2#152`: el inglés tampoco la traduce, se entiende por el parecido con «bueno» y se puede alargar como en el original («¡BUOOOOOOONO!»). En `#23`, además, *iron ship* pasa a «nave de hierro», como en `Event/EventMessageControlRoom/2#156`, y *eat* va siempre con «comer», que repite como el inglés. `#32` es idéntica a `#30`, y la misma forma serviría para las demás líneas de Horkos en `Event/EventMessageDungeonGimmic03`. Alternativa: «¡BUENO! ¡BUENO!», que se lee como una palabra cualquiera y pierde el italiano.
- [ ] `Event/EventMessageDungeonGimmic03/0#9`, `#11` (delicadas, muletilla, E-23): «...Buga, boo! Bugaboo, bugabooo!» / «......! Booo!» → «...¡Buga, boo! ¡Bugaboo, bugabooo!» / «¡......! ¡Booo!». Son los trozos de su nombre, que el glosario deja en «Bugaboo», con la misma forma de `Event/EventMessageDungeonGimmic02/3#118` y `#122`: se deciden juntas. Alternativa: «¡Buga, bu!» / «¡Buuu!», con el «¡bu!» de asustar, pero los trozos no suman el nombre.
- [ ] `Event/EventMessageDungeonGimmic03/0#72`, `#74`, `#75`, `#77`, `#80`, `#81` (delicadas, juego del hee-ho, E-23): la sílaba va dentro de una palabra que se reconoce, como en `Event/EventMessageDungeonGimmic01/2#224` a `#227`, y cada frase es la que se diría sin el tic. «Hu-jii-mano» ya está en el glosario.
  - `#72`: «I could hee-come stronger» → «podría volverme más fuer-jii-te». En la misma línea, *dog-eat-dog world* → «En este mundo, el pez grande se come al chico», el dicho equivalente. Alternativa: «podría ha-jii-cerme más fuerte».
  - `#74`: «I hee-know you can do it» → «Sé que puedes lo-jii-grarlo». Alternativa: «Sé que puedes ha-jii-cerlo».
  - `#75`: «Ho well. Tell me if you change your mind» → «Bue-jo-no, avísame si cambias de opinión». Aquí el inglés usa *ho*, no *hee*, y por eso va «-jo-»; la misma forma podría servir para *Hee-hoh well* en `Enemy/Talk/TalkToneHeehaw#73`, `#229` y `#230`. Alternativa: «En fin, jo. Avísame si cambias de opinión», más natural, pero con el tic fuera de la palabra.
  - `#77`: «Let me hee-have it» → «Dá-jii-melo». Alternativa: «Dé-jii-jame tenerlo», más literal, pero cuesta más leerla.
  - `#80`, `#81`: «hee-ro» → «hé-jii-roe», la misma forma las tres veces. Alternativa: «jii-roe», que cambia la primera sílaba como hace el inglés, pero se aparta de «hu-jii-mano».
  - `#81`: «I'd be willing to hee-help you out in a pinch» / «There's your hee-hint» → «No me importaría ayu-jii-darte en un apuro» / «Ahí tienes tu pis-jii-ta». «No me importaría» evita «dispuesto a a-jii-yudarte», que se traba. Alternativa: «Te ayu-jii-daría en un apuro».
- [ ] `Event/EventMessageDungeonGimmic02/6#11` (delicadas, fórmula ritual, E-23): «Humble, humble... I welcome you» → «Con humildad, con humildad... Te doy la bienvenida». La repetición hace que suene a rezo, como en el original, y dice lo mismo con pocas palabras. Podría venir de *kashikomi, kashikomi*, de las plegarias sintoístas, pero no se comprobó en el texto japonés. Alternativa: «Con toda humildad, con toda humildad...», más solemne, pero más larga y con un «toda» que el inglés no dice.
- [ ] `Event/EventMessageDungeonGimmic02/6#22` (delicadas, referencia bíblica, E-23): «I will sing a new song unto the Lord» / «covered by the shadow of death» → «cantaré al Señor un cántico nuevo» / «cubierta de sombra de muerte». Son dos fórmulas de los Salmos, y van con las palabras de las Biblias en español («cántico nuevo», «sombra de muerte»), para que se reconozcan igual que en inglés; se citaron de memoria, sin cotejar una edición. Alternativa: «le cantaré una nueva canción al Señor» / «cubierta por la sombra de la muerte», más corriente, pero sin el eco bíblico.
- [ ] `Event/EventMessageDungeonGimmic02/7#31`, `#32`, `#33` (delicadas, risa, E-23): «Hrmhrmhrmhrm...» → «Jmjmjmjm...». Es una risa con la boca cerrada: la jota la hace sonar a risa en español y la eme conserva los labios cerrados, con los mismos golpes que el inglés (cuatro, y tres en `#33`). Se distingue del «Mmm...» que ya traduce *Hrm...* cuando alguien piensa. Alternativa: «Jrmjrmjrmjrm...», más parecida al inglés, pero parece un carraspeo.
- [ ] `Event/EventMessageDungeonGimmic03/1#29` (delicadas, posible referencia, E-23): «the holy artifact that defeated the swine king» → «el artefacto sagrado que derrotó al rey cerdo». Parece aludir a la pelea entre Kamapua'a, el semidiós con aspecto de cerdo, y la diosa Pele, que cuenta el bestiario (`Enemy/NKMLoreData#114`); `Event/EventMessageDungeonGimmic03/1#42` habla de «the goddess who defeated the swine king». El original no los nombra, así que no se aclara; las dos líneas deben usar las mismas palabras. Alternativa: «el rey de los cerdos», que lo hace gobernar a los cerdos y no ser uno.
- [ ] `Event/EventMessageDungeonGimmic02/4#9` (revisor, E-42): pronombre junto a un objeto insertado de género desconocido; verlo en el juego.
- [ ] `Event/EventMessageDungeonGimmic02/7#18`, `Event/EventMessageDungeonGimmic03/0#50` (revisor y corrector): el referente o la acción no quedan claros en el inglés; verlos en el juego.
- [ ] `Event/EventMessageDungeonGimmic02/3#147`, `Event/EventMessageDungeonGimmic02/6#12`, `#21`, `#45`, `Event/EventMessageDungeonGimmic02/7#11`, `#60`, `Event/EventMessageDungeonGimmic03/0#61`, `Event/EventMessageDungeonGimmic03/1#1` (corrector y revisor): matices de naturalidad, sin hallazgo.
- [ ] `Event/EventMessageDungeonGimmic02/6#44` (editor, E-50): «reconozca mi valor y así poder subir de rango» mezcla dos construcciones. Alternativa: «y que así pueda subir de rango».
- [ ] `Event/EventMessageDungeonGimmic02/7#26` (editor): el inglés no aclara qué frases van a una persona y cuáles al grupo; verlo en el juego.

### Lote historia-015 (2026-12-23)

- [ ] `Event/EventMessageDungeonGimmic03/1#68` (traductor): la presentación en inglés incorrecto quedó normalizada. Confirmar.
- [ ] `Event/EventMessageDungeonGimmic03/1#111` (traductor, T-6): parece texto de desarrollo; se tradujo. Decidir si es relleno.
- [ ] `Event/EventMessageDungeonGimmic03/1#155`, `#158`, `#159` y los demás pedidos de materiales (traductor): no se sabe qué inserta el código `{8077:...}` delante de los nombres; verlo en el juego.
- [ ] `Event/EventMessageDungeonGimmic03/1#153` a `#179`, `Event/EventMessageDungeonGimmic03/2#62`, `#63`, `#68`, `#69`, `#75`, `Event/EventMessageDungeonGimmic03/4#37`, `#39` (traductor, E-30): voces sin ficha; tratan de *tú*, con el registro o el habla rota que tiene el inglés. Confirmar.
- [ ] `Event/EventMessageDungeonGimmic03/2#54` (traductor): *hideout* → «Santuario», por el glosario; podría ser un escondite cualquiera, como en `Event/EventMessageDungeonGimmic03/3#2`.
- [ ] `Event/EventMessageDungeonGimmic03/4#25` (traductor): no queda claro si se habla a una persona o al grupo; verlo en el juego.
- [ ] `Event/EventMessageDungeonGimmic03/1#76`, `#94`, `#96`, `Event/EventMessageDungeonGimmic03/2#2`, `#7`, `#29`, `#32`, `#56`, `Event/EventMessageDungeonGimmic03/3#2`, `Event/EventMessageDungeonGimmic03/4#9`, `#12` (delicadas, muletilla en italiano, E-23): «BUONO! BUONO!» / «Buo! Buo! Buono!» → «¡BUONO! ¡BUONO!» / «¡Buo! ¡Buo! ¡Buono!». Es la misma forma de `Event/EventMessageControlRoom/2#152` y `Event/EventMessageDungeonGimmic03/0#1`: se deciden juntas. Se alarga y se corta con las mismas letras que el inglés. `2#9` es idéntica a `1#96`. Alternativa: «¡BUENO! ¡BUENO!», que se lee como una palabra cualquiera y pierde el italiano.
- [ ] `Event/EventMessageDungeonGimmic03/2#2` (delicadas, posible juego de palabras, E-23): «WHY DO YOU TRY TO HOG ALL THE FOOD!?» → «¡¿POR QUÉ QUIEREN ACAPARAR TODA LA COMIDA?!». *Hog* es «acaparar» y también «cerdo», y lo dice Horkos; no se sabe si el inglés lo buscó, así que queda el sentido directo. Alternativa: «¡¿POR QUÉ QUIEREN TODA LA COMIDA, CERDOS?!», que recupera el juego, pero convierte el verbo en un insulto.
- [ ] `Event/EventMessageDungeonGimmic03/4#41` (delicadas, muletilla, E-23): «...Boo! Buga, boo!» → «...¡Boo! ¡Buga, boo!». Son los trozos de su nombre, que el glosario deja en «Bugaboo», con la misma forma de `Event/EventMessageDungeonGimmic02/3#118` y `Event/EventMessageDungeonGimmic03/0#9`: se deciden juntas. Alternativa: «...¡Bu! ¡Buga, bu!», con el «¡bu!» de asustar, pero los trozos no suman el nombre.
- [ ] `Event/EventMessageDungeonGimmic03/1#99` (delicadas, muletilla, E-23): «The {8067:0544+14} really works, yes?» → «{8067:0544+14} funciona de verdad, ¿sí?». Es la marca de Zelenin, con la misma forma de `Event/EventMessageControlRoom/2#83` y `5#222`; «de verdad» evita repetir el «sí» («sí funciona, ¿sí?»). Alternativa: «¿verdad?», más natural, pero sin la marca; en ese caso, «sí funciona, ¿verdad?».
- [ ] `Event/EventMessageDungeonGimmic03/1#103` (delicadas, refrán, E-23): «Talk about casting pearls before swine... geez.» → «Eso sí que es echarles perlas a los cerdos... caray.». El refrán existe en español y, como en inglés, el chiste sale solo: Jimenez llama «cerdo» a Horkos en otras líneas (`#106`). «Perlas» conserva la idea de algo valioso. Alternativa: «Eso sí que es echarles margaritas a los cerdos... caray», también muy conocida, pero hoy se entiende como flores.
- [ ] `Event/EventMessageDungeonGimmic03/1#123` (delicadas, posible guiño a la serie, E-23): «I'm so into it, I feel like I've been messing with the system for 20 years.» → «Me engancha tanto que siento que llevo 20 años jugando con el sistema.». La fusión de demonios viene de los primeros juegos de la serie, unos 20 años antes de este (de memoria, sin cotejar). Se conserva la cifra, y «jugando» sirve para quien habla y para un jugador veterano. «Me engancha» no marca el género de quien habla (E-40). Alternativa: «siento que llevo 20 años metiéndole mano al sistema», más coloquial, pero con doble sentido.
- [ ] `Event/EventMessageDungeonGimmic03/1#127`, `#128` (delicadas, contraseñas, E-23, T-6): «Nymph and Angel harem» / «Beast and Snake tangle» → iguales, en inglés. Se comprobó que están enteras, letra por letra, en `Camp/PswdData` (mensajes 5 y 6), que el juego compara con lo que escribe el jugador: en español no funcionarían. Por eso el resto dice «Puedes ingresarlo tal cual». `loc.py check` da dos avisos de glosario (G-3: *Nymph*, *Snake*), que son esperables. Se pierde la pista para quien no lea inglés, porque la frase también nombra las razas que se fusionan. Alternativa: poner al lado la traducción, «Nymph and Angel harem (harén de Ninfa y Ángel)», que conserva la pista, pero agrega texto (E-3); o cambiar también las contraseñas del juego (y T-6).
- [ ] `Event/EventMessageDungeonGimmic03/1#137` (delicadas, referencia, E-23): «Make good use of your library... er, I mean, Demon Compendium.» → «Aprovecha bien tu biblioteca... eh, digo, tu Compendio de demonios.». Se corrige a media frase, como en inglés, y el nombre es el del glosario. No se sabe si *library* alude a algo concreto; no se aclara. Alternativa: «tu colección... eh, digo, tu Compendio de demonios», más natural para demonios, pero se aparta de *library*.
- [ ] `Event/EventMessageDungeonGimmic03/2#39` (delicadas, referencia, E-23): «The lord of all creation doesn't seem to count for much here.» → «Parece que aquí el rey de la creación no es gran cosa.». «El rey de la creación» es la fórmula española para el ser humano, que es lo que parece decir la frase, y deja la misma ironía. Alternativa: «Parece que aquí el amo de la creación no cuenta mucho», más literal, pero podría entenderse que habla de Dios.
- [ ] `Event/EventMessageDungeonGimmic03/1#84`, `#98`, `#173`, `Event/EventMessageDungeonGimmic03/2#34`, `Event/EventMessageDungeonGimmic03/4#29` (revisor): matices de sentido o de intensidad («uf», «mierda», «un buen negocio», «gordo de mierda», «Esta es la Red Sprite»); sin hallazgo.
- [ ] `Event/EventMessageDungeonGimmic03/1#107` (revisor, E-42): pronombres junto a un nombre insertado de género desconocido; verlo en el juego.
- [ ] `Event/EventMessageDungeonGimmic03/1#135`, `#136`, `#153`, `Event/EventMessageDungeonGimmic03/2#15`, `Event/EventMessageDungeonGimmic03/4#30` (corrector): matices de naturalidad o referente poco claro; sin hallazgo.
- [ ] `Event/EventMessageDungeonGimmic03/1#130` (editor): «Eso cuesta hacer una» concuerda con «una Megami» de la misma escena, pero la línea dice «un demonio Megami». Alternativa: «hacer uno».

### Lote historia-016 (2026-12-23)

- [ ] `Event/EventMessageDungeonGimmic03/4#43` a `#101` (traductor, E-30): voces sin ficha; tratan de *tú* a una persona y de *ustedes* al grupo. Confirmar.
- [ ] `Event/EventMessageDungeonGimmic03/4#59`, `#77` (traductor, G-3): aviso de glosario falso; *Forma Search* → «Buscaformas».
- [ ] `Event/EventMessageDungeonGimmic03/4#70`, `#79`, `#93` (traductor): los nombres de misión deben coincidir con `Event/Mission/MissionStrData`.
- [ ] `Event/EventMessageDungeonGimmic03/4#108` a `#122` (traductor): *Lady*, como tratamiento, → «la señora», y *Ma'am* → «Señora»; en `Event/EventMessageDungeonGimmic02/2#23` se puso «la dama». Unificar.
- [ ] `Event/EventMessageDungeonGimmic03/4#125` (traductor, E-40): *my mentor* → «quien me instruyó», para no suponer género.
- [ ] `Event/EventMessageDungeonGimmic03/4#64`, `#87`, `#98`, `Event/EventMessageDungeonGimmic04/0#29`, `#30`, `#38`, `#41` y las demás con `{8077:...}` (traductor, E-42): objeto insertado de género desconocido, sin artículo o con «una unidad de»; verlo en el juego.
- [ ] `Event/EventMessageDungeonGimmic04/0#101` (traductor, E-65): al inglés le falta el verbo; se usó «Le entregas», como en `Event/EventMessageDeck/0#420`.
- [ ] `Event/EventMessageDungeonGimmic04/1#30`, `#35` (traductor, E-40): referente o género que el inglés no aclara; verlos en el juego.
- [ ] `Event/EventMessageDungeonGimmic03/4#49`, `#57`, `#58`, `#69` (delicadas, referencia, E-23): «good neighbors» / «good neighbor» / «Here's to good relations, eh neighbor?» → «buenos vecinos» / «buen vecino» / «Por unas buenas relaciones, ¿eh, vecino?». La palabra se repite en las cuatro, como en inglés, y prepara «Nuestra política del buen vecino» de `Event/EventMessageControlRoom/5#174`: se deciden juntas. En `#58` es una pulla de otro personaje, que devuelve la expresión. En `#69`, «unas» deja claro que es un brindis; «por las buenas» se podía leer como «por las buenas o por las malas». Alternativa: «Brindo por las buenas relaciones, ¿eh, vecino?», más clara todavía, pero con un verbo que el inglés no dice.
- [ ] `Event/EventMessageDungeonGimmic03/4#71` (delicadas, juego de palabras, E-23): «Those guys are shady like an oak tree» → «Esos tipos dan más mala espina que un rosal». *Shady* es «sospechoso» y también «que da sombra», como el roble. «Dar mala espina» es la frase hecha para lo sospechoso, y la espina es también la del rosal: sigue siendo una comparación con una planta que se entiende de las dos maneras. Alternativa: «Esos tipos son más turbios que un charco», también con doble sentido y con la palabra que ya usa Jimenez en `Event/EventMessageControlRoom/5#121` («esos tipos turbios»), pero sin la planta.
- [ ] `Event/EventMessageDungeonGimmic03/4#110` (delicadas, referencia, E-23): «the famous hound of Culann» → «famoso sabueso de Culann». Es el sentido del nombre Cú Chulainn en la mitología irlandesa, y el juego inserta el nombre justo después, así que se entiende sin aclararlo. Alternativa: «famoso perro de Culann», más literal, pero en español «perro» puede sonar a insulto.
- [ ] `Event/EventMessageDungeonGimmic04/1#25` (delicadas, muletilla, E-23): «I suppose we can't [...], yes?» → «supongo que es imposible [...], ¿sí?». Es la marca de Zelenin, con la misma forma de `Event/EventMessageControlRoom/2#83` y `5#222`. La frase pasó de «no podemos» a «es imposible», con el mismo sentido, para que el «¿sí?» no choque con un «no». Vale también para las copias idénticas de `Event/EventMessageDungeonGimmic04/2#25`, `3#25`, `6#25` y `7#25`. Alternativa: «supongo que no podemos [...], ¿verdad?», más natural, pero sin la marca.
- [ ] `Event/EventMessageDungeonGimmic04/0#50` (delicadas, referencia, E-23): «You don't call yourselves lords of creation for nothin', huh?» → «No por nada se hacen llamar los reyes de la creación, ¿eh?». «El rey de la creación» es la fórmula española para el ser humano, con la misma forma de `Event/EventMessageDungeonGimmic03/2#39`: se deciden juntas. La burla queda en «no por nada», como en inglés. Alternativa: «los amos de la creación», más literal, pero sin la fórmula conocida.
- [ ] `Event/EventMessageDungeonGimmic03/4#100`, `Event/EventMessageDungeonGimmic04/1#39` (revisor): número de oyentes que el inglés no marca; verlos en el juego.
- [ ] `Event/EventMessageDungeonGimmic03/4#114` (revisor): *Master* → «señor»; en lotes anteriores, «el amo». Unificar si corresponde.
- [ ] `Event/EventMessageDungeonGimmic04/1#45` (revisor, E-42): «No está diseñada» concuerda con un nombre insertado. Alternativa: «No se diseñó».
- [ ] `Event/EventMessageDungeonGimmic03/4#47`, `#49`, `#51`, `#62`, `Event/EventMessageDungeonGimmic04/0#9`, `#80`, `#94`, `Event/EventMessageDungeonGimmic04/1#22` (corrector): matices de naturalidad o de mayúscula tras puntos suspensivos; sin hallazgo.
- [ ] `Event/EventMessageDungeonGimmic03/4#99` (editor): la línea trata de *tú* a una persona y dice «de ustedes» para el grupo; mirarla en la lectura final.

### Lote historia-017 (2026-12-23)

- [ ] `Event/EventMessageDungeonGimmic04/2#192` (delicadas, referencia, E-23): «You sound like a guy who's first to die in the movies» / «Your name marks you for death.» → «Tienes pinta de ser el primero que muere en las películas» / «Con ese nombre, tienes los días contados». La segunda es la misma forma de `Event/EventMessageDeck/0#426`: se deciden juntas. Aquí él mismo supone que un personaje de un juego de hace tiempo se llamaba igual; como el original no dice cuál, no se aclara. Alternativa: «Pareces el que muere primero en las películas» / «Con ese nombre, no sales vivo de aquí», más directas, pero la segunda se aleja del original.
- [ ] `Event/EventMessageDungeonGimmic04/2#227` (delicadas, juego con el nombre, E-23): «I haven't lived up to my name yet.» → «Todavía no le hago honor a mi nombre.». «Hacer honor a su nombre» es la frase hecha con el mismo sentido, y la ironía sale sola, como en inglés: quien leyó `#192` sabe lo que anuncia ese nombre. Alternativa: «Mi nombre todavía no ha podido conmigo.», más clara si no se recuerda la broma, pero la explica un poco.
- [ ] `Event/EventMessageDungeonGimmic04/1#87`, `#89` (traductor, E-4): destinatario poco claro; se usó *tú*. Alternativa: *ustedes*.
- [ ] `Event/EventMessageDungeonGimmic04/1#94`, `#99` (traductor, E-4): «I shall show you» en plural. Alternativa: en singular.
- [ ] `Event/EventMessageDungeonGimmic04/1#122`, `#124` (traductor, E-20): la palabra partida va como «...dio... O... d...», sobre «Odio». Alternativa: partirla desde el inicio, «O... dio...».
- [ ] `Event/EventMessageDungeonGimmic04/2#181`, `7#113` (traductor, E-61): nombres de misión sin fila en el glosario; deben coincidir con `Event/Mission/MissionStrData`.
- [ ] `Event/EventMessageDungeonGimmic04/7#113` (traductor, E-65): el inglés repite «You have completed the»; se tradujo una sola vez.
- [ ] `Event/EventMessageDungeonGimmic04/2#301` (traductor, E-21): figura como «Demonio», pero se tradujo con la voz de Anthony, según su ficha; verlo en el juego.
- [ ] `Event/EventMessageDungeonGimmic04/3#140` a `#166` (traductor, E-40): voces sin género conocido; «los dos» y «los tres» quedan como genéricos.
- [ ] `Event/EventMessageDungeonGimmic04/3#180` (traductor, E-20): «brainwashing ray» → «rayo lavacerebros». Alternativa: «rayo de lavado de cerebro».
- [ ] `Event/EventMessageDungeonGimmic04/2#185`, `3#169` (revisor, E-40): género del tripulante sin marca en inglés; verlo en el juego. Alternativas: «Ya iba a jalar el gatillo», «Yo tengo heridas».
- [ ] `Event/EventMessageDungeonGimmic04/2#181`, `3#152` (revisor): número de oyentes que el inglés no marca; verlos en el juego.
- [ ] `Event/EventMessageDungeonGimmic04/2#118` (revisor): «¡Vino!», suelto, puede leerse como la bebida. Alternativa: «¡Llegó!».
- [ ] `Event/EventMessageDungeonGimmic04/2#153` (corrector): se cura la infección, no el parásito. Alternativa: «la infección del parásito de Delphinus ha sido curada».
- [ ] `Event/EventMessageDungeonGimmic04/1#133`, `#141`, `2#169`, `#171`, `#195`, `#286` (corrector): matices de naturalidad («la basura de cadáveres», «revertir la marea», «no cesas esta invasión»); sin hallazgo.
