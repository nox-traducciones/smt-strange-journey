# Plan

## Decisiones

Se cierran en la fase 0, porque son caras de cambiar después.

- **Variante:** español neutro (*tú*/*ustedes*, sin regionalismos de ningún país).
- **Original:** el inglés oficial de la versión de DS para Estados Unidos (`NTR-BMTE-USA`, revisión 0). No es *Redux*, la versión de 3DS.
- **Otra versión de apoyo:** la japonesa de DS, si se consigue, solo para género, sujeto omitido y trato (E-1). Mientras tanto, `support` de `loc.json` queda en `null`.
- **Terminología oficial (G-1):** en este orden, *SMT V: Vengeance*, *SMT III Nocturne HD Remaster* y *RAIDOU Remastered*. Lo que no esté en ninguno sale del glosario de nuestra traducción de *SMT IV: Apocalypse*.
- **Pruebas:** en emulador (melonDS). Cómo se instala la traducción se decide con la prueba técnica.
- **Sin spoilers:** los documentos, los commits y el chat nombran zonas o archivos, nunca hechos de la historia.
- **Contenido del repo:** solo la traducción y las herramientas propias; nunca archivos del juego.

## Fases

Cada fase cierra con su pull request (sin firma; lo fusiona el usuario). `loc.py progress --readme` lee estas casillas: la primera sin marcar es la etapa actual del README, y el estado de cada fase va a `status.json`, para la web.

### Fase 0. Decisiones

- [x] Cerrar las decisiones de arriba con el usuario.
- [x] Revisar con el usuario la base de STYLE.md: lo que no aplique se borra.
- [x] Repo en GitHub con las reglas comunes (`loc.py repo --apply --github`, REPO.md del kit).

### Fase 1. Prueba técnica

Antes de esto no se decide nada más.

- [x] Extraer los archivos del juego, a una carpeta fuera del repo (`tools/nds.py`).
- [x] Adaptador: exportar el texto al formato común (`source` de `loc.json`) e importarlo de vuelta (`tools/adapter.py`).
- [x] Ida y vuelta idéntica: 82 archivos y 21.747 mensajes sin diferencias (`tools/mtbl.py roundtrip`), y la ROM armada sin cambios tiene el mismo SHA-1 que la original (2026-12-22).
- [x] Caracteres: las dos fuentes principales ya traen las letras españolas (T-5). Falta ver dónde se usa la tercera, que no las tiene.
- [x] Límites: ancho y renglones de cada tipo de texto (T-3), y sus chequeos en `tools/hooks.py`.
- [ ] Pseudolocalización: todo el texto más largo y con letras españolas, en el juego, para ver cortes y glifos que faltan.
- [x] Completar TECH.md y `loc.json` (`codes`, `fixed_break`, `excluded`, `sections`).

### Fase 2. Inventario y costo

- [x] Volumen por sección (`loc.py progress`).
- [x] Costo estimado por sección, antes de empezarla.

Caracteres del inglés sin repetidos y sin códigos; cada lote, de unos 13.000 (METHOD.md, «Tamaño por caracteres»).

| Sección | Líneas | Sin repetidas | Caracteres | Lotes |
|---|---:|---:|---:|---:|
| Interfaz | 746 | 652 | 25.341 | 2 |
| Objetos y equipo | 3.306 | 2.486 | 82.547 | 7 |
| Criaturas | 793 | 702 | 70.368 | 6 |
| Lugares | 69 | 28 | 118 | con Interfaz |
| Historia | 7.678 | 6.251 | 778.994 | 60 |
| Secundarias | 431 | 333 | 43.859 | 4 |
| Negociaciones | 3.577 | 3.461 | 368.582 | 29 |
| **Total** | **16.600** | **13.913** | **1.369.809** | **108** |

- **Costo por lote**, medido en dos lotes de Xenosaga de 13.000 y 15.400 caracteres: entre 106.000 y 144.000 tokens escritos por los agentes, y entre 13 y 18 minutos. Para los 108 lotes, unos 11 a 16 millones de tokens escritos y 23 a 32 horas de trabajo de los agentes. Sin contar el glosario, las fichas ni el set de oro.
- Esos dos lotes son de antes de limitar las líneas delicadas a E-23, así que lo normal es que cueste menos. Se ajusta con el piloto.
- **Relleno:** 2.565 líneas de los desarrolladores («Dummy», «Not used», pruebas) quedan fuera (T-6).

### Fase 3. Glosario y fichas

- [ ] Glosario: el terminólogo propone las filas.
- [ ] Fichas de personajes: el perfilador, antes de cada sección.
- [ ] DECISIONS.md y PENDING.md al día.

### Fase 4. Set de oro

Obligatorio: sin él, `loc.py prepare` no arma lotes.

- [ ] Elegir con el usuario los casos reales (al menos uno de cada tipo; mejor dos o tres).
- [ ] Aprobarlo (`loc.py golden approve`).
- [ ] Probar a los agentes (`loc.py golden prepare`, traductor, revisor y corrector, `loc.py golden score`) hasta que pase.

### Fase 5. Piloto

- [ ] Un primer lote de cada tipo de texto con el equipo completo.
- [ ] Ajustar documentos y roles con lo que salga (y volver a pasar el set de oro si cambia un prompt).

### Fase 6. Traducción
- [ ] Interfaz
- [ ] Objetos y equipo
- [ ] Criaturas
- [ ] Lugares
- [ ] Historia
- [ ] Secundarias
- [ ] Negociaciones

### Fase 7. Prueba en el juego

- [ ] Jugar con la traducción completa y anotar cortes, cajas que se pasan, glifos que faltan y texto que quedó sin traducir.

### Fase 8. Entrega

- [ ] Instalador o parche, probado con una copia limpia del juego.
- [ ] `project.json` completo: plataforma, requisitos, pasos de instalación y descargas (REPO.md).
- [ ] CHANGELOG.md y versión: `0.x` mientras sea de prueba (beta), `1.0` cuando esté lista (REPO.md, «Versiones»).
- [ ] Publicación en GitHub (release con la etiqueta `vX.Y.Z`).
