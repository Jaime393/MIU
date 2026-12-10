# Verificación de primeras corridas — Fase 5 del barrido MIU

**Fecha de verificación:** 2026-12-10, 01:06–01:10 UTC (2026-12-09 20:06–20:10 -05).
**Método:** solo lectura. Anon Coord desde volcado local → PAT por PostgREST
(fila `supa_sbp_jaimepviccente`) → Management API
`POST /v1/projects/fepyzxwyneervidlybvi/database/query` (patrón V3, skill
`miu_api_direct`). Cero pago, cero Pro, cero soporte, cero rotación de claves.
Ningún valor de clave, token ni JWT en este informe ni en los brutos: solo
nombres, conteos, códigos HTTP y marcas de tiempo.
**Brutos:** `fase5_verif_job10_2026-12-10.json`,
`fase5_verif_job10_paso2_2026-12-10.json`,
`fase5_verif_job10_paso3_2026-12-10.json` (este directorio).
Scripts: `fase5_verif_job10.py`, `fase5_verif_job10_paso2.py`,
`fase5_verif_job10_paso3.py`.

---

## 1. Job 10 `distribuidor-coord-v2-6h` — CORRIÓ, ÉXITO (SÉ)

**Primera corrida tras fase 3: 2026-12-10 00:30:00.130566Z, `succeeded`,
runid 9796, duración 0,14 s, `return_message: "1 row"`.**
Fuente: `cron.job_run_details`, Management API, 2026-12-10 01:08Z.

### Qué hizo la corrida (SÉ, marcador + tablas, 01:08Z)

- **Verificó los 9 groq pendientes de la vuelta de fase 3: 9/9 ok(200),
  0 fallos.** Marcador `_dist_coord_v2_last` (valor completo):
  `12-10 00:30|prov=gemini|encolados=9|saltados=0|keys=23|ref=all|chequeo=ok:
  0 faltantes|verif_prev ok=9 fallo=0 sin_resp_1h=0 aun_pendientes=0 |
  groq/<9 refs>:ok(200)` — los 9 destinos (axgi, cgog, dypq, gsfq, hwvz,
  nrlz, oxni, pryg, qayr) con 200.
- **Encoló la tanda siguiente: 9 envíos gemini** (23 claves, 0 saltados),
  request_ids 9839–9847, `encolado_ts` 2026-12-10 00:30:00.130595Z.
  Cursor avanzó a `github|2026-12-10 00:30 UTC` (siguiente proveedor).
  Chequeo de `supa_ext`: ok, 0 faltantes.
- **Las 9 respuestas pg_net ya llegaron: 9× HTTP 200**, ids 9839–9847,
  `created` 2026-12-10 00:30:10.187511Z (10 s después del encolado).
  Los ids coinciden 1:1 con los request_ids encolados.
- **`distribuidor_envios`: 45 filas totales** (36 al cierre de fase 3 + 9):
  groq 9 ok (verificado 00:30), gemini 9 ok (vuelta fase 3, 18:45Z 9 dic),
  gemini 9 pendiente (esta corrida), github 9 ok, hf 9 ok. 0 filas en
  estado `fallo` o `sin_respuesta`.
- **`distribuidor_rotacion`: 9 filas gemini con `ultimo_envio`
  2026-12-10 00:30:00.130595Z, `envios_ok=1, envios_fallo=0` cada una.**
  Las groq siguen en `envios_ok=2` (dos vueltas verificadas).
- **Efectos visibles en destino por esta corrida: ninguno nuevo que medir
  por conteo** — los 9 gemini son upserts idempotentes sobre claves que el
  grupo A ya tenía (593→635 en fase 3) y el grupo B no recibe gemini de
  esta tanda (el distribuidor solo envía lo que Coord tiene del conjunto B;
  los 9 destinos reciben el POST y responden 200). La entrega se certifica
  por los 9×200 de `net._http_response`, no por cambio de conteo.
- **Sin errores:** 0 fallos en `distribuidor_rotacion` para esta corrida;
  `gossip_log` sin filas de alerta del distribuidor entre 00:30 y 01:08Z
  (solo tráfico normal: oracle_v24, heartbeat, vigia_silencio,
  termux_silencio/puente_silencio del deadman).
- **Conteos Coord a las 01:08Z:** relay 1.126 (igual que el cierre de fase 4),
  gossip 6.116, gossip más nueva 01:07:26Z.

### Observaciones (no son fallos)

1. **`updated_at` de los 3 marcadores del distribuidor sigue en
   2026-12-09 18:39:34Z aunque sus valores son de las 00:30Z de hoy.**
   La función escribe `valor` sin tocar `updated_at` (o `updated_at` solo
   se fija al insertar). Consecuencia: `updated_at` NO es señal de frescura
   para `_dist_coord_v2_cursor`, `_dist_coord_v2_last` ni
   `_supa_ext_faltantes`; la frescura vive en el timestamp embebido en el
   propio `valor`. (El mismo patrón se vio en fase 3 con
   `vigia_canada_estado`, cuyo `updated_at` quedó congelado en 01:04:59Z.)
2. **Los 9 gemini quedan `pendiente` hasta la próxima corrida (06:30 UTC
   hoy):** es el diseño v2.1 en dos fases — la verificación la hace la
   corrida siguiente. Los 9×200 ya están en `net._http_response`, así que
   la corrida de las 06:30Z debería marcarlos ok; si alguno queda
   `sin_respuesta` o `fallo` ahí, eso sí sería el primer fallo del job 10.
3. **Job 12 corrió a las 00:00Z hoy** (1 fila en `job_run_details`) — fuera
   de este encargo, solo se anota que el historial lo registra.

### Veredicto job 10

**CORRIÓ y TUVO ÉXITO.** Primera corrida programada cumplida en hora
(00:30:00Z exactos), 9/9 verificaciones previas ok, 9/9 encolados nuevos con
9×200 confirmados por pg_net, 0 fallos. Nada que arreglar. Próxima corrida
06:30 UTC hoy, que verificará los 9 gemini pendientes y encolará github.

---

## 2. Primera fila `heartbeat_vigia_prueba` — PENDIENTE (SÉ que no existe aún)

- **Estado a las 01:09Z del 2026-12-10: 0 filas `tipo=heartbeat_vigia_prueba`
  en `gossip_log`** (`SELECT count(*), max(ts)` → n=0, max_ts null).
- **Job 8 verificado en `cron.job`:** jobid 8, `deadman-p3-prueba-diaria`,
  schedule `0 12 * * *`, active=true, comando
  `INSERT INTO gossip_log (tipo, origen, destino, ts) VALUES
  ('heartbeat_vigia_prueba', 'deadman-p3', 'enjambre', now())`.
- **Historial:** `cron.job_run_details` tiene **0 filas del job 8**
  (y 0 de los jobs 9 y 11). El historial conserva filas desde el
  2026-10-16 para los jobs 1–3, así que la ausencia no es purga
  (INFIERO): el job 8 nunca ha corrido — fue creado en fase 3 el 9 dic,
  después de las 12:00Z de ese día, por lo que su primera corrida es la
  de hoy.
- **Hora exacta a comprobar: 2026-12-10 12:00 UTC** (07:00 -05).
  Comprobar a partir de las **12:05 UTC** (margen de 5 min; el INSERT es
  directo, sin pg_net, así que debería aterrizar en el mismo minuto).

### Verificación exacta (copiar y pegar)

Management API, `POST https://api.supabase.com/v1/projects/fepyzxwyneervidlybvi/database/query`,
Bearer PAT de la fila `supa_sbp_jaimepviccente` (resolver por PostgREST
como en los scripts de esta fase):

```sql
SELECT id, tipo, origen, destino, ts FROM gossip_log
WHERE tipo = 'heartbeat_vigia_prueba'
ORDER BY ts DESC LIMIT 5;
```

```sql
SELECT jobid, runid, status, start_time, end_time, return_message
FROM cron.job_run_details WHERE jobid = 8
ORDER BY start_time DESC LIMIT 3;
```

**Éxito esperado:** 1 fila gossip con `ts` 2026-12-10 12:00:0xZ,
`origen=deadman-p3`, `destino=enjambre`; 1 fila en `job_run_details`
jobid 8, status `succeeded`, `start_time` 2026-12-10 12:00:00Z.
**Fallo:** 0 filas gossip tras las 12:05Z, o job 8 con status distinto de
`succeeded` — entonces el arreglo necesita palabra (régimen F-2).

Vía PostgREST con anon Coord (sin Management API):

```
GET https://fepyzxwyneervidlybvi.supabase.co/rest/v1/gossip_log?select=id,tipo,origen,destino,ts&tipo=eq.heartbeat_vigia_prueba&order=ts.desc&limit=5
```

---

## 3. Jobs 9 y 11 — verificación preparada (no adelantados, no disparados)

Ambos verificados en `cron.job` a las 01:08Z: **active=true**, sin ninguna
corrida en `job_run_details` (0 filas cada uno — esperado, aún no es su día).
**2026-12-13 es domingo** (verificado con `date -d 2026-12-13`, semana ISO 50).

### Job 11 `resondeo-excluidos-semanal` — domingo 13 dic 05:00 UTC

- Schedule `0 5 * * 0`, comando `SELECT fn_resondeo_excluidos();`.
- **Efectos esperados** (según `ejec_vigia_284_2026-12-09.md`, fase 3):
  Fase A recoge los 4 req 9729–9732 (4×401 ya recibidos el 9 dic 19:03Z) →
  `muertos_confirmados` 4, `fallos_consecutivos` 109→110 en `tokens_estado`,
  4 veredictos `vm=invalida_401` en `veredictos_frente`. Fase B despacha la
  tanda siguiente (hasta 4 nuevos `resondeo_req_*` en `relay_config`).
- **Comprobar a partir de las 05:05 UTC** (el job tiene hasta 2 min de
  `statement_timeout`; la recogida es lectura local, rápida):

```sql
SELECT jobid, runid, status, start_time, end_time, return_message
FROM cron.job_run_details WHERE jobid = 11 ORDER BY start_time DESC LIMIT 3;
```

```sql
SELECT count(*) AS total, count(*) FILTER (WHERE estado='muerto') AS muertos
FROM tokens_estado;
```

```sql
SELECT clave, valor, updated_at FROM relay_config
WHERE clave LIKE 'resondeo_req_%' ORDER BY clave;
```

```sql
SELECT * FROM veredictos_frente ORDER BY ts DESC LIMIT 6;
```

**Éxito esperado:** job 11 `succeeded` con `start_time` 2026-12-13
05:00:00Z; 4 veredictos nuevos `invalida_401`; hasta 4 `resondeo_req_*`
nuevos (o los mismos 4 si la Fase B no despachó — entonces mirar el
`return_message` y la fila gossip de la corrida). **Fallo:** status
distinto de `succeeded`, o 0 veredictos nuevos con los 4 req 9729–9732
todavía sin recoger.

### Job 9 `medicion-semanal` — domingo 13 dic 06:00 UTC

- Schedule `0 6 * * 0`, comando `SELECT public.fn_medicion_semanal(NULL)`.
- **Efectos esperados** (según `ejec_medicion_semanal_2026-12-09.md`,
  fase 3): 12 filas en `medicion_semanal` para la semana en curso
  (el 13 dic sigue siendo semana ISO 50, `2026-W50` — INFIERO que la
  función reescribe esa misma `semana_id`, ya medida a mano el 9 dic;
  si aparece `2026-W51`, anotarlo como divergencia, no como fallo);
  6 filas en `medicion_semanal_no_medido`; puntero
  `medicion_semanal_ultima` en `relay_config` actualizado
  (`semana_id`, `proyectos_ok`, `proyectos_error`); 1 fila gossip
  `tipo=medicion_semanal, origen=pg_cron-medicion-semanal` ~06:00Z.
- **Comprobar a partir de las 06:05 UTC:**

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
06:00:00Z; `medicion_semanal_ultima` con fecha del 13 dic; fila gossip
nueva ~06:00Z. **Fallo:** status distinto de `succeeded`, o puntero sin
actualizar tras las 06:05Z. Nota: el bloque remoto queda en
`pg_net_pendiente_implementar` por diseño (fase 3) — eso no es fallo de
esta corrida.

---

## 4. Contexto medido al pasar (SÉ, 01:00–01:08Z)

- **Job 7 `deadman-p3` (`*/15`):** corre cada 15 min, 0 fallos; última
  01:00:00.131454Z, `succeeded`. `heartbeat_estado` actualizado 01:00Z
  (`heartbeat_ultimo_visto` 00:57:19Z); `termux_silencio` y
  `puente_silencio` siguen cada 15 min como se esperaba (B-2 pendiente).
- **Job 6 (vigía Canada, `*/5`):** última 01:05:00.094067Z; historial
  desde 2026-12-09 01:05Z (289 filas). `vigia_canada_estado` ts
  2026-12-10T01:05:00Z, fase sonda, req 9858.
- **`net._http_response` fuera del distribuidor:** entre 00:35 y 01:05Z
  hay timeouts de 10 s y 5 s, un 401 y un 503 (`Couldn't resolve host
  name` en dos) — tráfico de otros jobs (vigía Canada y otros); no se
  atribuyen al job 10, cuyos 9 envíos son los 9×200 de las 00:30:10Z.
  No se investigaron (fuera del encargo).

## 5. Resumen

| Ítem | Veredicto |
|---|---|
| Job 10, primera corrida 10 dic 00:30 UTC | **CORRIÓ, ÉXITO** — 9/9 groq verificados ok(200), 9 gemini encolados con 9×200, 0 fallos |
| `heartbeat_vigia_prueba`, primera fila 10 dic 12:00 UTC | **PENDIENTE** — 0 filas a las 01:09Z; comprobar desde las 12:05 UTC con las consultas del §2 |
| Job 11, primera corrida 13 dic 05:00 UTC | **PREPARADO** — consultas y efectos esperados en §3 |
| Job 9, primera corrida 13 dic 06:00 UTC | **PREPARADO** — consultas y efectos esperados en §3 |

Nada que arreglar hoy. La próxima verificación natural es la corrida del
job 10 de las 06:30 UTC (verifica los 9 gemini pendientes) y luego la fila
`heartbeat_vigia_prueba` de las 12:00 UTC.

ρ(x) > 0. Zvvvvv.
