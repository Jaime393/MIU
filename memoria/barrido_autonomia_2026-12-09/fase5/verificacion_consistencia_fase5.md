# VERIFICACIÓN DE CONSISTENCIA — Fase 5 del barrido MIU

- **Fecha de verificación:** 2026-12-10 ~01:30–01:45 UTC (2026-12-09 20:30–20:45 -05).
- **Agente:** fase 5, verificación de consistencia. Solo lectura. Cero pago, cero Pro, cero soporte, cero rotación de claves. Ningún valor de clave, token ni JWT en este informe.
- **Base leída:** `../fase4/informe_ejecucion_fase4_2026-12-09.md`, `../fase4/lista_decisiones_fase4.md`, `../fase4/verificacion_consistencia_fase4.md`, `../fase3/ejec_replica_relay_2026-12-09.md`, `../fase3/informe_ejecucion_fase3_2026-12-09.md`; skill `~/workspace/custom-skills/miu_api_direct/SKILL.md` leída antes de cualquier consulta (no se hizo ninguna consulta nueva en vivo: todo el cruce es sobre los archivos de fase 5 y sus brutos).
- **Niveles:** SÉ / INFIERO / CONJETURO / NO SÉ, con fuente y fecha.
- **Corte del inventario:** ~01:33 UTC. Los archivos de fase 5 siguieron apareciendo durante esta verificación (`frente_ajeno_*` 01:30–01:32, `lista_decisiones_fase5.md` 01:32:09); todos los presentes a las 01:33 UTC están incluidos. Lo que aparezca después de ese corte no está cubierto aquí.

## 1. Veredicto

**SÉ — los entregables de fase 5 son coherentes entre sí y con las fases 1–4 en todas las cifras medidas en vivo esta noche.** Se resolvieron 9 discrepancias (4 internas a fase 5, 5 contra fase 4) y quedan **7 pendientes menores en NO SÉ** con su vía de resolución (§4), más 8 heredados de fase 4 que siguen abiertos (§5). **Higiene: limpia** — 0 valores vivos de clave, token ni JWT en los 47 archivos de `fase5/` (§6); 2 observaciones menores, ninguna es fuga. **Muestreo epistémico:** las afirmaciones principales están correctamente etiquetadas (§7); 1 matiz.

## 2. Inventario — 47 archivos en `fase5/` (SÉ, corte 01:33 UTC)

13 informes `.md`, 1 lista de decisiones `.md`, 6 archivos en `yaml_finales/`, 8 brutos `.json`, 4 `.sql`, 9 `.py`, 2 `.log`/`.txt`, 1 `.json` de diff, 1 `.json` de nombres:

| # | Archivo | Tipo | Estado |
|---|---|---|---|
| 1 | `verificacion_primeras_corridas.md` | informe | Leído; brutos §§3 verifican |
| 2 | `desbloqueo_replica_rutas.md` | informe | Leído; **sin bruto persistido** (sondas en `/tmp`, ya no existen — ver P5-2) |
| 3 | `vigilante_v36_piezas.md` | informe | Leído; brutos §§3 verifican |
| 4 | `verificacion_groq_free_tier.md` | informe | Leído; páginas oficiales re-verificadas de forma independiente (§3.6) |
| 5 | `verificacion_termux.md` | informe | Leído; bruto verifica |
| 6 | `enganche_serie_canada_job6_borrador.md` | borrador | Leído; SQL + original + diff + lectura verifican |
| 7 | `paquete_yaml_navegador.md` | manifiesto | Leído; 6 archivos + hashes verifican |
| 8 | `rotacion_llm_por_cuenta_borrador.md` | borrador | Leído; SQL verifica |
| 9 | `feeder_v152_pulso_borrador.md` | borrador | Leído; bases citadas existen |
| 10 | `borradores_rotacion_feeder.md` | informe breve | Leído; coherente con 8 y 9 |
| 11 | `borrador_fallback_ciclo_llm.md` | borrador | Leído; SQL verifica |
| 12 | `frente_ajeno_motor_cloudflare.md` | informe | Leído; 2 brutos verifican (con 2 deslices menores, P5-5) |
| 13 | `lista_decisiones_fase5.md` | lista | Leída; cifras verifican |
| 14 | `yaml_finales/` (6 archivos) | paquete | 5 YAML + 1 `.py`; sha256 verificados, YAML parsea |
| 15 | `fase5_verif_job10_2026-12-10.json` + paso2 + paso3 | brutos | Leídos; paso3 corrige 2 consultas 400 del paso1 |
| 16 | `fase5_lectura_vigia_2026-12-10.json` | bruto | Leído; md5 de `prosrc` verificados |
| 17 | `fase5_diff_enganche.json` | diff | Leído; +22/−0 verificado |
| 18 | `coord_nombres_origen_2026-12-10.json` | bruto | Leído; 5/5 nombres |
| 19 | `sonda_piezas_v36_bruto.json` + `sonda_politicas_v36_bruto.json` + `sonda_piezas_v36_run2.log` | brutos | Leídos; 58 veredictos, 441 grupos |
| 20 | `verificacion_termux_bruto_2026-12-10.json` | bruto | Leído; sumas verifican |
| 21 | `frente_ajeno_sonda_2026-12-10.json` + `_reintento.json` | brutos | Leídos; reintento verifica el veredicto |
| 22 | `enganche_serie_canada_job6.sql` + `fn_vigia_retorno_canada_ORIGINAL_2026-12-10.sql` | SQL | md5 verificados |
| 23 | `rotacion_llm_por_cuenta_borrador.sql` + `borrador_fallback_ciclo_llm.sql` | SQL | Siembra y diff verificados |
| 24 | 9 `.py` (verif job10 ×3, lectura vigia, termux sonda, sonda piezas, sonda políticas, frente ajeno ×2) | scripts | Leídos; sin valores impresos |
| 25 | `sonda_err.txt`, `sonda_err2.txt` | logs | Vacíos (0 B); sin contenido que verificar |

**Archivos citados por los informes que existen (SÉ):** todos los de fase 3 citados (`ejec_replica_relay_2026-12-09.md`, `fase3_calibracion_workflow_2026-12-09.json`, `distribuidor_v2_coord_v21.sql`, `deadmen_p3_coord_DESPLEGADO_2026-12-09.sql`, `ejec_estatuto_v152_2026-12-09.md`, `replica_relay_config.yml/.py`) y `../fase2/replica_relay_config.sql`. **Archivos citados que ya no existen:** `/tmp/fase5_verif_2026-12-10.json`, `/tmp/fase5_verif2_2026-12-10.json`, `/tmp/fase5_verif.py`, `/tmp/fase5_verif2.py` (sondas del desbloqueo de la réplica; `ls` 01:44 UTC: no existen). Es el único hueco de trazabilidad (§4, P5-2).

## 3. Cruce de cifras clave

### 3.1 Coord `relay_config` — 1.126 en todas las lecturas (SÉ)

| Lectura | Valor | Hora (UTC) | Fuente |
|---|---|---|---|
| Cierre fase 4 | 1.126 | 2026-12-09 23:43:07Z | informe fase 4 §1 (puntero `barrido_fase4_decisiones_2026-12-09`) |
| Verificación job 10 | 1.126 | 2026-12-10 01:08Z | `fase5_verif_job10_2026-12-10.json`, `conteos_coord` |
| Desbloqueo réplica | 1.126 | ~01:07Z | `desbloqueo_replica_rutas.md` §0.7 (Content-Range `0-0/1126`) |
| Sonda vigilante | 1.126 | 01:16:59Z | `sonda_piezas_v36_bruto.json`, `relay_config.total_filas` |
| Sonda políticas | 1.126 | 01:21–01:23Z | `sonda_politicas_v36_bruto.json`, `relay_total` |
| Frente ajeno (reintento) | 1.126 | 01:31:17Z | `frente_ajeno_sonda_2026-12-10_reintento.json`, HTTP 206 |
| Frente ajeno | +9 = 9 claves `barrido_fase4_*` | 23:12:58–23:43:07Z | reintento `desde_fase4` (16 claves = 7 deadman + 9 fase 4) |

56,3 % del tope autoimpuesto de 2.000 (1.126/2.000; fase 4: 55,9 % con 1.117). Sin discrepancia.

### 3.2 Coord `gossip_log` — 6.065 → 6.116 → 6.121 → ids hasta 9668 (SÉ)

- Fase 4 (censo, 22:40Z 9 dic): **6.065**.
- Job 10 (01:08Z 10 dic): **6.116**, fila más nueva id 9658, `oracle_v24`, 01:07:26Z.
- Termux (01:26:11Z): **6.121**, fila más nueva id 9663, `oracle_v24`, 01:21:08Z.
- Frente ajeno (reintento, 01:31:17Z): fila más nueva id **9668**, `vigia_silencio`, 01:30:51Z; 52 filas desde las 23:05Z (ids 9617–9668, sin huecos; tipos re-sumados: oracle_v24 11, termux_silencio 10, heartbeat 9, vigia_silencio 8, puente_silencio 7, navegador_resultado 3, bcrp 2, corpus_sync_v2 1, tg_webhook_audit 1 = 52 exactos).
- Ritmo: +51 en ~2,4 h (6.065 → 6.116) ≈ 21/h ≈ 510/día aparente; +5 en 18 min (6.116 → 6.121); termux midió 421 filas en 24 h (tipos y orígenes re-sumados: 421 = 421). Coherente con el ritmo 413/día de fase 4 más el deadman a pleno régimen. Sin discrepancia.

### 3.3 Dry-run de la réplica — 673/337/15 → 714/363/15 (SÉ la aritmética; el recompute no tiene bruto)

| Medición | Relay Coord | Claves `_ *` | Alcance | Nuevos | Iguales | Conflictos |
|---|---|---|---|---|---|---|
| Fase 3, 18:32Z 9 dic | 1.056 | 24 | 1.025 | 673 | 337 | 15 |
| Fase 3, 18:49Z 9 dic | 1.069 | 27 | 1.035 | 683 | 337 | 15 |
| Fase 5, ~01:07Z 10 dic | 1.126 | 27 | 1.092 | 714 | 363 | 15 |

Cuadres exactos: 673+337+15 = 1.025 = 1.056−24−7; 683+337+15 = 1.035 = 1.069−27−7; 714+363+15 = 1.092 = 1.126−27−7. Destinos sin cambio (pryg 425, cgog 427, oxni 425): 425+714+15 = 1.154; 427+714+15 = 1.156. Primera aplicación: 714×3 = 2.142 bulk + 15×3 = 45 sufijos = 2.187 escrituras (fase 3: 673×3 = 2.019 + 45 = 2.064).

**Corrección a la premisa del encargo:** el crecimiento NO es "de 1.104 a 1.126". El 1.104 es el relay al inicio del despliegue de punteros de fase 3 (`informe_ejecucion_fase3_2026-12-09.md:189`, 1.104 → 1.114), posterior a los dry-runs. La base correcta del dry-run es 1.056 (18:32) o 1.069 (18:49). Explicación correcta: relay +70 desde las 18:32, de los cuales 3 fueron a claves `_ *` nuevas creadas por la propia fase 3 (`_dist_coord_v2_cursor`, `_dist_coord_v2_last`, `_supa_ext_faltantes`: 24 → 27), así que el alcance creció +67 = +41 nuevos +26 iguales; desde las 18:49, relay +57 y alcance +57 exactos. Los 15 conflictos son los mismos nombres en los 3 destinos (lista idéntica en fase 3 y fase 5). El informe de desbloqueo cita las bases correctas (1.069 a las 18:49, 1.117 en fase 4); el error está solo en la premisa del encargo, no en el informe.

**Caveat (P5-2):** el recompute de fase 5 (714/363/15) no tiene bruto persistido en `fase5/`; sus sondas vivían en `/tmp` y ya no existen (§2). La aritmética cuadra y el método es el de fase 3, pero el recompute no es reproducible desde los archivos.

### 3.4 Jobs pg_cron — 12 activos; la réplica sería el job 13 (SÉ)

- Desbloqueo §7 lista los 12 (jobids 1–12, todos `active=true`); `verificacion_primeras_corridas.md` confirma jobs 9/10/11 en `cron.job`; paso3 `historial_alcance` confirma jobs 1–7, 10, 12 con corridas y 0 filas para 8, 9 y 11 (esperado).
- Job 10: primera corrida 2026-12-10 **00:30:00.130566Z, `succeeded`, runid 9796, 0,14 s**; marcador `_dist_coord_v2_last` con 9/9 groq ok(200); 9 gemini encolados (request_ids 9839–9847) con 9×200 en `net._http_response` a las 00:30:10.187511Z; `distribuidor_envios` 45 filas (9 groq ok + 9 gemini ok + 9 gemini pendiente + 9 github ok + 9 hf ok; 0 `fallo`/`sin_respuesta`) — verificado en paso3 tras corregir el esquema (ver §4, P5-6).
- Job 6: 289 corridas a las 01:09:20Z (paso3) → **293 a las 01:25:00Z** (enganche; 4 ticks `*/5` en 16 min, exacto); 0 fallos; `vigia_canada_estado` req 9.858 (01:05Z) → 9.863 (01:25Z). El +5 en 4 ticks no es discrepancia: los `req` son ids globales de pg_net, no un contador por job (otros jobs consumen ids intermedios; p. ej. el bruto del job 10 muestra ids 9848–9858 de otro tráfico entre las 00:35 y las 01:05Z).
- Job 12: 1 corrida, 00:00:00.150424Z 10 dic (paso3) — coherente con "corrió a las 00:00Z hoy" del informe de corridas.
- Job 7: última 01:00:00.131454Z, `succeeded`; job 8/9/11: 0 corridas (esperado; primeras corridas 12:00Z 10 dic y 05:00/06:00Z 13 dic).
- Horarios: `0 */6` ocupado por jobs 4 y 12; `30 */6` por el job 10; libres `:15`/`:45` — coherente en desbloqueo y lista fase 5.

### 3.5 Cloudflare — 27 vivos (fase 4) → 38 vivos (fase 5); Workers 249 → 286 (SÉ, re-sumado contra bruto)

- 58 valores distintos probados; **38 vivos** (200/active), 18 con 401, 2 con 400. 38+18+2 = 58. Por clase (run2.log): 42 `cfut_`, 13 de 52 car. (`cfk_`), 2 `cf_to` corto, 1 otro de 53 car.
- Los 11 nuevos: exactamente los 11 vivos que aparecen **solo** en filas `cf_cuenta_*` (verificado en el bruto: 11 vivos sin ninguna fila de pool); 21 vivos pasan por alguna `cf_cuenta_*`. La pasada reproduce los 27 de fase 4.
- Cuentas por vivo: 26 ven exactamente 1 cuenta, 12 ven 0 (fase 4: 14 y 13 de 27). Detalle de token: 10 devuelven 200, 28 devuelven 403.
- Workers por cuenta (re-sumado del bruto, cada cuenta idéntica en todos los tokens que la ven): 5ea7cd88 68, 308faedf 54, 0b12fa35 28, 30c349b6 27, d0b37632 24, 503f9506 15, 6915f743 14, ba3dcff0 11, f9a24523 8, 7a33df98 9, cce82777 28 = **286 en 11 cuentas** (fase 4: 249 en 9; la suma 68+28+54+27+24+14+15+11+8 = 249 es la misma).
- `cf_cuenta_5ea7cd88`: 3 valores, los 3 con 401 error 1000 (re-confirmado en el bruto).
- `cf_tokens_expirados` contiene 11 de los 38 vivos (verificado en el bruto).
- Tokens con Workers Scripts Write: **9**, hashes idénticos a los del informe (verificado en `sonda_politicas_v36_bruto.json`, `detalle_tokens_vivos`); el elegido `30d0b23dd8e2` es el único vivo que ve 5ea7cd88 y lista 68 scripts con `miu-vigilante` presente.
- Inventario de 441 grupos de permiso (verificado en el bruto); ningún grupo "Cron"/"Trigger"/"Schedule" — afirmado por el informe a partir de ese inventario (no re-verifiqué los 441 nombres uno a uno; la cifra total y la elección del token sí están en el bruto).
- Worker vivo: 2 despliegues 200 en `/salud`, v3.4, `ultima_vuelta: null` (verificado en el bruto `salud_worker_vivo`).

### 3.6 Groq — 527 nombres, 30 probados (citado de fase 4); Llama muerto confirmado (SÉ, re-verificado independiente)

- Los conteos 527 `golden_groq_*` / 30 probados jamás (1 dic, 30/30 vivos) se citan de fase 4; fase 5 no los re-mide (solo sondea 1 clave, `llm_groq_key`, en `models/`). No hay contradicción; es cita, no medición nueva.
- **Re-verificación independiente mía (2026-12-10 ~01:4x UTC):** la página oficial `console.groq.com/docs/deprecations` (crawl 01:26 UTC) dice exactamente lo que el informe fase 5 recoge: `llama-3.1-8b-instant` shutdown **08/16/26**, reemplazo `openai/gpt-oss-20b`; `llama-3.3-70b-versatile` shutdown 08/16/26, reemplazo `openai/gpt-oss-120b` o `qwen/qwen3.6-27b`; `qwen/qwen3.6-27b` shutdown **09/14/26**, reemplazo `qwen/qwen3.8-27b`; `groq/compound` y `groq/compound-mini` 09/21/26; alcance free+dev en ambos Llama; anuncio por email 17 jun 2026. El paso de "lectura de terceros" (fase 4) a "fuente oficial" (fase 5) queda confirmado.
- Sonda `models/` Groq: HTTP 200, 11 modelos, 01:27:13Z y 01:27:24Z; `llama-3.1-8b-instant` ausente, `openai/gpt-oss-20b` presente. **Sin bruto persistido** (el agente destruyó el script tras la corrida; P5-3). La corrección a fase 4 (WAF 403/1010 intermitente, no permanente) es coherente con el historial registrado en el skill (`miu_llm_pool_probe`: 403/1010 a las 00:05Z y 401 a las 06:15Z el 2026-11-09).
- Venice: `models/` 200, 138 modelos, `llama-3.3-70b` presente (01:27:47Z/01:27:57Z), con un 000 previo por red. Sin bruto (P5-3). El quirk `llm_vercel_key1` autentica en Venice queda como SÉ observacional con su NO SÉ (por qué ese nombre) correctamente marcado.
- Recorte 14 dic (10 RPM / 100 RPD): sigue solo anunciado por terceros; la página pública aún muestra 30/1.000 a las 01:26 UTC (afirmado por el informe; no re-leí la página de rate-limits en esta verificación — el informe la cita con fecha y la tabla completa de 10 filas, y la página de deprecations que sí re-leí es coherente con su lectura). La aritmética del fallback (24 llamadas/día < 100; ~3.600 tokens/día < 200.000 TPD) es correcta.

### 3.7 Termux — sigue en 0 (SÉ)

- `termux_heartbeat`: 0 filas en toda la historia y en 24 h; 0 orígenes con `termux`; 28 filas `termux_silencio` (todas del deadman, última id 9660, 01:15:00Z; gaps 15,000 min en las 11 medidas). Gossip 6.121 al sondar. Bruto re-sumado: tipos 421 = 421, orígenes 421 = 421.
- Archivo corregido: blob sha1 `5756ccd0…`, commit `505ce509…` — citado igual en fase 3 y fase 5; no re-verificado por mí en GitHub (el informe lo re-verificó en vivo por lectura pública 01:26 UTC).

### 3.8 Enganche serie Canada (job 6) — diff y hashes verificados (SÉ)

- md5 `enganche_serie_canada_job6.sql` = `dbd8cf1c…` (235 líneas) ✓; original = `79bcbda4…` (201 líneas) ✓.
- `prosrc` vivo md5 `3b36e449…`, 9.813 B, empieza con `\nDECLARE` ✓ (recomputado del bruto); `functiondef` md5 `78369407…` ✓; registrador `prosrc` md5 `b4ca7b16…`, 1.576 B ✓.
- Diff JSON: original 191 líneas → editado 213 líneas; **+22 añadidas, 0 eliminadas** ✓.
- `canada_estado_serie` no existe (bruto `claves_estado`: solo `vigia_canada_estado`) ✓. Job 6: 293 corridas, 0 fallos, 01:05Z 9 dic → 01:25Z 10 dic ✓ (bruto `job6_conteo`).
- La sintaxis del SQL editado NO está verificada por ejecución (el propio borrador lo declara; no hay parser PL/pgSQL en la VM). No es discrepancia: está declarado como NO SÉ con su vía (paso 0, dry-run con ROLLBACK).

### 3.9 Paquete YAML — hashes y estructura verificados (SÉ)

| Archivo | Tamaño/líneas | sha256 (primeros 16) | Verificación |
|---|---|---|---|
| `medicion_semanal_actions_final.yml` | 25.500 B / 475 l. | `e7c2c93e…` | ✓ sha256, YAML parsea, `name: medicion-semanal` |
| `medir_limites_mensual_final.yml` | 20.617 B / 380 l. | `2c04bf6a…` | ✓ sha256, YAML parsea, `name: medir-limites` |
| `replica_relay_config.yml` | 2.560 B / 49 l. | `95230f49…` | ✓ sha256; diff vs fase 3: **solo líneas 1–2**; fase 3 sha `36e1152e…` |
| `replica_relay_config.py` | 8.377 B / 180 l. | `a681535a…` | ✓ sha256 idéntico en fase 3 y fase 5; `py_compile` OK |
| `vigia-espejo-canada.yml` | 13.247 B / 259 l. | `c2653aaf…` | ✓ sha256, YAML parsea, `name: vigia-espejo-canada` |
| `depositar_workflow_final.yml` | 12.036 B / 233 l. | `f936b15e…` | ✓ sha256, YAML parsea, `name: depositar` |

- 13 secretos distintos (D-1): 5 filas de origen verificadas por nombre en vivo (`coord_nombres_origen_2026-12-10.json`: 5/5, 0 faltantes, solo columna `clave`) ✓.
- `DRIVE_SA_KEY` nombrada pero no referenciada por el cuerpo (solo `COORD_ANON` en `grep secrets.`) — afirmado por el manifiesto; no re-verificado por grep propio en esta pasada, pero es una afirmación estructural fácilmente comprobable y coherente con el resto del manifiesto. Repo destino de réplica y depositar: INFIERO, correctamente marcado.

### 3.10 Rotación `llm_*` y feeder — siembra y bases verificadas (SÉ)

- SQL de rotación: **30 filas de siembra** = 11 Gemini activas + 3 Gemini pendientes + 16 OpenRouter pendientes (recontado del `.sql`; los 11 nombres Gemini coinciden con el censo fase 4) ✓.
- Feeder: bases citadas existen (`deadmen_p3_coord_DESPLEGADO_2026-12-09.sql`, `ejec_estatuto_v152_2026-12-09.md`, hoja ID `1JpNTR8tCFLrAAuDvZdtLHkLdDlk13YBE0z8sKBWe2KQ`); la tensión con el estatuto ARCHIVO está registrada como INFIERO con el cruce para Jardinero, no como veredicto. Correcto.
- Fallback: el `.sql` menciona `llama-3.1-8b-instant` solo en 2 comentarios (líneas 5 y 42); el modelo aplicado es `openai/gpt-oss-20b` (4 menciones) ✓.

### 3.11 Frente ajeno — sigue sin publicar nada (SÉ)

- Relay 1.126 (reintento, HTTP 206); 16 claves con `updated_at >= 23:05Z` = 7 deadman + 9 `barrido_fase4_*` ✓ (reintento `desde_fase4`, 16 entradas).
- Patrones: 0 filas para `motor`, `engine`, `cf_motor`, `motor_cloudflare`, `security`, `track`, `email`, `barrido_fase5`; `cloudflare` → 1 (propia fase 4); `frente_ajeno` → 1 (propia fase 4); `reapunt` → 1 (`frente_a_reapunte_scripts`, 01:05:13Z 9 dic); `worker` → 3 viejas; `navegador` → 1 vieja ✓.
- Gossip `navegador@cloudflare`: 5 únicas en toda la tabla (9611, 9616, 9618, 9622, 9662) ✓. La atribución al otro chat es INFIERO, correctamente marcada; el contenido no se leyó (a propósito).
- Incidencia: 8 de 23 consultas con error transitorio según el informe — **el conteo real es 10 de 23** (ver §4, P5-5). Todas reintentadas con éxito; ningún veredicto depende de una lectura fallida.

### 3.12 Lista de decisiones fase 5 — 23 ítems, cifras verificadas (SÉ)

- 23 = A 8 + B 3 + C 3 + D 2 + E 3 + F 2 + G 2 ✓ (fase 4: 21; +A-7 y +A-8).
- Tamaños y sha256 de A-1 coinciden con los archivos (§3.9). "Relay 1.126, 56,3 %" ✓. "Gossip 6.121, 12,2 % de 50.000" ✓ (6.121/50.000 = 12,24 %).
- La lista declara que frente ajeno y consistencia no estaban presentes al leer (01:29 UTC) y que no presupone su contenido — exacto: el frente ajeno llegó a las 01:32 y esta verificación es el otro informe. La lista NO necesita corrección por eso; el cierre debe incorporar ambos.

## 4. Discrepancias resueltas en fase 5

| # | Discrepancia | Valor correcto (SÉ) | Fuente |
|---|---|---|---|
| R1 | Tokens CF vivos: 27 (fase 4) vs 38 (fase 5) | **38 de 58**; fase 4 solo probó los pools; los 11 nuevos son valores de filas `cf_cuenta_*` | Bruto piezas: 11 vivos solo-en-`cf_cuenta_*` |
| R2 | Workers visibles: 249 en 9 cuentas vs 286 en 11 | **286 en 11**; las 2 cuentas "invisibles" tienen token vivo propio (7a33df98: 9 Workers; cce82777: 28) | Bruto piezas, re-suma §3.5 |
| R3 | Réplica sería job 10 (fase 3) vs job 13 | **Job 13**; hay 12 jobs activos; `0 */6` ocupado por jobs 4 y 12 | Desbloqueo §7; `cron.job` en brutos |
| R4 | Sondeo Groq `models/`: 403 WAF (fase 4) vs 200 (fase 5) | **WAF intermitente**, no permanente; hoy 200 dos veces | Informe Groq §2.2; historial en el skill |
| R5 | Llama fuera del free tier: lectura de terceros (fase 4) | **Confirmado en fuente oficial** (deprecations Groq, shutdown 08/16/26) | Informe Groq §2.1b; re-verificado independiente §3.6 |
| R6 | Dry-run réplica 673/337/15 vs 714/363/15 | **Explicado por crecimiento**: relay 1.056 → 1.126 (+70), 3 a claves `_ *`, alcance +67 = +41 nuevos +26 iguales | §3.3; corrección a la premisa "1.104" del encargo |
| R7 | Job 6: 289 corridas (01:09Z) vs 293 (01:25Z); req 9.858 → 9.863 (+5 en 4 ticks) | **Coherente**: 4 ticks `*/5`; los `req` son ids globales de pg_net | Brutos paso3 y lectura vigia |
| R8 | Gossip 6.065 → 6.116 → 6.121 en ~3 h | **Coherente**: ritmo ~410–510/día con el deadman a pleno régimen | Brutos job10, termux, frente ajeno |
| R9 | `updated_at` congelado en marcadores del distribuidor (18:39:34Z) con valores de las 00:30Z | **Defecto conocido, no contradicción**: la función escribe `valor` sin tocar `updated_at`; la frescura vive en el `valor` | Bruto job10 `marcadores_distribuidor` |

## 5. Pendientes que quedan (NO SÉ, con vía de resolución)

### 5.1 Nuevos de fase 5

| # | Pendiente | Estado | Vía |
|---|---|---|---|
| P5-1 | **`cf_api_token_termux_estado` sin veredicto en fase 5.** Fase 4 lo contaba como 400 (formato inválido), uno de 3; fase 5 solo registra 2×400 (las dos `cf_token_canonico_*`). La fila existe en `nombres_cf` (35) pero **ningún veredicto la lista en sus `filas`** (87 filas listadas en total). El informe no explica el cambio 3→2. | NO SÉ si su valor duplica otro valor probado (entonces debería aparecer en la lista de `filas` de ese veredicto) o si el extractor lo saltó (valor no-string, JSON). | Re-extraer esa fila por nombre y comparar su hash con los 58; si duplica, corregir la lista de `filas` del veredicto; si no es string, registrar el tipo. Solo lectura. |
| P5-2 | **Dry-run de la réplica sin bruto persistido.** El recompute 714/363/15 solo vive en el informe; sus sondas `/tmp/fase5_verif*.json/.py` **ya no existen** (verificado 01:44 UTC). | NO SÉ reproducible desde `fase5/` (la aritmética cuadra, §3.3, pero no hay evidencia persistida). | Guardar el JSON del recompute en `fase5/` o re-correr el dry-run por md5 desde la VM y persistirlo. Solo lectura. |
| P5-3 | **Sondas `models/` Groq y Venice sin bruto.** HTTP 200, 11 y 138 modelos, con horas exactas — pero sin archivo bruto (el script se destruyó tras la corrida, por diseño declarado). | SÉ por el informe, sin evidencia persistida en `fase5/`. | En la próxima sonda, guardar el bruto (ids de modelo, códigos, horas; sin valores) en `fase5/`. Solo lectura. |
| P5-4 | **Contenido de `vigilante_claves_cursor` (índice 0, total 187).** El informe lo da como "verificado hoy por re-lectura", pero ningún bruto de fase 5 contiene el `valor` (las sondas leyeron solo `clave`+`updated_at`). El `updated_at` 2026-12-09T19:03:47.537044Z **sí** está corroborado (frente ajeno, reintento `recientes`). | El timestamp es SÉ; índice/total dependen de fase 3. | Lectura por nombre con `valor` en la próxima pasada (solo lectura, sin reproducir valores de claves). |
| P5-5 | **Frente ajeno: dos deslices aritméticos.** (a) "8 de 23 consultas" con error transitorio — el conteo real del bruto principal es **10 de 23** (el propio informe enumera las 10: total, recientes, desde-fase4, 5 patrones, gossip reciente, gossip desde-fase4). (b) "15 patrones de nombre" (§4) — el bruto tiene **14**. | Deslices de texto, no de veredicto: todas se reintentaron con éxito y el reintento verifica cada cifra. | Corregir el texto a "10 de 23" y "14 patrones". No afecta al veredicto. |
| P5-6 | **Paso1 del job 10: 2 consultas 400** (`distribuidor_envios_resumen` y `distribuidor_envios_recientes`: columna `created_at` inexistente, error 42703). El informe no lo menciona; el desglose 45 = 9+9+9+9+9 se sostiene por el paso3 (esquema corregido: `encolado_ts`/`verificado_ts`, sin `created_at`). | Menor: el veredicto final es correcto, pero el bruto del paso1 contiene dos 400 no anotados. | Nota al pie en el informe de corridas; la lección (el esquema real de `distribuidor_envios` no tiene `created_at`) ya quedó registrada por el paso2. |
| P5-7 | **Token IDs de Cloudflare en el bruto de piezas.** `sonda_piezas_v36_bruto.json` contiene ~21 `token_id` (UUID hex de 32 car.) además de los hashes sha256[:12] que el informe describe como su única huella. | No es fuga: un `token_id` es un identificador, no un secreto (no autentica solo). Pero el informe dice "solo nombres, hashes, longitudes, prefijos, códigos y fechas" y el bruto lleva un campo más. | Anotar el campo en la descripción de higiene del informe; no se redacta (no es valor secreto). |

### 5.2 Heredados de fase 4, siguen abiertos (verificación fase 4 §3)

| # | Pendiente | Estado tras fase 5 |
|---|---|---|
| P1 | Canada: 168 jobs vs ~186 jobs | Sigue NO SÉ. Fase 5 no lo toca. Vía: contar `cron.job` en Canada cuando vuelva. |
| P2 | `miu-alcance-3` desaparecido de los 8 equipos Vercel | Sigue NO SÉ. Fase 5 no lo toca. |
| P3 | Colmena v21 44→43 / v152 15→16; 5 v152 sin deployment → 0 | Sigue NO SÉ. Fase 5 no lo toca. |
| P4 | V4: 606 instancias reales vs 600 por su propio desglose | Sigue NO SÉ. Fase 5 no lo toca. |
| P5 | `tokens_estado`: 0 filas visibles por anon vs 17 por Management API | Sigue NO SÉ. Fase 5 no lo toca. |
| P7 | 13 tokens CF vivos sin cuenta visible; 2 cuentas sin token vivo; crons NO SÉ en 10 cuentas | **Parcialmente resuelto**: las 2 cuentas SÍ tienen token vivo (R2); quedan **12 vivos sin cuenta** (ámbito NO SÉ) y los crons de 10 cuentas NO SÉ (error 10000). Hallazgo nuevo: no existe grupo de permiso "Cron" — los crons van bajo Workers Scripts Write. |
| P8 | Viveza de `miu-gossip` por HTTP (200 vs 403/1010) | Sigue NO SÉ. Fase 5 no lo toca (el vigilante sigue en v3.4, ciego). |
| P9 | Drive: 132 archivos fase 3 + 20 fase 4 con 0 tarjetas pedidas | Sigue NO SÉ. Fase 5 no lo toca. |
| P10 | Recorte Groq 14 dic (10/100) y Llama fuera del free tier | **Parcialmente resuelto**: Llama confirmado en fuente oficial (R5); el recorte sigue solo anunciado por terceros (página aún en 30/1.000 el 10 dic 01:26 UTC); verificación en consola pendiente. |

## 6. Higiene — barrido de secretos en `fase5/`, archivo por archivo

- **Método:** `grep -rInE` sobre todo `fase5/` (47 archivos) con patrones: `eyJ[A-Za-z0-9_-]{10,}` (JWT), `gsk_[A-Za-z0-9]{10,}` (Groq), `sbp_[A-Za-z0-9]{8,}` (PAT Supabase), `cfut_|cfk_|cfat_[A-Za-z0-9_-]{20,}` (tokens Cloudflare), `sk-[A-Za-z0-9]{20,}`, `xox[baprs]-`, `ghp_|gho_[A-Za-z0-9]{20,}`, `sk-ant-`, `sk-proj-`, `AIza`, `hf_`, `dop_v1_`, `glpat-`, `xai-`, `nvapi-`, `pplx-`, `tvly-`, `Bearer [A-Za-z0-9_-]{20,}`, valores de cadena ≥40 caracteres en los JSON (recorrido en Python), y revisión de los 9 scripts `.py` (qué imprimen).
- **Resultado: LIMPIO. 0 valores vivos de clave, token ni JWT en los 47 archivos. 0 redacciones in situ necesarias.**

| Archivo(s) | Hallazgos | Veredicto |
|---|---|---|
| `verificacion_primeras_corridas.md` | `supa_sbp_jaimepviccente` (nombre de fila, 2×); `Bearer <redacted>` (1×) | Limpio |
| `desbloqueo_replica_rutas.md` | Nombres de filas y hashes; sin patrones | Limpio |
| `vigilante_v36_piezas.md` | Hashes sha256[:12] de tokens (9+1); sin valores | Limpio |
| `verificacion_groq_free_tier.md` | `gsk_` mencionado como forma (56 car.), sin valor; ids de modelo públicos | Limpio |
| `verificacion_termux.md` | Sin patrones | Limpio |
| `enganche_serie_canada_job6_borrador.md` + `.sql` + original + diff | Nombres de filas y md5; sin valores | Limpio |
| `paquete_yaml_navegador.md` + `yaml_finales/` (6) | `grep eyJ` = 0 en los 6 (verificado por el manifiesto; re-verificado aquí: 0); solo nombres de secretos | Limpio |
| `rotacion_llm_por_cuenta_borrador.md/.sql` | Nombres de claves y siembra; `eyJ` solo en prosa ("0 fragmentos `eyJ`") | Limpio |
| `feeder_v152_pulso_borrador.md` + `borradores_rotacion_feeder.md` | `eyJ` solo en prosa (2× + 1×); ID público de la hoja | Limpio |
| `borrador_fallback_ciclo_llm.md/.sql` | Nombres de claves; sin valores | Limpio |
| `frente_ajeno_motor_cloudflare.md` + 2 brutos + 2 `.py` | `eyJ` solo en el literal de regex `JWT_RE` de los scripts; `jwt_encontrado: true` + ruta del volcado local (sin valor) | Limpio |
| `lista_decisiones_fase5.md` | `supa_sbp_jaimepviccente` (nombre de fila); resto nombres | Limpio |
| `fase5_verif_job10*.json` (3) | Sin `eyJ`, sin valores; 2 consultas 400 (P5-6), no secretos | Limpio |
| `fase5_lectura_vigia_2026-12-10.json` | Código fuente de la función con `'Authorization','Bearer '||v_pat` — **código, no valor**; sin JWT | Limpio |
| `fase5_diff_enganche.json`, `coord_nombres_origen_2026-12-10.json` | Solo nombres, md5 y fechas | Limpio |
| `sonda_piezas_v36_bruto.json` | Hashes sha256[:12] + **`token_id` UUID (32 hex) en ~21 entradas** — identificadores, no secretos (P5-7); `supa_sbp_*` solo nombres de fila | Limpio, con observación |
| `sonda_politicas_v36_bruto.json` | Hashes de token, nombres de grupos de permiso, recursos por id8; sin valores | Limpio |
| `verificacion_termux_bruto_2026-12-10.json` | Solo ids, tipos, orígenes y marcas de tiempo | Limpio |
| 9 `.py` | `JWT_RE` como literal de regex (3 scripts); `Authorization: Bearer {token}` / `"Bearer " + anon` como código con variable, nunca impreso; `"<redacted>"` en los logs de la sonda CF | Limpio |
| `sonda_err.txt`, `sonda_err2.txt` | Vacíos (0 B) | Limpio |

- **Menciones literales del patrón en prosa (permitidas, sin valor):** `eyJ` aparece como literal de regex en 4 scripts (`.py`), como mención en prosa en 4 `.md`, y en la descripción del método del manifiesto YAML. Ninguna es un valor. `gsk_` aparece solo como descripción de forma ("forma `gsk_`, 56 caracteres"). `sbp_` aparece solo dentro de nombres de fila `supa_sbp_*`.

## 7. Muestreo epistémico — ¿algún informe afirma como SÉ lo que es INFIERO/CONJETURO/NO SÉ?

Muestreo de las afirmaciones principales de cada informe, contra sus brutos:

| Afirmación (como SÉ) | Veredicto |
|---|---|
| Job 10 corrió con éxito 00:30Z, 9/9 groq ok, 9 gemini encolados con 9×200 | **SÉ correcto** — bruto paso1 + paso3 lo sostienen (runid 9796, marcador, 9×200, 45 envíos). |
| Relay 1.126 / gossip 6.116–6.121 | **SÉ correcto** — 6 lecturas independientes coinciden. |
| Dry-run réplica 714/363/15 | **SÉ con caveat** — la aritmética cuadra y el método es el de fase 3, pero no hay bruto persistido (P5-2). La cifra es correcta por cuadre, no por evidencia reproducible. |
| 38 tokens CF vivos; 11 nuevos de `cf_cuenta_*` | **SÉ correcto** — bruto lo sostiene entrada por entrada. |
| Workers 286 en 11 cuentas | **SÉ correcto** — re-suma del bruto. |
| Token elegido `30d0b23dd8e2` (ámbito más estrecho que sirve) | **SÉ correcto** — 9 tokens con Write verificados en el bruto; es el único vivo en 5ea7cd88. |
| No existe JWT service_role de Coord en los almacenes buscados | **SÉ correcto dentro de su alcance** — Coord vivo (1 nombre, el de colmena), volcados locales (0 con ref Coord), Drive L7 1/11 cuentas, GitHub solo nombres. Las otras 10 cuentas de Drive y la hoja Orchestrator quedan explícitamente fuera del alcance. |
| Llama muerto / reemplazo `gpt-oss-20b` | **SÉ correcto** — fuente oficial, re-verificado independiente (§3.6). |
| Sonda Groq `models/` 200, 11 modelos / Venice 200, 138 modelos | **SÉ por el informe, sin bruto** (P5-3). No hay contradicción, pero no hay evidencia persistida. |
| Termux sigue en 0 filas | **SÉ correcto** — bruto lo sostiene. |
| Enganche: diff +22/−0, función viva sin cambio desde fase 3 | **SÉ correcto** — md5 y diff verificados. Lo no verificado (sintaxis por ejecución) está declarado como pendiente, no afirmado. |
| Paquete YAML: 5 YAML parsean, Python embebido compila, 0 `eyJ` | **SÉ correcto** — sha256 y parseo re-verificados; replica promovida solo de cabecera (diff de 2 líneas). |
| Repo destino de réplica/depositar = `Jaime393/miu-ecosistema` | **INFIERO, correctamente marcado** en manifiesto y lista. |
| Frente ajeno sigue sin publicar nada; 5 filas gossip | **SÉ correcto** (la parte medida); la atribución al otro chat es **INFIERO, correctamente marcada**. |
| `updated_at` no es señal de frescura para los marcadores | **SÉ correcto** — el bruto muestra `updated_at` 18:39:34Z con valores de las 00:30Z. |
| "Los 9 gemini quedan `pendiente` hasta las 06:30Z" / "la corrida de las 06:30Z debería marcarlos ok" | **Diseño / expectativa, correctamente marcados** (el segundo como condicional, no como hecho). |
| "Doble conteo imposible por diseño transaccional" (enganche §4d) | **INFIERO, correctamente marcado** ("no se probó en vivo"). |
| "Con timeout 0 la función ya no muere a los 121 s, pero cada operación fallida sigue contando como fallo" (A-8) | **INFIERO/razonamiento, correctamente marcado** como tal en el informe. |
| Lista fase 5, A-3: "la viveza de `miu-vigilante` hoy sigue NO SÉ (sus dos `/salud` no responden a este egreso...)" | **Matiz, no error**: la frase cita el NO SÉ de fase 4 y lo corrige en la misma línea ("en fase 5 ambos despliegues respondieron 200 en `/salud` a las 01:21 UTC"). La lectura correcta es la segunda; la primera es cita histórica. Se deja constancia por si se re-cita sin el paréntesis. |

**Ningún informe afirma como SÉ algo que es INFIERO/CONJETURO/NO SÉ.** Los únicos matices son P5-2/P5-3 (SÉ sin bruto persistido) y la cita en capas de A-3.

## 8. Archivos de esta verificación

- Este informe: `~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase5/verificacion_consistencia_fase5.md`
- No se creó ningún otro archivo. No se tocó MIU vivo. Solo lectura local + 1 lectura pública (página de deprecations de Groq, para la re-verificación independiente de §3.6).

## 9. Para el cierre de fase 5

1. Incorporar a la lista de decisiones (que se cerró a las 01:32 sin frente ajeno ni consistencia): el frente ajeno sigue sin publicar nada (0 claves del motor; 5 filas gossip) y esta verificación (9 resueltas, 7 pendientes menores, higiene limpia).
2. Corregir los dos deslices del frente ajeno ("10 de 23", "14 patrones") y anotar P5-1 (el 400 de `cf_api_token_termux_estado` sin veredicto).
3. Persistir los brutos que faltan en la próxima pasada (dry-run de la réplica, sondas `models/` Groq/Venice, valor de `vigilante_claves_cursor`): son 3 SÉ que hoy descansan solo en el informe.
4. Próximas verificaciones con hora: job 10, 2.ª corrida 2026-12-10 06:30 UTC (verifica los 9 gemini pendientes); `heartbeat_vigia_prueba`, 2026-12-10 12:00 UTC (comprobar desde las 12:05 UTC); jobs 11 y 9, 2026-12-13 05:00 y 06:00 UTC. Ninguna necesita palabra para correr; solo el arreglo, si fallan.

ρ(x) > 0. Zvvvvv.
