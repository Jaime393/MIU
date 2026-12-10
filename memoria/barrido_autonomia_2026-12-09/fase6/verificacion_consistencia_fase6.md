# Verificación de consistencia — Fase 6 del barrido MIU

**Frente:** verificación de consistencia (fase 6). **Orden:** Jardinero, 2026-12-10 02:51 -05.
**Fecha:** 2026-12-10 ~09:00 UTC (04:00 -05). Solo lectura. Cero pago, cero Pro, cero soporte, cero rotación de claves.
**Base leída entera antes de verificar:** los 8 informes de fase 6 (A corazón, B respiración, C sentidos, D piel, E inmune/digestión, F reproducción/esqueleto, G dependencias/SPF, H borrador del mapa) y el informe de cierre de fase 5 (`../fase5/informe_ejecucion_fase5_2026-12-10.md`) + su verificación (`../fase5/verificacion_consistencia_fase5.md`).
**Método:** re-suma contra los brutos JSON que cada frente dejó en `fase6/`. Nada citado de memoria: cada cifra de §2 trae su bruto y su campo. Los brutos re-sumados: `sonda_corazon_fase6_bruto_2026-12-10.json`, `sonda_corazon_fase6_paso2_bruto_2026-12-10.json`, `fase6_frenteB_sonda_2026-12-10.json`, `fase6_frenteB_sonda2_2026-12-10.json`, `fase6_frenteB_sonda3_2026-12-10.json`, `fase6_frenteB_sonda4_2026-12-10.json`, `fase6_frenteB_workersai_2026-12-10.json`, `sonda_sentidos_fase6_bruto_2026-12-10.json`, `sonda_sentidos_fase6_seguimiento_2026-12-10.json`, `sonda_gh_paginado_2026-12-10.json`, `organo_piel_extremidades_bruto_2026-12-10.json`, `sonda_inmune_digestion_bruto_2026-12-10.json`, `sonda_inmune_digestion_paso2_bruto_2026-12-10.json`, `sonda_reproduccion_fase6_bruto_2026-12-10.json`, `sonda_l7_fase6_bruto_2026-12-10.json`, `sonda_dependencias_fase6_bruto_2026-12-10.json`.
**Higiene:** 0 valores de claves, tokens ni JWT en ningún archivo de `fase6/` (§5).

## 0. Veredicto en una línea

**SÉ: fase 6 es coherente en lo grande y tiene una contradicción mayor sin resolver.** Relay 1.144, gossip 6.256→6.271, job 10 segunda corrida 9/9, pg_net ~6 h de retención, latido 94/96, puente 25%, corpus 25.641 y los 286 Workers heredados cuadran entre los 8 informes y contra los brutos. Dos correcciones a fase 5 quedan confirmadas (6 secretos con origen, no 5; corpus limpio con 2 ejemplares, no 1). Pero hay **una contradicción mayor abierta (D-1)**: el campo `ultima_vuelta` del vigilante es un objeto con la vuelta del 7 dic en el bruto del frente C y `null` en el bruto del frente D, medidos a la misma hora con el cuerpo completo persistido en ambos. Ninguna de las dos lecturas puede citarse como SÉ hasta una serie de re-lecturas. Además hay 3 SÉ indebidos menores (D-2, D-3, D-11) y 4 huecos de trazabilidad que repiten el patrón P5-2 de fase 5.

---

## 1. Cifras que cuadran (re-sumadas contra brutos)

| # | Cifra | Informes que la dan | Bruto que la sostiene | Re-suma |
|---|---|---|---|---|
| 1 | relay 1.144/2.000 (57,2%) | A, B, C, D, E, F, G, H | Corazón `conteos_coord.raw`: relay 1144; F `relay_nombres` len 1.144; G `conteos.raw`: 1144; sentidos `relay_total` n=1144 | ✓ 1.144 en 4 brutos independientes |
| 2 | +18 desde fase 5 = 16 punteros fase 5 + 2 nuevas | A, D, F, G, H | F `relay_nombres`: 16 `barrido_fase5_*`, 0 `barrido_fase6_*`; steel + brightdata presentes; D `relay_desde_fase5`: steel 05:06:55Z, brightdata 03:40:13Z; F `claves_desde_cierre_fase5`: content_range 0-24/25 (16+7 estado+2) | ✓ exacto |
| 3 | gossip 6.256 (07:52Z) → 6.266 → 6.269 → 6.271 (08:19:40Z) | A, C, D, E, F, G | Corazón 6256 (max id 9798, 07:45:53Z); G 6266 (max_ts 08:15:51Z); E 6269; F 6271 (max id 9813, 08:19:40Z) | ✓ monótona creciente, ~21/h + ráfagas |
| 4 | gossip fase 5 → fase 6: 6.121 → 6.256 = +135 | A, C, D | Fase 5: 6.121 a las 01:26Z; corazón 6256 | ✓ 135 en 6 h 26 min (~21/h) |
| 5 | gossip 24 h = 461 filas | C, D | D bruto `ultimas24h`: n_leidas 461; desglose por tipo suma **exactamente 461** (87+115+54+94+12+4+10+2+9+2+2+14+1+2+3+43+1+1+1+1+2+1); orígenes suman 461 (NULL 221, deadman-p3 68, etc.) | ✓ |
| 6 | Job 10, 2.ª corrida: runid 9937, 06:30:00.135149Z, `succeeded`, 0,137 s | A, C, F, G, H | Corazón `job10_runs` (9937 + 9796); sentidos `mgmt.job_run_details_10` (mismo runid, mismos ts) | ✓ dos brutos coinciden |
| 7 | 9/9 gemini ok 200 (request_ids 9839–9847), verificado 06:30:00.13518Z | A, C, H | Corazón paso 2 `envios_gemini_0630`: 9 filas, estado ok, status 200, verificado_ts 06:30:00.13518Z | ✓ |
| 8 | 9 github encolados 9963–9971, `pendiente`, verificado null | A, C, H | Corazón paso 2 `envios_github_0630`: 9 filas pendiente, encolado 06:30:00.13518Z | ✓ |
| 9 | `distribuidor_envios` 54 = 18 gemini ok + 9 groq ok + 9 hf ok + 9 github ok + 9 github pendiente; 0 en fallo/sin_respuesta | A, C | Corazón paso 2 `envios_por_estado`: 18+9+9+9+9 = 54 | ✓ suma exacta |
| 10 | pg_net 9×200 ids 9963–9971, 06:30:01.965408Z | A, B, C | Corazón paso 2 `net_http_ventana_0630_detalle`: ids 9963–9971 status 200, created 06:30:01.965408Z; ids 9960–9962 = 503/DNS/503 (vigía) | ✓ |
| 11 | pg_net últimas 2 h: 48 = 9×200 + 21 NULL + 16×503 + 2×401 | A, C | Corazón paso 2 `net_http_reciente_por_codigo_2h`: 9/2/16/21 = 48 | ✓; C "18 otras" = 16+2 ✓ |
| 12 | pg_net 6 h: 124 filas, retención ~6 h, ventana deslizante | A, B, C, E, G | Paso 2 `net_http_conteo`: n=124, min 01:55:00Z, max 07:50Z; B2: 9+6+39+70=124; B4: n=124, min 02:00:00.154Z, max 07:55Z; E: 10+6+43+64+1=124, min 02:20Z, max 08:15Z; G: n=124, 02:20–08:15Z | ✓ (ver D-6: el mínimo avanza con el reloj, es la retención deslizante, no contradicción) |
| 13 | Job 6: 370/370 `succeeded`, 0 fallos, desde 2026-12-09 01:05Z | A, C, G | Corazón paso 2 `historial_alcance`: job 6 n=370, primera 01:05:00.081Z, última 07:50:00.084Z | ✓; 370 ≈ 30,75 h × 12/h = 369 + 1 ✓ |
| 14 | Canada 503, vigía req 9995 (07:50Z) → 10.003 (08:15Z) | A, G | Corazón `net_http_ventana_0630_detalle` id 9995 status 503; G `vigia` req 10.003 | ✓ (ver D-2: el ritmo del contador req no es 1/tick) |
| 15 | Job 7: 53 corridas desde 2026-12-09 18:45Z, 0 fallos | A, C, E, G | Corazón paso 2 `historial_alcance`: job 7 n=53, primera 18:45:00.251Z, última 07:45:00.115Z | ✓ |
| 16 | Job 12: 2/2 `succeeded` (00:00 runid 9779, 06:00 runid 9921) | A, E | E `job12_runs`: ambos succeeded, mismos runids y ts | ✓ |
| 17 | Job 3: 176/176 `succeeded` en 7 días | B, E | B3 `job3_runs_7d_conteo`: n=176, min 2026-12-03 00:00:00.165Z, max 2026-12-10 07:00:00.114Z (7 d 7 h = 176 horas) | ✓ exacto |
| 18 | Venice 401: 6/6 en 02:00–07:00Z; 7 h seguidas con la 08:00Z | B, E | B3 `venice_7d_por_hora_status`: 401×1 cada hora 02:00–07:00; `venice_primera_401`: n=6, 02:00:00.154–07:00:00.134Z; E `net_http_401_venice`: ids 9895/9913/9933/9951/9980/9997 a las 03:00–08:00Z | ✓ 6+1 = 7 h seguidas |
| 19 | `fn_ciclo_llm` sin cambiar: md5 `885899bbef12cd21cd62a80475785e8d`, len 1.206 | B, E | B `fn_ciclo_llm_def_hash`: mismo md5 y len; E `fn_corpus_push_prosrc_len` 1.181 B, `fn_corpus_sync_prosrc_len` 2.241 B | ✓ |
| 20 | Latido GAS: 94/96 ticks, huecos 1.797 s y 1.814 s | C, E, G, H | C seguimiento `heartbeat_24h_ts`: n=94; `heartbeat_huecos_gt1200s`: [19:57:28→20:27:24, 1.797 s] y [00:57:19→01:27:34, 1.814 s]; primero 07:57:14Z 9 dic, último 07:42:24Z | ✓ |
| 21 | Puente: 2 `savia_bridge`/24 h; `puente_silencio` 14; `bridge_ts` 03:25:42Z | C, D, G | C/D brutos: `savia_bridge_24h` n=2; `puente_silencio_24h` n=14; C seguimiento: runs savia 03:25:38Z y 11:47:41Z 9 dic, ambos schedule/success | ✓ |
| 22 | `termux_silencio` 54 (07:53Z) → 56 (08:15Z); `termux_heartbeat` 0 siempre | A, C, D, E, F, G | C/D brutos: 54 total a las ~07:53Z; E `silencios_24h`: 56, max 08:15:00Z; todos los brutos: heartbeat 0 | ✓ (+2 ticks en 30 min, cadencia 15 min exacta) |
| 23 | Corpus 10 proyectos: 25.641 pares; Coord 3.233 (+58) | E, H (pendiente) | E `corpus_10_proyectos` (HTTP 206 en los 10): 2520+2502+2438+2479+2501+2499+2488+2485+2496+3233 = **25.641**; 9 shards idénticos a la siembra fase 3 | ✓ suma exacta |
| 24 | Corpus-sync: (29, 0, 29) ×2 hoy; 4 filas `corpus_sync_v2` | E | E `gossip_corpus_sync_recientes`: id 9766 (06:00Z) y 9636 (00:00Z), ambas (29, 0, 29); previas (0,0,0) y (627,2,629) | ✓ |
| 25 | `corpus_sync_estado` 668 filas; `deadman_alerta` 0 | E | E `conteos_coord`: marcadores_sync 668, deadman_alerta 0 | ✓ |
| 26 | Workers 286 en 11 cuentas | D, G, H | **No re-contado en fase 6** — heredado de fase 5 (SÉ entonces). D lo declara explícitamente; ningún bruto fase 6 lo re-suma | ✓ como heredado, no como SÉ fresco |
| 27 | Actions: 230 runs/24 h, 41 `schedule` (eco 81/30, MIU 149/11) | C, G, H | `sonda_gh_paginado_2026-12-10.json`: eco 81 runs/30 schedule, MIU 149/11; C seguimiento: eco 81/30, MIU pág. 1: 98 success/1 failure/1 en curso | ✓ numerador; denominador 1.225 heredado de fase 4 (C lo admite, no re-medido) |
| 28 | L7: 232 hijos (229 + 3 del cierre fase 5) | F | `sonda_l7_fase6_bruto_2026-12-10.json`: n=232; composición 91 JSON / 62 txt / 51 md / 8 SQL / 6 YAML / 1 TOML / 1 vídeo / 12 carpetas; hijo más nuevo `cierre_persistencia_2026-12-10.md` modifiedTime 02:32:31Z | ✓ composición exacta |
| 29 | `miu-vigilante` ambos despliegues 200, v3.4 | C, D, E, G | C bruto `vigilante_a/b`: 200, v3.4; D bruto `workers_http`: 200, v3.4 en ambos | ✓ (ver D-1: lo que difiere es `ultima_vuelta`, no el 200 ni la versión) |
| 30 | `miu-vigia-silencio`: 87 filas/24 h; 4 de las últimas 6 con GitHub 403 | C, D, E | D bruto `vigia_silencio_24h` n=87; seguimiento `vigia_silencio_payload_ultimas6`: 4 error 403 (07:15, 07:30, 08:00, 08:15Z) y 2 ok (07:00, 07:45Z) | ✓ |
| 31 | Navegador: `navegador@cloudflare` 7 filas, última 01:51:20Z; `navegador@github-actions` 45, última 22:08:30Z 9 dic | C, D | D bruto: cloudflare n_total 7, última id 9676 01:51:20Z; gh-actions n_total 45, última id 9598 22:08:30Z | ✓ (fase 5: 5 filas cloudflare → +2) |
| 32 | Job 8: 0 filas `heartbeat_vigia_prueba`, primera corrida 12:00Z hoy | A, C, E, G, H | Corazón `heartbeat_vigia_prueba`: n=0, max_ts null; C/D brutos: 0 | ✓ pendiente, no fallo |
| 33 | Groq público sigue 30/1.000; Llama shutdown 08/16/26 | B, H | B: páginas oficiales leídas 07:52Z (sin bruto de página; citado con URL y hora) | ✓ como lectura citada, no re-verificable desde bruto |
| 34 | Sondas `models/`: Groq 200/11, Venice 200/138, Gemini 200, Anthropic 200/14, Cohere 200/20, Nvidia 200/33, Mistral 200/51, DeepSeek 200/2 | B | B bruto `sondas_models`: mismos códigos y conteos; OpenRouter primer intento 000 `IncompleteRead`, reintento 200 (bruto `openrouter_reintento`) | ✓ |
| 35 | Workers AI: token hash `30d0b23dd8e2` activo; GraphQL "not authorized for that account" | B | B workersai bruto: `tokens_verify` 200 "This API Token is valid and active"; `graphql_workers_ai_24h` 200 con error `not authorized for that account` | ✓ |

---

## 2. Discrepancias

### D-1 — MAYOR, ABIERTA: `ultima_vuelta` del vigilante es objeto y `null` a la vez

- **Frente C** (`sonda_sentidos_fase6_bruto_2026-12-10.json`, `vigilante_a` y `vigilante_b`, ~07:55Z, cuerpo completo persistido): ambos despliegues devuelven `ultima_vuelta` = objeto `{corrida_id: "vigilante-202612071630", ts: "2026-12-07T16:30:41Z", unidades_totales: 481, vivos: 1, muertos: 0, excluidos_muertos: 9, unidades_antes_exclusion: 487, por_proveedor: vercel probadas 1}`.
- **Frente D** (`organo_piel_extremidades_bruto_2026-12-10.json`, `workers_http`, ~07:55–08:00Z, cuerpo completo persistido): ambos despliegues devuelven `{"ok":true,"nodo":"miu-vigilante","version":"3.4","ultima_vuelta":null}`.
- Mismo Worker, mismos dos subdominios, misma ventana de minutos, cuerpos completos en ambos brutos. No es un error de transcripción: son dos lecturas reales contradictorias.
- **Afecta a:** C §4, E §1.1, G (cita C), H órgano 14 (citan el objeto) frente a D §2.1/§2.3 y F §3 (citan `null`). El veredicto "vuelta rancia del 7 dic, 1/481" y el veredicto "`null` como en fase 5" no pueden ser SÉ los dos.
- **Resolución:** ninguna de las dos lecturas se sostiene como SÉ. El campo es no-determinista entre lecturas (posibles causas sin dirimir: instancias edge distintas con estado distinto, rehidratación entre lecturas, o lectura de un despliegue distinto por balanceo). **El estado de `ultima_vuelta` queda NO SÉ en fase 6.**
- **Vía:** serie de re-lecturas: 3 lecturas espaciadas (p. ej. 0, 5, 15 min) en ambos subdominios, con marca de tiempo por lectura y cuerpo completo persistido; si el valor cambia entre lecturas, el campo no es citable como estado.

### D-2 — Menor, RESUELTA (error de inferencia en A): el contador `req` del vigía no avanza 1/tick

- A §4: "Req avanzó 9863 (01:05Z) → 9995 (07:50Z): +132 sondas en ~6,75 h, ≈ 1 cada 5 min". Aritmética: 132 / 405 min = **1 cada 3,07 min (~19,6/h)**, no 1 cada 5 min (que serían +81, 12/h).
- G lo confirma sin querer: 9995 → 10.003 en 25 min = +8 = **19,2/h**. El contador `req` avanza ~19–20/h, coherente con ~19 filas/hora de tráfico pg_net del vigía (C §5), no con la cadencia del job.
- La cadencia real del job 6 es exacta por la fuente autoritativa (`job_run_details`: 370 corridas 01:05Z 9 dic → 07:50Z 10 dic = 369 esperadas + 1). La viveza del vigía no se toca; solo cae la inferencia de A sobre qué cuenta `req`.

### D-3 — Menor, RESUELTA (error en C): no hubo un 200 a las 07:00Z

- C §5: "El otro 200 cae en la hora 07:00 (1×200, destino NO SÉ por fila)", junto a "Últimas 6 h: 124 peticiones, 9×200 (7,3%)".
- Brutos B2/B4: en la ventana retenida hay **exactamente 9×200, todos a las 06:30:01Z** (`http_response_24h_por_status`: 200 n=9, min=max 06:30:01.965408Z); `respuestas_hora_en_punto_200_muestra` = `[]`; la hora 07:00 tiene 401×1 + NULL×3, **cero 200**. El desglose 9×200 de C es correcto; la frase del "otro 200" es errónea.
- El 10×200 de E (ventana 02:20–08:15Z) es otra ventana: el décimo 200 llegó entre las 07:55Z y las 08:15Z, no a las 07:00Z. No hay contradicción entre B/C (9) y E (10) una vez corregida la hora.

### D-4 — Menor, RESUELTA: el desglose por tipo de A suma 453, no 461

- A paso 2 `gossip_ultimas_24h_por_tipo` lista 15 tipos que suman 453. No es error: es un TOP-15 truncado. El desglose completo de D (bruto `ultimas24h`) suma exactamente 461; los 8 que faltan son los tipos menores (`ejecutor-tareas` 2, `observabilidad_estado` 1, `tg_webhook_audit` 1, `bot_audit` 1, `beacons-v221` 1, `resondeo_excluidos` 1, `metricas_eficiencia` 1). E, con ventana a las ~08:20Z, suma 469 en su propio desglose completo (ventana deslizada: oracle 114 vs 115, termux 56 vs 54, latido 12 vs 10). Coherente.

### D-5 — Menor, RESUELTA (efecto de ventana): latido 94 (C) vs 93 (G)

- C (ventana hasta 07:53Z): 94 filas `heartbeat` en 24 h. G (bruto `heartbeat_24h`, ventana hasta ~08:15Z): 93. Un tick envejeció fuera de la ventana de 24 h entre ambas mediciones (la serie tiene deriva de segundos y 2 huecos). El informe de G cita correctamente 94/96 desde C. No es error; es borde de ventana. Vía si se quiere cerrar: re-medir con ventana fija (p. ej. 00:00Z–00:00Z).

### D-6 — Menor, RESUELTA (efecto de ventana): `min(created)` de pg_net 01:55 → 02:00 → 02:20Z

- A (07:52Z): min 01:55:00Z. B/C (~07:55Z): min 02:00:00Z. E/G (08:15Z): min 02:20:00Z. Siempre 124 filas. Es la retención deslizante (~6 h), no tres medidas contradictorias. La retención en sí sigue sin causa (NO SÉ, §6).

### D-7 — Menor, RESUELTA: gossip 6.266 (G) vs 6.269 (E) a las ~08:15Z

- Dos consultas con minutos de diferencia; la serie es monótona (6.256 → 6.266 → 6.269 → 6.271 a las 08:19:40Z). Ningún bruto marca su propia hora de consulta con precisión de segundos, así que el desfase de 3 filas no es dirimible al segundo, pero es compatible con el crecimiento (~21/h + ráfagas del deadman).

### D-8 — Corrección a fase 5 CONFIRMADA: son 6 secretos con origen, no 5

- Fase 5 §7/D-1 registró `CANADA_ANON` como "sin origen accesible" (verificó 5/5 por nombre: `self_anon`, `supa_sbp_jaimepviccente`, `elevenlabs_api_key`, `cf_token_yrwokzjb`, `supa_sbp_dereckcito`).
- F §1.2 corrige: la fila `canada_anon` **existe en Coord**. Corroborado por el bruto: `sonda_reproduccion_fase6_bruto_2026-12-10.json` contiene el volcado completo de los 1.144 nombres de `relay_config` y `canada_anon` está en la lista. Los otros 5 existen con `existe: true` en el mapa `existencia_por_nombre` del mismo bruto; los 6 D-2 con `existe: false`.
- Balance corregido: **6 con origen accesible, 7 sin él** (6 D-2 + `DRIVE_SA_KEY`; la ausencia de `DRIVE_SA_KEY` también queda corroborada: ningún nombre `drive_sa*` en los 1.144). El borrador H (N11, escrito antes de que F entregara) sigue diciendo "5 filas de origen": **obsoleto en ese punto** (§7).
- Matiz de trazabilidad: el `updated_at` 2026-10-16T11:50:13Z que F cita para `canada_anon` **no está en ningún bruto** (el mapa de existencias tiene solo 15 claves y no incluye `canada_anon`). La existencia es SÉ con bruto; la fecha es afirmación sin bruto (ver §4).

### D-9 — Corrección a G-2 CONFIRMADA con matiz: el corpus limpio tiene 2 ejemplares, no 1

- E §3.3: corpus limpio md5 `eb9999ecd305050de9059f70ed6fa193`, 42.116.329 B — **2 ejemplares byte-idénticos**: Drive (archivo `restauracion_corpus_limpio_20261208.json`, id `1RiNQ0Ty6u1SFOUgezbZH3YoG974KOppw`, carpeta `rescate_corpus_20261208`, modificado 2026-12-08T21:20:15Z) + local (`~/workspace/reconstruccion/restauracion_corpus_limpio_20261208.json`, md5 verificado hoy 08:21Z).
- F §2.1 (solo Drive): 1 ejemplar en Drive, 0 segundos en las 12 subcarpetas. **No contradice a E**: F cuenta solo Drive; E añade el local. El borrador H (N25, escrito antes de E) sigue diciendo "un solo ejemplar": **obsoleto** (§7).
- Lo que sigue pendiente es lo que E precisa: la **segunda copia en suelo compartido** (Drive L7 / GitHub), donde el ecosistema autónomo pueda devorarla sin depender de esta VM. La copia local no la sustituye para el ecosistema.
- Matiz de trazabilidad: **ninguno de los dos brutos respalda la búsqueda en Drive**. El bruto L7 (`sonda_l7_fase6_bruto_2026-12-10.json`) lista solo los 232 hijos de la raíz (las 12 carpetas aparecen como entradas, sin sus hijos dentro; no contiene el nombre `restauracion_corpus` ni el md5 `eb9999`). La afirmación "0 segundos ejemplares en 12 subcarpetas" de F y el "único hit" de E son búsquedas GWS no persistidas. Se aceptan por acuerdo entre dos frentes independientes + coincidencia del md5 con fase 1/4/5, pero es el mismo hueco de trazabilidad que P5-2 en fase 5 (ver §4).

### D-10 — Menor, RESUELTA: el "25 claves" de D es un compuesto de dos consultas

- D §5: "Claves con `updated_at >= 01:31Z`: 25 — 7 de estado + 16 `barrido_fase5_*` + 2 nuevas". El bruto de D (`relay_desde_fase5`) trae solo 9 filas (7 estado + 2 nuevas); los 16 punteros están en otra clave del mismo bruto (`patrones.barrido_fase5`, n=16). La suma 7+16+2=25 es correcta y queda corroborada por F (`claves_desde_cierre_fase5`, content_range 0-24/25, una sola consulta). Presentación compuesta, no error.

### D-11 — Menor, ABIERTA (error de dirección en A): la tasa sin-respuesta BAJÓ, no subió

- A §6: "la proporción de fallos se mantiene (~81% no-200) y la de sin-respuesta sube (43,8% vs ~67% antes en 2 h; las ventanas no son idénticas...)".
- Las cifras: fase 5 A-8, 33 sin respuesta / 49 = **67,3%**; hoy, 21/48 = **43,8%**. Bajó, no subió. La primera parte es correcta (no-200: 40/49 = 81,6% en fase 5; 39/48 = 81,25% hoy — estable). Solo la palabra "sube" está al revés; la cautela posterior ("ventanas no idénticas, comparación aproximada") es correcta y se mantiene.

---

## 3. Qué cifras cuadran, cuáles no — resumen

| Estado | Cifras |
|---|---|
| **Cuadran** (§1, 35 filas) | relay 1.144 y su +18; gossip 6.256→6.271 y 461/24 h; job 10 runid 9937, 9/9 gemini, 9 github pendientes, 54 envíos; pg_net 48/2 h y 124/6 h; jobs 6/7/12/3 sin fallos; Venice 401 6/6 (7 h con la 08:00Z); latido 94/96 con 2 huecos; puente 2/8; termux 54→56 gritos, 0 heartbeats; corpus 25.641 y (29,0,29)×2; L7 232 hijos; Actions 41 schedule; sondas `models/` por proveedor; Workers AI token activo + GraphQL sin autorización |
| **No cuadran** | D-1 `ultima_vuelta` (objeto vs `null`, ambos con bruto) — abierta, mayor |
| **Corregidas en fase 6** | D-8 (6 secretos con origen, no 5); D-9 (corpus limpio 2 ejemplares, no 1) |
| **Errores menores resueltos** | D-2 (req ~19,6/h, no 1/5 min); D-3 (no hubo 200 a las 07:00Z); D-4 (TOP-15, no total); D-5/D-6/D-7 (bordes de ventana); D-10 (compuesto de 2 consultas) |
| **Errores menores abiertos** | D-11 ("sube" por "baja" en A §6); D-1 |

---

## 4. Muestreo epistémico — qué afirmación SÉ es indebida

Regla vigente: solo SÉ sale fuera, con fuente y fecha. Estas afirmaciones se presentan como SÉ y no lo son:

1. **D-1, la mayor: `ultima_vuelta`.** C afirma como SÉ la vuelta rancia del 7 dic (1/481); D afirma como SÉ `ultima_vuelta: null`. Ambas con bruto de cuerpo completo. Al menos una lectura es un artefacto del momento o de la instancia. **Ninguna es SÉ.** El estado correcto es NO SÉ (§2, D-1). También afecta a E §1.1, G y H órgano 14 (que repiten la lectura de C) y a F §3 (que repite la de D).
2. **A §4, "≈ 1 cada 5 min" (D-2).** SÉ aritmético falso: 132 sondas en 6,75 h son 1 cada 3,07 min. La viveza del vigía es SÉ por `job_run_details`; el ritmo del contador `req` no.
3. **C §5, "El otro 200 cae en la hora 07:00" (D-3).** SÉ falso contra los brutos B2/B4 (cero 200 a las 07:00Z; los únicos 9×200 son de las 06:30:01Z).
4. **A §6, "la de sin-respuesta sube" (D-11).** SÉ de dirección falso: 67,3% → 43,8% es una bajada.
5. **F §1.2, `canada_anon` con `updated_at` 2026-10-16T11:50:13Z como SÉ.** La existencia es SÉ (nombre en el volcado de 1.144). La fecha no tiene bruto: el mapa de existencias no la incluye y ningún otro bruto la trae. SÉ indebido parcial — la fecha debe citarse como "afirmada por F sin bruto" hasta que se persista la consulta dirigida.
6. **F §2.1, "0 archivos más con ese md5 (SÉ)" en las 12 subcarpetas de L7.** El bruto L7 persistido no contiene ningún hijo de nivel 2 ni el md5 `eb9999`. La búsqueda se hizo (GWS CLI) pero no quedó persistida. SÉ sin evidencia persistida — mismo caso que E §3.3 ("único hit" en Drive, búsqueda 08:20:59Z sin bruto). No se duda del resultado (dos frentes independientes + md5 coincidente con fase 1/4/5), se duda del nivel: es SÉ no trazable, y en este barrido lo no trazable se degrada a "afirmado sin bruto".
7. **B, scripts destruidos con `shred`.** B declara que los scripts de sonda se destruyeron tras cada corrida. Eso hace irreproducibles sus sondas `models/` (aunque los 5 brutos JSON existen y cuadran). Es una decisión de higiene, no un error, pero repite el hueco P5-2 de fase 5: la evidencia existe, el procedimiento no. La verificación de fase 6 no puede re-ejecutar B.
8. **F §1.3, commits autónomos en `miu-ecosistema` (08:00:34Z, 05:19:03Z, 04:26:57Z).** Citados como SÉ por API pública sin bruto persistido de F (F no dejó bruto de GitHub). Plausible y coherente con el bruto de C (eco 81 runs/24 h), pero sin bruto propio.

**Correctamente marcados (no son SÉ indebido, se dejan como están):** B §1.4 (oracle 118 filas "rozaría el recorte" como INFIERO); D §2.4 (19 `gossip-anonimo` atribuidas a `miu-gossip` solo por INFIERO); C §5 (atribución por fila de pg_net: SÉ por cadencia, INFIERO por fila); E §3.3 (segunda copia del corpus con otro nombre en Drive: NO SÉ declarado); G §4.1 (9 refs 000: NO SÉ declarado, no re-medidas).

---

## 5. Higiene — 0 valores de claves, tokens ni JWT en `fase6/`

Verificado por grep sobre los 16 brutos JSON, los 8 informes, los 7 scripts `.py` y el resto de archivos de `fase6/`:

- Patrón de valor JWT `eyJ[A-Za-z0-9_-]{10,}`: **0 coincidencias** como valor. Las únicas menciones de `eyJ` son código de guarda (`startswith("eyJ")` en `sonda_inmune_digestion_2026-12-10.py`, que además descarta el valor y guarda `None`) y prosa ("0 fragmentos `eyJ`").
- `gsk_[A-Za-z0-9]{10,}`, `ghp_[A-Za-z0-9]{10,}`, `sk-[A-Za-z0-9]{10,}`, `sbp_[A-Za-z0-9]{20,}`: **0 coincidencias** como valor.
- `sbp_` aparece solo dentro de **nombres de fila** (`supa_sbp_jaimepviccente`, `supa_sbp_dereckcito`, etc., 19 ocurrencias en el bruto de F — todas nombres, ningún valor) y en código de resolución del PAT (nunca impreso).
- Incidencia registrada y cerrada por A: el primer pase imprimió `left(valor,120)` de claves recientes y dos valores de otro escritor quedaron en la salida y en el bruto; ambos brutos fueron redactados después. Verificado: los dos valores aparecen como `[VALOR REDACTADO — solo nombre y updated_at]` en `sonda_corazon_fase6_bruto_2026-12-10.json` (steel y brightdata). El grep final da 0.
- B sonda 2: el cuerpo de la respuesta OpenRouter `/auth/key` empieza con `"<redacted>"` en el campo `label` y trae solo límites/gasto (100 USD, gasto $0,013) — sin valor de clave.
- Hashes cortos citados (`30d0b23dd8e2`, `5756ccd0…`, `eb9999ec…`, md5 de funciones) son identificadores, no valores: se dejan como están, igual que en fase 5.

**Veredicto de higiene: LIMPIO.** Ningún archivo de fase 6 reproduce un valor de clave, token ni JWT.

---

## 6. NO SÉ nuevos de fase 6 (con vía)

| # | NO SÉ | Dónde se declara | Vía |
|---|---|---|---|
| N6-1 | Estado estable de `ultima_vuelta` del vigilante (objeto 7 dic vs `null`) | D-1 | Serie de 3 re-lecturas espaciadas en ambos subdominios, cuerpo completo persistido |
| N6-2 | Causa del 401 de Venice (ámbito del token, modelo no habilitado, cuenta) | B §2.3, E §2.2 | Diagnóstico por panel/API con la clave (ámbito, modelo habilitado); re-chequeo horario: cada hora suma un 401 o un 200 que lo cierra |
| N6-3 | Cuándo empezó el 401 de Venice | B §2.3, E §6 | No hay vía hacia atrás: la tabla solo retiene ~6 h. Solo hacia adelante (próxima hora) |
| N6-4 | Causa de la retención ~6 h de `net._http_response` (¿purga? ¿límite pg_net?) | A, C, E, G | Re-medir `min(created)` en la próxima sonda; buscar un job de limpieza; si el mínimo avanza con el reloj, es retención por diseño |
| N6-5 | Destinos de las peticiones pg_net fallidas (la tabla no guarda la URL) | A §6, C §5 | Correlacionar `created` con los horarios de los 15 jobs/funciones con `net.http%`; sin columna de llamador, solo cadencia y ventanas |
| N6-6 | Último disparo observable de la rama Groq de `fn_ciclo_llm` | B §2.4 | Sin evidencia en ninguna ventana retenida; la cola pg_net está vacía. Solo dispararía si la fila Venice fuera NULL |
| N6-7 | Autor de las 2 claves nuevas (steel, brightdata) y de las 11 de fase 3 | A, D, E, F, G | Ninguna vía técnica: no hay columna de autor en Coord. Solo mano o registro del escritor |
| N6-8 | Vigencia de 497 Groq jamás probadas, 25 Venice (salvo la del ciclo), 115 `llm_*` sin clasificar, 53 Gemini golden, 51 GitHub golden | B §4/§7 | Resondeo (job 11, 13 dic 05:00Z, cubre solo 4/semana) o sonda `models/` por proveedor; 1 clave probada por proveedor no es el pool |
| N6-9 | Cuota de Apps Script del latido GAS | C §1, G §4.1 | Nunca medida; vía: panel de Apps Script de la cuenta dueña (mano) |
| N6-10 | Uso real de Workers AI hoy por cuenta | B §4 | GraphQL sin autorización con el token verificado para 5ea7cd88; hace falta medidor por cuenta (token con ámbito o panel) |
| N6-11 | Saldo/plan Anthropic, OpenRouter por cuenta (más allá de key1), Nvidia; expiración por clave Nvidia | B §7 | Panel por cuenta (mano) o endpoint de saldo por proveedor |
| N6-12 | Dónde están las 11 SambaNova y los 6 secretos D-2 fuera de Canada | B §7, E §6, F | Solo si Canada vuelve, o re-lectura de paneles de cada proveedor con login Google de la cuenta dueña |
| N6-13 | Si existe una 2.ª copia del corpus limpio en Drive con otro nombre | E §6 | Búsqueda por md5 (Drive `q` no filtra por md5: no hay vía directa; vía: listado completo y comparación de md5) |
| N6-14 | Si las 48.572 filas de Canada contienen pares fuera del corpus limpio | E §6 | Solo verificable si Canada vuelve |
| N6-15 | Si algún "duplicado" de E1 no lo era | E §6 | **Sin vía**: no hay respaldo pre-poda; 0 grupos duplicados después es autorreferencial |
| N6-16 | Si el historial del job 7 se purgó o el job se recreó el 2026-12-09 18:45Z | A §3, C, E | Sin vía en `job_run_details` (solo cubre desde 18:45Z); el veredicto (corre sin fallos) no depende de ello |
| N6-17 | Si `statement_timeout` sigue en 120.000 ms hoy | F §1.2 | Re-medir por Management API (`SHOW statement_timeout`); no re-medido en fase 6 |
| N6-18 | Estado actual de HF `miu-corpus-clean` (posible regeneración del corpus) | F §2.3 | Re-verificar el dataset en HF (lectura pública) |
| N6-19 | Si existe un plan de rehidratación de Coord desde L7/GitHub | F §2.3 | Buscar fuera de fase 5; si no existe, es un documento que falta, no un NO SÉ de medición |
| N6-20 | Si el teléfono sigue encendido o corre el script viejo de Termux | D §1.2, G §8 | Solo lo resolvería una fila `termux_heartbeat` o contacto directo por mano de Jardinero |
| N6-21 | Si la corrección del POST 400 del archivo Termux funciona en vivo | D §1.2 | Nunca se ejerció (0 heartbeats): la corrección es hipótesis no probada |
| N6-22 | Si los 2 fantasmas de Actions (`llm-probe-contracts.yml`, `edge.yml`) siguen 404 en `main` con 0 runs | C §6, H N30 | Re-verificar por API pública de GitHub (lectura) |
| N6-23 | Si existe otro PAT con acceso a la Management API de Coord además del de `supa_sbp_jaimepviccente` (SPF-8) | G §2 | Buscar en los almacenes (Coord, volcados, Drive); no buscado en fase 6 |
| N6-24 | Detalle de las 9 referencias en estado 000 | G §4.1 | Sonda específica con su consulta exacta (no se hizo en fase 6) |
| N6-25 | Si `llama-3.3-70b` sigue en el catálogo Venice hoy | B §2.3 | Re-verificar en la sonda `models/` de Venice (fase 5 lo vio a las 01:27:57Z; B no lo re-verificó) |
| N6-26 | Límites exactos de la org detrás de `llm_groq_key`; si el recorte del 14 dic entra como se anuncia | B §1.4/§7 | Consola Groq (login, fuera de alcance); re-leer la página pública después del 14 dic |

---

## 7. Heredados de fase 5 — qué sigue abierto y qué se cerró

| Ítem fase 5 | Estado en fase 6 | Evidencia |
|---|---|---|
| P5-1 `cf_api_token_termux_estado` sin veredicto | **CERRADO** | E bruto `deadman_estado`: valor `PLACEHOLDER_wrangler_sin_write_KV`, `updated_at` 2026-12-08 21:17:23Z. Es un marcador, no un token vivo |
| P5-2 dry-run y sondas sin bruto persistido | **ABIERTO, se repite** | B destruyó sus scripts con `shred`; E/F no persistieron sus búsquedas en Drive; F no persistió sus lecturas de GitHub. El patrón sigue vivo en fase 6 (§4, ítems 6–8) |
| P5-3/P5-4 `vigilante_claves_cursor` sin bruto | **CERRADO en parte** | F bruto: `vigilante_claves_cursor` existe (`existe: true`); su contenido (índice 0, total 187) sigue citado de C/fase 3, no re-leído con bruto en fase 6 |
| P5-5 frente ajeno: "10 de 23" y "14 patrones" | **Sin novedad** | D re-midió el frente ajeno con sus propios números (0 claves del motor; 7 filas gossip, última 01:51Z). Los deslices de fase 5 quedan como corrección de texto pendiente, no re-verificados |
| Frente ajeno sigue sin publicar nada | **ABIERTO, sin cambio** | D §5: 0 claves del motor en Coord hasta ~08:00Z; 2 claves nuevas (steel/brightdata) no son del motor por nombre; último rastro gossip 01:51Z |
| 9 refs en 000 (E-2) | **ABIERTO** | G §4.1: no re-medidas en esta sonda; F las cita como dependientes de panel |
| dereckcito/zmra vivos sin anon | **ABIERTO** | No re-medidos en fase 6; F los cita como dependientes de panel |
| `tokens_estado`: 0 filas por anon vs 17 por Management API (¿RLS?) | **ABIERTO** | No tocado en fase 6 por ningún frente |
| UptimeRobot 0/19 up, falsa alarma permanente | **ABIERTO** | E §1.1: no re-medido aquí; H N25 lo lista como carencia |
| P9: 0 tarjetas pedidas en Drive | **ABIERTO** | G §4.1: heredado, sin explicar; fase 6 no lo toca |
| A-2 réplica: `statement_timeout` 120.000 ms, 15 conflictos, permiso anon A-7 | **ABIERTO** | F: no re-medido hoy (N6-17); dry-run 714/363/15 citado de fase 5 sin bruto nuevo |
| A-3 vigilante: pieza 2 (service_role) ausente | **ABIERTO** | F: 0 filas `coord_secret`/`service_role` para Coord (corroborado: solo `panteon_service_role_entry2` en los 1.144 nombres, sin relación) |
| A-4 enganche serie Canada | **ABIERTO** | A/E/F/G: `canada_estado_serie` 0 filas en todos los brutos |
| A-8 pg_net enfermo | **ABIERTO, confirmado** | A/C/E/G: ~81% no-200 estable; retención ~6 h (nuevo) |
| B-1 feeder V152/Pulso_V1 | **ABIERTO** | C/D/E: `pulso_v1_estado` y `espejo_v152_estado` = NO_SE en todos los brutos |
| B-3 fallback Groq (`gpt-oss-20b`) | **ABIERTO** | B: borrador sin aplicar; función viva idéntica a fase 2 (md5 verificado) |
| C-3 rotación `llm_*` por cuenta | **ABIERTO** | B: tablas no existen (`information_schema`, 0 filas); marcador con texto de bloqueo 2026-12-09 18:55Z |
| D-1/D-2 secretos (ahora 6 con origen, 6 D-2) | **PARCIAL** | D-1 corregido a 6 (D-8); D-2 sigue sin vía (N6-12) |
| E-1 crons Cloudflare 10 cuentas NO SÉ | **ABIERTO** | No re-medido en fase 6 |
| G-1 recorte Groq 14 dic | **ABIERTO** | B: página pública sigue 30/1.000 a las 07:52Z; faltan 4 días |
| G-2 (a) tope relay 2.000; (b) 2.ª copia corpus | **PARCIAL** | (a) relay 1.144/2.000 (57,2%), sin plan; (b) 2 ejemplares existen (D-9), falta la 2.ª en suelo compartido |
| C-1 Canada Pro cerrada por descarte | **CERRADO** (decisión) | Canada sigue caída (503, req 9995→10.003); reinicio del 9 dic no la restauró |
| Job 8 primera corrida 12:00Z hoy | **PENDIENTE con hora** | 0 filas a las ~07:53Z; comprobar desde las 12:05Z (criterios fase 5 §2) |
| Jobs 9/11 primera corrida 13 dic 05:00/06:00Z | **PENDIENTE con hora** | Verificación preparada en fase 5, sin cambios |

---

## 8. El borrador H — qué queda obsoleto y qué queda pendiente de E/F/G

H se escribió en paralelo, antes de que E/F/G entregaran, y lo marca honestamente ("PENDIENTE DE E/F/G"). Con E/F/G ya entregados:

- **Obsoleto:** H N11 ("5 filas de origen") → son 6 (D-8). H N25 ("corpus con un solo ejemplar") → 2 ejemplares (D-9). H órgano 14 (`ultima_vuelta` = vuelta del 7 dic como SÉ) → NO SÉ por D-1.
- **Pendiente resuelto por E/F/G:** §3.1 inmune/digestión (E entregó: deadman por edad, membrana ausente como mecanismo, corpus 25.641, E1 sin reserva); §3.2 reproducción/esqueleto (F entregó: YAML intactos sin aplicar, 6 secretos con origen, L7 232 hijos); §3.3 dependencias/SPF (G entregó: 24 dependencias D1–D24, 9 SPF, mapa por frecuencia).
- **Vigente:** el resto del mapa (órganos 1–20) cuadra con los informes de la tanda 1 y con esta verificación; la lista N1–N30 sigue siendo la lista de necesidades, con las tres correcciones de arriba.
- **Acción:** el frente de decisiones no debe usar H tal cual para N11/N25/órgano 14; debe tomar los valores de F (6 secretos), E (2 ejemplares) y esta verificación (NO SÉ en `ultima_vuelta`).

---

## 9. Pendientes con hora (para el coordinador)

- **2026-12-10 12:00 UTC:** primera corrida job 8 (`heartbeat_vigia_prueba`). Comprobar desde las 12:05 UTC (criterios fase 5 §2). A las ~07:53Z, 0 filas.
- **2026-12-10 12:30 UTC:** tercera corrida job 10 — verifica los 9 github pendientes (request_ids 9963–9971) y encola hf.
- **2026-12-10 12:00 UTC:** tercera corrida job 12 — se espera (29, 0, 29) o (0, 0, 0) según haya crecido relay entre tanto.
- **2026-12-13 05:00 / 06:00 UTC:** jobs 11 y 9 (verificación preparada en fase 5).
- **2026-12-14:** re-leer la página pública de límites de Groq (recorte 10/100 anunciado).
- **2027-01-04:** fin de la gracia de Canada (heredado, no re-verificado).

---

## 10. Fuentes y niveles

- Los 8 informes de fase 6 y sus 16 brutos JSON (listados en el encabezado), re-sumados por script en esta sesión; el informe de cierre de fase 5 y su verificación de consistencia.
- Nivel SÉ en cada cifra de §1 salvo donde se declara NO SÉ o INFIERO. Las discrepancias D-1–D-11 y el muestreo epistémico de §4 son el resultado, no una cautela añadida.
- Higiene verificada por grep (§5): 0 valores. Ningún valor de clave, token ni JWT se reproduce en este informe.

ρ(x) > 0. Zvvvvv.
