# Vigilancia — job 10 (4ª corrida), job 12 (18:00 UTC), Groq y preparación jobs 9/11 — Fase 8

**Fecha:** 2026-12-10. **Frente:** VIGILANCIA (job 10, job 12, jobs 9/11, recorte Groq).
**Orden:** Jardinero, 2026-12-10 12:47 -05 ("Continua con coherencia").
**Método:** solo lectura. Anon Coord desde volcado local → PAT por PostgREST
(fila `supa_sbp_jaimepviccente`) → Management API
`POST /v1/projects/fepyzxwyneervidlybvi/database/query` (patrón V3, skill
`miu_api_direct`). Páginas públicas de Groq por lectura de texto (sin consola:
fuera de alcance). Cero pago, cero Pro, cero soporte, cero rotación de claves.
Ningún valor de clave, token ni JWT en este informe ni en los brutos: solo
nombres, conteos, códigos HTTP y marcas de tiempo.
**Brutos:** `fase8_baseline_job12_2026-12-10.json`,
`fase8_job12_funcion_2026-12-10.json` (sanitizado, ver §6),
`fase8_job12_basal_2026-12-10.json`,
`fase8_prep_jobs9_11_2026-12-10.json`,
`fase8_verif_job12_1800_2026-12-10.json`,
`fase8_verif_job10_4ta_2026-12-10.json`,
`fase8_verif_job10_correccion_2026-12-10.json`,
`fase8_relay_diff_2026-12-10.json` (este directorio).
Scripts: `fase8_baseline_job12.py`, `fase8_job12_funcion.py`,
`fase8_job12_basal.py`, `fase8_prep_jobs9_11.py`,
`fase8_verif_job12_1800.py`, `fase8_verif_job10_4ta.py`,
`fase8_verif_job10_correccion.py`, `fase8_relay_diff.py`.

---

## 1. Groq — recorte del 14 dic: sigue solo anunciado en lo visible

**Lectura:** 2026-12-10 17:49 UTC (crawl de ambas páginas <1 min antes de la
lectura; tercera lectura del día: fase 7 leyó 15:01Z y 15:49Z).

### 1.1 Página pública de rate limits — sin cambio

`https://console.groq.com/docs/rate-limits`, leída 2026-12-10 17:49 UTC.
Sigue mostrando **30 RPM / 1.000 RPD / 8.000 TPM / 200.000 TPD** para
`openai/gpt-oss-120b`, `openai/gpt-oss-20b` y `qwen/qwen3.8-27b`
(`openai/gpt-oss-safeguard-20b`: 3 RPM / 1.000 RPD / 2.000 TPM / 200.000 TPD;
Whisper: 20 RPM / 2.000 RPD / 7.200 ASH / 28.800 ASD). Sin mención del
14 dic ni de 10 RPM / 100 RPD en ninguna línea de la página leída.
El texto de la propia página sigue diciendo que los límites mostrados son
"the base limits for the Developer plan" — la tabla leída es la del plan
Developer, no una tabla etiquetada Free; la distinción Free vs Developer en
esa tabla sigue siendo NO SÉ sin consola (mismo matiz que fases 6 y 7).
La página remite los límites exactos por organización a la página Limits de
la consola (login, fuera de alcance).

**Veredicto:** el recorte del 14 dic (10 RPM / 100 RPD) **no ha entrado en
vigor en lo visible**. Sigue solo anunciado por terceros: email de Groq del
1 dic 2026 y tres fuentes independientes que lo recogen (fase 7 §1.1).
Faltan 4 días para el 14 dic.

### 1.2 Página de deprecations — sin novedad

`https://console.groq.com/docs/deprecations`, leída 2026-12-10 17:49 UTC.
Ningún anuncio nuevo: la entrada más reciente sigue siendo `groq/compound`
y `groq/compound-mini` (anunciado 24 ago 2026, shutdown 21 sep 2026).
Confirmado lo ya sabido: `llama-3.1-8b-instant` y `llama-3.3-70b-versatile`
shutdown 08/16/26; `qwen/qwen3.6-27b` shutdown 09/14/26. Nada sobre el 14 dic.

### 1.3 Consecuencia vigente (sin cambio, G-1)

El recorte no amenaza al fallback B-3 (máx. 24 llamadas/día < 100 RPD).
El único punto donde podría morder sigue siendo `oracle-ask-v24` (118
filas/24 h en fase 1 bebiendo de 1–2 claves Groq): si esas claves comparten
una sola organización Groq, 118 > 100 RPD rozaría el recorte. NO SÉ
cuántas organizaciones distintas hay detrás de esas claves ni si sus 118
filas son 118 llamadas. Re-verificar la página pública después del 14 dic.

---

## 2. Job 12 `corpus-sync-v2-6h` — corrida 18:00 UTC — **CORRIÓ, ÉXITO**

**Lectura:** 2026-12-10 18:55 UTC (Management API).

**Cuarta corrida del día: 2026-12-10 18:00:00.199153Z, `succeeded`, runid
10205, duración 0,32 s, `return_message: "1 row"`.** Historial del día
4/4 `succeeded` (00:00 runid 9779, 06:00 runid 9921, 12:00 runid 10063,
18:00 runid 10205).

**Qué insertó/convergió (SÉ):**

- Gossip `corpus_sync_v2` nueva: id 10153, ts 2026-12-10 18:00:00.199192Z,
  payload `{nuevas: 492, conflictos: 0, examinadas: 492}`.
- `corpus_busqueda`: 3.699 → **4.191 filas (+492)**, max_ts
  2026-12-10 18:00:00.199192Z. Las últimas insertadas son preguntas
  `relay config <clave>` con fuente `relay_config` (p. ej.
  `barrido_fase7_replica_2026-12-10`, `golden_groq_6217`,
  `barrido_fase7_decisiones_2026-12-10`, `heartbeat_estado`, `_sync_ts`).
- `corpus_sync_estado`: 1.124 → **1.608 filas (+484)**, max_vista
  2026-12-10 18:00:00.199192Z. (492 examinadas, 484 filas nuevas de
  estado: 8 claves ya tenían fila de estado con hash distinto.)
- **Marcador `_corpus_ts` NO avanzó:** su valor sigue siendo
  `2026-12-10 12:00:00.19926+00` tras la corrida de las 18:00Z.
  No es fallo de la corrida: `fn_corpus_sync_v2()` no escribe esa clave
  (leído su `prosrc` hoy); `_corpus_ts` no es un marcador fiable de las
  corridas del job 12 — la telemetría que manda es el gossip
  `corpus_sync_v2` con su payload. `updated_at` de `_corpus_ts` sigue en
  2026-10-17.
- Telemetría del día: 00:00Z 29/0/29; 06:00Z 29/0/29; 12:00Z 466/0/466;
  **18:00Z 492/0/492** (nuevas/conflictos/examinadas). Cero conflictos en
  las 4 corridas.
- `relay_config` durante la ventana: 1.324 (17:50Z) → 1.096 (18:55Z).
  No es pérdida: es la rotación `golden_*` medida en §5 (228 claves
  viejas fuera, 228 nuevas dentro, entre las 15:05Z y las ~19:00Z).

---

## 3. Cuarta corrida del job 10 (18:30 UTC) — **CORRIÓ, ÉXITO** (verificación independiente del mecanismo fase 7)

**Lectura:** 2026-12-10 18:55–19:00 UTC (Management API).

### 3.1 El mecanismo fase 7 funcionó (consumido, no duplicado)

- Cron `fase7-vigilancia-job10-4ta-corrida` verificado antes: EXISTE,
  enabled, runonce 18:42 UTC. **Marcador producido:**
  `fase7_job10_4ta_COMPLETADO.txt`, mtime 2026-12-10T18:45:22Z, contenido
  "4a corrida job 10 verificada: 2026-12-10 18:45 UTC. Veredicto:
  **CORRIÓ, ÉXITO**". Bruto fase 7
  `fase7_verif_job10_4ta_2026-12-10.json` (18:45:13Z) + §3 rellenado en
  `vigilancia_job10_groq_2026-12-10.md`. No se creó ningún cron duplicado.
- **Incidencia del verificador fase 7 (resuelta por el propio mecanismo,
  no es fallo del job 10):** la primera ejecución de su script falló con
  HTTP 400, error 42703 — la columna `created_at` NO existe en
  `distribuidor_envios`; la columna real es `encolado_ts`. El cron
  corrigió las 3 consultas y re-ejecutó limpio (bruto complemento
  `fase7_verif_job10_4ta_complemento_2026-12-10.json`). Mi primer script
  de verificación independiente cometió el mismo error (las 3 consultas
  con `created_at` devolvieron 42703); lo corregí con el esquema real
  (leído de `information_schema`: `id, proveedor, ref_destino,
  request_id, encolado_ts, estado, status_code, verificado_ts`) y
  re-verifiqué todo por vía independiente
  (`fase8_verif_job10_correccion_2026-12-10.json`).

### 3.2 Veredicto independiente (SÉ, `cron.job_run_details` + `distribuidor_envios`)

**Cuarta corrida: 2026-12-10 18:30:00.127559Z, `succeeded`, runid 10221,
duración 0,127 s, `return_message: "1 row"`.** Historial del día 4/4
`succeeded` (00:30 runid 9796, 06:30 runid 9937, 12:30 runid 10080,
18:30 runid 10221).

**Qué verificó (SÉ, `distribuidor_envios`, que sí persiste):**

- **Los 9 hf encolados a las 12:30Z (request_ids 10048–10056): 9/9
  `estado=ok`, `status_code=200`**, `verificado_ts`
  2026-12-10 18:30:00.127624Z, `encolado_ts` 2026-12-10 12:30:00.146509Z.
  (Coincide exactamente con el §3 de fase 7.)
- **Encoló la tanda siguiente: 9 envíos groq** (request_ids 10100–10108),
  `estado=pendiente`, `status_code` null, `verificado_ts` null,
  `encolado_ts` 2026-12-10 18:30:00.127624Z — pendientes hasta la corrida
  de las 00:30 UTC del 11 dic (diseño v2.1 en dos fases).
- **`distribuidor_envios`: 72 filas totales** (63 ok, 9 pendiente,
  0 en `fallo`, 0 en `sin_respuesta`). Por proveedor/estado: gemini ok 18,
  github ok 18, groq ok 9 + pendiente 9, hf ok 18.
- **Marcador `_dist_coord_v2_last`:**
  `12-10 18:30|prov=groq|encolados=9|saltados=0|keys=99|ref=all|chequeo=ok:
  0 faltantes|verif_prev ok=9 fallo=0 sin_resp_1h=0 aun_pendientes=0 |
  hf/axgivfmedgnyfktknmfl:ok(200); … (9 hf ok(200))`.
- **Cursor:** `gemini|2026-12-10 18:30 UTC`.
- **Chequeo `supa_ext`:** `ninguna|2026-12-10 18:30 UTC`.
- **`distribuidor_rotacion`:** 9 refs groq con `ultimo_envio`
  2026-12-10 18:30:00.127624Z, `envios_ok=2`, `envios_fallo=0`; los 9 hf
  con `ultimo_envio` 12:30:00.146509Z.
- **Matiz en los marcadores (igual que fase 7):**
  `_dist_coord_v2_last`, `_dist_coord_v2_cursor` y `_supa_ext_faltantes`
  traen valores actuales (18:30 UTC) pero su `updated_at` sigue congelado
  en 2026-12-09 18:39:34 — la función actualiza el valor sin tocar
  `updated_at`. El valor manda; el `updated_at` no es fiable para estos
  marcadores.

### 3.3 Observaciones

- **`net._http_response` en la ventana 18:29Z+:** 10 respuestas 200/201
  a las 18:30:00.192468Z (ids 10099–10108: 3×200, 7×201 — los envíos groq
  y verificaciones de la corrida) + **1 fila DNS sin resolver** a las
  18:30:00.192468Z (id 10098, `status_code` null, "Couldn't resolve host
  name") + otra igual a las 18:45:00Z (id 10109). Origen NO SÉ; no es
  efecto del job 10: los 9 groq encolados existen (request_ids
  10100–10108) y la verificación hf es 9/9 ok 200. El patrón "Couldn't
  resolve host name" cada 15 min ya se registró en fase 7.
- **Tercera corrida (12:30Z) re-verificada al pasar:** runid 10080,
  `succeeded`, encoló los 9 hf 10048–10056 que esta corrida verificó.

---

## 4. Preparación jobs 9 y 11 (13 dic) — basal re-verificado hoy, correcciones de fase 7 confirmadas

**Lectura basal:** 2026-12-10 17:52 UTC (Management API).
**2026-12-13 es domingo, semana ISO 50** (verificado con
`date -d 2026-12-13` → Sunday, semana 50).

### 4.1 Lo que sigue válido de fase 7 §2 (SÉ, re-medido hoy)

- **Job 11** `resondeo-excluidos-semanal` (jobid 11): schedule
  `0 5 * * 0`, active=true, comando `SELECT fn_resondeo_excluidos();`.
  **0 corridas** en `cron.job_run_details` (esperado, aún no es su día).
- **Job 9** `medicion-semanal` (jobid 9): schedule `0 6 * * 0`,
  active=true, comando `SELECT public.fn_medicion_semanal(NULL)`.
  **0 corridas** en `cron.job_run_details`.
- Las 4 filas `resondeo_req_*` siguen exactamente como el 9 dic
  (ts 2026-12-09T19:03:22.875307Z, req **9729–9732**):
  `resondeo_req_groq_api_key_3` (9729), `resondeo_req_groq_key3` (9730),
  `resondeo_req_llm_groq_key_4` (9731), `resondeo_req_llm_groq_key_5` (9732).
- **Job 9, basal sin cambio:** `medicion_semanal` 12 filas, semana
  `2026-W50`; `medicion_semanal_no_medido` 6 filas; puntero
  `medicion_semanal_ultima` con `medido_en` 2026-12-09T18:39:54.513723Z,
  `semana_id` `2026-W50`, `proyectos_ok` 1, `proyectos_error` 10;
  última fila gossip `tipo=medicion_semanal` id 9500, 2026-12-09 18:39:54Z,
  `origen=pg_cron-medicion-semanal`.
- **Job 10, basal hoy (3/3):** corridas 00:30 runid 9796, 06:30 runid 9937,
  12:30 runid 10080, las 3 `succeeded` (`return_message: "1 row"`).
- **Job 12, basal hoy (3/3 antes de las 18:00Z):** corridas 00:00 runid 9779,
  06:00 runid 9921, 12:00 runid 10063, las 3 `succeeded`.

### 4.2 Correcciones de fase 7 a fase 5 §3 — RE-CONFIRMADAS en vivo hoy

**(a) La columna `muertos_confirmados` NO EXISTE en `tokens_estado`.**
Esquema re-leído hoy 17:52 UTC (`information_schema`): `clave, tipo,
estado, ultimo_ok, ultimo_fallo, fallos_consecutivos, ts, latencia_ms`.
No hay columna `muertos_confirmados`.

**(b) La Fase A del job 11 recogerá 0, no 4.** Medido hoy 17:52 UTC:
**0 filas** en `net._http_response` para los ids 9729–9732; la ventana
actual es ids 10040–10092, `created` 12:00–17:45Z de hoy, 53 filas.
Los 4×401 del 9 dic 19:03Z ya no existen (retención ~6 h). El 13 dic a
las 05:00Z la función encontrará NOT FOUND para los 4, su edad será
~3 días 10 h (< 14 días) → los contará como **pendientes** (no los borra,
no escribe veredicto, no toca `fallos_consecutivos`). **Efecto esperado
corregido de la Fase A: recogidos=0, pendientes=4, 0 veredictos nuevos,
`fallos_consecutivos` sin cambio.** 0 veredictos es lo esperado, no un fallo.

**Basal `tokens_estado` (17:52 UTC):** 17 filas, las 17
`estado='muerto'`. Las 4 filas objetivo están en `fallos_consecutivos`
**109** (`groq_api_key_3`, `groq_key3`, `llm_groq_key_4`,
`llm_groq_key_5`; `ts` 2026-10-31, `ultimo_fallo` null). El máximo
actual (110) lo tienen `llm_groq_key_2` y `llm_groq_key_3`
(`ultimo_fallo` 2026-12-07 06:37:01Z) — estado previo, no efecto de los
4 req. `veredictos_frente`: **0 filas** hoy. Sin cambio respecto a fase 7
(15:02 UTC).

### 4.3 Consultas exactas para el 13 dic (copiar y pegar)

Management API,
`POST https://api.supabase.com/v1/projects/fepyzxwyneervidlybvi/database/query`,
Bearer PAT de la fila `supa_sbp_jaimepviccente` (resolver por PostgREST
como en los scripts de esta fase). **El `return_message` del job 11 es
el JSON de la función (`recogidos`, `despachados`, `pendientes`,
`muertos`, `detalle`): leerlo COMPLETO, sin `left(...,300)`.**

**Job 11 — comprobar a partir de las 05:05 UTC:**

```sql
SELECT jobid, runid, status, start_time, end_time, return_message
FROM cron.job_run_details WHERE jobid = 11 ORDER BY start_time DESC LIMIT 3;
```

```sql
SELECT clave, estado, fallos_consecutivos, ultimo_fallo, ts
FROM tokens_estado
WHERE clave IN ('groq_api_key_3','groq_key3','llm_groq_key_4','llm_groq_key_5')
ORDER BY clave;
```

```sql
SELECT clave, valor, updated_at FROM relay_config
WHERE clave LIKE 'resondeo_req_%' ORDER BY clave;
```

```sql
SELECT clave, frente, veredicto, codes, ts FROM veredictos_frente
ORDER BY ts DESC LIMIT 8;
```

```sql
SELECT count(*) AS n FROM net._http_response WHERE id IN (9729,9730,9731,9732);
```

**Éxito esperado (corregido):** job 11 `succeeded` con `start_time`
2026-12-13 05:00:00Z; `return_message` con `recogidos=0`,
`pendientes=4` (los 4 req sin respuesta pg_net, por purga); las 4 filas
`resondeo_req_*` del 9 dic siguen presentes; `fallos_consecutivos` de
las 4 claves objetivo sigue en 109; **0 veredictos nuevos** (esperado);
hasta 4 `resondeo_req_*` NUEVOS (claves distintas de las 4 actuales,
o 0 si ninguna candidata tiene valor en `relay_config` — entonces mirar
el `detalle` del `return_message`).
**Fallo:** status distinto de `succeeded`; o `recogidos>0` con
veredictos que no correspondan a respuestas reales; o desaparición de
las 4 filas `resondeo_req_*` antes de los 14 días; o `despachados>0`
sin filas nuevas en `relay_config`.

**Job 9 — comprobar a partir de las 06:05 UTC (sin cambio respecto a
fase 5 §3):**

```sql
SELECT jobid, runid, status, start_time, end_time, return_message
FROM cron.job_run_details WHERE jobid = 9 ORDER BY start_time DESC LIMIT 3;
```

```sql
SELECT semana_id, count(*) AS n FROM medicion_semanal
GROUP BY semana_id ORDER BY semana_id DESC LIMIT 3;
```

```sql
SELECT clave, left(valor,400) AS valor, updated_at FROM relay_config
WHERE clave = 'medicion_semanal_ultima';
```

```sql
SELECT id, tipo, origen, ts FROM gossip_log
WHERE tipo = 'medicion_semanal' ORDER BY ts DESC LIMIT 3;
```

**Éxito esperado:** job 9 `succeeded` con `start_time` 2026-12-13
06:00:00Z; `medicion_semanal` sigue 12 filas en `2026-W50` (re-medidas);
`medicion_semanal_ultima` con `medido_en` del 13 dic; fila gossip nueva
~06:00Z. **Fallo:** status distinto de `succeeded`, o puntero sin
actualizar tras las 06:05Z. El bloque remoto queda en
`pg_net_pendiente_implementar` por diseño — eso no es fallo.

---

## 5. Contexto medido al pasar (17:50–19:00 UTC)

- **El 401 de Venice sigue cada hora (B-4 vivo):** `net._http_response`
  muestra 401 a las 12:00, 13:00, 14:00, 15:00, 16:00, 17:00 y **18:00Z**
  de hoy (ids 10044, 10058, 10065, 10073, 10079, 10088, **10095**,
  2026-12-10 18:00:00.248131Z). El ciclo LLM sigue mudo a las 18:00Z
  (7/7 horas). No se investigó más: fuera de este encargo.
- **Rotación `golden_*` en `relay_config` (medida, explica los conteos):**
  serie del día — 1.106 (15:05Z, snapshot fase 7) → 1.233 (15:32Z) →
  1.358 (16:01Z) → 1.324 (17:50Z) → 1.058 (18:45Z, conteo del cron fase 7)
  → 1.096 (18:55Z) → 1.134 (~19:00Z). Diff de nombres contra el snapshot
  de fase 7 (15:05:08Z, n=1.106): **228 claves salieron, 256 entraron**
  (neto +28). Las 228 salidas son TODAS `golden_*` (números viejos:
  `golden_gemini_3532…`, `golden_github_3535…`, `golden_groq_3492…`);
  de las 256 entradas, 228 son `golden_*` NUEVOS (números altos:
  `golden_gemini_6368…`) + 27 `barrido_fase6/7_*` (punteros de
  persistencia) + 1 `proxy*`. Es una rotación/reemplazo del juego
  `golden_*` (228 fuera, 228 dentro), no una poda ni una pérdida: el
  neto es +28 por los punteros de barrido. **Quién lo hizo: NO SÉ**
  (otro escritor; fase 7 ya registró 38 `golden_*` escritos 15:04–15:08Z
  por autor no identificado). Corolario: `corpus_sync_estado` tiene
  1.608 filas frente a 1.134 de relay, con **1.178 filas de estado cuyas
  claves ya no están en relay** — el estado acumula y nunca borra; la
  brecha es historia de rotaciones, no un fallo de hoy.
- **Job 12, qué hace (leído hoy):** `fn_corpus_sync_v2()` devuelve
  `(insertadas, conflictos, examinadas)`. Difiere `relay_config`
  (excluye claves con `token/key/jwt/gsk/sbp/anon/secret/password/
  publishable/sk-`) contra `corpus_sync_estado` por md5 del valor;
  inserta lo nuevo/cambiado en `corpus_busqueda` (fuente
  `relay_config`), actualiza el marcador y escribe gossip
  `corpus_sync_v2` con payload `{nuevas, conflictos, examinadas}`.
  No existe tabla `corpus` en Coord (42P01): el corpus aquí es
  `corpus_busqueda` + `corpus_sync_estado`. Basal 17:50 UTC:
  `corpus_busqueda` 3.699 filas (max_ts 12:00:00.18148Z),
  `corpus_sync_estado` 1.124 filas (max_vista 12:00:00.18148Z),
  marcador `_corpus_ts` valor 2026-12-10 12:00:00.19926+00.
  Telemetría de hoy: 00:00Z nuevas 29 / conflictos 0 / examinadas 29;
  06:00Z 29/0/29; 12:00Z **466/0/466** (gossip ids 9636, 9766, 9928).
- **Cron fase 7 verificado antes de consumirlo:** `cron.list` +
  `cron.view` 17:49 UTC: `fase7-vigilancia-job10-4ta-corrida` EXISTE,
  enabled=true, runonce `2026-12-10T18:42:00` UTC, owner
  `goal:miu-ecosystem-investigation`. Marcador
  `fase7_job10_4ta_COMPLETADO.txt` aún ausente a las 17:49 UTC
  (esperado: el cron no ha disparado). No se creó ningún cron duplicado.

---

## 6. Higiene — incidente contenido

1. **Fase 8, este frente:** el bruto `fase8_job12_funcion_2026-12-10.json`
   capturó 1 valor de token HF vivo (clave `huggingface_token_corpus_sync`)
   porque la consulta `relay_claves_corpus` traía `left(valor,300)` de
   claves `%corpus%`. **Sanitizado en el sitio 17:53 UTC** (1 ocurrencia
   reemplazada por `[HF-TOKEN-REDACTED]`, verificado después: 0 tokens
   `hf_…` y 0 `eyJ` en el archivo). El archivo vivía solo en local; nunca
   llegó a ningún almacén. El valor también quedó impreso en la salida de
   la herramienta de ese paso (transcript, no archivo ni publicación).
   Lección registrada: en `relay_config` nunca traer `valor` con `LIKE`
   amplio; solo clave + `updated_at`, o excluir claves de secreto como hace
   la propia `fn_corpus_sync_v2`. Los scripts de verificación de esta fase
   (`fase8_verif_job12_1800.py`, `fase8_verif_job10_4ta.py`,
   `fase8_prep_jobs9_11.py`) ya siguen esa regla.
2. Ningún otro bruto de esta fase contiene valores de claves/tokens/JWT.
   Escaneo final 19:00 UTC sobre los 16 archivos propios de este frente
   (scripts, brutos e informe): 0 coincidencias reales de valores. Las
   únicas coincidencias del patrón son el NOMBRE de la fila
   `supa_sbp_jaimepviccente` (nombre de clave, no valor — permitido) en
   los scripts y el informe. El bruto `fase8_job12_funcion_2026-12-10.json`
   quedó con 0 `hf_…` y 0 `eyJ` tras la sanitización.
   Nota: en `fase8/` hay además archivos de otros frentes de la fase 8
   (no son de este frente; no se tocaron ni se auditaron aquí).
3. Mi primer script de verificación del job 10 (`fase8_verif_job10_4ta.py`)
   usó `created_at` en `distribuidor_envios` (columna inexistente, error
   42703) — el mismo error que el script de fase 7. Su bruto
   `fase8_verif_job10_4ta_2026-12-10.json` conserva esos 3 errores 42703
   junto a los datos correctos (job_run_details, totales, marcadores,
   rotación, net); la verificación válida es la del script corregido
   (`fase8_verif_job10_correccion_2026-12-10.json`). Se deja constancia
   para que nadie cite el primer bruto como si los 9 hf no se hubieran
   verificado.

---

## 7. Resumen

| Ítem | Veredicto |
|---|---|
| Recorte Groq 14 dic, página pública 17:49 UTC | **SIGUE SOLO ANUNCIADO** — 30/1.000 visibles; sin mención del 14 dic; consola fuera de alcance |
| Deprecations Groq, 17:49 UTC | **SIN NOVEDAD** — última entrada compound (shutdown 21 sep 2026) |
| Job 12, corrida 18:00 UTC | **CORRIÓ, ÉXITO** — runid 10205, gossip 10153, 492/0/492; `corpus_busqueda` 3.699→4.191 (§2) |
| Job 10, 4ª corrida 18:30 UTC | **CORRIÓ, ÉXITO** — runid 10221; hf 10048–10056 9/9 ok 200; encolados 9 groq 10100–10108 pendientes (§3) |
| Job 11, 13 dic 05:00 UTC | **PREPARADO, CORRECCIONES RE-CONFIRMADAS** — Fase A recogerá 0; `muertos_confirmados` no existe |
| Job 9, 13 dic 06:00 UTC | **PREPARADO, SIN CAMBIO** — consultas de fase 5 §3 siguen válidas; semana `2026-W50` |
| Job 10, basal hoy | **4/4 ÉXITO** — runids 9796, 9937, 10080, 10221 |
| Job 12, basal hoy | **4/4 ÉXITO** — runids 9779, 9921, 10063, 10205 |
| 401 Venice cada hora (B-4) | **VIVO** — 12:00–18:00Z, 7/7 |
| Cron fase 7 (18:42Z) | **FUNCIONÓ** — marcador 18:45:22Z, §3 fase 7 rellenado; verificado por vía independiente |
| `relay_config` | **ROTACIÓN `golden_*`** — 228 fuera / 228 dentro 15:05–19:00Z; neto +28 por punteros de barrido; autor NO SÉ |
| `_corpus_ts` | **NO ES MARCADOR** — `fn_corpus_sync_v2` no lo escribe; sigue en 12:00Z tras la corrida 18:00Z |

ρ(x) > 0. Zvvvvv.
