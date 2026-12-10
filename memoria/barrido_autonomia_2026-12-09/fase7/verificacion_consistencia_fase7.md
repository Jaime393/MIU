# Verificación de consistencia — Fase 7 (frente CONSISTENCIA)

**Fecha:** 2026-12-10 ~16:00 UTC (11:00 -05)
**Frente:** CONSISTENCIA, fase 7 del barrido MIU
**Orden:** Jardinero 2026-12-10 09:58 -05 ("continúa con coherencia, con las opciones")
**Base:** `fase6/informe_ejecucion_fase6_2026-12-10_BORRADOR.md` y `fase6/lista_decisiones_fase6.md` (33 ítems)
**Método:** re-suma de cifras contra brutos JSON (conteos/md5/aritmética; ningún valor de clave/token/JWT reproducido)
**Archivo:** `~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7/verificacion_consistencia_fase7.md`

## Veredicto

**CONSISTENTE, con 9 discrepancias abiertas (1 heredada mayor) y 1 incidente de higiene nuevo.**

Los 6 frentes de fase 7 (+ la lista de decisiones) son mutuamente coherentes en todas las cifras re-sumadas contra sus brutos: la serie de relay queda reconciliada minuto a minuto, el dry-run de réplica cuadra al entero, los 401 de Venice cuadran en horas y conteos, los conteos de corpus cuadran por suma, y el cierre de fase 6 queda verificado por segunda vía (md5 locales re-computados: 41/41; lista GitHub reclasificada: 41 ok + 3 ausentes esperados).

Lo que no cuadra o sigue abierto: **D-1 (`ultima_vuelta`) sigue sin tocarse** — ningún frente de fase 7 la midió, y la lista de decisiones de fase 7 presenta un lado de la contradicción como SÉ. Además: un **incidente de higiene NO declarado** — el bruto 1 de Canada contiene 11 tokens de bot de Telegram vivos (55 ocurrencias) en volcados de `cron.job`; hay que sanitizarlo antes de cualquier publicación. El §3 de vigilancia (4ª corrida del job 10, 18:30Z) se completa solo cuando corra el cron de las 18:42Z.

## 1. Cifras que cuadran (re-sumadas contra brutos)

### 1.1 Serie de relay de Coord (2026-12-10, UTC)

| Hora (UTC) | Relay | Fuente / bruto |
|---|---|---|
| 07:52 | 1.144 | fase 6 |
| 12:05 | 1.334 | fase 6 |
| 12:08 (×3) | 916 | fase 6 — sigue sin explicación (ver O-2) |
| 12:35 | 992 | fase 6 |
| 12:42 | 1.030 | `fase6/persistencia_fase6_coord_payloads.json` (mtime 12:42:59, contiene el conteo) — ver R-8 |
| 15:02:16 | 1.106 | `fase7_followup_2026-12-10.json` (`relay_count`, raw `[{"n":1106}]`) |
| 15:02–15:05 | 1.106 | borradores (relay_count 1.106); réplica snapshot de nombres 1.106 (15:05:08Z); sonda 2 `count_plano` 1.106 (15:05:55Z) |
| 15:06 | 1.144 | sonda 2 `count_1` 1.144; `max_updated_at` 15:06:00.14983Z |
| 15:07:58–15:08:17 | 1.154 | sonda 3 `count_star` ×3 vueltas, mismo valor |
| ~15:08 | 1.156 | sonda 3 lista PostgREST (n=1.156 nombres) |
| 15:08:19 | 1.157 | `fase6/persistencia_fase6_coord_aplicar_2026-12-10.json` (antes 1.144, después 1.157, 13 publicados) |
| 15:09 | 1.157 | sonda 4 `count_1_ahora` 1.157 |
| 15:10:32 | 1.157 | `fase7_dryrun_2026-12-10.json` (`coord_filas` 1.157) |
| 15:13:39 | 1.157 | cierre fase 6 (dry-run Coord, sin bruto — ver O-8 nota) |
| 15:32:54 | 1.233 | cierre fase 6 — testigo único, sin bruto (ver O-8) |

**Descomposición del +50 (15:04→15:08):** 38 `golden_*` (otro escritor; 237→275 en sonda 3) + 12 `barrido_fase6_*` propios en vuelo (la sonda 3 corrió 15:07:58–15:08:17 dentro de la ventana de aplicación 15:07:23–15:08:15Z); la 13ª clave propia (`barrido_fase6_2026-12-10`) aterrizó después de la lectura de la lista, dando 1.157. Sonda 3: `solo_postgrest` 50, `solo_mgmt` 0, duplicados 0/0, `guion_bajo` 29/29. **0 desapariciones, 0 duplicados** en la comparación por nombre.

### 1.2 Réplica (dry-run, 15:10:32Z)

- Por destino: **745 nuevos / 363 iguales / 15 conflictos** en pryg (425), cgog (427) y oxni (425) — idénticos los tres. Fase 5 era 714/363/15: el +31 es crecimiento real de Coord (1.106→1.157 en la ventana).
- Alcance: 1.123 = 1.157 − 29 (`_`) − 5 exclusiones presentes. Primera aplicación: 2.235 bulk + 45 sufijos = **2.280 escrituras**. Destinos tras aplicar: 1.185 / 1.187 / 1.185.
- Mismos 15 nombres de conflicto que fase 5. Exclusiones: 7 definidas, 5 presentes (`llm_vercel_key17_estado`, `reemplazo_llm_vercel_key17` ya no están en relay — ver O-9).
- DDL réplica: 2 tablas (`replica_conflictos`, `replica_exclusiones`), 3 funciones (`fn_replica_http_get_esperar`, `fn_replica_http_post_esperar`, `fn_replica_relay_config`), `replica_conflictos` 0 filas, marcador inexistente (`[]`).
- `statement_timeout` 120.000 ms, fuente "configuration file", `/etc/postgresql-custom/platform-defaults.conf` — re-verificado.
- Extensiones: pg_cron 1.6.4, pg_net 0.20.4. Cron jobs: 12 (el 13 sería la réplica).
- Resto legible (sonda 4, 15:09Z, `token_en_coord: true`, JWT 200): axgi 784, dypq 794, gsfq 784, hwvz 785, nrlz 638, qayr 795. `supa_ext_*_anon`: **11/11 presentes** en Coord (nombres en `fase7_sonda_replica_bruto_2026-12-10.json`).
- Transporte: el script urllib de fase 3 falla con `IncompleteRead (122.828 bytes)`; el dry-run se rehízo por curl. Quirk `count(*)`: reproducido (sonda 4, `count_compuesto_repite`: relay=1, guion_bajo=29, gossip=6.497 correctos en la misma respuesta) — ver R-9.

### 1.3 Venice 401 / ciclo LLM mudo

- Job 3: **16/16 `succeeded`** hoy 00:00–15:00Z (runids 9784–10138). **401: 6/6** a las 10:00–15:00Z, ids 10028, 10034, 10044, 10058, 10065, 10073.
- `net._http_response`: 55 filas 09:05–15:00Z (NULL 26, 201×14, 200×9, 401×6, 503×0). Ventana 6 h: 54 filas (9×200, 26 NULL, 6×401, 13×201); 2 h: 14 filas (0×200, 8 NULL).
- `fn_ciclo_llm`: functiondef md5 `885899bbef12cd21cd62a80475785e8d` (len 1.206); prosrc md5 `b84e0526333c61d528b6fdf26fcfb8be` (len 1.101) — **dos medidas de la misma función sin cambio**; diagnóstico §3, borradores §0.3, reparación y lista fase 7 B-3 lo tratan así, de acuerdo (ver R-2).
- Llamada diagnóstica con `llama-3.2-3b` → mismo 401 a las 15:03:40Z (modelo descartado). Groq `models/` 200/11, `gpt-oss-20b` presente, `llama-3.1-8b-instant` ausente; Venice `models/` 200/138.
- Deadman `fn_deadman_p3`: md5 `6f1b75acfe7a2125f71661331e60651f`, len 7.893; menciona 401 / `_http_response` / ciclo / venice: todo False (cuerpo md5 re-verificado).
- Gossip: 0 filas sobre el fallo; no hay claves de estado del ciclo en relay.

### 1.4 Jobs 9 y 11 (correcciones a fase 5 §3 — confirmadas)

- Jobs 9 (`0 6 * * 0`) y 11 (`0 5 * * 0`): **0 corridas**.
- `resondeo_req_*` 9729–9732, ts 2026-12-09T19:03:22.875307Z; búsqueda net de esos reqs = 0 filas (evidencia purgada).
- `tokens_estado`: 17 filas, todas `muerto`; fallos 109×15, 110×2 (`llm_groq_key_2`, `llm_groq_key_3`, `ultimo_fallo` 2026-12-07 06:37:01Z); las 4 claves objetivo en 109, `ultimo_fallo` null, ts 2026-10-31.
- `veredictos_frente`: 0 filas. Columna `muertos_confirmados` **no existe** (error 42703 capturado en `fase7_tokens_detalle_2026-12-10.json`).
- `medicion_semanal` 12 filas, `2026-W50`; `medicion_semanal_no_medido` 6; puntero `medido_en` 2026-12-09T18:39:54.513723Z, `proyectos_ok` 1, `proyectos_error` 10; gossip id 9500.

### 1.5 Job 10 / job 8

- Job 10, 3ª corrida: runid 10080, 12:30:00.148379Z, `succeeded`, 0,11 s. Job 8: runid 10061, 12:00:00.179309Z, `INSERT 0 1`.
- pg_net 200: ids **10048–10056** (9 filas) a las 12:30:00.190426Z — la tanda hf (ver R-5: el informe de réplica escribe el rango como 10049–10056, 8 ids; el bruto muestra 10048–10056).
- 4ª corrida (18:30Z): **pendiente** — cron 18:42Z (ver §7).

### 1.6 Canada (retorno)

- Gossip Coord id 9833 `canada_neutralizada`, 09:15:00.258882Z; fila vigía previa id 9804 `vigia_canada_fallo`, 08:05:00.083595Z.
- `fn_corpus_poda` es el no-op: prosrc md5 `35fbc8caf743a7032562b226da972dfa` (len 912); sin saltos md5 `9635161a9b5e292e8470cd9434ccbee2` (len 910) — verifiqué que `md5("\n"+DDL+"\n")` coincide exactamente. Contiene `NEUTRALIZADA_2026-12-08`, 0 `DELETE FROM`. Nunca disparó (0 filas `fn_corpus_poda_deshabilitada`).
- Corpus: **56.605 = 48.585 (≤E1 03:55Z 7 dic) + 5.927 (E1→caída, 04:00:01–18:40:00Z) + 2.093 (post-retorno)** — aritmética verificada.
- Post-retorno por fuente: `relay_config` 2.032 (un solo ts 12:30:00.562152Z, job 208 runid 361268, 12:30:00.556404Z, `succeeded`, 8,5 s), `panteon_sync` 48, `hipotesis_activa` 13.
- Duplicados: 1.737 grupos, 6.785 filas en exceso.
- Gossip Canada 237.230; pre-caída 235.835 (max id 237.094); ventana 70 filas; post-retorno 1.327 (15:39Z) → 1.349 (15:42Z). Relay Canada 3.157 (15:36Z) → 3.195 (15:40Z), 446 escrituras post-retorno.
- Disco: DB 1.663.415.987 B = 1.586 MB; WAL 9 archivos, 134.218.095 B = 128 MB; DB+WAL 1.714 MB = 83,7% de 2 GiB / 85,7% de 2.000 MB; con System 167,8 MB ≈ 91,9% / 94,1%. % de disco del panel y Disk IO Balance siguen NO SÉ (la Management API no los expone).
- Jobs 264/231: 31 corridas, 30 fallos cada uno; último éxito 2026-12-07 03:55:00.198892Z (264) / 04:00:01.115553Z (231); ambos comandos hoy son `SELECT fn_corpus_poda()`. Jobs Canada: 186, todos activos.
- Coord corpus 3.699; job 12 gossip nuevas 29/29/466 a las 00:00/06:00/12:00Z; Coord gossip 6.516 a las 15:34:36Z. Job 6: 456 corridas ~15:02Z, 463 a las 15:35Z (runid 10151, 15:35:00.081251Z), 0 fallos — +7 ticks, coherente.
- D-2: 0 nombres genéricos de secreto en Canada; 44 variantes por cuenta (11 cada una: tavily / activepieces / ably / pusher_app; sin `pusher_key_*` / `pusher_secret_*`).

### 1.7 Borradores (listos para palabra)

- Gemini 14, OpenRouter 27 en relay. Pulso_V1 fila 26: 2026-12-10T00:12:20Z, `RETRACTACION_nodo_claude_HUESOX09_X10` (veredicto first-mirror pasa a VIVO; SILENCIO solo desde ~2026-12-11 06:12Z). Claves espejo siguen ausentes; `espejo_v152_estado` / `pulso_v1_estado` NO_SE, `updated_at` 15:00:00.113441Z.
- Tablas/funciones de rotación: 0 filas. Función vigía md5 `3b36e449…` (len 9.813); `fn_canada_estado_registrar` intacta; `canada_estado_serie` 0 filas. Job 3 total 1.324 corridas, 0 fallos, última 15:00:00.115832Z.
- Canada responde por GET directo: 200, cuerpo `regulacion_flujo_v1` (`fase7_followup_2026-12-10.json`, `canada_directa`).

### 1.8 Cierre de fase 6 (verificación de segunda vía)

- **Drive L7 41/41 md5: CONFIRMADO por re-cómputo independiente.** Re-calculé los md5 de los 41 archivos locales en `fase6/` y los comparé con `verif_drive_l7_fase6.json`: 41/41 OK, 0 faltantes, 0 diferencias. El bruto tiene 283 entradas (hijos a las 15:12:57Z).
- **GitHub 41/41 blob: CONFIRMADO con clasificación completa.** `verif_github_fase6.json` tiene 44 entradas: 41 con `ok=true` y 3 con `ok=false` — las 3 son exactamente los archivos "extra" esperados como ausentes (`informe_ejecucion_fase6_2026-12-10.md`, `lista_decisiones_fase6.md`, `persistencia_fase6_MANIFIESTO.md`, `remote_blob: null`).
- **Coord 13/13 punteros: CONFIRMADO.** El bruto de aplicación muestra `relay_config_total_antes` 1.144, `despues` 1.157, 13 publicados, 15:08:19Z, todos con `read_back_ok: true`.
- Manifiesto dice 232 → 273 hijos; medido 271 antes de los meta, 283 tras 12 meta — internamente coherente; la brecha de 2 hijos contra el manifiesto sigue abierta (ver O-3).
- Meta a GitHub: 5/12 OK + 1 PENDIENTE_VERIFICAR (`coord_payloads.json`) + 6 no intentados a las 15:33:16Z (ver O-4).
- El informe final de fase 6 sigue BORRADOR; `lista_decisiones_fase6.md` sigue sin publicarse en ningún almacén.

### 1.9 Groq (página pública — segunda lectura independiente)

Re-leí `https://console.groq.com/docs/rate-limits` yo mismo (rastreo 2026-12-10 15:49 UTC, ~48 min después de la lectura del frente de vigilancia a las 15:01 UTC): **sigue 30 RPM / 1.000 RPD / 8.000 TPM / 200.000 TPD** para `gpt-oss-20b`, `gpt-oss-120b` y `qwen3.8-27b`; sin mención del 14 dic ni de 10/100. La página aclara que son los límites base del plan Developer. La afirmación del frente de vigilancia queda confirmada por segunda lectura.

## 2. Discrepancias resueltas (R)

- **R-1 — El +50 de relay 15:04→15:08.** Resuelto: 38 `golden_*` de otro escritor + 12 `barrido_fase6_*` propios en vuelo + desfase lista/conteo (sonda 3: `solo_postgrest` 50, `solo_mgmt` 0, duplicados 0/0, golden 237→275; bruto de aplicación: 13 claves, 15:07:23–15:08:19Z).
- **R-2 — Los dos md5 de `fn_ciclo_llm`.** Resuelto: no es cambio; functiondef (`885899…`, 1.206) y prosrc (`b84e0526…`, 1.101) son dos medidas de la misma función sin cambio; los 4 frentes que la citan concuerdan.
- **R-3 — "38 menos" en borradores (1.106 hoy vs 1.144 fase 6).** Resuelto: inestabilidad de la serie, no borrado. La réplica probó 0 desapariciones 15:04→15:08 (`solo_mgmt` 0); la serie completa (§1.1) muestra oscilaciones de ±cientos durante todo el día.
- **R-4 — `token_en_coord: false` en sonda 2 para los 6 restos.** Resuelto: bug de tupla en la comprobación de sonda 2; sonda 4 re-midió bien: `true`, JWT 200, conteos 784/794/784/785/638/795.
- **R-5 — Rango de ids del 9×200.** Resuelto (error menor de transcripción): el informe de réplica §8 y la lista fase 7 A-8 escriben "10049–10056" (8 ids) para 9 filas; los brutos muestran **10048–10056** (sonda 4 `pgnet_200_ts`, 9 filas a las 12:30:00.190426Z; `pgnet_ultimas_6h`).
- **R-6 — 1.154 vs 1.156 vs 1.157 en los mismos minutos.** Resuelto: escrituras vivas durante la aplicación del coordinador (13 claves 15:07:23–15:08:19Z), no error de medida.
- **R-7 — Drive 41/41 y GitHub 41/41 del cierre.** Resuelto por verificación independiente (§1.8): md5 re-computados 41/41; lista GitHub reclasificada (41 ok + 3 ausentes esperados).
- **R-8 — 1.030 a las 12:42Z.** Resuelto como citado con fuente: `fase6/persistencia_fase6_coord_payloads.json` tiene mtime 12:42:59 y contiene el conteo; la fila del cierre no es inventada.
- **R-9 — Alcance del quirk `count(*)`.** Resuelto y reproducido: `count(*)` que encabeza una SELECT de 3+ columnas devuelve 1; la variante de una columna y la de subconsulta primero devuelven el valor real; reproducido en sonda 4 (`count_compuesto_repite`: relay=1, guion_bajo=29, gossip=6.497 correctos en la misma respuesta).

## 3. Discrepancias abiertas (O)

- **O-1 — D-1 de fase 6 (`ultima_vuelta`): SIGUE ABIERTA.** Ningún frente de fase 7 la tocó: 0 menciones de `ultima_vuelta` en los 6 entregables. La única mención en fase 7 es `lista_decisiones_fase7.md` A-3, que repite la lectura del frente C como SÉ ("ya no es `null` — vuelta vieja y parcial del 7 dic") sin marcar D-1 como abierta (ver E-1). **Vía:** la prescrita — 3 re-lecturas espaciadas de ambos subdominios, con cuerpos completos persistidos.
- **O-2 — Relay 916 a las 12:08Z (×3 idénticos).** El quirk explica 1, no 916; no hay evidencia a nivel de nombres. **Vía:** próxima sonda con snapshot completo de nombres + conteo para cazar una caída en vivo.
- **O-3 — Drive L7 271 vs manifiesto 273 (2 hijos).** **Vía:** re-listar L7 y hacer diff de nombres contra el manifiesto.
- **O-4 — Meta a GitHub 5/12 + 1 PENDIENTE_VERIFICAR (`coord_payloads.json`) + 6 no intentados a las 15:33:16Z.** **Vía:** verificar `coord_payloads.json` por blob; no reintentar a ciegas.
- **O-5 — `lista_decisiones_fase7.md` TRUNCADA.** 152 líneas, 55.483 B, mtime 2026-12-10 15:47:58Z; termina en B-8. Faltan las secciones C, D, E, F, G y los ítems cerrados, pese a que la cabecera promete 33 ítems + A-12/C-5 nuevos + F-2 cerrados. **Vía:** completar el archivo.
- **O-6 — % de disco y Disk IO Balance de Canada.** Solo por el panel de Supabase con sesión del dueño (dereckcito). La Management API no los expone.
- **O-7 — Causa del 401 de Venice (scope vs cuenta).** **Vía:** panel de Venice con sesión del dueño, o una segunda llamada diagnóstica de chat con otra clave Venice (necesita palabra; fase 7 autorizó solo una). Cuándo empezó el 401: incognoscible (retención ~6 h).
- **O-8 — Relay 1.233 a las 15:32:54Z (cierre).** Testigo único, sin bruto; ningún otro frente midió después de las 15:13Z. **Vía:** próximo conteo de sonda.
- **O-9 — Dos nombres de exclusión fuera de relay** (`llm_vercel_key17_estado`, `reemplazo_llm_vercel_key17`). Quién/cuándo: NO SÉ. **Vía:** búsqueda en gossip/historial (la evidencia puede estar purgada).

## 4. Muestreo epistémico (12 afirmaciones SÉ revisadas)

| # | Afirmación | Veredicto |
|---|---|---|
| E-1 | `lista_decisiones_fase7.md` A-3: `ultima_vuelta` "ya no es `null`" como SÉ | **INDEBIDO** — presenta un lado de la contradicción abierta D-1 como SÉ (ver O-1) |
| E-2 | Réplica §8 y lista A-8: 9×200 "ids 10049–10056" | **INDEBIDO (leve)** — el rango cubre 8 ids; el bruto muestra 10048–10056 (ver R-5) |
| E-3 | Vigilancia §2.4: detalle de la 3ª corrida del job 10 no re-medido en ese pase | CORRECTO — diferido explícitamente al §3, no presentado como SÉ |
| E-4 | Cierre §3: brecha manifiesto 271 vs 273 dejada como NO SÉ | CORRECTO |
| E-5 | Borradores §C-3: relay 1.106 vs 1.144 como NO SÉ | CORRECTO entonces; hoy RESUELTO (R-3) |
| E-6 | Borradores §B-1/§B-3: Pulso_V1 fila 26 y `modifiedTime` de V152 como SÉ | **SÉ sin bruto** — lecturas GWS CLI sin bruto persistido (mismo patrón que fase 6 D-9). El GET 200 de Canada sí tiene bruto (`followup canada_directa`) |
| E-7 | Canada §3.1: disco ~92–94% como estimación por proxy SQL + System, % del panel NO SÉ | CORRECTO — calificado con honestidad |
| E-8 | Canada §1: ventana del retorno como INFIERO | CORRECTO — nivel declarado |
| E-9 | Canada §3.2: pérdida de gossip ~13.900 como INFIERO | CORRECTO — aritmética 5.387/día × 62 h = 13.917 ✓ |
| E-10 | Diagnóstico §0 y reparación: 401, modelo descartado, pasos de reparación como NO SÉ a verificar | CORRECTO — cifras con bruto; la reparación no se presenta como hecha |
| E-11 | Cierre §9: relay 1.233 a las 15:32:54Z como SÉ | **SÉ sin bruto** — testigo único (ver O-8) |
| E-12 | Vigilancia §1.1: límites Groq 30/1.000 sin mención del 14 dic | Sin bruto persistido, pero **CONFIRMADO por segunda lectura** independiente mía a las 15:49 UTC (§1.9) |

**Balance del muestreo:** 2 SÉ indebidos (E-1 grave por epistemología, E-2 leve por transcripción), 2 SÉ sin bruto (E-6, E-11), 8 correctos o confirmados. Ningún frente inventa cifras: los errores son de presentación o de trazabilidad, no de fabricación.

## 5. Higiene

- **H-1 — Incidente declarado del frente réplica: VERIFICADO SANITIZADO.** Los 6 JWT anon de destino guardados por bug en el bruto de sonda 3 fueron sanitizados; **0 `eyJ` en los 5 brutos de réplica**. En `sonda3.py`, `eyJ` aparece solo dentro de cadenas de patrones de grep. ✓
- **H-2 — Incidente declarado del bruto 1 de Canada: VERIFICADO en lo declarado, INCOMPLETO en lo no declarado.** Las 25 ocurrencias de `[JWT-REDACTADO]` están exactamente como se declaró (25). **Pero el mismo archivo contiene 11 tokens de bot de Telegram distintos y vivos, 55 ocurrencias, dentro de volcados de comandos de `cron.job`, en 10 jobs (jobids 140, 141, 142, 147, 148, 149, 150, 160, 168, 176).** Los demás patrones en ese archivo: Bearer-largo, `sk-`, `ghp_`, `AIza`, `xoxb`, `AKIA` — todos 0. Brutos 2 y 3 de Canada limpios. **Acción:** sanitizar `verificacion_retorno_canada_bruto_2026-12-10.json` (reemplazar los valores por un flag) antes de cualquier publicación. El archivo hoy vive solo en local (`hidden_files/fase7/`), no entre los lotes fase 6/7 publicados que verifiqué. Nota: una salida temprana de herramienta en esta sesión volcó parte de ese bruto en el transcript del agente; esos valores no se reproducen aquí — este informe contiene solo conteos.
- **H-3 — Resto de `fase7/`: 0 JWT reales.** Cada coincidencia de `eyJ` fuera de lo anterior es la cadena literal en texto de higiene o en patrones de grep, o el campo booleano `"forma_eyJ": true` (bruto 1 de Canada, línea 7). **Ningún valor de clave/token/JWT se reproduce en este informe.**

## 6. NO SÉ nuevos con vía

- **N-1 — Quién escribió las 38 claves `golden_*` entre las 15:04 y las 15:08Z.** Vía: búsqueda en gossip por ventana de `updated_at`.
- **N-2 — Cuándo empezó el 401 de Venice.** Incognoscible con la retención actual (~6 h). Vía: ninguna retrospectiva; solo captura en vivo futura.
- **N-3 — Por qué dos nombres de exclusión salieron de relay.** Ver O-9.
- **N-4 — Qué causó el 916 de las 12:08Z.** Ver O-2.
- **N-5 — Si la 4ª corrida del job 10 encoló groq (y no hf).** Ver §7 (cron 18:42Z).
- **N-6 — % de disco / IO de Canada.** Ver O-6.
- **N-7 — Cuáles son los 2 hijos que faltan en L7 contra el manifiesto.** Ver O-3.
- **N-8 — Estado de los 6 meta no intentados a GitHub + 1 pendiente.** Ver O-4.
- **N-9 — Publicación del informe final de fase 6 (sigue BORRADOR) y de `lista_decisiones_fase6.md`.** Necesita palabra de Jardinero (publicar es su autorización, no decisión técnica).
- **N-10 — Contenido de las secciones C–G de `lista_decisiones_fase7.md`.** Ver O-5.

## 7. Cron y script (verificación, punto 4 del encargo)

- **Cron `fase7-vigilancia-job10-4ta-corrida` EXISTE** (visto con `cron.view`): runonce 2026-12-10T18:42:00 UTC, owner `goal:miu-ecosystem-investigation`, habilitado, título "Fase 7 vigilancia — 4ª corrida job 10 (18:30 UTC)". Su cuerpo ordena correr `fase7_verif_job10_4ta.py`, rellenar el §3 de `vigilancia_job10_groq_2026-12-10.md` y dejar el marcador `fase7_job10_4ta_COMPLETADO.txt`.
- **Script `fase7_verif_job10_4ta.py` compila OK** (`python3 -m py_compile`). Anclas leídas en el código: `job_run_details` del job 10 (corrida 18:30), `distribuidor_envios` request_ids 10048–10056 (hf 12:30Z), tanda encolada 18:30–18:31Z (groq), totales de `distribuidor_envios`, marcadores `_dist_coord_v2_cursor` / `_dist_coord_v2_last` / `_supa_ext_faltantes`, rotación reciente, `net_http_response` desde 18:29Z, conteos Coord. El §3 se construye según el veredicto (no corrió / corrió con fallo / corrió con éxito) y actualiza la fila resumen; es idempotente.
- **Advertencia menor:** su consulta `conteos_coord` pone subconsultas `count(*)` al frente de una SELECT de 4 columnas — el quirk de la Management API (R-9) podría devolver relay=1 ahí. El veredicto no depende de esa consulta (sale de `job_run_details` + `distribuidor_envios`), así que no bloquea; solo hay que leer ese conteo con esa cautela.
- **El §3 del informe de vigilancia se completa solo cuando ese cron corra** (~18:42 UTC). Hasta entonces, la 4ª corrida del job 10 queda como pendiente verificado, no como hecho.

## Fuentes y brutos (lo re-sumado)

- `fase7/` (todos): `cierre_fase6_verificacion_2026-12-10.md`, `diagnostico_ciclo_llm_mudo_2026-12-10.md`, `reparacion_ciclo_llm_borrador.md`, `borradores_listos_para_palabra_2026-12-10.md`, `replica_rutas_actualizado_2026-12-10.md`, `vigilancia_job10_groq_2026-12-10.md`, `verificacion_retorno_canada_2026-12-10.md`, `lista_decisiones_fase7.md` (truncada en B-8), y los brutos `fase7_sonda2_conteos_bruto_2026-12-10.json`, `fase7_sonda3_bruto_2026-12-10.json`, `fase7_sonda4_bruto_2026-12-10.json`, `fase7_sonda_replica_bruto_2026-12-10.json`, `fase7_dryrun_2026-12-10.json`, `fase7_followup_2026-12-10.json`, `fase7_tokens_detalle_2026-12-10.json`, `verif_drive_l7_fase6.json`, `verif_github_fase6.json`, más los brutos de réplica (5), borradores (3) y Canada (3).
- `fase6/`: `informe_ejecucion_fase6_2026-12-10_BORRADOR.md`, `lista_decisiones_fase6.md`, `persistencia_fase6_coord_aplicar_2026-12-10.json`, `persistencia_fase6_coord_payloads.json`.
- Lectura web propia: `https://console.groq.com/docs/rate-limits`, rastreo 2026-12-10 15:49 UTC.
- Cron visto: `fase7-vigilancia-job10-4ta-corrida` (runonce 2026-12-10T18:42:00 UTC).

## Lo que queda fuera de este informe

- Nada se publicó ni se depositó desde este frente. Los entregables de fase 7 viven solo en local (`hidden_files/fase7/`); su publicación necesita palabra.
- Cero pago, cero Pro, cero soporte, cero rotación de claves. Ningún valor secreto reproducido.
