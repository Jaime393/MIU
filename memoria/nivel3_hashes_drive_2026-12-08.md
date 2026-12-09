# Nivel 3 del tejido y hashes de respaldos en Drive — 2026-12-08

- **Fecha de medición:** 2026-12-08 ~23:21–23:35 -05 (2026-12-09T04:21–04:35Z).
- **Régimen:** SOLO lectura en Drive. Nada se borra ni se marca prescindible desde aquí. Ningún valor de clave, token, JWT ni credencial en este informe: solo nombres, conteos, hashes, tamaños y fechas.
- **Cuenta conectada:** Drive (2-C), la misma de los informes previos.
- **Base:** `duplicados_rondas_drive_2026-12-08.md` (nivel 2, hashes raíz vs L7 y r13 vs r14) y `puntos_ciegos_drive_2026-12-08.md` (§4, respaldos).
- **Método:** `hatch_gws_cli drive files list` por carpeta padre (`'<id>' in parents and trashed=false`, `pageSize 1000`, `--page-all`, `fields` con `md5Checksum`), parseando el stdout COMPLETO con `raw_decode` (un solo objeto JSON). Descarga de control con `files get` + `alt:"media"` y `--output` a `/tmp/n3test/` (borrado al terminar). Ningún contenido de archivo se abrió.
- **Corrección de método en esta pasada:** la primera medición del nivel 3 devolvió exactamente 1 hijo por carpeta (21/21). Era el mismo fallo de parseo del informe anterior: cada objeto `files[]` va en una línea con coma final, así que `json.loads` por línea solo tragaba el último. Se detectó por el patrón imposible (21 carpetas con exactamente 1 hijo) y se re-midió entero parseando el stdout completo. Los 21 unos de la primera pasada quedan descartados, no se usan en ningún veredicto. Los TSV de esa pasada se sobrescribieron con la re-medición correcta.
- **Caveat de viveza:** Drive está vivo mientras se mide; los números son fotos con hora.

## Resumen ejecutivo

- **(a) Nivel 3 medido entero: 21 subcarpetas, 138 hijos (135 archivos + 3 subcarpetas de nivel 4), 241.013.917 B (~229,8 MB).** Nada de persistencia ni orquestador por nombre. El grueso son datos de ejecución reutilizados: el par `indicators.tab` + `HSall_members.csv` es el mismo blob en r14–r21, y los EDF S001–S020 viven en r11/r12.
- **(b) Variantes de respaldo r15: n01 y n13 son re-empaquetados de r15** (los 4 archivos de datos con md5 idéntico; solo el manifiesto se regeneró, con md5 distinto en cada uno — mismo patrón que r13/r14). **n14** añade `b2_normalizado.jsonl`; **n16 es un estado distinto** (claims, resumen y provenance con md5 distinto). **respaldo_pre_n11** es un estado anterior (4 archivos, sin `confirmaciones.jsonl`, con `manifiesto_shas.txt` y `NOTA_ORIGEN.md`).
- **(c) `confirmaciones.jsonl`: el blob congelado cubre 6 respaldos, no 7.** r11, r12, r13, r14, r15 y b2 comparten `cebe1b99e28fc9edd7d33e0e6280c297`, 169.361 B. **r10 difiere: 167.108 B, md5 `ba9facb8428e10d673e267b9592e3231`** — es la versión anterior del archivo. La expectativa de "169.361 B en 7 respaldos" ya estaba contradicha por la propia tabla del informe previo (r10: 167.108 B); queda corregida por hash.
- **(d) Límite del CLI re-confirmado en esta pasada:** los `.json` descargados con `alt:"media"` llegan a 0 B; los `.jsonl` llegan íntegros (md5 local = md5 de Drive en el control). Todos los veredictos de `.json` se apoyan en el `md5Checksum` de Drive.

## (a) Nivel 3 del tejido — solo metadatos

Padre `MIU_TEJIDO_2026-11-12`, rondas 11–22 y 24. Las 21 subcarpetas listadas:

| Ruta (ronda / padre / carpeta) | Hijos (arch / subc) | Bytes |
|---|---|---|
| ronda_11 / ejecucion_f2 / datos | 36 (35 / 1) | 106.579.407 |
| ronda_12 / ejecucion_f3 / datos | 25 (25 / 0) | 25.915.157 |
| ronda_13 / ejecucion_f3 / datos | 1 (1 / 0) | 6.201.455 |
| ronda_13 / verificacion_fase2 / _verif_f2_tmp | 6 (6 / 0) | 25.239 |
| ronda_14 / ejecucion_f3 / datos | 2 (2 / 0) | 11.740.181 |
| ronda_14 / verificacion_fase2 / _verif_f2_tmp | 14 (14 / 0) | 730.918 |
| ronda_15 / ejecucion_f3 / datos | 2 (2 / 0) | 11.740.181 |
| ronda_15 / verificacion_fase2 / _verif_f1_tmp | 1 (1 / 0) | 56.989 |
| ronda_15 / verificacion_fase2 / _verif_f2_tmp | 6 (6 / 0) | 863.754 |
| ronda_15 / verificacion_fase2 / _verif_f3_f6_tmp | 3 (3 / 0) | 7.428 |
| ronda_15 / verificacion_fase2 / _verif_f4_f7_f9_tmp | 2 (2 / 0) | 20.793 |
| ronda_16 / ejecucion_f3 / datos | 2 (2 / 0) | 11.740.181 |
| ronda_17 / ejecucion_f3 / datos | 2 (2 / 0) | 11.740.181 |
| ronda_18 / ejecucion_f3 / datos | 2 (2 / 0) | 11.740.181 |
| ronda_18 / verificacion_fase2 / _verif_f2_tmp | 2 (2 / 0) | 6.429 |
| ronda_19 / ejecucion_f3 / datos | 4 (4 / 0) | 11.835.770 |
| ronda_19 / verificacion_fase2 / _verif_f2_tmp | 14 (13 / 1) | 63.111 |
| ronda_20 / ejecucion_f3 / datos | 2 (2 / 0) | 11.740.181 |
| ronda_20 / verificacion_fase2 / _verif_f2_tmp | 7 (6 / 1) | 9.301 |
| ronda_21 / ejecucion_f3 / datos | 2 (2 / 0) | 11.740.181 |
| ronda_22 / ejecucion_f3 / datos | 3 (3 / 0) | 6.516.899 |
| **Total** | **138 (135 / 3)** | **241.013.917 (~229,8 MB)** |

### (a1) Las carpetas `datos` — el mismo dataset reutilizado

- **Par congelado r14–r21:** `indicators.tab` (5.538.726 B, md5 `6b99fc99568b…`) + `HSall_members.csv` (6.201.455 B, md5 `fd3f6f704642…`) aparecen con el mismo md5 en r14, r15, r16, r17, r18, r20 y r21 (11.740.181 B exactos en cada una). r13 trae solo `HSall_members.csv` (mismo md5); r19 añade `gorski2011.txt` (10.752 B) + `gorski2011.pdf` (84.837 B); r22 trae `HSall_members.csv` + dos json (`commits_miu_ecosistema_desde_2026-11-15.json`, 92.914 B; `autocura_runs_2026-11-16.json`, 222.530 B) y ya no trae `indicators.tab`.
- **r11/datos (35 archivos, 106.579.407 B):** el grueso es `Bottura-PhD-thesis-2023.pdf` (69.276.104 B) + `Bottura-etal-bioRxiv-2023-preprint.pdf` (5.314.982 B), 20 EDF `S001R01`–`S010R02` (1.275.936 B cada uno, md5 distintos entre sí), `indicators.tab` (5.538.726 B, mismo md5 que en r14–r21), `SHA256SUMS.txt` (259.919 B, md5 `0370203eca8a…`), `thesis.txt`, `preprint.txt`, dos html GDELT, `m55_log.jsonl`, `m55_docs.json`, `m55_export_stdout*.log`, `descarga_r11.log`, `dv_indicators.json` y la subcarpeta `m55` (nivel 4, ver abajo). Todo 13 nov 2026.
- **r12/datos (25 archivos, 25.915.157 B):** 20 EDF `S011R01`–`S020R02` (1.275.936 B cada uno salvo `S014R01`, 1.255.296 B — 20.640 B menos que sus hermanos, única anomalía de tamaño del nivel 3), `SHA256SUMS.txt` (259.919 B, mismo md5 `0370203eca8a…` que en r11), `m58_s001_intento_pmc.html`, `m58_s001_intento_europepmc.html`, `m58_pmc_fulltext.xml`, `m58_oa_fcgi.html`. Todo 14 nov 2026.
- **Veredicto (a1):** `datos` es material de ejecución (EDF, tesis, GDELT, CSV de miembros) reutilizado entre rondas por copia del mismo blob, no datos nuevos por ronda. Ningún archivo con `orquestador*`, `relay*`, `*persistencia*` ni credenciales por nombre.

### (a2) Las carpetas `_verif_*_tmp` — temporales de verificación

9 carpetas, 51 archivos, 1.669.842 B en total. Archivos pequeños de trabajo (`sd.json`, `pers.json`, `flow_now.json`, `ev_now.json`, `runs_*.json`, `dedup_*.py`, `recalc_*`, `medir_m78_*.py`, `repro_m81_m82.*`, `audit_r15.txt`).

- **Blobs compartidos entre rondas:** `sd.json` (952 B, `63a3c4fa627f…`), `pers.json` (14.718 B, `17f80ebb1b68…`) y `flow_now.json` (832 B, `41f9b3951cc4…`) son idénticos en r13, r14 y r15. `ev_now.json` de r14 (329 B, `8e5a719ca8a3…`) es el mismo blob que `estado_vivo_now.json` de r15 (329 B, mismo md5) con otro nombre.
- **Duplicados internos:** r19 `dedup_run_1.txt` = `dedup_run_2.txt` = `dedup_run_3.txt` (890 B, `eba1e4a50192…`); r20 `_dedup_f2_run1.json` = `run2` = `run3` (633 B, `4ec2bb27eee4…`). Tres copias del mismo resultado de dedup en cada caso.
- **Veredicto (a2):** temporales de verificación, coherentes con su nombre. Nada de persistencia.

### (a3) Nivel 4 descubierto dentro del nivel 3 (3 subcarpetas)

- **ronda_11 / ejecucion_f2 / datos / m55** (ID `1Fkre86VyB165nNEvfuNFnVXIxsx6zaBZ`): **206 archivos, 4.473.935 B, todos 13 nov 2026** — 103 pares `.json` + `.txt` con el mismo stem (103 stems, 0 sueltos). Es el dataset m55 completo; por nombre son IDs de documento, no persistencia. Listado entero en el TSV/JSON de artefactos.
- **ronda_19 / verificacion_fase2 / _verif_f2_tmp / f6** (ID `12hk0EjEFwOLP-wzHd-PoXabxN0iUfFmv`): **vacía (0 hijos)**.
- **ronda_20 / verificacion_fase2 / _verif_f2_tmp / f6_rerun** (ID `1tSF79t6sZ_XYQtO48WrZrRrEONfRpvg0`): **vacía (0 hijos)**.
- Con esto el nivel 3 queda medido entero y el nivel 4 que contenía también (no hay nivel 5 dentro de `m55`: sus 206 hijos son todos archivos).

**Veredicto (a):** el nivel 3 del tejido es archivo de trabajo de rondas de noviembre: datos de ejecución reutilizados por blob y temporales de verificación. El punto 1 del informe previo (`puntos_ciegos_drive_2026-12-08.md` §1) queda cerrado a nivel 3 y nivel 4, salvo el contenido dentro de los archivos (nunca se abrió ninguno).

## (b) Hashes md5 en vivo de las variantes de respaldo r15 y de respaldo_pre_n11

`md5Checksum` que reporta Drive, sin descargar. Fechas: todas 14 nov 2026, 07:43–07:45Z (n11: 00:15Z).

| Archivo | r15 (5 arch, 1.211.780 B) | n01 (5, 1.211.746 B) | n13 (5, 1.211.746 B) | n14 (6, 1.222.525 B) | n16 (6, 1.223.735 B) |
|---|---|---|---|---|---|
| `claims.jsonl` | 976.415 B, `1fedb4349f5a…` | 976.415 B, `1fedb4349f5a…` | 976.415 B, `1fedb4349f5a…` | 976.415 B, `1fedb4349f5a…` | **977.386 B, `c6cfb13d2365…`** |
| `claims_resumen.json` | 17.364 B, `61fe0ff85b44…` | 17.364 B, `61fe0ff85b44…` | 17.364 B, `61fe0ff85b44…` | 17.364 B, `61fe0ff85b44…` | **17.378 B, `bd4f50b4c339…`** |
| `confirmaciones.jsonl` | 169.361 B, `cebe1b99e28f…` | 169.361 B, `cebe1b99e28f…` | 169.361 B, `cebe1b99e28f…` | 169.361 B, `cebe1b99e28f…` | 169.361 B, `cebe1b99e28f…` |
| `provenance.sha256` | 47.794 B, `10a0efc294b2…` | 47.794 B, `10a0efc294b2…` | 47.794 B, `10a0efc294b2…` | 47.794 B, `10a0efc294b2…` | **47.930 B, `992e8aea5069…`** |
| `manifiesto_shas.json` | 846 B, `86f14ecfe926…` | 812 B, `c288fa1267f6…` | 812 B, `d860724dd43d…` | 951 B, `648f76f0ff4e…` | 932 B, `bca55f720ce6…` |
| extra | — | — | — | `b2_normalizado.jsonl` 10.640 B, `0611240d0523…` | `dataset_nodos_Df.csv` 10.748 B, `547a8b4cfd0b…` |

- **n01 y n13 = re-empaquetados de r15.** Los 4 archivos de datos son el mismo blob (md5 idéntico); solo el manifiesto se regeneró (812 B en ambos, pero md5 distinto entre n01 y n13: cada regeneración produce un manifiesto distinto). Mismo patrón que r13/r14 del informe anterior. La diferencia de 34 B en el total (1.211.780 → 1.211.746) es solo el manifiesto.
- **n14 = r15 + `b2_normalizado.jsonl`.** Los 4 archivos de datos idénticos a r15; manifiesto distinto (951 B) porque lista el archivo extra.
- **n16 = estado distinto.** `claims.jsonl` (+971 B), `claims_resumen.json` (+14 B) y `provenance.sha256` (+136 B) tienen md5 distinto; añade `dataset_nodos_Df.csv`. Solo `confirmaciones.jsonl` se mantiene congelado.
- **respaldo_pre_n11** (ronda_12, 4 archivos, 974.111 B, 14 nov 00:15Z): `claims.jsonl` 956.227 B (`c984cc3f8576…`), `claims_resumen.json` 16.734 B (`f112b6397405…`), `manifiesto_shas.txt` 165 B (`16e998a70aa1…`), `NOTA_ORIGEN.md` 985 B (`3c0fd265651f…`). Sin `confirmaciones.jsonl` ni `provenance.sha256` ni `huecos.jsonl`. Nota: su `claims_resumen.json` mide lo mismo que el de r12 (16.734 B) pero el md5 difiere (r12: `50ef317fa8ff…`) — mismo tamaño, contenido distinto. Por fechas y contenido es un estado entre r11 (13 nov 22:48Z) y r12 (14 nov 00:06Z), coherente con su nombre ("pre n11" es engañoso: su claims de 956.227 B cae entre r11 951.030 B y r12 956.693 B).

**Veredicto (b):** de las 5 variantes, 3 son el mismo estado de datos que r15 (n01, n13, n14) con manifiesto regenerado; n16 es un estado posterior distinto; n11 es un estado anterior distinto. Ninguna variante es una copia literal byte a byte de r15 como carpeta (el manifiesto siempre difiere).

## (c) Hashes md5 de `confirmaciones.jsonl` en r10/r11/r12/r15/b2 (y re-verificación r13/r14)

| Respaldo | Tamaño (B) | md5_drive | Veredicto |
|---|---|---|---|
| r10 (13 nov 21:01Z) | 167.108 | `ba9facb8428e10d673e267b9592e3231` | **DISTINTO** — versión anterior |
| b2 (13 nov 21:00Z) | 169.361 | `cebe1b99e28fc9edd7d33e0e6280c297` | IDÉNTICO al blob congelado |
| r11 (13 nov 23:11Z) | 169.361 | `cebe1b99e28fc9edd7d33e0e6280c297` | IDÉNTICO |
| r12 (14 nov 00:16Z) | 169.361 | `cebe1b99e28fc9edd7d33e0e6280c297` | IDÉNTICO |
| r13 (14 nov 03:26Z) | 169.361 | `cebe1b99e28fc9edd7d33e0e6280c297` | IDÉNTICO (re-verificado en esta pasada; coincide con el informe anterior) |
| r14 (14 nov 04:45Z) | 169.361 | `cebe1b99e28fc9edd7d33e0e6280c297` | IDÉNTICO (re-verificado; coincide) |
| r15 (14 nov 07:43Z) | 169.361 | `cebe1b99e28fc9edd7d33e0e6280c297` | IDÉNTICO |

**Corrección:** la expectativa del encargo ("169.361 B exactos en 7 respaldos") no se cumple y ya estaba contradicha por la propia tabla del informe previo, que daba r10 en 167.108 B. El blob congelado `cebe1b99…` cubre **6 respaldos (b2, r11–r15)**; r10 trae la versión anterior (`ba9facb8…`, 2.253 B menos). El salto de r10 a b2 (21:00–21:01Z, mismo minuto) marca el momento en que `confirmaciones.jsonl` se congeló.

**Control por descarga (esta pasada):** `confirmaciones.jsonl` de r15 descargado con `alt:"media"` llega íntegro: 169.361 B, md5 local `cebe1b99e28fc9edd7d33e0e6280c297` = md5 de Drive. La verificación por hash de Drive queda corroborada por bytes locales en este archivo.

**Veredicto (c):** `confirmaciones.jsonl` es el mismo blob en 6 de los 7 respaldos; r10 es la excepción, con su propia versión anterior. Queda cerrado lo que el informe anterior dejó sin medir para este archivo.

## (d) Límite del CLI en descargas — re-confirmado en esta pasada

- `.json` con `alt:"media"` y `--output`: **0 B** (`manifiesto_shas.json` de r15, 846 B en Drive → 0 B en disco). El contenido va a stdout re-serializado; el archivo de salida queda vacío. Mismo comportamiento que el informe anterior.
- `.jsonl` con `alt:"media"` y `--output`: **íntegro** (`confirmaciones.jsonl` de r15: 169.361 B, md5 local = md5 de Drive).
- Un `files get` sobre un ID de carpeta devuelve 403 `fileNotDownloadable` ("Only files with binary content can be downloaded") — error de uso en la prueba, no del CLI: el ID era de carpeta, no de archivo.
- Consecuencia: todos los veredictos sobre `.json` en esta pasada se apoyan en el `md5Checksum` de Drive (hash de los bytes almacenados), no en descarga local. Un sha256 local de esos archivos exigiría otra vía de descarga (no disponible sin navegador).

## Qué queda sin medir y por qué

- **Contenido dentro de los 135 archivos del nivel 3 (y los 206 de `m55`):** por diseño de esta pasada (solo metadatos). Un nombre no dice si un jsonl trae claims válidos o duplicados; los md5 dicen qué blobs se repiten, no qué contienen.
- **Hashes de `claims.jsonl` de r5/r7/b2/r11/r12 y del claims de absorción (25 nov, 1.089.904 B):** en esta pasada se midieron los de r15/n01/n13/n14/n16/n11 y los de r10/r13/r14 como control; los de r5/r7/b2/r11/r12 siguen con la evidencia de tamaño del informe previo, no de hash. El claims de absorción sigue sin cruzarse con r15 (propuesta del informe previo, sin ejecutar).
- **sha256 local de los archivos `.json`:** imposible por el límite del CLI (§d); veredicto por md5 de Drive.
- **Papelera de Drive y Drives de las otras cuentas:** fuera del encargo; siguen como en el informe previo (papelera 270.462 B sin listar; otras cuentas NO SÉ con motivo).
- **Primera pasada fallida del nivel 3:** sus 21 TSV con 1 hijo se sobrescribieron con la re-medición correcta; no se conserva el artefacto erróneo.

## Artefactos de esta pasada

- Este informe: `~/workspace/reconstruccion/nivel3_hashes_drive_2026-12-08.md`
- Listados brutos nivel 3 (21 TSV + 21 JSON con md5, uno por subcarpeta): `~/workspace/reconstruccion/nivel3_hashes_raw/L3_*.tsv`, `L3_*.json`
- Resumen nivel 3 (JSON con conteos, tamaños y fechas): `~/workspace/reconstruccion/nivel3_hashes_raw/nivel3_resumen.json`
- Hashes de respaldos (JSON con md5 de Drive de los 12 respaldos/variantes listados): `~/workspace/reconstruccion/nivel3_hashes_raw/hashes_respaldos.json`
- Nivel 4 (TSV + JSON): `~/workspace/reconstruccion/nivel3_hashes_raw/L4_*.tsv`, `L4_*.json`
- Scripts de medición: `~/workspace/reconstruccion/nivel3_hashes_raw/list_l3.py`, `list_hashes.py`
- Copias temporales de descarga en `/tmp/n3test/` borradas al terminar (verificado: el directorio ya no existe).
- Copia en Drive `MIU_PERSISTENCIA_L7` (subcarpeta nueva), copia en GitHub `Jaime393/MIU` bajo `memoria/` y puntero en Coord `relay_config` — ver informe de entrega al coordinador.
