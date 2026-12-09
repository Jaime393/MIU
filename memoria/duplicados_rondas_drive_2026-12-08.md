# Duplicados y rondas en Drive — verificación por hash y nivel 2 — 2026-12-08

- **Fecha de medición:** 2026-12-08 ~22:52–23:05 -05 (2026-12-09T03:52–04:05Z).
- **Régimen:** SOLO lectura. Ningún borrado, movimiento ni subida a Drive ni a GitHub. Ningún valor de clave, token, JWT ni credencial en este informe: solo nombres, conteos, hashes, tamaños y fechas.
- **Cuenta conectada:** Drive (2-C), la misma del informe previo `puntos_ciegos_drive_2026-12-08.md`.
- **Método:** `hatch_gws_cli drive files get` con `fields=id,name,size,md5Checksum,modifiedTime,mimeType` (el `md5Checksum` es el hash que calcula Google sobre los bytes almacenados: es la autoridad para "byte a byte idéntico") + descarga con `alt:"media"` y `--output` a `/tmp/dupcheck/` para calcular md5/sha256 locales donde el CLI entrega bytes. Listados por padre con `files list`, `pageSize 1000`, `--page-all`.
- **Caveat de viveza:** Drive está vivo mientras se mide; los números son fotos con hora.
- **Corrección de método en esta pasada:** la primera medición del nivel 2 (c) devolvió 0 hijos en las 172 subcarpetas: el CLI con `--page-all` emite JSON bonito multilínea (un solo objeto), no NDJSON, y el parseo línea por línea fallaba en silencio. Se detectó por contradicción con el informe previo (ronda_23/ejecucion_f9 tenía 17 archivos) y se re-midió entero parseando el stdout completo. Los ceros de la primera pasada quedan descartados, no se usan en ningún veredicto.
- **Límite del CLI en descargas:** los archivos `.json` descargados con `alt:"media"` y `--output` llegan con 0 bytes: el CLI interpreta el cuerpo JSON y lo vuelca a stdout en vez de escribir los bytes. Los `.md`, `.jsonl` y `.sha256` sí se descargan íntegros (tamaño exacto; md5 local = md5 de Drive en todos los casos). Para los `.json` el veredicto se apoya en el `md5Checksum` de Drive, que es hash de los bytes almacenados, no de metadatos.
- **Copias temporales:** todas las descargas en `/tmp/dupcheck/` se borraron al terminar (`rm -rf`; verificado: el directorio ya no existe). Ningún contenido de archivo se reproduce en este informe.

## Resumen ejecutivo

- **(a) Raíz vs L7: 7/7 byte a byte idénticos.** Los 7 archivos del 7 dic 23:37 en la raíz y sus gemelos de las 23:39 en `MIU_PERSISTENCIA_L7` tienen el mismo `md5Checksum` (y, donde la descarga local funcionó, el mismo sha256). La raíz es la copia anterior; L7 es la posterior y canónica por fecha. Duplicado confirmado, sin divergencia.
- **(b) r13 vs r14: re-empaquetado del mismo estado.** 4 de 5 archivos byte a byte idénticos (mismo md5 y mismo sha256 local). El quinto, `manifiesto_shas.json`, difiere (812 B vs 813 B, md5 distinto) solo en su `_meta`: cambia la redacción del `estado` y el número de ronda; los hashes de los 4 archivos de datos que el manifiesto lista son idénticos en ambos. r14 no es un estado nuevo.
- **(c) Nivel 2 de rondas 11–22 y 24: medido entero, patrón confirmado.** 172 subcarpetas, 1.543 hijos (1.522 archivos + 21 subcarpetas de nivel 3), 59.381.131 B (~56,6 MB). El patrón de rondas se repite sin sorpresas: `ejecucion_f1`–`f9`, `conectar`, `deposito`, `verificacion`/`verificacion_fase2`, `tejido_cruzado`, `retejido`, `grietas`. Nada de orquestador ni persistencia por nombre. Anomalías menores: 4 subcarpetas vacías y 21 subcarpetas de nivel 3 sin medir (`datos`, `_verif_*_tmp`).

## (a) Duplicados raíz vs L7 — tabla de hashes

Lado A = raíz de Drive ("Mi unidad", modificado 2026-12-07 23:37–23:38Z). Lado B = `MIU_PERSISTENCIA_L7` (ID `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`, modificado 2026-12-07 23:38–23:40Z). `md5_drive` = `md5Checksum` de Google. `sha256_local` solo donde la descarga entregó bytes (ver límite del CLI arriba); `—` = descarga de 0 bytes, veredicto por md5 de Drive.

| Archivo | Tamaño (B) | md5_drive (A = B) | sha256_local (A = B) | Veredicto |
|---|---|---|---|---|
| `relay_config_coord_20261207.json` | 179.297 | `1779a9eed3a4b4915d7d303ebfe8ffc1` | — (json, 0 B) | IDÉNTICO |
| `registro_cuentas_variables_20261203.md` | 173.082 | `59dabe5a09798ca1ceb799d12c324b7c` | `c63057c951fb396dc34156fdb2e48e7495a70e90e9da8b78535a2c2fd170228d` | IDÉNTICO |
| `mapa_cuentas_variables_seed_20261203.json` | 82.978 | `b4ae43d5b8b878cf5f19ee554bf2a1c6` | — (json, 0 B) | IDÉNTICO |
| `registro_unificado_v5.md` | 7.025 | `dd8b71ca756bd4f5bb1df6e17e15ff84` | `b54c86edb5be4d2b4ea9b878f52a1e4c436021b622302d14ab7489c39c4b8ac4` | IDÉNTICO |
| `totp_candidatos_20261207.json` | 6.279 | `e08f1da35f0881d9aa48d0c520fcfcb9` | — (json, 0 B) | IDÉNTICO |
| `manifiesto_l7_frente2.json` | 5.517 | `bd1b54e9add288985eb920b5f49cd526` | — (json, 0 B) | IDÉNTICO |
| `drive_verificacion_20261207.json` | 2.682 | `e79874c93568b2aacbf007c2c5c8df5f` | — (json, 0 B) | IDÉNTICO |

**Veredicto (a):** las 7 copias son el mismo blob subido dos veces con ~75–105 s de diferencia (raíz 23:37:39–23:38:16Z; L7 23:38:59–23:40:32Z). La copia canónica por fecha es la de L7. La raíz no divergió: es un duplicado exacto, no una versión distinta.

**Observación (fuera de los 7):** L7 tiene un octavo archivo de nombre parecido sin gemelo en la raíz: `drive_verificacion_20261207_carpeta.json` (2.609 B, 2026-12-07T23:40:32Z). No se comparó por hash con nada porque no tiene contraparte; queda registrado como archivo solo en L7.

**Propuesta (sin ejecutar):** si el ecosistema marca la raíz como prescindible, la copia raíz puede borrarse con respaldo previo (regla vigente: toda poda es un respaldo primero); la canónica es L7. No se borra nada desde esta pasada.

## (b) r13 vs r14 — comparación por hash

Respaldo r13 (2026-11-14 03:19–03:26Z) vs r14 (2026-11-14 04:38–04:45Z), ambos subcarpetas de `ronda_13` y `ronda_14` del tejido. Los 5 archivos de cada uno:

| Archivo | Tamaño r13 / r14 (B) | md5_drive r13 | md5_drive r14 | sha256_local (ambos lados) | Veredicto |
|---|---|---|---|---|---|
| `claims.jsonl` | 964.678 / 964.678 | `85f4eb344fd0541e796451f9fed8533c` | `85f4eb344fd0541e796451f9fed8533c` | `7deb15ffb25fd7a01da015a5950be2dc7ea104d6a673dfac36f2f2cd5cbb9854` | IDÉNTICO |
| `claims_resumen.json` | 16.997 / 16.997 | `2b5ba42f23e6071dd4266942966fcc98` | `2b5ba42f23e6071dd4266942966fcc98` | — (json, 0 B) | IDÉNTICO |
| `confirmaciones.jsonl` | 169.361 / 169.361 | `cebe1b99e28fc9edd7d33e0e6280c297` | `cebe1b99e28fc9edd7d33e0e6280c297` | `dc94458bc42a9854d16a8f74da20ac6481f6fe241fe2cfae11a6f44633dc7cc5` | IDÉNTICO |
| `manifiesto_shas.json` | 812 / 813 | `f9f4dffb9508d8ecead760e9a2f3c113` | `98b8f401c1d19014194802ef78490fa8` | — (json, 0 B) | **DISTINTO** |
| `provenance.sha256` | 47.240 / 47.240 | `d1bd6290a3acd43a7726e017a7950841` | `d1bd6290a3acd43a7726e017a7950841` | `dbe4a4909242be911c4b72b4eef9109079bb80f55af1fb5b98e18aaa5efbeb3d` | IDÉNTICO |

**Qué cambia en el manifiesto (única diferencia):** el contenido parseado de ambos `manifiesto_shas.json` difiere solo en `_meta`: r13 dice `estado: "pre-absorcion (post-N-12, claims 1.168)", ronda: 13`; r14 dice `estado: "pre-absorcion (claims 1.168, sin orden)", ronda: 14` (fecha `2026-11-13` en ambos). Las entradas de hash de los 4 archivos de datos (`claims.jsonl`, `claims_resumen.json`, `confirmaciones.jsonl`, `provenance.sha256`) son idénticas en ambos manifiestos; el manifiesto también lista una entrada `huecos.jsonl` aunque ninguna de las dos carpetas contiene ese archivo (coherente con el informe previo: r11–r15 tienen manifiesto y no tienen `huecos.jsonl`). La diferencia neta de tamaño es de 1 B (812 → 813); el desglose exacto byte a byte no se puede derivar del stdout re-serializado del CLI, pero el contenido parseado muestra que la única divergencia es `_meta`.

**Veredicto (b): r14 es un re-empaquetado del mismo estado que r13, no un estado nuevo.** Los 4 archivos de datos son el mismo blob; solo se regeneró el manifiesto con otra redacción de `_meta` y el número de ronda, ~1 h 20 min después. La sospecha del informe previo ("r14 es re-empaquetado de r13") queda confirmada por hash, con la precisión de que el manifiesto sí se regeneró (no es copia literal).

**Corolario:** `confirmaciones.jsonl` (`cebe1b99…`, 169.361 B) es el mismo blob en r13 y r14; por tamaño ya se sabía congelado en r10–r15 y b2 (7 respaldos), y ahora hay hash en 2 de ellos. Los otros 5 respaldos quedan sin hash en esta pasada (ver § "Qué queda sin medir").

## (c) Nivel 2 de las rondas 11–22 y 24 del tejido — solo metadatos

Carpeta padre `MIU_TEJIDO_2026-11-12`. Se listaron las 172 subcarpetas de nivel 2 de las 13 rondas (ronda_23 ya estaba medida en el informe previo y no se repite). Ningún contenido de archivo se abrió.

| Ronda | Hijos directos (arch / subc) | Nivel 2: subc. listadas | Nivel 2: hijos | Nivel 2: archivos | Nivel 2: subc. (nivel 3) | Nivel 2: bytes |
|---|---|---|---|---|---|---|
| ronda_11 | 20 (5 / 15) | 15 | 122 | 121 | 1 | 4.333.055 |
| ronda_12 | 25 (9 / 16) | 16 | 107 | 106 | 1 | 5.130.153 |
| ronda_13 | 22 (7 / 15) | 15 | 108 | 106 | 2 | 3.950.501 |
| ronda_14 | 21 (7 / 14) | 14 | 120 | 118 | 2 | 4.768.416 |
| ronda_15 | 25 (7 / 18) | 18 | 158 | 153 | 5 | 9.129.200 |
| ronda_16 | 19 (7 / 12) | 12 | 103 | 102 | 1 | 3.095.658 |
| ronda_17 | 20 (8 / 12) | 12 | 103 | 102 | 1 | 3.224.543 |
| ronda_18 | 20 (8 / 12) | 12 | 105 | 103 | 2 | 3.155.520 |
| ronda_19 | 19 (7 / 12) | 12 | 106 | 104 | 2 | 3.671.513 |
| ronda_20 | 20 (8 / 12) | 12 | 126 | 124 | 2 | 4.037.807 |
| ronda_21 | 18 (7 / 11) | 11 | 138 | 137 | 1 | 4.189.955 |
| ronda_22 | 18 (7 / 11) | 11 | 131 | 130 | 1 | 4.371.967 |
| ronda_24 | 16 (4 / 12) | 12 | 116 | 116 | 0 | 6.322.843 |
| **Total** | **263 (92 / 171)** | **172** | **1.543** | **1.522** | **21** | **59.381.131 (~56,6 MB)** |

**Patrón (confirmado en las 13 rondas):** subcarpetas `ejecucion_f1`–`f9` (f8 falta en r11–r17 y aparece en r18–r24), `conectar`, `deposito`, `verificacion` (r11, r16) o `verificacion_fase2` (r12–r15, r17–r22), `tejido_cruzado` (r11–r18; r19–r22 lo sustituyen por `ejecucion_fase3`/`fase_3`/`fase2`/`fase3`), `retejido` (r11–r15), `grietas` (r11–r12), `respaldo_pre_rN` (r11–r15) y `tejido` (solo r16). Fechas: 13–17 nov 2026 en todo el nivel 2. Ningún archivo con `orquestador*`, `relay*`, `*persistencia*` ni credenciales por nombre.

**Anomalías registradas:**

- **4 subcarpetas de nivel 2 vacías (0 hijos):** `ronda_12/grietas`, `ronda_13/deposito_github`, `ronda_19/deposito`, `ronda_20/deposito`. (Las demás `deposito` sí tienen contenido; `ronda_24/deposito` tiene 5 archivos, 42.243 B.)
- **21 subcarpetas de nivel 3 (no listadas, ver § sin medir):** `datos` dentro de `ejecucion_f3` en r12–r22 y dentro de `ejecucion_f2` en r11; `_verif_f2_tmp` dentro de `verificacion_fase2` en r13, r14, r18, r19, r20; y en r15/verificacion_fase2 cuatro: `_verif_f1_tmp`, `_verif_f2_tmp`, `_verif_f3_f6_tmp`, `_verif_f4_f7_f9_tmp`.
- **Variantes de respaldo en ronda_15 (pendiente del informe previo §4, ahora medidas a nivel 1):** `respaldo_pre_r15` (5 archivos, 1.211.780 B) y las variantes `n01` (5 archivos, 1.211.746 B), `n13` (5 archivos, 1.211.746 B), `n14` (6 archivos, 1.222.525 B: añade `b2_normalizado.jsonl`, 10.640 B) y `n16` (6 archivos, 1.223.735 B: `claims.jsonl` 977.386 B — 971 B más que r15 —, `claims_resumen.json` 17.378 B, `provenance.sha256` 47.930 B, y añade `dataset_nodos_Df.csv`, 10.748 B). n01 y n13 coinciden en los 5 tamaños al byte; n14 y n16 son estados distintos por tamaño. Además `ronda_12` trae `respaldo_pre_n11` (claims 956.227 B, entre r11 951.030 B y r12 956.693 B). Los hashes de estas variantes no se midieron (ver § sin medir).
- **Crecimiento monótono de `manifiesto_tejido_rN.json` en `ejecucion_f9`:** r11 1.118.656 B → r12 1.159.221 → r13 1.201.364 → r14 1.242.256 → r15 1.305.196 → r16 1.371.354 → r17 1.425.610 → r18 1.464.526 → r19 1.512.689 → r20 1.581.839 → r21 1.657.562 → r22 1.731.216 → r24 1.898.213 B. `ejecucion_f9` es la subcarpeta más pesada en cada ronda (1,3–2,3 MB). La segunda familia pesada es `sintesis_integrada_r1_rN.md` (238.819 B en r16 → 346.179 B en r22; en r19–r21 vive en `ejecucion_fase3`/`fase_3`, en r16 en `tejido/`, en r17–r18 en `tejido_cruzado/`).
- **ronda_24/ejecucion_f2** trae dos archivos grandes atípicos: `actions_runs_100_r24.json` (1.485.081 B) y `actions_runs_r24.json` (445.838 B) — los únicos `actions_runs*` de todo el nivel 2 medido. Solo se registra su existencia, tamaño y fecha (16–17 nov); el contenido no se abrió.

**Veredicto (c):** el nivel 2 de las rondas 11–22 y 24 es archivo de trabajo de rondas de noviembre con el patrón ya conocido; no aparece material de persistencia u orquestador desconocido por nombre. El punto 1 del informe previo queda cerrado a nivel 2 salvo el nivel 3 (§ siguiente).

## Qué queda sin medir y por qué

- **Nivel 3 del tejido (21 subcarpetas):** `datos` (12: en `ejecucion_f3` de r12–r22 y en `ejecucion_f2` de r11) y `_verif_*_tmp` (9: en `verificacion_fase2` de r13–r15, r18–r20). No se listaron porque el encargo pedía solo el nivel 2 de las rondas; son ~21 listados más, triviales de hacer en una pasada de seguimiento. Por nombre son datos de ejecución y temporales de verificación, no persistencia.
- **Contenido dentro de los 1.522 archivos del nivel 2:** por diseño de esta pasada (solo metadatos). Un nombre no dice si un jsonl trae claims válidos o duplicados.
- **Hashes de `confirmaciones.jsonl` en r10, r11, r12, r15 y b2:** solo r13/r14 tienen hash en esta pasada; los otros 5 respaldos siguen con la evidencia de "mismo tamaño exacto, 169.361 B" del informe previo, no de hash. Misma razón para `claims.jsonl` de r5/r7/r10/b2/r11/r12/r15 y del `claims.jsonl` de absorción (25 nov, 1.089.904 B).
- **Hashes de las variantes `respaldo_pre_r15_n01/n13/n14/n16` y `respaldo_pre_n11`:** medidas solo por tamaño en (c). n01 vs n13 coinciden en los 5 tamaños pero sin hash no se puede afirmar que sean el mismo blob; n14/n16 difieren por tamaño (estados distintos).
- **sha256 local de los 5 archivos `.json` de (a) y de 2 de (b):** el CLI no entrega los bytes de un `.json` con `--output` (llega a 0 B; el contenido va a stdout re-serializado). El veredicto se apoya en el `md5Checksum` de Drive, que es hash de los bytes almacenados. Un sha256 local de esos archivos exigiría otra vía de descarga (no disponible en esta pasada sin navegador).
- **Papelera de Drive y Drives de las otras cuentas:** fuera del encargo; siguen como en el informe previo (papelera 270.462 B sin listar; otras cuentas NO SÉ con motivo).
- **Primera pasada fallida del nivel 2:** sus 172 TSV con 0 hijos se sobrescribieron con la re-medición correcta; no se conserva el artefacto erróneo.

## Artefactos de esta pasada

- Este informe: `~/workspace/reconstruccion/duplicados_rondas_drive_2026-12-08.md`
- Listados brutos nivel 2 (172 TSV, uno por subcarpeta): `~/workspace/reconstruccion/duplicados_rondas_raw/L2_ronda_*.tsv`
- Resumen nivel 2 (JSON con conteos, tamaños, fechas y listas de archivos): `~/workspace/reconstruccion/duplicados_rondas_raw/nivel2_rondas_11_22_24.json`
- Hashes (a) y (b) (JSON con md5 de Drive, md5/sha256 locales y tamaños de descarga): `~/workspace/reconstruccion/duplicados_rondas_raw/hashes_a_b.json`
- Base previa reutilizada (IDs): `~/workspace/reconstruccion/drive_blindspots_raw/` (`root.tsv`, `L7.tsv`, `respaldo_pre_r13.tsv`, `respaldo_pre_r14.tsv`, `tejido_1FpH__ronda_*.tsv`)
- Nada subido a Drive ni a GitHub; el coordinador persiste este informe.
