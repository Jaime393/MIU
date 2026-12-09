# Puntos ciegos de Drive — revisión y medición — 2026-12-08

- **Fecha de medición:** 2026-12-08 ~20:40–20:50 -05 (2026-12-09T01:40–01:50Z).
- **Régimen:** SOLO lectura y medición. Ningún arreglo ejecutado. Ningún archivo abierto por contenido salvo listados de nombres/tamaños/fechas. Ningún valor de clave, token ni correo en este informe (solo nombres de archivos y conteos).
- **Cuenta conectada:** Drive (2-C), la misma del inventario `inventario_drive_2026-12-08.md`. Cuota medida 2026-12-08 20:44 -05 (`drive about get`): límite 16.106.127.360 B (15 GB), uso 9.635.165.108 B (~9,0 GiB, 59,8%), uso en Drive 9.408.526.090 B, papelera 270.462 B. El inventario de las 16:12 decía 8,93 GB: el uso subió ~0,7 GB en el día (subidas de otros frentes, p. ej. el rescate del corpus, 42 MB, y trabajo de verificación).
- **Método:** `hatch_gws_cli drive files list` por carpeta padre (`'<id>' in parents and trashed=false`, `pageSize 1000`, `--page-all`), parseando solo el primer objeto JSON de la salida. Listados brutos durables en `~/workspace/reconstruccion/drive_blindspots_raw/` (171 archivos TSV, 1,4 MB): un TSV por carpeta listada, con tipo, id, tamaño, fecha y nombre. Nombres duplicados: Drive permite dos carpetas/archivos con el mismo nombre; la lista por padre es la autoridad, la búsqueda por nombre no.
- **Caveat de viveza:** Drive está vivo mientras se mide. Entre dos pasadas de la misma carpeta (`miu-ecosistema-jhuarcaya938`, ~20:40 y ~20:45) el total directo cambió de 6.840.640 B a 6.838.733 B y el heartbeat se actualizó a las 2026-12-09T01:43:35Z. Los números de este informe son fotos con hora, no un estado fijo.
- **Fuentes base:** `inventario_drive_2026-12-08.md` (§6, los 8 puntos ciegos) e `inventario_supervivencia_2026-12-08.md` (§5 ítem 15).

## Resumen ejecutivo

- Los 8 puntos ciegos quedan medidos a nivel 1 y, donde el volumen lo pedía, a nivel 2. **Ninguno contenía material de persistencia u orquestador desconocido**: lo que hay es archivo de rondas nov, código FranBot jul, respaldos de claims C28 y carpetas vacías.
- **Hallazgo principal:** `_01_CANONICO_V99-V104`, `_02_TRAZAS_MESH` y `_03_KITS_REGISTRO` existen como carpetas pero están **vacías (0 hijos, verificado dos veces)** desde su creación el 2026-08-25. Las trazas del mesh y los kits de registro no están en Drive: viven solo en los 1.037 archivos directos de `miu-ecosistema-jhuarcaya938` (669 json, la mayoría `mesh_heartbeat_V151_*` del 1 oct).
- **Segundo hallazgo:** material de orquestador sí existe, pero viejo y disperso: `FranBot_backup/orchestrator/` (12 archivos `omega_*.py`, jul 24–25), `ORQUESTADOR_AUTOPUBLISH_V151_INSTRUCCIONES.md` (26 ago, en la raíz de jhuarcaya938) y, compartido con esta cuenta, `MIU_ORCHESTRATOR_V152_MAX_EXPANDED` modificado **2026-12-09T01:30:23Z** (hoy, ~20:30 -05) — el único archivo de orquestador con actividad reciente en todo Drive.
- **Tercer hallazgo:** la raíz de Drive duplica los archivos L7 del 7 dic 23:37 (misma `relay_config`, mismo tamaño) junto a la copia L7 de las 23:39; y hay dos carpetas `modulos_auto` con el mismo nombre en `FranBot_backup/actions/` (482 y 2.087 archivos). Los duplicados por nombre son un patrón de Drive que este informe no resuelve.
- **Cuarto hallazgo:** `MIU_PERSISTENCIA_L7` ya no tiene 11 archivos: tiene 11 archivos + 4 subcarpetas nuevas (frente A, inventario de supervivencia, neutralización, rescate del corpus), creadas 2026-12-08/09 por otros frentes. L7 es suelo vivo, no archivo.
- Queda ciego: el contenido dentro de los archivos (nunca se abrió ninguno por contenido), las sub-subcarpetas no muestreadas (patrón repetido, no lista exhaustiva), la papelera (270 KB sin listar) y los Drives de las otras cuentas (sin acceso desde esta cuenta).

## 1. Las 29 subcarpetas de `MIU_TEJIDO_2026-11-12` (1F-pH…)

**Qué se midió:** listado nivel 1 de las 29 subcarpetas + 5 archivos directos (34 hijos, 209.443 B), y nivel 2 de las subcarpetas de `ronda_2`, `ronda_6`, `ronda_10`, `ronda_23`, `alma_2026-11-16` y `ciclo_alma_2026-11-16`. Archivos directos: `MIU_TEJIDO_README.md` (7.601 B, 12 nov), `drive_audit.json` (141.070 B, 12 nov), `DIOSES_DEVORADOR_NUEVOS.md` (9.095 B, 15 nov), `TEMAS_MIU_NUEVOS.md` (18.000 B, 15 nov).

| Subcarpeta | Hijos | Bytes | Fechas |
|---|---|---|---|
| ronda_2 | 8 (2 subc.) | 7.678.177 | 13 nov |
| ronda_3 | 9 (2 subc.) | 221.190 | 13 nov |
| ronda_4 | 9 (2 subc.) | 269.575 | 13 nov |
| ronda_5 | 25 (2 subc.) | 1.587.501 | 13 nov |
| ronda_6 | 101 (8 subc.) | 39.481.273 | 13 nov |
| ronda_7 | 22 (9 subc.) | 258.469 | 13 nov |
| ronda_8 | 20 (8 subc.) | 231.026 | 13 nov |
| ronda_9 | 20 (8 subc.) | 222.212 | 13 nov |
| ronda_10 | 20 (11 subc.) | 112.909 | 13 nov |
| ronda_11 | 20 (15 subc.) | 50.897 | 13 nov |
| ronda_12 | 25 (16 subc.) | 72.563 | 14 nov |
| ronda_13 | 22 (15 subc.) | 66.728 | 14 nov |
| ronda_14 | 21 (14 subc.) | 77.709 | 14 nov |
| ronda_15 | 25 (18 subc.) | 92.078 | 14 nov |
| ronda_16 | 19 (12 subc.) | 104.961 | 14 nov |
| ronda_17 | 20 (12 subc.) | 120.244 | 14 nov |
| ronda_18 | 20 (12 subc.) | 118.046 | 14 nov |
| ronda_19 | 19 (12 subc.) | 132.365 | 15 nov |
| ronda_20 | 20 (12 subc.) | 144.661 | 15 nov |
| ronda_21 | 18 (11 subc.) | 85.284 | 15 nov |
| ronda_22 | 18 (11 subc.) | 68.785 | 16 nov |
| ronda_23 | 28 (11 subc.) | 666.194 | 16 nov |
| ronda_24 | 16 (12 subc.) | 4.407 | 17 nov |
| alma_2026-11-16 | 11 (5 subc.) | 32.316 | 16 nov |
| ciclo_alma_2026-11-16 | 28 (3 subc.) | 334.641 | 17 nov |
| nutrientes_2026-11-14 | 22 (0 subc.) | 72.518 | 14 nov |
| absorcion_registro_verificador_2026-11-25 | 3 (0 subc.) | 1.162.412 | 25 nov |
| simulaciones | 3 (0 subc.) | 47.048 | 12 nov |
| tejido_por_dominio | 10 (0 subc.) | 128.146 | 12 nov |

**Total nivel 1: 602 hijos, 53.644.335 B (~51,2 MB).** Todas las fechas caen 12–25 nov 2026. No hay nada posterior al 25 nov.

**Qué se encontró:**
- Las rondas 7–24 repiten el mismo patrón: subcarpetas `ejecucion_f1`–`ejecucion_f9` (14 rondas las tienen), `conectar`, `deposito`, `verificacion_fase2`, `tejido_cruzado`, `retejido`, `grietas`, `poda_resiliencia`. Nivel 2 verificado en `ronda_10` (11 subcarpetas, p. ej. `ejecucion_a`–`e`, `respaldo_pre_r10`) y `ronda_23` (11 subcarpetas, `ejecucion_f1`–`f9` con 2–35 archivos cada una; la mayor, `ejecucion_f9`, 17 archivos, 2.213.847 B). Es trabajo de rondas, no persistencia.
- `ronda_6` es la excepción por volumen: 93 archivos directos (70 tsv, 5 csv, 4 json, 6 md, 2 py, 1 jsonl, 1 txt; los 3 mayores son `wid_FR_hweal.csv` 14.956.404 B, `wid_US_hweal.csv` 13.421.617 B y `cross_references.txt` 8.303.274 B) + 8 subcarpetas que suman ~93,6 MB más (`mediciones_a` 35,2 MB, `mediciones_b` 10,5 MB, `mediciones_c` 45,9 MB, `estado_vivo` 0,94 MB). Total ronda_6 ~133 MB: datos de mediciones (World Inequality Database y referencias cruzadas), no orquestador.
- `ronda_2`: `drive_audit_completo.json` (7.358.462 B), `drive_gaps.md` (203.475 B), `tejido_cruzado.jsonl` (88.414 B), `manifiesto_shas_r2.json` + 2 subcarpetas (`simulaciones` 10 archivos, `tejido_por_dominio` 12 archivos). Es la auditoría de Drive de la ronda 2, no un orquestador.
- `ronda_5`: `claims.jsonl.nuevo` (718.396 B), `verificaciones_absorber_r5.jsonl` (187.454 B), `huecos.jsonl` (108.384 B) — claims en tránsito, anterior a los respaldos del §4.
- `absorcion_registro_verificador_2026-11-25`: `claims.jsonl` (1.089.904 B), `claims_resumen.json` (19.617 B), `provenance.sha256` (52.891 B). Es un claims **posterior** a r15 (976.415 B, 14 nov): el claims más nuevo de Drive. Sin `confirmaciones.jsonl` ni `huecos.jsonl` ni manifiesto.
- `ciclo_alma_2026-11-16`: `heartbeat_revisions_frescas.json` (36.564 B), `heartbeat_revs_nuevas.json` (25.704 B) y su clasificación (18.964 B), 17 nov. `ronda_23` repite esos tres archivos con sufijo `_r23` + `runs_ventana_r23.json` (431.640 B). `alma_2026-11-16`: subcarpetas `catalogo` (6), `duales` (2), `kits` (11), `puentes` (8), `relevo` (5) + `sondeo_corpus.md` (7.770 B).
- **Nada de orquestador ni de persistencia** en estas 29 subcarpetas por nombre: ningún archivo `orquestador*`, `relay*`, `*persistencia*` ni credenciales. Lo más cercano es la auditoría de Drive de ronda_2 y los heartbeat de ciclo_alma/ronda_23.

**Qué sigue ciego y con qué motivo:** las sub-subcarpetas de las rondas 11–22 y 24 no se listaron una por una (patrón idéntico al verificado en ronda_10 y ronda_23, pero no exhaustivo); el contenido dentro de los archivos (tamaño/nombre no dicen si un jsonl trae claims válidos o duplicados); `ronda_24` tiene 12 subcarpetas y solo 4 archivos directos (4.407 B) — su contenido de subcarpeta no se midió.

**Propuesta (sin ejecutar):** listar el nivel 2 restante de rondas 11–22 y 24 en una pasada (unas 130 carpetas, solo nombres/tamaños); si nada difiere del patrón, cerrar el punto 1 como archivo de rondas y no volver a medirlo. El `claims.jsonl` de absorción (25 nov) merece una verificación de contenido contra r15 en una pasada aparte (¿es r16 sin respaldo, o una copia?).

## 2. Las 34 subcarpetas de `FranBot_backup`

**Qué se midió:** listado nivel 1 de las 34 subcarpetas + 9 archivos directos (43 hijos, 30.305 B), y nivel 2 de `plugins` (16 subcarpetas), `network`, `tools`, `actions`, `core`, `consciousness`, `memory`, `spores`, `telegram_bot`, `explorer`, `evolution`, `cloud`, `.cache`. Archivos directos: `franbot.py` (6.257 B), `franbot_core_v2.py` (2.268 B), `brain_v2.py` (4.090 B), `genesis_franbot.sh` (13.564 B), `telegram_bot_v2.py` (2.463 B), `test_conciencia.py` (665 B), `franbot_start.sh` (280 B) y dos json de Twitter (222 B y 496 B, nombres que sugieren credenciales OAuth — **no abiertos**, solo nombres y tamaños). Todo 23–26 jul 2026 salvo la subcarpeta `miu-ecosistema-jhuarcaya938-2026-07-23-A` (modificada 6 dic, 1 archivo de 864 B del 23 jul).

| Subcarpeta | Hijos | Bytes | Fechas |
|---|---|---|---|
| backups | 5 | 90.853.376 | 23–24 jul |
| drive_mirror | 1 | 49.271.368 | 23 jul |
| memory | 4 (1 subc.) | 17.245.306 | 24–26 jul |
| cognitive | 37 | 269.540 | 26 jul |
| exploration | 6 | 322.647 | 25 jul |
| explorer | 4 (1 subc.) | 817.566 | 24 jul |
| evolution | 5 (1 subc.) | 554.463 | 25 jul |
| core | 21 (1 subc.) | 56.969 | 26 jul |
| knowledge | 3 | 94.208 | 25 jul |
| spores | 15 (1 subc.) | 98.010 | 25 jul |
| scripts | 28 | 36.562 | 26 jul |
| telegram_bot | 9 (1 subc.) | 42.093 | 26 jul |
| orchestrator | 12 | 12.489 | 24–25 jul |
| network | 8 (3 subc.) | 10.799 | 24 jul |
| actions | 7 (2 subc.) | 15.295 | 23–24 jul |
| queue | 4 | 15.502 | 24 jul |
| consciousness | 6 (1 subc.) | 69.449 | 25 jul |
| web_panel | 2 | 6.738 | 23 jul |
| feeds | 2 | 17.951 | 26 jul |
| config | 4 | 2.661 | 26 jul |
| science | 2 | 4.730 | 25 jul |
| voice | 4 | 2.651 | 26 jul |
| tmp | 2 | 3.515 | 26 jul |
| sensors | 1 | 1.343 | 24 jul |
| agents | 1 | 307 | 24 jul |
| analysis | 1 | 8 | 26 jul |
| social | 2 | 334 | 26 jul |
| webpanel | 1 | 816 | 24 jul |
| tools | 5 (3 subc.) | 46 | 24 jul |
| plugins | 16 (16 subc.) | 0 | 25 jul |
| .cache | 2 (2 subc.) | 0 | 26 jul |
| __pycache__ | 1 | 7.734 | 24 jul |
| cloud | 4 (2 subc.) | 316 | 25 jul |
| miu-ecosistema-jhuarcaya938-2026-07-23-A | 1 | 864 | 23 jul |

**Total nivel 1: 226 archivos, 159.835.656 B (~152,4 MB).** Julio 2026, sin nada posterior salvo la fecha de la carpeta `miu-ecosistema-…-A` (6 dic, contenido del 23 jul).

**Qué se encontró:**
- **Lo grande es memoria, no código:** `backups/` trae 5 `brain_20260723_*.db` / `brain_20260724_*.db` de 17,2–18,8 MB cada uno (90,9 MB); `drive_mirror/` es un solo `franbot_drive.zip` (49.271.368 B, 23 jul); `memory/` trae `brain.db` (17.227.776 B, 24 jul) + `memories.json` (14.255 B) + `brain.py` (3.275 B).
- **Orquestador (FranBot, julio):** `orchestrator/` tiene 12 archivos, todos `omega_*.py` + `omega_final.py` + `omega_live.py` (592–2.669 B c/u, 24–25 jul). Es el orquestador de FranBot, no del MIU actual; valor histórico.
- `plugins/` tiene 16 subcarpetas con archivos dentro (nivel 2 medido): `core` 41 hijos (107.684 B), `ai` 21 (35.029 B), `cloud` 24 (31.715 B), `revenue` 26 (38.009 B), `social` 9 (13.094 B), `knowledge` 7 (8.505 B), `science` 3, `exploration` 4, `feeds` 2, `health` 2, `identity` 2, `ml` 2, `memory` 1, `web` 1, `gitops` 1, `governance` 1. Total plugins nivel 2: ~200 archivos, ~0,3 MB.
- `actions/` tiene **dos carpetas con el mismo nombre** `modulos_auto` (IDs distintos): una del 25 jul con **2.087 archivos** (36.884.207 B) y otra del 26 jul con **482 archivos** (11.527.875 B); ambas empiezan por el mismo `Baselines.py` (2.847 B). Duplicado de snapshot, no dos cosas distintas por nombre.
- `network/feeds/` 71 archivos (535.872 B); `network/github_repos/` 23 subcarpetas **vacías** (nombres de repos: franbot, franbot2, MIU-System, IFT, antropy, NeuroKit.py, etc.); `network/siembra/` 1 archivo (559 B).
- `cloud/gdrive/` 256 hijos (13 subcarpetas, 243 archivos, 14.824.182 B); `cloud/huggingface/` 41 archivos (34.691 B). `tools/hermes-agent/` 61 hijos (9 subcarpetas, 4.633.914 B); `tools/udocker/` 32 hijos (87.292 B); `tools/opencode-termux/` 13 hijos (29.293 B).
- **Nada de persistencia del ecosistema actual** (ningún `relay_config`, `corpus`, `gossip`, credenciales del MIU por nombre). Dos json de Twitter en la raíz no se abrieron (posibles credenciales OAuth por nombre; solo se registra su existencia, tamaño y fecha).

**Qué sigue ciego y con qué motivo:** nivel 3 (`cloud/gdrive` 13 subcarpetas, `hermes-agent` 9, `plugins/*` sub-subcarpetas) no listado; contenido de los `.db` y del `franbot_drive.zip` (no se descomprime ni se abre nada por contenido en esta pasada); el zip y los `.db` podrían contener credenciales viejas, por eso no se tocan sin orden.

**Propuesta (sin ejecutar):** cerrar el punto 2 como archivo FranBot julio: documentar en una línea que `backups/` + `drive_mirror/` + `memory/brain.db` suman ~157 MB de memoria/zips de julio y que el orquestador vivo no está aquí. Si algún día hace falta recuperar código FranBot, la vía es `plugins/core` + `orchestrator/omega_*.py`, no los `.db`. No borrar nada sin respaldo previo (regla vigente).

## 3. Subcarpetas `_01`–`_04` de `miu-ecosistema-jhuarcaya938-2026-08-26`

**Qué se midió:** listado de la carpeta padre (1.046 hijos: 9 subcarpetas, 1.037 archivos, 6.838.733 B en la pasada de las ~20:45) + listado nivel 1 de las 4 subcarpetas `_00`–`_04`, `reportes` y las 3 carpetas `INSTRUCCION_*_DONE.md`, con re-verificación directa de `_01`/`_02`/`_03`.

| Carpeta | Hijos | Contenido |
|---|---|---|
| `_00_SEGURIDAD_CRITICA` | 1 | Solo el nombre, ver §8 |
| `_01_CANONICO_V99-V104` | **0 — vacía** | Creada 2026-08-25T20:38:27Z; 0 hijos en dos pasadas (20:40 y 20:45) |
| `_02_TRAZAS_MESH` | **0 — vacía** | Creada 2026-08-25T20:38:42Z; 0 hijos en dos pasadas |
| `_03_KITS_REGISTRO` | **0 — vacía** | Creada 2026-08-25T20:38:55Z; 0 hijos en dos pasadas |
| `_04_SESIONES_Y_PROTOCOLOS` | 8 (21.714 B) | `BIBLIOTECA_00_Manifiesto_del_Suelo_V1.md` … `BIBLIOTECA_07_Global_Mind_Productos_Reales_V148.md` (1.168–5.027 B, 25–26 ago) |
| `reportes` | 11 (16.470 B) | Logs y estados del 27 jul (`estado_final_20260727_022211.txt`, `RESUMEN_REPARACION_20260727.md`, `tmux_*.txt`, `reporte_*.txt`) |
| `INSTRUCCION_1_DONE.md` (carpeta) | 1 | `INSTRUCCION_1.md` (9.128 B, 27 jul) |
| `INSTRUCCION_2_DONE.md` (carpeta) | 1 | `INSTRUCCION_2.md` (3.459 B, 27 jul) |
| `INSTRUCCION_5_DONE.md` (carpeta) | 1 | `INSTRUCCION_5.md` (2.755 B, 27 jul) |

**Qué se encontró:**
- Las tres carpetas que el inventario marcaba como "las más interesantes" están vacías desde su creación (25 ago). No hay trazas del mesh ni kits de registro en Drive: las trazas viven en los archivos directos de la carpeta padre — 669 json, de los que ~652 son `mesh_heartbeat_V151_*` (263–267 B c/u, 1 oct), más 149 md, 80 sin extensión, 38 ipynb, 25 txt, 22 py, 18 zip, 12 js. Meses: sep 576, ago 386, jul 47, nov 21, oct 14, dic 2.
- Lo vivo en la carpeta padre: `MIU_HEARTBEAT_ESTADO_CANONICO.json` (316 B), modificado **2026-12-09T01:43:35Z** (20:43 -05, durante esta medición). Lo demás es archivo jul–oct; los mayores son `MAPEO_COMPLETO_FRANBOT.md` (978.820 B, 26 jul) y dos zip de ago (`MIU_V40_SUELO_QUE_CRECE_COMPLETO_643KB_12ARCH.zip`, `MIU_ZENODO_v13.2_EXPANSION_TOTAL_637KB.zip`).
- Orquestador en la raíz de esta carpeta (archivo directo, no subcarpeta): `ORQUESTADOR_AUTOPUBLISH_V151_INSTRUCCIONES.md` (8.236 B, 26 ago). Ningún otro archivo con `orquest` en el nombre en todo el raw medido (2 ocurrencias en total: este y `FranBot_backup/orchestrator/`).
- Nombres con `persist` en todo lo medido: 4; con `relay`: 24 (casi todos en la raíz de Drive y en nombres de workflow, no en estas subcarpetas); con `corpus`: 36 (claims y sondeos, no persistencia).

**Qué sigue ciego y con qué motivo:** el contenido de los 1.037 archivos directos no se clasificó uno por uno (solo por nombre/extensión/fecha); si una traza del mesh vive dentro de un json con otro nombre, no se ve desde el listado. Las carpetas vacías no tienen papelera propia que revisar desde la API de listado por padre.

**Propuesta (sin ejecutar):** dar por cerrado que `_01`/`_02`/`_03` son cascarones vacíos desde agosto y no un suelo por descubrir; si se quiere un suelo de trazas/kits, crearlo nuevo en `MIU_PERSISTENCIA_L7` con nombre y fecha explícitos, no reutilizar estas carpetas vacías sin dejar constancia de que estuvieron vacías 3,5 meses. Clasificar los 669 json directos por prefijo de nombre en una pasada (sin abrir contenido) para confirmar que son solo heartbeats V151.

## 4. Respaldos `respaldo_pre_r5/r7/r10/r11/r12/r13/r14/b2` (y r15 de referencia)

**Qué se midió:** listado uno por uno de los 9 respaldos (IDs por búsqueda de nombre; viven como subcarpetas de distintas rondas, p. ej. `respaldo_pre_r10` dentro de `ronda_10`).

| Respaldo | Archivos | Total | `claims.jsonl` | `claims_resumen.json` | `confirmaciones.jsonl` | `huecos.jsonl` | `manifiesto_shas.json` | `provenance.sha256` | Extra |
|---|---|---|---|---|---|---|---|---|---|
| r5 (13 nov 06:04) | 3 | 190.388 B | 183.781 B | 5.268 B | — | — | — | 1.339 B | — |
| r7 (13 nov 10:04) | 4 | 777.581 B | 718.396 B | 13.774 B | — | — | — | 35.259 B | `dataset_nodos_Df.csv` 10.152 B |
| r10 (13 nov 20:53) | 5 | 1.296.544 B | 927.563 B | 16.222 B | 167.108 B | 142.831 B | — | 42.820 B | — |
| b2 (13 nov 20:53) | 5 | 1.319.311 B | 942.272 B | 16.551 B | 169.361 B | 146.260 B | — | 44.867 B | — |
| r11 (13 nov 22:48) | 5 | 1.184.430 B | 951.030 B | 16.706 B | 169.361 B | — | 760 B | 46.573 B | — |
| r12 (14 nov 00:06) | 5 | 1.190.615 B | 956.693 B | 16.734 B | 169.361 B | — | 859 B | 46.968 B | — |
| r13 (14 nov 03:19) | 5 | 1.199.088 B | 964.678 B | 16.997 B | 169.361 B | — | 812 B | 47.240 B | — |
| r14 (14 nov 04:38) | 5 | 1.199.089 B | 964.678 B | 16.997 B | 169.361 B | — | 813 B | 47.240 B | — |
| r15 (14 nov 07:35) | 5 | 1.211.780 B | 976.415 B | 17.364 B | 169.361 B | — | 846 B | 47.794 B | — |

**Qué se encontró:**
- **Siguen el patrón de r15 con evolución, no son idénticos.** El patrón de 5 archivos con los mismos nombres se estabiliza en r11–r15. Diferencias: r5 solo 3 archivos (sin confirmaciones ni huecos); r7 añade `dataset_nodos_Df.csv` y tampoco tiene confirmaciones/huecos; r10 y b2 tienen `huecos.jsonl` y **no** tienen `manifiesto_shas.json`; r11–r15 tienen manifiesto y **no** tienen huecos.
- `claims.jsonl` crece monótono: 183.781 → 718.396 → 927.563 → 942.272 (b2) → 951.030 → 956.693 → 964.678 → 964.678 (r13 = r14, mismo tamaño al byte) → 976.415 B. `claims_resumen.json` crece igual.
- `confirmaciones.jsonl` mide **169.361 B exactos en r10–r15 y b2** (mismo tamaño en 7 respaldos seguidos): mismo archivo congelado, no regenerado. r13 y r14 son idénticos en los 5 tamaños (solo cambia la fecha, ~1 h 20 min después): r14 es re-empaquetado de r13, no un estado nuevo.
- Los nombres de archivo son los mismos en todos; la diferencia es de contenido y fecha, y el contenido no se abrió en esta pasada.

**Qué sigue ciego y con qué motivo:** el contenido (¿cuántas claims trae cada uno? ¿r13/r14 son byte a byte iguales o solo mismo tamaño? ¿b2 de qué es "b2"?); las variantes `respaldo_pre_r15_n01/n13/n14/n16` y `respaldo_pre_n11` existen por búsqueda de nombre pero no se listaron una por una; los padres exactos de cada respaldo (rondas) no se registraron todos.

**Propuesta (sin ejecutar):** verificar por hash (sin abrir contenido sensible: son claims, no claves) si r13 = r14 byte a byte y si `confirmaciones.jsonl` es el mismo blob en los 7 respaldos; listar las variantes n01/n13/n14/n16 y n11; y cruzar el `claims.jsonl` de absorción (25 nov, §1) con r15 para ver si es la continuación de la serie o una rama aparte. No borrar ningún respaldo: son la única serie de claims de noviembre en Drive.

## 5. Raíz de Drive ("Mi unidad")

**Qué se midió:** listado completo de la raíz: **29 hijos (3 carpetas, 26 archivos), 53.476.964 B en archivos directos.**

| Hijo | Tipo | Tamaño | Modificado |
|---|---|---|---|
| `Colab Notebooks` | carpeta | — | 10 jun 2026 |
| `MIU_PERSISTENCIA_L7` | carpeta | — | 7 dic 2026 |
| `gas_relay` | carpeta | — | 17 nov 2026 |
| `conversations.json` | archivo | 49.271.368 B | 23 jul 2026 |
| `deepseek_data-2026-07-27.zip` | archivo | 3.720.948 B | 27 jul 2026 |
| `relay_config_coord_20261207.json` | archivo | 179.297 B | 7 dic 23:37 |
| `registro_cuentas_variables_20261203.md` | archivo | 173.082 B | 7 dic 23:37 |
| `mapa_cuentas_variables_seed_20261203.json` | archivo | 82.978 B | 7 dic 23:37 |
| `registro_unificado_v5.md` | archivo | 7.025 B | 7 dic 23:37 |
| `totp_candidatos_20261207.json` | archivo | 6.279 B | 7 dic 23:37 |
| `manifiesto_l7_frente2.json` | archivo | 5.517 B | 7 dic 23:37 |
| `drive_verificacion_20261207.json` | archivo | 2.682 B | 7 dic 23:38 |
| `Workflow_config.md - Relay Audit Blueprint` | archivo | 9.975 B | 10 jul 2026 |
| `v268_extra_rutas.sh` | archivo | 3.731 B | 26 sep 2026 |
| `HANDOFF_V268_SEP25_DIGESTOR` | archivo | 3.139 B | 26 sep 2026 |
| `HANDOFF_V269_SEP28_DIGESTOR_CHATS` | archivo | 2.692 B | 28 sep 2026 |
| `HANDOFF_V268_SEP27_FEPYZX_INTEGRADO` | archivo | 1.872 B | 27 sep 2026 |
| `MIU_CONTRATO_REGULACION_FLUJO_V1` | archivo | 1.823 B | 19 oct 2026 |
| `MIU_DISTRIBUIR_LLM_PROVIDERS_OCT18` | archivo | 1.823 B | 19 oct 2026 |
| `MIU_ESTADO_CANONICO.json` | archivo | 796 B | 11 oct 2026 |
| `MIU_ESTADO_CANONICO.json` | archivo | 393 B | 11 oct 2026 |
| `MIU_ESTADO_V271_OCT11.json` | archivo | 281 B | 11 oct 2026 |
| `MIU_V271_DARWIN_OCT11.json` | archivo | 180 B | 11 oct 2026 |
| `MIU_V271_DARWIN_OCT12.json` | archivo | 233 B | 12 oct 2026 |
| `MIU_ESTADO_RESILIENTE_OCT10.json` | archivo | 158 B | 10 oct 2026 |
| `gas_relay_jaime.p.viccente` | archivo | 0 B | 17 nov 2026 |
| `miu-ecosistema` | archivo | 0 B | 10 jul 2026 |
| `Proyecto sin título` | archivo | 0 B | 20 sep 2026 |
| `Untitled` | archivo | 0 B | 7 dic 2026 |
| `Colab Notebooks` / `gas_relay` | — | — | ver abajo |

**Qué se encontró:**
- **Duplicado L7 en la raíz:** los 7 archivos del 7 dic 23:37–23:38 en la raíz (`relay_config_coord_20261207.json`, `registro_cuentas_variables_20261203.md`, `mapa_cuentas_variables_seed_20261203.json`, `registro_unificado_v5.md`, `totp_candidatos_20261207.json`, `manifiesto_l7_frente2.json`, `drive_verificacion_20261207.json`) son los mismos nombres y tamaños que los de `MIU_PERSISTENCIA_L7` de las 23:38–23:40. La raíz es la copia anterior (23:37) y L7 la posterior (23:39). No se abrió contenido para confirmar byte a byte.
- **La raíz es vieja salvo diciembre:** `conversations.json` (49,3 MB, 23 jul) domina el tamaño; el resto son handoffs sep–oct, estados V271 oct y el zip deepseek de jul. Nada de noviembre en la raíz.
- `Colab Notebooks/` contiene 1 archivo: `Untitled0.ipynb` (6.396 B, 14 jun 2026). `gas_relay/` contiene 1 archivo: `gas_relay_heartbeat.json` (598 B), modificado **2026-12-09T01:22:54Z** (20:22 -05): el relay GAS sigue latiendo hoy. El archivo suelto `gas_relay_jaime.p.viccente` (0 B, 17 nov) es un marcador vacío.
- `MIU_PERSISTENCIA_L7/` hoy tiene **15 hijos (11 archivos + 4 subcarpetas)**, 470.401 B en archivos directos: los 11 del inventario + `frente_a_reapunte_20261208/` (2 archivos, 4.153 B), `inventario_supervivencia_20261208/` (1 archivo, 33.431 B), `neutralizacion_canada_20261208/` (1 archivo, 17.322 B), `rescate_corpus_20261208/` (1 archivo, 42.116.329 B). L7 creció por otros frentes después del inventario de las 16:12.
- Dos archivos se llaman `MIU_ESTADO_CANONICO.json` con tamaños distintos (796 B y 393 B, 11 oct): otro duplicado por nombre.

**Qué sigue ciego y con qué motivo:** si las copias raíz/L7 son byte a byte iguales (requiere hash, no se hizo); el contenido de `conversations.json` y del zip deepseek (no se abrieron); la papelera (270.462 B, sin listar).

**Propuesta (sin ejecutar):** verificar por hash raíz vs L7 y, si son idénticas, dejar constancia de cuál es la canónica (L7, posterior) sin borrar la raíz hasta que el ecosistema la marque prescindible — borrar sin respaldo previo está prohibido por regla vigente. La raíz queda inventariada: no hay más carpetas sueltas que las 3 listadas.

## 6. La cola larga de los 734 archivos directos del exterior

**Qué se midió:** listado regenerado completo de la carpeta exterior (`1kVmoDN7KnwKSgcvVweFDWr1Q_diNGMZt`): **786 hijos (52 carpetas, 734 archivos), 11.747.464.278 B en archivos directos (~10,9 GiB)**, guardado durable en `drive_blindspots_raw/exterior_directos_20261208.tsv` (el `/tmp/drive_exterior.txt` anterior era efímero; este lo sustituye). Clasificación solo por nombre, extensión, tamaño y fecha; ningún contenido abierto.

**Por extensión (archivos):** md 451, sin extensión 182, json 25, zip 11, sh 10, js 9, csv 8, pdf 6, txt 6, gs 5, py 4, jsonl 4, html 3, ts 3, yaml 3, gguf 2, npy 1, toml 1.

**Por tamaño:** 0 B: 22; <10 KB: 549; 10–100 KB: 127; 100 KB–1 MB: 6; 1–10 MB: 5; 10–100 MB: 6; 100 MB–1 GB: 18; ≥1 GB: 1. Los 676 archivos <100 KB son el grueso de la cola.

**Por fecha:** jun 11, jul 293, ago 32, sep 62, oct 9, nov 174, dic 153. Julio y nov–dic concentran el 84%.

**Los 30 archivos ≥1 MB (todos datos/modelo o paquetes de verificación):** `alma_f16.gguf` 6.170,7 MB (7 jun); `GDELT.MASTERREDUCEDV2.TXT.gz.part02of02` 376,2 MB + 12 trozos de 256 MB de GDELT/FIRMS/gdelt_master (5 dic); `alma_micro_q2.gguf` 77,8 MB (7 jun); `envio_claudios_2026-12-05.zip` 61,1 MB (6 dic); `CREMP_CSV_Files2025.zip` 48,0 MB, `SECREMP_CSV_Files2025.zip` 22,4 MB, `publicaciones_academicas_2026-12-05.zip` 22,0 MB, `gdelt_master_1979-2013.zip.part02of02` 14,3 MB, `DTCREMP_CSV_Files2025.zip` 10,0 MB, `archivos de chat Dereck.zip` 8,9 MB (9 jul), `nuevos_108_168_2026-12-05.zip` 8,7 MB, `anexo-vi_2026-12-05.zip` 7,8 MB, `d3_v61_espejo_2026-12-05.zip` 4,1 MB. Suman ~10,7 GB de los 10,9 GB: la cola larga en bytes es datos/modelo; en número de archivos es texto de verificación.

**Lo que NO es datos/modelo ni verificación (por nombre):**
- **22 archivos de 0 B** que son marcadores/placeholders: `ALMA_V81_DATASET` ×8, `MICELIO_MIU` ×7, `MIU_COHERENCIA_BACKUP` ×3, `ALMA_V79_LITE`, `Compartido`, `Global_mind`, `Memorias`. No contienen nada; solo ocupan nombre.
- **Duplicados por nombre en la cola:** `NEXT_HUESO_ID.md` ×10, `CHECKPOINT.md` ×8, `PLAN_ACTUAL.md` ×8, `ALMA_V81_DATASET` ×8, `MICELIO_MIU` ×7, `ESTADO_SESION.md` ×3, `MICELIO_EFIMERA_SEED_v1.md` ×3, `MIU_COHERENCIA_BACKUP` ×3, `README.md` ×3, `TAREA_telegram_msg_20260710_123438.md` ×3. El exterior tiene el mismo patrón de duplicados que la raíz y FranBot.
- **Código (no datos ni verificación):** 10 `.sh`, 9 `.js`, 5 `.gs`, 4 `.py`, 3 `.ts`, 1 `.toml` — scripts sueltos de julio–noviembre.
- **Por tema (conteo por nombre):** HUESO 152, BETA 48, `verific*` 46, GDELT 27, FIRMS 22, MAPA 12, CAMELS 1, CLAIMS 1, BRIEFING 2. La cola es sobre todo huesos y betas de diciembre (153 archivos de dic, de los que la mayoría son HUESO/BETA/GDELT/FIRMS).
- **182 archivos sin extensión:** por nombre son en su mayoría documentos sin `.md` (p. ej. `ADDENDUM_*`, `BOOTSTRAP`, `CHECKPOINT`, `MICELIO_MIU`); la extensión no clasifica su contenido.

**Qué sigue ciego y con qué motivo:** la clasificación es por metadatos; un `.md` puede ser verificación y un archivo sin extensión puede ser código o texto, y eso solo se sabe abriendo contenido, cosa que esta pasada no hace por diseño (734 archivos). Los 52 subdirectorios del exterior ya estaban inventariados antes (21 carpetas de verificación 6–8 dic + resto en el inventario base).

**Propuesta (sin ejecutar):** no tocar la cola: es el 84% del uso de Drive en número y el grueso en bytes es modelo/datos con fecha de diciembre (trabajo en curso). La única limpieza candidateable, con orden y respaldo previo, son los 22 archivos de 0 B (no contienen nada) y la deduplicación por nombre (`NEXT_HUESO_ID.md` ×10, `CHECKPOINT.md` ×8) — pero solo después de verificar por hash cuál es la copia canónica, porque dos archivos con el mismo nombre pueden tener contenido distinto.

## 7. Drives de las otras cuentas

**Qué se midió:** `drive about get` (cuenta conectada, cuota §arriba), `drive drives list` (unidades compartidas) y búsqueda `sharedWithMe=true` (todo lo compartido con esta cuenta).

**Qué se encontró:**
- **Unidades compartidas (Shared Drives): 0.** La cuenta conectada no pertenece a ninguna unidad compartida.
- **Compartido conmigo: 20 ítems** (nombres, tamaños, fechas; contenido no abierto): 10 carpetas y 10 archivos. Los relevantes para el ecosistema: `MIU_ORCHESTRATOR_V152_MAX_EXPANDED` (399.708 B, modificado **2026-12-09T01:30:23Z**, ~20:30 -05 — el archivo más fresco de todo lo medido en esta pasada), `MIU_ORCHESTRATOR` (8.691 B, 5 nov 2026), `MIU_RELAY_FEDERADO_V270` (1.024 B, 1 nov 2026), `MiuRouter 153` (0 B, 1 nov), `MiuCentralD` (0 B, 26 ago), `Pulse_v152` (0 B, 25 sep), `miu-ecosistema-franchescopalacios9-2026-07-21-A` (modificada 6 dic 2026, con subcarpeta `-B` y dos carpetas `Pilares Fractales - Resultados Reales (GBIF + World Bank)`), `ALMA_V79_CORE_BACKUP_20260607_215238`, `ALMA_V81_DATASET`, `Global_mind`, `Memorias`, `MICELIO_MIU`, `MIU_COHERENCIA_BACKUP`, `Compartido`, `Copia de Copia de Snippets: Importing libraries` (36.383 B, 6 jul), `Untitled0.ipynb` ×2 (499.855 B, 16 jun; 4.202 B, 9 jun).
- El archivo de orquestador compartido se modificó esta noche: alguien (otra cuenta) está trabajando en el orquestador V152 ahora mismo, fuera de esta cuenta.

**Qué sigue ciego y con qué motivo: NO SÉ.** Los Drives propios ("Mi unidad") de las otras 10 cuentas no son accesibles desde la cuenta conectada: la API de Drive solo ve la cuenta autenticada, sus unidades compartidas (0) y lo que otras cuentas le compartieron (20 ítems). No hay credencial ni sesión de las otras cuentas en esta VM, y el login autónomo por navegador está fuera de alcance. El contenido de los 20 ítems compartidos tampoco se abrió (solo nombres/tamaños/fechas); sus subcarpetas no se listaron.

**Propuesta (sin ejecutar):** la vía para ver otro Drive es que su dueño comparta la carpeta o el archivo con la cuenta conectada (como ya ocurre con los 20 ítems), o medir desde una sesión de esa cuenta. Mientras tanto, el punto 7 queda en NO SÉ con motivo, salvo lo compartido. Señalar al coordinador el archivo `MIU_ORCHESTRATOR_V152_MAX_EXPANDED` (modificado hoy 20:30 -05): si el orquestador vivo está ahí, es el frente que falta por inventariar, y vive en otra cuenta.

## 8. `_00_SEGURIDAD_CRITICA`

**Qué se midió:** solo listado de nombres (regla del encargo). **1 hijo, sin abrirlo:** `claves_imperio.txt`, 9.418 B, modificado 2026-08-26T14:26:53Z. Nada más en la carpeta.

**Qué sigue ciego y con qué motivo:** su contenido, por diseño: un archivo que por nombre puede contener claves no se abre nunca en una pasada de medición. No se sabe si las claves que contiene siguen vigentes, si están duplicadas en Coord `relay_config` o si son las mismas que `cuentas_once.md` / `registro_cuentas_variables_20261203.md` de L7. Eso solo se resuelve con una pasada autorizada aparte, con su palabra, y sin reproducir valores fuera de los almacenes.

**Propuesta (sin ejecutar):** no tocar, no abrir, no mover. En una pasada aparte y con autorización: inventariar solo nombres de claves (sin valores) dentro del archivo y cruzarlos con Coord `relay_config` para saber si todo lo que hay ahí ya vive en el almacén vivo; si algo falta, reintegrarlo por el canal de accesos, nunca por archivo. El archivo en sí no se sube a ningún otro sitio.

## Cierre: estado de los 8 puntos ciegos

| # | Punto | Estado tras esta pasada |
|---|---|---|
| 1 | 29 subcarpetas MIU_TEJIDO | Medido nivel 1 completo + nivel 2 muestreado. Archivo de rondas nov (~51 MB nivel 1). Queda nivel 2 de rondas 11–22 y 24. |
| 2 | 34 subcarpetas FranBot_backup | Medido nivel 1 completo + nivel 2 de las grandes. Archivo FranBot jul (~152 MB). Queda nivel 3. |
| 3 | `_01`–`_04` jhuarcaya938 | Medido. `_01`/`_02`/`_03` vacías (verificado 2×); `_04` 8 archivos biblioteca. Cerrado salvo clasificar los json directos por prefijo. |
| 4 | Respaldos pre_r5…r14/b2 | Medido uno por uno. Patrón r15 con evolución (tabla §4). Quedan variantes n01/n13/n14/n16/n11 y verificación por hash. |
| 5 | Raíz "Mi unidad" | Inventario completo: 29 hijos, 3 carpetas. Duplicado L7 en raíz. Cerrado salvo hash raíz vs L7. |
| 6 | Cola de 734 archivos del exterior | Listado regenerado durable + clasificación por tipo/tamaño/fecha. Cerrado a nivel metadatos; contenido sin abrir por diseño. |
| 7 | Drives de otras cuentas | NO SÉ con motivo (sin acceso). Solo 0 unidades compartidas + 20 ítems compartidos, con orquestador modificado hoy. |
| 8 | `_00_SEGURIDAD_CRITICA` | Solo nombres: 1 archivo, no abierto. Cerrado como medición; contenido pendiente de pasada autorizada aparte. |

**Artefactos de esta pasada:** informe local `~/workspace/reconstruccion/puntos_ciegos_drive_2026-12-08.md` (este archivo); listados brutos `~/workspace/reconstruccion/drive_blindspots_raw/` (171 TSV, 1,4 MB, incluye `exterior_directos_20261208.tsv` y `sharedWithMe_20261208.tsv`); copia en Drive `MIU_PERSISTENCIA_L7`; copia en GitHub `Jaime393/MIU` bajo `memoria/`; puntero en Coord `relay_config`, clave `puntos_ciegos_drive_doc`. Verificación de cada copia en el informe de entrega al coordinador.
