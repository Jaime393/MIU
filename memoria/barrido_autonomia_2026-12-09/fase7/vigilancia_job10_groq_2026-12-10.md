# Vigilancia — job 10 (4ª corrida), Groq y preparación jobs 9/11 — Fase 7

**Fecha:** 2026-12-10. **Frente:** VIGILANCIA (job 10, jobs 9/11, recorte Groq).
**Método:** solo lectura. Anon Coord desde volcado local → PAT por PostgREST
(fila `supa_sbp_jaimepviccente`) → Management API
`POST /v1/projects/fepyzxwyneervidlybvi/database/query` (patrón V3, skill
`miu_api_direct`). Páginas públicas de Groq por lectura de texto (sin consola:
fuera de alcance). Cero pago, cero Pro, cero soporte, cero rotación de claves.
Ningún valor de clave, token ni JWT en este informe ni en los brutos: solo
nombres, conteos, códigos HTTP y marcas de tiempo.
**Brutos:** `fase7_prep_jobs9_11_2026-12-10.json`,
`fase7_tokens_detalle_2026-12-10.json`,
`fase7_tokens_detalle2_2026-12-10.json`,
`fase7_net_req_2026-12-10.json` (este directorio).
Scripts: `fase7_prep_jobs9_11.py`, `fase7_tokens_detalle.py`,
`fase7_tokens_detalle2.py`, `fase7_net_req.py`.

---

## 1. Groq — recorte del 14 dic: sigue solo anunciado en lo visible

**Lectura:** 2026-12-10 15:01 UTC (crawl de ambas páginas <1 min antes de la
lectura).

### 1.1 Página pública de rate limits — sin cambio

`https://console.groq.com/docs/rate-limits`, leída 2026-12-10 15:01 UTC.
Sigue mostrando **30 RPM / 1.000 RPD / 8.000 TPM / 200.000 TPD** para
`openai/gpt-oss-120b`, `openai/gpt-oss-20b` y `qwen/qwen3.8-27b`
(`openai/gpt-oss-safeguard-20b`: 3 RPM / 1.000 RPD / 2.000 TPM / 200.000 TPD;
Whisper: 20 RPM / 2.000 RPD / 7.200 ASH / 28.800 ASD). Sin mención del
14 dic ni de 10 RPM / 100 RPD en ninguna línea de la página leída.
El texto de la propia página dice que los límites mostrados son
"the base limits for the Developer plan" — la tabla leída es la del plan
Developer, no una tabla etiquetada Free; la distinción Free vs Developer en
esa tabla sigue siendo NO SÉ sin consola (mismo matiz que fase 6, G-1).
La página remite los límites exactos por organización a la página Limits de
la consola (login, fuera de alcance).

**Veredicto:** el recorte del 14 dic (10 RPM / 100 RPD) **no ha entrado en
vigor en lo visible**. Sigue solo anunciado por terceros: email de Groq del
1 dic 2026 ("GroqCloud rate limit update effective December 14") y tres
fuentes independientes que lo recogen (klymentiev.com/blog/groq-pricing,
efreedirectory.com, klymentiev.com/blog/groq-api-free-tier — las tres
coinciden en 10 RPM / 100 RPD en todos los modelos free desde el 14 dic,
TPM/TPD sin cambio). Faltan 4 días para el 14 dic.

Matiz: una de las fuentes terceras (theaisideproject.com) afirma que la
documentación de Groq "still lists those three at the old figures" y que
esas cifras son la base del plan Developer — coherente con lo leído hoy.
Otra (efreedirectory.com) afirma que las cifras nuevas salen de la página
de rate limits leída el 8 dic; eso **no** coincide con la lectura directa
de hoy (15:01 UTC, 30/1.000). NO SÉ si esa fuente leyó otra pestaña
(Free) de la página; en el texto obtenido hoy no aparece ninguna pestaña
Free ni valores 10/100.

### 1.2 Página de deprecations — sin novedad

`https://console.groq.com/docs/deprecations`, leída 2026-12-10 15:01 UTC.
Ningún anuncio nuevo: la entrada más reciente sigue siendo `groq/compound`
y `groq/compound-mini` (anunciado 24 ago 2026, shutdown 21 sep 2026).
Confirmado lo ya sabido: `llama-3.1-8b-instant` y `llama-3.3-70b-versatile`
shutdown 08/16/26 (free+dev), reemplazos `openai/gpt-oss-20b` y
`openai/gpt-oss-120b` o `qwen/qwen3.6-27b` (este último a su vez retirado el
09/14/26, reemplazado por `qwen/qwen3.8-27b`); `qwen/qwen3.6-27b` shutdown
09/14/26. Nada sobre el 14 dic.

### 1.3 Consecuencia vigente (sin cambio, G-1)

El recorte no amenaza al fallback B-3 (máx. 24 llamadas/día < 100 RPD).
El único punto donde podría morder sigue siendo `oracle-ask-v24` (118
filas/24 h en fase 1 bebiendo de 1–2 claves Groq): si esas claves comparten
una sola organización Groq, 118 > 100 RPD rozaría el recorte. NO SÉ
cuántas organizaciones distintas hay detrás de esas claves ni si sus 118
filas son 118 llamadas. Re-verificar la página pública después del 14 dic.

---

## 2. Preparación jobs 9 y 11 (13 dic) — consultas re-verificadas contra el vivo

**Lectura basal:** 2026-12-10 15:02 UTC (Management API).
**2026-12-13 es domingo, semana ISO 50** (verificado con
`date -d 2026-12-13` → Sunday, semana 50).

### 2.1 Lo que sigue válido de fase 5 §3 (SÉ)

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
- `fn_medicion_semanal` leída en vivo (cabeza del `prosrc`): calcula la
  semana como `to_char(date_trunc('week', now()), 'IYYY-"W"IW')`. El
  13 dic (domingo) cae en la semana que empieza el lunes 7 dic → **sigue
  siendo `2026-W50`**; la función reescribirá esa misma `semana_id`
  (INFIERO: 12 filas re-medidas; si aparece `2026-W51`, anotarlo como
  divergencia, no como fallo — mismo criterio que fase 5).

### 2.2 CORRECCIÓN a fase 5 §3 — el efecto esperado del job 11 cambia

Dos correcciones, ambas medidas en vivo hoy:

**(a) La columna `muertos_confirmados` NO EXISTE en `tokens_estado`.**
Fase 5 §3 esperaba "`muertos_confirmados` 4" como efecto de la Fase A.
El esquema real de `tokens_estado` (leído de `information_schema`,
15:02 UTC) es: `clave, tipo, estado, ultimo_ok, ultimo_fallo,
fallos_consecutivos, ts, latencia_ms`. No hay columna
`muertos_confirmados` (la consulta con esa columna devuelve error 42703).
Lo que la Fase A hace de verdad ante un 401 (leído el `prosrc` completo
de `fn_resondeo_excluidos` hoy): `ultimo_fallo = now()`,
`fallos_consecutivos = fallos_consecutivos + 1`, `ts = now()`, y un
veredicto `invalida_401` (frente `vm`, codes `[401]`) en
`veredictos_frente` (upsert por `(clave, frente)`).

**(b) La Fase A NO podrá recoger los 4 req 9729–9732: la evidencia ya se
purgó.** `fn_resondeo_excluidos` Fase A busca cada req en
`net._http_response WHERE id = v_req`. Medido hoy 15:02 UTC:
**0 filas** para los ids 9729–9732; la ventana actual de
`net._http_response` es ids 10020–10074, `created` 09:05–15:00Z de hoy,
55 filas. Los 4×401 del 9 dic 19:03Z ya no existen (retención ~6 h,
medida en fase 6, A-8). El 13 dic a las 05:00Z la función encontrará
NOT FOUND para los 4, su edad será ~3 días 10 h (< 14 días) → los contará
como **pendientes** (no los borra, no escribe veredicto, no toca
`fallos_consecutivos`). **Efecto esperado corregido de la Fase A:
recogidos=0, pendientes=4, 0 veredictos nuevos, `fallos_consecutivos`
sin cambio.** El criterio de fallo de fase 5 ("0 veredictos nuevos con
los 4 req todavía sin recoger") queda **invertido**: 0 veredictos es lo
esperado, no un fallo. Los 4 req solo se borrarían como `timeout_sonda`
cuando su edad supere 14 días (23 dic), no el 13 dic.

**Basal `tokens_estado` (15:02 UTC):** 17 filas, las 17
`estado='muerto'`. Las 4 filas objetivo están en `fallos_consecutivos`
**109** (`groq_api_key_3`, `groq_key3`, `llm_groq_key_4`,
`llm_groq_key_5`; `ts` 2026-10-31, `ultimo_fallo` null). El máximo
actual (110) lo tienen `llm_groq_key_2` y `llm_groq_key_3`
(`ultimo_fallo` 2026-12-07 06:37:01Z) — no es efecto de los 4 req, es
estado previo. `veredictos_frente`: **0 filas** hoy.

**Fase B (la que sí actuará el 13 dic):** selecciona muertos con
`now() - GREATEST(ultimo_fallo, ultimo_ok, ts) > 7 días`,
< 2 veredictos `invalida_401` en los últimos 7 días, sin
`resondeo_req_*` existente, LIMIT 4. Los 4 req actuales siguen
existiendo, así que esas 4 claves quedan excluidas de la Fase B; la
tanda nueva saldrá de otros muertos con `ts` 2026-10-31 (candidatos:
`groq_1`–`groq_5`, `groq_api_key_2`, `groq_api_key_activo`,
`groq_key_2`, `llm_venice_key17`), ordenados por tener fila en
`relay_config` primero y luego por clave; cada uno solo se despacha si
su valor existe en `relay_config` (si no, `sin_valor_canada`, saltado).

### 2.3 Consultas actualizadas para el 13 dic (copiar y pegar)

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

### 2.4 Contexto medido al pasar (15:02 UTC, no es fallo de este frente)

- **Job 10, tercera corrida: CORRIÓ, ÉXITO** — 2026-12-10 12:30:00.148379Z,
  `succeeded`, runid 10080, duración 0,11 s, `return_message: "1 row"`.
  (El detalle —qué verificó, qué encoló— no se midió en esta pasada;
  lo verifica el bloque 3 con la cuarta corrida.)
- **Job 8, primera corrida: ÉXITO** — 2026-12-10 12:00:00.179309Z,
  `succeeded`, runid 10061, `return_message: "INSERT 0 1"`. Primera fila
  `heartbeat_vigia_prueba` existe: n=1, ts 2026-12-10 12:00:00.179363Z.
  **F-2 cerrada** (el encargo la daba por cerrada en fase 6; aquí queda
  re-verificada en vivo).
- **El 401 de Venice sigue cada hora (B-4 vivo):** `net._http_response`
  muestra 401 a las 11:00, 12:00, 13:00, 14:00 y 15:00Z de hoy (ids
  10034, 10044, 10058, 10065, 10073). No se investigó más: fuera de
  este encargo, solo se anota que el ciclo LLM sigue mudo a las 15:00Z.

---

## 3. Cuarta corrida del job 10 (18:30 UTC) — [PENDIENTE, después de las 18:35 UTC]

*(Se completa tras las 18:35 UTC del 2026-12-10.)*

---

## 4. Resumen

| Ítem | Veredicto |
|---|---|
| Recorte Groq 14 dic, página pública 15:01 UTC | **SIGUE SOLO ANUNCIADO** — 30/1.000 visibles; sin mención del 14 dic; consola fuera de alcance |
| Deprecations Groq, 15:01 UTC | **SIN NOVEDAD** — última entrada compound (shutdown 21 sep 2026); Llama muerto 08/16/26 confirmado |
| Job 11, 13 dic 05:00 UTC | **PREPARADO, CRITERIO CORREGIDO** — Fase A recogerá 0 (evidencia pg_net purgada); `muertos_confirmados` no existe como columna |
| Job 9, 13 dic 06:00 UTC | **PREPARADO, SIN CAMBIO** — consultas de fase 5 §3 siguen válidas; semana `2026-W50` |
| Job 10, 4ª corrida 18:30 UTC | **PENDIENTE** — verificar después de las 18:35 UTC (§3) |
| Job 8, primera fila `heartbeat_vigia_prueba` | **ÉXITO RE-VERIFICADO** — runid 10061, 12:00:00Z, 1 fila gossip (F-2 cerrada) |
| Job 10, 3ª corrida 12:30 UTC | **ÉXITO** — runid 10080, `succeeded` (detalle en §3) |

ρ(x) > 0. Zvvvvv.
