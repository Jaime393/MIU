# Preparación — A-12, C-5, duplicados y D-2 (fase 8, frente 2)

**Orden:** Jardinero, 2026-12-10 12:47 -05 — "Continua con coherencia".
**Alcance:** preparar opciones exactas con consecuencias. **Nada ejecutado.** Todo lo que sigue exige su palabra.
**Mediciones:** 2026-12-10 17:50–18:03 UTC (sonda principal + 3 complementos) y 18:37–18:40Z (lote 208 de las 18:30Z + verificación).
**Base leída antes de trabajar:** `../fase7/informe_ejecucion_fase7_2026-12-10.md` §§7–9 y `../fase7/lista_decisiones_fase7.md` (A-4/A-12/C-5/D-2). Nada citado de memoria: cada cifra trae su hora.
**Frente 1:** a las 17:49Z no existía aún su informe en `hidden_files/fase8/` (directorio vacío salvo este frente). El ritmo fresco de ingesta se mide aquí directamente (§2.5); si el frente 1 publica otro ritmo, ese manda por ser su frente.
**Método:** solo lectura por Management API (PAT Coord `supa_sbp_jaimepviccente`, PAT Canada `supa_sbp_dereckcito`, obtenidos en vivo de Coord por nombre) y PostgREST Coord (`self_anon`). **Nunca se seleccionó `valor` de `relay_config` en Canada** salvo conteos por patrón de nombre; **nunca se volcó `command` de `cron.job`** (solo booleanos `LIKE` y longitudes); **nunca se volcaron `pregunta`/`respuesta` del corpus** (solo conteos de grupos). Ningún valor de clave, token ni JWT en este informe ni en los brutos (higiene verificada, §6).
**Brutos:** `fase8_sonda_canada_vigia_2026-12-10.json`, `fase8_sonda_complemento_2026-12-10.json`, `fase8_sonda_complemento2_2026-12-10.json`, `fase8_sonda_complemento3_2026-12-10.json`, `fase8_sonda_lote1830_2026-12-10.json`, `fase8_sonda_lote1830_verif_2026-12-10.json`, `fase8_fn_vigia_sonda_canada_2026-12-10.json`. Scripts: `fase8_sonda_canada_vigia.py`, `fase8_sonda_lote1830.py`.

## §0. Lo medido en fresco — fase 7 vs fase 8

| Medida | Fase 7 (15:36–15:42Z) | Fase 8 (17:50–18:03Z) | Delta |
|---|---|---|---|
| Canada: `pg_database_size` | 1.663.415.987 B (1.586 MB) | 1.666.545.331 B (1.589,4 MB) | +3.129.344 B (+2,98 MB) en ~2 h 15 min |
| Canada: WAL (`pg_ls_waldir`, 9 archivos) | 134.218.095 B (128 MB) | 134.218.095 B (128 MB) | 0 |
| Canada: DB + WAL | 1.714 MB | 1.717,4 MB | +3,1 MB |
| Canada: `corpus_busqueda` | 56.605 | 56.629 (max `ts` 17:40:00Z) | +24 |
| Canada: `corpus_busqueda` post-retorno (`ts` > 09:15Z) | 2.093 | 2.117 | +24 |
| Canada: duplicados (grupos / exceso) | 1.737 / 6.785 | **1.737 / 6.801** | 0 grupos / +16 exceso |
| Canada: `gossip_log` | 237.230 | 237.698 (max id 238.929, max `ts` 17:50:00Z) | +468 |
| Canada: `relay_config` | 3.195 (15:40Z) | 3.233 | +38 |
| Canada: `fn_corpus_poda` | no-op md5 `35fbc8…`, len 912 | **no-op md5 `35fbc8caf743a7032562b226da972dfa`, len 912, SECURITY DEFINER** | sin cambio |
| Canada: jobs | 186, 186 activos | 186, 186 activos | sin cambio |
| Canada: `fn_corpus_poda_deshabilitada` | 0 filas | 0 filas | sin cambio (264/231 aún no corren: 03:00/03:30Z 11 dic) |
| Coord: vigía estado | `neutralizada` (fecha 2026-12-08) | `neutralizada`, sin cambio; `updated_at` 2026-12-09 01:04:59Z | sin cambio |
| Coord: job 6 (vigía) | 463 corridas, 0 fallos | **490 corridas, 0 fallos**, última 17:50:00Z | +27 ticks, todos `succeeded` con retorno temprano |
| Coord: job 2 (`reporte-canada`) | — | **2.652 corridas, 0 fallos**, última 17:30:00Z | — |
| Coord: `relay_config` | 1.358 (tras persistencia fase 7, ~16:01Z) | **1.324** (17:51Z) | −34, causa NO SÉ (ver §5) |
| Coord: `gossip_log` | 6.497–6.499 (15:05–15:11Z) | 6.602 (max id 10.144, max `ts` 17:45:51Z) | +103 |

Quirk de instrumento (SÉ, esta sonda): la consulta de `fn_corpus_poda` del script principal devolvió 201 con 0 filas — la misma consulta sin el filtro `pronamespace='public'::regnamespace` devuelve la fila con el md5 esperado. El re-chequeo (dos consultas independientes, §6) confirma el no-op byte a byte con fase 7. Se registra como anomalía del script, resuelta, no como cambio en Canada.

**Re-medición tras el lote 208 de las 18:30Z (18:37Z, verificada 18:40Z):** corpus 58.689 (+2.060); DB 1.667.069.619 B (+0,5 MB); WAL sin cambio; duplicados **1.836 grupos / 8.526 exceso** (+99 / +1.725). Detalle en §2.6 y §3.1.

## §1. A-12 — Qué necesita ver el vigía para detectar una recaída

### §1.1. Estado verificado hoy (SÉ)

- **El vigía está en `neutralizada` y cada tick retorna sin sondear.** `fn_vigia_retorno_canada`, `prosrc` md5 `3b36e4493601e69846b5459c17f8add8`, len 9.813, sin cambio desde fase 7. Paso 0 del código (leído en `../fase7/fase7_verificacion_borradores_2026-12-10.json`): si `vigia_canada_estado.estado = 'neutralizada'`, `RETURN` inmediato. Job 6 `vigia-retorno-canada`, `*/5`, activo, 490 corridas, 0 fallos, última 17:50:00Z, `return_message` `1 row` en las 5 últimas — el `succeeded` no dice si Canada vive; dice que el retorno temprano funcionó.
- **El job 2 tampoco comprueba HTTP.** `fn_reporte_canada`, `prosrc` md5 `6de235b9d12d319fac85f03565e28b2c`, len 751 (leído entero en `../fase7/verificacion_retorno_canada_bruto2_2026-12-10.json`): `PERFORM net.http_post(...)` a `gossip_log` de Canada y fin. No lee `net._http_response`, no menciona `status_code`. Job 2 `reporte-canada`, `*/30`, activo, 2.652 corridas, 0 fallos, última 17:30:00Z.
- **Pero el testigo existe y nadie lo lee.** `net._http_response` en Coord, últimas 6 h (medido 17:56Z): **53 filas = 9×200 + 12×201 + 6×401 + 26 NULL**. Los 12×201 son exactamente la cadencia del job 2 (2/h × 6 h); los últimos 201 tienen `created` a las :00/:30 (p. ej. 17:30:00.157Z, 0,04 s después del arranque del job 2 de las 17:30:00.118Z). Los 9×200 son el distribuidor (corrida 12:30Z); los 6×401, Venice (B-4); los 26 NULL, `Couldn't resolve host name` (jobs 1/7, cada 15 min). **Conclusión (SÉ por cadencia y marca temporal): los POST del job 2 dejan un 201 en `_http_response` en cada tick.** Si Canada cae, esos 201 se convierten en NULL/error o desaparecen — pero hoy nadie mira esa tabla salvo en barridos manuales, y la tabla retiene solo ~6 h.
- **Existe una sonda huérfana, lista para reutilizar.** `fn_vigia_sonda_canada`, `prosrc` md5 `489874ec2d13276a81e6235588ec5bc3`, len 595: hace `net.http_get` real a `relay_config?select=clave&limit=1` de Canada (timeout 10 s) y devuelve el `request_id` de pg_net. **Ningún job la llama** (0 jobs con ese nombre en su comando; solo el job 2 aparece en la búsqueda, por `fn_reporte_canada`). No comprueba la respuesta ella misma — el llamador debe leer `_http_response` por el id, igual que hace el vigía en sus fases 1–2a.
- **No existe ninguna clave de salud.** Búsqueda en Coord: 0 filas `*canada*salud*`, `*salud*canada*`, `*canada_muestra*`, `canada_estado_serie` (esta última sigue sin existir, 0 filas).
- **Descartado como testigo: `heartbeat_sustrato`.** Canada recibió 153 `heartbeat_sustrato` post-retorno, exactamente **18/h** (9 en la hora 09, 18 en cada hora 10–17), todos con `origen='postgres'`. El job 2 corre 2/h. **18/h ≠ 2/h: el grueso de esos latidos no viene del job 2** (autor NO SÉ; `origen='postgres'` es el nombre de la base, no un firmante). No sirve como testigo limpio del job 2 ni de Coord→Canada. Su ausencia total solo se vería desde dentro de Canada, que es justo lo que se pierde cuando Canada cae.

### §1.2. Opción A-12/1 — Testigo del job 2 (detección rápida, mínima)

**Qué se crea:** una función nueva en Coord (`fn_canada_salud_job2`, nombre propuesto) + un job nuevo + una clave marcador propia (`canada_salud_job2`, una sola fila, actualizada in situ: crecimiento cero tras crearla).

**Pasos exactos:**
1. La función lee `net._http_response` de las últimas 2 h y cuenta los 201 (atribución por cadencia + marca :00/:30: el job 2 es el único escritor de 201 en la ventana — 12/12 en 6 h hoy).
2. Escribe el marcador: `{"estado": "VIVO"|"SIN_RESPUESTA", "ultimo_201": "<ts>", "ticks_sin_201": N, "medido_en": "<ts>"}`. En cambio de estado, una fila en `gossip_log` (`tipo='canada_salud_alerta'` al caer, `tipo='canada_salud_recuperada'` al volver).
3. Job nuevo cada 15 min, en fase desplazada de los ticks del job 2 (p. ej. `:07/:22/:37/:52`): el 201 de un tick aparece en `_http_response` en <1 s, así que mirar con 7 min de margen basta; mirar 65 min atrás cubre 2 ticks del job 2.
4. Umbral: **ALARMA si 0×201 en los últimos 65 min** (2 ticks perdidos); **RECUPERADO al primer 201**.

**Cadencia:** chequeo cada 15 min; detección de una caída en ≤65 min + 15 min de fase ≈ **≤80 min** desde que Canada deja de responder.

**Qué detecta:** Canada inalcanzable desde Coord (POST sin 201, NULL `Couldn't resolve host name`, timeout) y job 2 muerto. **Qué no detecta:** Canada viva pero con disco al 100% o IO a 0 (el POST seguiría dando 201 hasta que Postgres deje de aceptar escrituras); corrupción o pérdida dentro de Canada; caídas de menos de ~65 min; nada fuera del camino Coord→Canada. La atribución por cadencia es frágil: si otro escritor empieza a dejar 201 en la ventana, el testigo daría falsos VIVO (hoy no existe ese escritor: 12/12 son del job 2).

**Si no se hace:** nada cambia: la próxima caída de Canada será silenciosa hasta que alguien la sondee a mano, igual que hoy. El `succeeded` del job 6 y del job 2 seguirá diciendo éxito mientras Canada no responda.

**Coste:** gratis (1 función + 1 job + 1 clave; el marcador no crece; gossip solo en cambio de estado).

**Qué exige su palabra:** crear función + job + clave en Coord vivo (un escritor nuevo en el corazón, mismo régimen que A-4/B-6). No toca Canada, no toca el vigía ni el job 2.

### §1.3. Opción A-12/2 — Muestreo periódico con clave propia (detección con profundidad, reutiliza la sonda huérfana)

**Qué se crea:** una función nueva en Coord (`fn_canada_salud_muestreo`, nombre propuesto) + un job nuevo + una clave marcador propia (`canada_salud_muestreo`). **No se crea sonda nueva: se reutiliza `fn_vigia_sonda_canada`** (ya existe, md5 `489874ec…`, huérfana).

**Pasos exactos (patrón en dos fases, igual que el vigía, porque pg_net es asíncrono):**
1. Tick N: la función llama a `fn_vigia_sonda_canada()` (GET real a Canada, timeout 10 s), guarda `{"req": <id>, "enviado_en": "<ts>"}` en el marcador y retorna.
2. Tick N+1: lee `net._http_response WHERE id = <req>`; registra `{"http": 200|NULL|error, "medido_en": "<ts>"}` y, si el GET fue 200, dos medidas más por PostgREST a Canada con `canada_anon` (lectura ya probada en fase 7): conteo de `relay_config` (cabecera `Content-Range`) y `max(ts)` de `gossip_log` (`?select=ts&order=ts.desc&limit=1`). En cambio de estado, una fila en `gossip_log`.
3. Job nuevo cada **6 h** (p. ej. `15 */6 * * *`, fase distinta de los jobs 4/10/12 que ocupan `:00`/`:30`): cada muestreo son 2 ticks (envío + lectura) separados por el intervalo del job.

**Cadencia:** una muestra cada 6 h; detección de una caída en **≤6 h + 6 h de fase ≈ ≤12 h** (o diaria, 1 muestra/día, detección ≤48 h — más barata en ruido, más lenta; la elección de cadencia es parte de la decisión).

**Qué detecta:** Canada inalcanzable (GET sin 200), caída del conteo de `relay_config`, `gossip_log` sin frescura (`max(ts)` rancio). **Qué no detecta:** disco % y Disk IO Balance (no visibles por PostgREST — solo panel, O-6); el tamaño de `corpus_busqueda` ni su conteo (no verificado si `canada_anon` puede leer esa tabla por PostgREST — NO SÉ; si se verifica que sí, el muestreo puede incluirlo; si no, queda fuera); caídas de menos de 6 h; fallos de jobs dentro de Canada.

**Si no se hace:** Canada queda sin ninguna medida de profundidad: el testigo rápido (opción 1) diría "no responde" pero nadie sabría si el conteo o la frescura se degradaron antes de la caída.

**Coste:** gratis (1 función + 1 job + 1 clave; 4 muestras/día; gossip solo en cambio de estado).

**Qué exige su palabra:** crear función + job + clave en Coord vivo. No toca Canada (solo lecturas GET con `canada_anon`, ya probadas), no toca el vigía. **Verificación previa obligatoria el día de aplicar:** re-leer `fn_vigia_sonda_canada` viva y comparar su md5 (`489874ec…`); confirmar que `canada_anon` sigue leyendo `relay_config` y `gossip_log` por PostgREST (200 en fase 7).

### §1.4. Opción A-12/3 — Re-arme del vigía a sonda + serie de salud (A-4 opción b)

**Qué se crea:** nada nuevo. Se re-arman dos cosas que ya existen: `vigia_canada_estado` vuelve a fase `sonda` y se aplica el enganche A-4 (`fn_canada_estado_registrar`, md5 `b4ca7b…`, len 1.576, intacta; serie en la clave `canada_estado_serie`, hoy 0 filas).

**Pasos exactos:** (1) re-escribir `vigia_canada_estado` a `{"fase": "sonda", ...}`; (2) aplicar el diff del borrador A-4 (solo inserciones, 22 líneas) en `fn_vigia_retorno_canada`; (3) el vigía vuelve a sondear, Canada responde 200, el vigía re-envía el DDL del no-op a Canada y registra **una** muestra de la serie; (4) el estado vuelve a `neutralizada` y la serie se congela.

**Cadencia:** una sola muestra por ciclo de re-arme. No es continua.

**Qué detecta:** que el camino de neutralización sigue funcionando, una vez. **Qué no detecta:** todo lo demás — tras la re-neutralización el vigía vuelve a ser ciego. **Esta opción NO resuelve A-12**; se incluye porque A-4 la lista, para que no se elija por error creyendo que es salud continua.

**Si no se hace:** nada; el borrador A-4 se archiva (opción a de A-4) y el retorno queda registrado solo en `gossip_log` id 9833.

**Coste:** gratis. **Qué exige su palabra:** editar una función viva que corre cada 5 min + re-escribir la clave de estado del vigía + re-enviar un DDL a Canada. Un error de sintaxis ahí tumba todos los ticks. Es la opción de mayor riesgo y menor beneficio de las tres.

### §1.5. Combinación y recomendación de diseño (no una decisión tomada)

La opción 1 (rápida, ≤80 min, testigo del job 2) y la opción 2 (profunda, ≤12 h, muestreo con sonda huérfana) son complementarias, no excluyentes: la 1 grita pronto, la 2 dice qué se degradó. Juntas son 2 funciones + 2 jobs + 2 claves, todo gratis. La opción 3 no sustituye a ninguna. **Nada de esto se aplica sin su palabra por ítem.**

## §2. C-5 — Dejar la ingesta o pararla

### §2.1. Ritmo medido en fresco (SÉ)

- **Corpus post-retorno por hora** (`ts` > 09:15Z, total 2.117 a las 17:52Z): hora 09: 10 filas; 10: 12; 11: 12; **12: 2.043**; 13: 8; 14: 8; 15: 8; 16: 8; 17: 8. El lote de las 12:30Z (job 208, runid 361268, `succeeded`, 8,5 s) es casi toda la ingesta post-retorno.
- **Por fuente, post-retorno:** `relay_config` 2.032 filas (el lote 12:30Z entero); `panteon_sync` 72 filas (8/h, job 229, corridas 13:40/14:40/15:40/16:40/17:40Z `succeeded`); `hipotesis_activa` 13 filas (las 13 llegaron antes de las 12:30Z; ninguna después — resuelve la línea de fase 7: eran filas de `corpus_busqueda` con `fuente='hipotesis_activa'`, no de una tabla `hipotesis_activa`, que **no existe** en Canada, error 42P01). Totales históricos por fuente: `relay_config` 44.249, `panteon_sync` 7.006, `hipotesis_activa` 5.374 (suma 56.629, cuadra exacto).
- **Escritores de `hipotesis_activa`:** candidatos por mención en comando: jobs 93 (`hf-corpus-push-2h`, `45 */2`), 187 (`hf-corpus-sync-8h`, `45 */8`) y 208. Atribución por fila: NO SÉ. La tabla `hipotesis` (distinta) tiene 6.086 filas; `estado='activa'` post-retorno: 36 filas.
- **Resto del crecimiento de Canada en la ventana:** `gossip_log` +468 filas (~213/h, ~5.100/día); `relay_config` +38 filas (~17/h). Tipos de gossip post-retorno (top): `heartbeat_sustrato` 153, `oracle_v24` 123, `ciclo_venice` 112, resto ~52 cada uno (guardian, gk_*, ciclo_gas, kv, d1_sello).

### §2.2. Disco (SÉ por SQL; el % del panel sigue NO SÉ)

| Contabilidad | Fase 7 (15:37Z) | Fase 8 (17:50–17:52Z) |
|---|---|---|
| DB (`pg_database_size`) | 1.663.415.987 B = 1.586 MB | **1.666.545.331 B = 1.589,4 MB** |
| WAL (9 archivos) | 134.218.095 B = 128 MB | **134.218.095 B = 128 MB** |
| DB + WAL | 1.714 MB | **1.717,4 MB = 83,9% de 2 GiB (2.048 MB) / 90,0% de 2.000 MB** |
| + System último conocido (167,8 MB, panel 2026-12-08, **no re-medido**) | ≈ 1.882 MB ≈ 91,9% / 94,1% | **≈ 1.885,2 MB ≈ 92,1% de 2 GiB / 94,3% de 2.000 MB** |
| Holgura hasta el 95% | — | **60,4 MB (contabilidad 2 GiB) / 14,8 MB (contabilidad 2.000 MB)** |

Crecimiento de la DB medido: **+3.129.344 B (+2,98 MB) en 2 h 15 min = 1,33 MB/h ≈ 32 MB/día si se sostiene.** Composición NO SÉ: en esa ventana el corpus creció solo 24 filas, gossip 468 y relay 38 — muy pocas filas para explicar 3 MB por tamaño de fila; puede ser tuplas muertas, hinchazón de índices o contabilidad de WAL (NO SÉ; lo dirimiría medir `pg_total_relation_size` por tabla en dos instantes — hecho aquí una sola vez: gossip 212 MB, corpus 145 MB, relay 1,2 MB a las 17:51Z).
**Disk usage % del panel y Disk IO Balance: NO SÉ** (solo dirimibles por panel con la sesión de dereckcito; la Management API no los expone — el GET del proyecto devuelve solo identidad y `status: ACTIVE_HEALTHY`, verificado en fase 7).

### §2.3. Las dos ramas del ritmo — DIRIMIDO: rige la rama R en filas (lote 18:30Z, §2.6)

El lote 208 de las 12:30Z (2.032 filas, todas `fuente='relay_config'`, mismo `ts`) es el 96% de la ingesta post-retorno. El lote de las **18:30Z repitió a tamaño completo: 2.034 filas `relay_config`** (job 208, runid 363143, 18:30:00.42–18:30:05.30Z, `succeeded`). **Rama R confirmada en filas: el lote NO fue catch-up; es régimen** — ~2.030 filas cada 6 h, ≈ 8.240 filas de corpus/día. La rama C queda descartada en filas.

**Pero la traducción filas→MB no acompaña:** la DB creció solo **+524.288 B (+0,5 MB)** entre las 17:51Z y las 18:37Z, ventana que incluye el lote entero de 2.036 filas (WAL sin cambio: 134.218.095 B, 9 archivos). El coste en disco por lote medido es ~0,5 MB, no los ~21 MB/día que daría el tamaño medio de fila de tabla+índice (~2.562 B/fila, que incluye tuplas muertas e índices). A 0,5 MB/lote × 4 lotes/día ≈ **2 MB/día de crecimiento de DB atribuible a los lotes**, más el crecimiento steady (gossip ~213/h, relay ~17/h). Con la holgura de 60,4 MB (2 GiB) eso da **~30 días**; con la de 14,8 MB (2.000 MB), **~7 días**. **Pero** la ventana anterior (15:37→17:52Z) midió +2,98 MB en 2 h 15 min (1,33 MB/h ≈ 32 MB/día) sin lote de por medio — un ritmo 16× mayor, de composición NO SÉ. **Tiempo hasta el 95%: sigue NO SÉ** — las dos ventanas medidas discrepan en un orden de magnitud y ninguna explica a la otra. Lo dirimiría una segunda medición de `pg_database_size` + WAL en 24 h (lectura, sin palabra; trabajo del frente 1 o de la verificación del 11 dic).

### §2.4. Opción C-5/a — Dejarla correr

**Qué pasa si se deja:** Canada sigue ingiriendo a su ritmo. La rama R rige en filas (§2.3, §2.6): ~8.240 filas de corpus/día, de las que ~85% son duplicados (§3.1). Pero el coste en disco medido por lote es solo ~0,5 MB, así que **la ingesta de corpus no es la amenaza de disco a corto plazo que parecía**: a 2 MB/día por lotes, la holgura da semanas, no días — salvo que el ritmo de +1,33 MB/h de la ventana 15:37–17:52Z sea el que sostiene, en cuyo caso el 95% llega en ~2 días (2 GiB) o ~11 h (2.000 MB). Las dos ventanas discrepan y no se sabe cuál sostiene. El no-op protege el corpus de la poda, **no del crecimiento por ingesta**. En ambas lecturas: nadie mide el % del panel en vivo, así que el cruce del 95% sería silencioso (ver A-12: hoy no hay testigo). El plan de fase 3 (§5: no reanudar ingesta si disco ≥95%) ya no se cumplió — la ingesta se reanudó sola sin lectura del panel; dejarla correr es ratificar ese estado, no ejecutar el plan.

**Qué exige su palabra:** ninguna acción; la decisión es "no parar", que es también una decisión sobre el plan roto.

### §2.5. Opción C-5/b — Pararla

**Vía exacta (2 rutas, mismo efecto):**
- **Ruta API (sin panel):** Management API `POST /v1/projects/fxmupxpwzzxnjcscpyuw/database/query` con el PAT de Canada (`supa_sbp_dereckcito`, ya verificado en vivo): `UPDATE cron.job SET active = false WHERE jobid IN (208, 229);` — una sola sentencia, verificable después con `SELECT jobid, active FROM cron.job WHERE jobid IN (208, 229)`. Jobs: **208 `corpus-busqueda-sync-6h`** (`30 */6`, el lote de 2.032 filas) y **229 `corpus-absorber-panteon-1h`** (`40 * * * *`, 8 filas/h). No se toca 264/231 (poda, ya neutralizada por el no-op) ni ningún otro job.
- **Ruta panel:** sesión de dereckcito en el panel de Supabase → proyecto Canada → Database → Cron Jobs → desactivar 208 y 229 (interruptor por job). Misma verificación: ambos `active=false`.
- **Rollback exacto:** misma vía con `active = true` (o interruptor). El `schedule` se conserva: al re-activar, 208 vuelve a correr a las :30 de cada 6 h y 229 a los :40 de cada hora. Una corrida en vuelo al pausar termina; la siguiente ya no se programa. **No se usa `cron.unschedule`**: borraría el job y su historial de programación (no recomendado; `active=false` lo conserva todo).

**Qué se rompe si se para:** `corpus_busqueda` de Canada deja de crecer (se congela en ~56.629 + lo que entre antes de la pausa). Se corta: la copia de cambios de `relay_config` al corpus (2.032 filas/lote) y la absorción del panteón (8/h). **Qué NO se para (SÉ):** `gossip_log` sigue creciendo (~213/h) porque lo escriben los 186 jobs y los emisores externos; `relay_config` sigue creciendo (~17/h, autor NO SÉ); la tabla `hipotesis` sigue creciendo (sus escritores son NO SÉ más allá de los candidatos 93/187/208 por mención en comando); los pushes a HF (jobs 93/187) no se pausan con 208/229. **Consecuencia honesta: parar 208+229 congela el corpus, no el disco.** El crecimiento de DB observado (1,33 MB/h) continuaría en parte desconocida (composición NO SÉ, §2.2). Parar la ingesta no es un freno de disco; es un freno de corpus.
- **Efecto colateral:** parar 208+229 detiene ~8.240 filas/día de corpus, pero el ahorro de disco medido es solo ~0,5 MB por lote (≈ 2 MB/día): **parar la ingesta compra poco disco** — la amenaza de disco, si la hay, no está en los lotes de corpus sino en el ritmo de +1,33 MB/h de la ventana 15:37–17:52Z, de composición NO SÉ (§2.2). Lo que sí compra parar es frenar la deriva de duplicados (§3: cada lote añade ~1.725 exceso). Si la amenaza que se quiere frenar es el disco, la pausa de 208+229 no es el freno; si es la calidad del corpus, sí lo es.

**Qué exige su palabra:** pausar 2 jobs vivos en Canada es un acto sobre un proyecto vivo (escritura por Management API o por panel). Nada de esto se hizo.

### §2.6. Resultado del lote 208 de las 18:30Z — RAMA R CONFIRMADA EN FILAS (SÉ, sonda 18:37Z + verificación 18:40Z)

- **Corpus: 56.629 → 58.689** (+2.060 filas). Hora 18: **2.036 filas** (2.034 `relay_config` + 2 `hipotesis_activa`).
- **Job 208, corrida 18:30Z:** runid 363143, `succeeded`, 18:30:00.420–18:30:05.301Z, `return_message` `DO` (anterior: runid 361268, 12:30Z). El lote repite a tamaño completo: **2.034 vs 2.032 filas**. No fue catch-up.
- **DB: 1.666.545.331 → 1.667.069.619 B (+524.288 B, +0,5 MB)** en la ventana 17:51→18:37Z; WAL sin cambio (134.218.095 B, 9 archivos). Verificado de nuevo a las 18:40Z: mismo tamaño (1.667.069.619 B).
- **Duplicados tras el lote: 1.836 grupos / 8.526 exceso** (antes: 1.737/6.801) — ver §3.1. Reconciliación exacta: 2.060 filas nuevas = 335 pares distintos nuevos + 1.725 exceso (335 + 1.725 = 2.060); de los 335, 236 quedaron como singletons y 99 formaron grupos duplicados nuevos.

## §3. Duplicados del corpus — re-medición en fresco y opciones

### §3.1. Medición fresca (SÉ, 17:51–17:53Z; re-medición tras el lote 18:30Z a las 18:37Z y 18:40Z)

- **17:51Z: 1.737 grupos / 6.801 filas en exceso** (agrupando por `(pregunta, respuesta)`, exceso = Σ(c−1)). Fase 7 (15:37Z): 1.737 / 6.785. **Neto: 0 grupos nuevos, +16 exceso en ~2 h 15 min.** El exceso era el **12,0%** del corpus (6.801/56.629).
- **18:37Z, tras el lote 208 de las 18:30Z: 1.836 grupos / 8.526 exceso** (verificado de nuevo 18:40Z, idéntico). **El lote añadió +99 grupos y +1.725 exceso: el 85% de sus 2.034 filas `relay_config` duplican pares ya existentes.** El exceso es ahora el **14,5%** del corpus (8.526/58.689). Reconciliación exacta de las 2.060 filas nuevas desde las 17:52Z: 335 pares distintos nuevos + 1.725 exceso (335 + 1.725 = 2.060).
- **Máxima repetición: 25** filas en un grupo; **8 grupos con ≥10 repeticiones.**
- **Solo filas post-retorno** (`ts` > 09:15Z): 8 grupos / 64 exceso — el lote 12:30Z ya trae duplicados entre sí.
- **Ventana ≤15:37Z re-medida hoy: 1.737 grupos / 6.777 exceso**, 8 menos que los 6.785 de fase 7 para la misma ventana. **INFIERO (aritmética, no SÉ):** la sonda de fase 7 corrió entre las 15:36 y las 15:42Z y su conteo incluyó el lote de las 15:40Z del job 229 (8 filas, todas duplicados de pares existentes: +8 exceso exactos). No hay borrado entre medias (0 filas `fn_corpus_poda_deshabilitada`, no-op verificado).
- **Ritmo de re-acumulación:** desde las 15:37Z entraron 24 filas al corpus y el exceso subió 16 — **~2 de cada 3 filas nuevas steady son duplicados de pares ya existentes** (INFIERO del cociente 16/24; muestra pequeña, 2 h 15 min). E1 lo había dejado en 0 grupos el 7 dic; 3 días después hay 1.737.
- **Esquema (SÉ):** `corpus_busqueda` (`id` bigint PK, `pregunta` text, `respuesta` text, `fuente` text, `tsv` tsvector, `ts` timestamptz). Índices: PK en `id`; `idx_corpus_busqueda_dup` en `(pregunta, respuesta, id)` — **ya existe un índice pensado para dedupe**. No hay constraint UNIQUE sobre `(pregunta, respuesta)`. Tamaño tabla+índices: 145.047.552 B (~2.562 B/fila); el exceso (6.801 filas) ocupa **~17,4 MB**.

### §3.2. Opción DUP-1 — No hacer nada

**Consecuencias:** el exceso crece ~16 por 2 h 15 min en régimen steady **más ~1.725 por cada lote 208** (4 lotes/día → ~6.900 exceso/día solo por 208, a ritmo de hoy). En una semana a este ritmo, el exceso rondaría las ~50.000 filas (~85% del corpus duplicado si nada cambia — INFIERO lineal, no SÉ). El corpus pierde valor como espejo (1 de cada 7 filas es copia ya hoy) y cualquier conteo por pregunta/respuesta queda inflado. El disco no es la amenaza principal aquí (el exceso entero, 8.526 filas, ocupa ~21,8 MB a tamaño medio de tabla+índice; el lote entero solo añadió 0,5 MB a la DB); la amenaza es la deriva de calidad. **Coste:** 0. **Palabra:** ninguna (es la inacción, que también es una decisión).

### §3.3. Opción DUP-2 — Dedupe con la regla de poda (respaldo primero, lotes ≤500)

**Qué se crea:** una tabla de respaldo en Canada + un borrado por lotes. **No se re-activa `fn_corpus_poda` original** (su cuerpo vive en `e1_aplicar_corpus_20261206.py` según el comentario del no-op, no verificado aquí; re-activarla repetiría E1). El dedupe es una operación aparte, no la poda de los jobs 264/231.

**Pasos exactos:**
1. **Respaldo primero:** `CREATE TABLE corpus_busqueda_respaldo_20261210 AS SELECT * FROM corpus_busqueda;` Verificar: `count(*)` = conteo del momento (58.689 a las 18:40Z) y re-medir grupos/exceso sobre la copia (deben ser 1.836/8.526 a esa hora). Sin esta verificación, no se borra nada.
2. **Dry-run del borrado:** contar candidatos `SELECT count(*) FROM (SELECT id, row_number() OVER (PARTITION BY pregunta, respuesta ORDER BY id) AS rn FROM corpus_busqueda) s WHERE rn > 1;` — debe dar 8.526 (a las 18:40Z). Se conserva `min(id)` por grupo (la fila más antigua); se borran las demás.
3. **Borrado en lotes ≤500:** repetir `DELETE FROM corpus_busqueda WHERE id IN (SELECT id FROM (SELECT id, row_number() OVER (PARTITION BY pregunta, respuesta ORDER BY id) AS rn FROM corpus_busqueda) s WHERE rn > 1 LIMIT 500);` con verificación de conteo tras cada lote. 8.526/500 = **18 lotes** (17 de 500 + 1 de 26). Cada lote es una sentencia Management API (o panel SQL).
4. **Verificación final:** re-medir grupos/exceso — objetivo 0/0 — y `count(*)` = 58.689 − 8.526 = 50.163 (a las cifras de las 18:40Z; re-medir el momento de aplicar, porque el corpus sigue creciendo ~2.060 filas por lote).
5. **Rollback exacto:** si un lote sale mal, `INSERT INTO corpus_busqueda SELECT * FROM corpus_busqueda_respaldo_20261210 WHERE id IN (...)` (los ids borrados en ese lote, registrados antes de borrar) o re-inserción completa desde la copia. La copia se conserva hasta verificar el final.

**Qué no arregla:** los escritores siguen insertando duplicados (208 copia cambios de `relay_config` sin comprobar existencia en corpus; 229 absorbe el panteón). Sin cambiar a los escritores, el exceso vuelve: E1 lo demostró (0 → 1.737 en 3 días). El dedupe es un corte, no una cura.
**Variante DUP-2b (freno mecánico, decisión aparte):** tras el dedupe, `CREATE UNIQUE INDEX` sobre `(pregunta, respuesta)` — los insertos duplicados futuros fallarían con `unique_violation` en vez de acumularse. **Riesgo:** si el job 208 no captura esa excepción, su corrida pasaría a `failed` en vez de `succeeded` silencioso (el comportamiento de 208 ante `unique_violation` es NO SÉ; su comando tiene 1.027 caracteres y no se volcó). Es una decisión de arquitectura sobre los escritores, no parte del dedupe.
**Coste:** gratis. **Qué exige su palabra:** crear tabla de respaldo + 14 borrados en Canada vivo (escrituras y borrados consecuentes; la regla "toda poda es un respaldo primero" es orden suya del 2026-12-08).

## §4. D-2 — Re-verificación en fresco por NOMBRE y mapeo a los 6 secretos

### §4.1. Verificación fresca (SÉ, 17:51–17:53Z, solo columna `clave` + `ts`, nunca `valor`)

| Patrón en Canada `relay_config` | Filas | `ts` (rango) |
|---|---|---|
| `tavily_api_key_<cuenta>` | **11** | 2026-12-03 23:56 → 2026-12-04 01:10Z |
| `activepieces_api_key_<cuenta>` | **11** | 2026-12-04 01:11 → 01:31Z |
| `ably_api_key_<cuenta>` | **11** | 2026-12-05 00:52 → 02:42Z |
| `pusher_app_<cuenta>` | **11** | 2026-12-05 02:48 → 03:35Z |
| `pusher_key_<cuenta>` | **0** | — |
| `pusher_secret_<cuenta>` | **0** | — |
| **Total patrones** | **44** | — |
| 6 nombres genéricos (`tavily_api_key`, `activepieces_api_key`, `ably_api_key`, `pusher_app_id`, `pusher_key`, `pusher_secret`) | **0 en Canada, 0 en Coord** | — |

**En Coord: 0 variantes de los 6 patrones** (Management API, 201, listas vacías para `tavily_api_key_%`, `activepieces_api_key_%`, `ably_api_key_%`, `pusher_app_%`, `pusher_key_%`, `pusher_secret_%`). **La única copia conocida de estos 44 valores es Canada.** (La primera sonda PostgREST a Coord dio 400 por sintaxis `like` con `%`; rehecha por Management API con `LIKE`, 201, vacía — la vía correcta queda registrada.)

**Cuentas (sufijos, 11 por grupo):** `cipher19051997`, `dereckcito` (tavily/activepieces) / `dereckcitovg16` (ably/pusher), `dieguito` / `dieguitovg16`, `franchescopalacios9`, `franrussell81`, `jaimedanielmartinez75`, `jaimepviccente`, `jaimepvicente`, `javier19051997`, `jhuarcaya938`, `tabletonephantom`.
**Matiz (SÉ por los nombres):** ably y pusher usan los sufijos `dereckcitovg16` / `dieguitovg16`, mientras tavily y activepieces usan `dereckcito` / `dieguito`. La correspondencia "misma cuenta" entre servicios es INFIERO, no SÉ — los sufijos difieren y no hay tabla que los ligue. Las dos bases `jaimepvicente` (1 C) y `jaimepviccente` (2 C) aparecen en los 4 grupos (regla de bases sin puntos).

### §4.2. Mapeo: qué secreto cubre cada variante

| Secreto (D-1) | Origen posible en Canada | Resoluble por esta vía |
|---|---|---|
| `TAVILY_API_KEY` | 11 × `tavily_api_key_<cuenta>` | **Sí, en principio** — falta elegir LA cuenta (el nombre genérico no dice cuál) y verificar que ese valor sigue válido en Tavily |
| `ACTIVEPIECES_API_KEY` | 11 × `activepieces_api_key_<cuenta>` | **Sí, en principio** — misma falta (cuenta + vigencia) |
| `ABLY_API_KEY` | 11 × `ably_api_key_<cuenta>` | **Sí, en principio** — misma falta (cuenta + vigencia) |
| `PUSHER_APP_ID` | 11 × `pusher_app_<cuenta>` | **Sí, en principio** — misma falta (cuenta + vigencia). Ojo: es un ID de app, no una clave; aun así se trata como valor, nunca se reproduce |
| `PUSHER_KEY` | **ninguna** (`pusher_key_*`: 0 filas) | **No** — no existe variante ni genérico en Canada ni en Coord |
| `PUSHER_SECRET` | **ninguna** (`pusher_secret_*`: 0 filas) | **No** — ídem |

### §4.3. Opciones exactas por secreto

**Para los 4 cubribles (`TAVILY_API_KEY`, `ACTIVEPIECES_API_KEY`, `ABLY_API_KEY`, `PUSHER_APP_ID`) — tres vías, en orden:**
1. **Elegir la variante por cuenta y probar su vigencia (lectura con manejo de valor, sin reproducirlo).** Pasos: (a) Jardinero dice qué cuenta corresponde al servicio que usan los YAML (o se infiere del uso: NO SÉ hoy cuál es); (b) un agente lee ESA variante de Canada y la prueba contra la API del proveedor (p. ej. un ping de listado) sin imprimir, guardar ni citar el valor — el veredicto que sale fuera es solo `válido/inválido` + fecha; (c) si es válida, se crea el secreto de Actions con ese valor (D-1; creación a mano en navegador, el conector no crea secretos). Si la primera variante es inválida, se prueba la siguiente (11 como máximo por servicio). **Qué exige su palabra:** (a) la elección de cuenta, (b) el manejo del valor para la prueba, (c) la creación del secreto. **Riesgo:** 11 variantes × 4 servicios son hasta 44 pruebas; cada prueba es una llamada con una credencial real — no se hace sin su palabra por variante o por lote.
2. **Re-leer del panel del proveedor con su sesión** (Tavily / Activepieces / Ably / Pusher, login Google de la cuenta dueña, por navegador). No usa las variantes; es la vía alternativa de D-2 original. **Qué exige:** su mano en navegador.
3. **Dejar el medidor en `secreto_ausente`.** El run no se tumba (manifiesto fase 5 §5); la medición de ese servicio queda degradada. **Coste:** 0.

**Para los 2 no cubribles (`PUSHER_KEY`, `PUSHER_SECRET`) — dos vías:**
1. **Panel de Pusher con su sesión** (única vía conocida): leer `key` y `secret` de la app Pusher que corresponda (la app es la de `pusher_app_<cuenta>` — misma cuenta que la vía 1 de `PUSHER_APP_ID`, si se resuelve). **Qué exige:** su mano en navegador.
2. **Declarar que no se resuelve por esta vía y quitar el medidor Pusher de los YAML** (o dejarlo en `secreto_ausente` para siempre). Quitarlo es una edición de los YAML finales (A-1) — **qué exige su palabra:** la edición + el despliegue por navegador. Dejarlo en `secreto_ausente` no exige nada (es el estado actual).

**Consecuencia si no se hace nada:** los 6 secretos siguen sin origen (D-1: 6 con origen, 7 sin él — los 6 D-2 + `DRIVE_SA_KEY`); los YAML no corren completos aunque se desplieguen (A-1); la medición semanal/mensual corre degradada con 4 medidores en `secreto_ausente` (Tavily, Activepieces, Ably, Pusher) o, si se resuelven los 4 cubribles, solo Pusher queda degradado.

## §5. NO SÉ nuevos y observaciones (con dónde se buscó)

1. **Coord `relay_config` 1.324 a las 17:51Z vs 1.358 a las ~16:01Z (fase 7, persistencia).** −34 filas, causa NO SÉ. No hay snapshot de nombres de las 16:01Z con el que hacer diff (la persistencia verificó 10/10 punteros por read-back, no una lista completa). La serie ya era inestable en fase 7 (1.144 → 1.334 → 916 → 992 → 1.106 → 1.144 → 1.156 → 1.157 → 1.233). Vía: snapshot completo de nombres + diff contra el snapshot de fase 7 (`fase7_coord_relay_nombres_2026-12-10.json`, 1.106 nombres, 15:04Z).
2. **Tiempo hasta el 95% de disco de Canada.** NO SÉ: el lote 18:30Z dirimió la rama R en filas (los lotes repiten ~2.034/6 h), pero las dos ventanas de crecimiento de DB medidas discrepan en un orden de magnitud (+2,98 MB en 2 h 15 min sin lote vs +0,5 MB en 46 min con lote). Lo dirimiría una segunda medición de `pg_database_size` + WAL en 24 h.
3. **% de disco del panel y Disk IO Balance de Canada.** NO SÉ (solo panel con sesión de dereckcito; Management API no los expone).
4. **Composición del crecimiento de DB (+2,98 MB en 2 h 15 min).** NO SÉ (corpus +24, gossip +468, relay +38 no explican 3 MB por tamaño de fila).
5. **Autor de las 38 escrituras de `relay_config` en Canada en la ventana** (3.195 → 3.233). NO SÉ (la tabla tiene solo `clave, valor, ts`; sin `updated_at`).
6. **Autor de los 153 `heartbeat_sustrato`/post-retorno.** NO SÉ más allá de `origen='postgres'` (genérico). 18/h no es la cadencia del job 2 (2/h).
7. **Escritores exactos por fila de `hipotesis` y de las 13 filas `fuente='hipotesis_activa'`.** Candidatos por mención en comando: jobs 93, 187, 208. Atribución por fila NO SÉ.
8. **Si `canada_anon` puede leer `corpus_busqueda` por PostgREST** (para incluir su conteo en el muestreo A-12/2). NO SÉ (no probado; fase 7 leyó corpus solo por Management API).
9. **Comportamiento del job 208 ante `unique_violation`** (para la variante DUP-2b). NO SÉ (comando de 1.027 caracteres, no volcado por higiene).
10. **Qué cuenta corresponde a cada uno de los 6 secretos genéricos.** NO SÉ (el nombre genérico no dice la cuenta; los sufijos `vg16` difieren entre servicios).
11. **Vigencia de las 44 variantes** (¿siguen válidas en Tavily/Activepieces/Ably/Pusher?). NO SÉ (probarlas exige manejar el valor; no autorizado en esta fase).

## §6. Higiene y trazabilidad

- Escaneo de los brutos de esta fase (`grep -c` sobre `fase8_*.json` y `*.py`): 0 fragmentos JWT (`eyJ`), 0 `sbp_`, 0 tokens Telegram, 0 `sk-/ghp-/gsk-/AIza/xoxb/AKIA`. Los brutos contienen solo nombres de claves, conteos, md5, códigos HTTP, fechas y booleanos. (La cadena literal `eyJ` aparece solo en el código de los scripts como prefijo de forma, igual que en fase 7.)
- La sonda principal guardó `canada_fn_corpus_poda` sin md5 por la anomalía del §0; el re-chequeo en `fase8_sonda_complemento_2026-12-10.json` (`poda_v1`, `poda_v2`) lo cierra con md5 `35fbc8…` idéntico a fase 7.
- Horas (UTC): sonda principal 17:50:10–17:52:59Z; complementos 17:53–18:03Z; lote 18:30Z medido 18:37Z y verificado 18:40Z. Todas las cifras SÉ llevan su hora en su sección.
- **Nada ejecutado:** cero escrituras en MIU vivo (ni Coord ni Canada), cero despliegues, cero pausas, cero borrados. Solo lectura + borradores.

ρ(x) > 0. Zvvvvv.
