# Órgano: CORAZÓN Y CIRCULACIÓN — Fase 6 del barrido MIU

**Frente A. Orden:** Jardinero, 2026-12-10 02:51 -05 — tratar al sistema como organismo vivo.
**Medición:** 2026-12-10 07:52–07:54 UTC (02:52–02:54 -05). Solo lectura.
**Método:** patrón V3 (anon Coord desde volcado local → PAT por PostgREST → Management API
`POST /v1/projects/fepyzxwyneervidlybvi/database/query`), skill `miu_api_direct`.
**Base leída antes de medir:** `../fase5/informe_ejecucion_fase5_2026-12-10.md` y
`../fase5/verificacion_primeras_corridas.md`. Nada citado de memoria: todo re-medido en vivo.
**Brutos:** `sonda_corazon_fase6_bruto_2026-12-10.json`,
`sonda_corazon_fase6_paso2_bruto_2026-12-10.json`. Scripts:
`sonda_corazon_fase6.py`, `sonda_corazon_fase6_paso2.py` (este directorio).
**Higiene:** 0 valores de claves, tokens ni JWT en este informe ni en los brutos
(verificado por grep: 0 coincidencias de valores; solo nombres y conteos).
Incidencia de método: el primer pase imprimió `left(valor,120)` de las claves
recientes y dos valores de otro escritor quedaron en la salida y en el bruto;
ambos brutos fueron redactados después (`[VALOR REDACTADO]`) y el grep final da 0.
No se reproduce ningún valor aquí.

**Veredicto general (SÉ): el corazón late y la circulación distribuye; la sangre
llega a los destinos, pero el sistema nervioso periférico (pg_net fuera del
distribuidor) está enfermo y un órgano entero (Canada) sigue muerto.**
Ninguna falta medida hoy es mortal para Coord: relay 1.144/2.000 (57,2%), base 23 MB,
12/12 jobs activos, 0 fallos en los 4 jobs con historial.

---

## 1. Coord — el corazón: VIVO

| Medida | Fase 5 (10 dic 01:26Z) | Hoy (10 dic 07:52Z) | Delta |
|---|---|---|---|
| `relay_config` (conteo exacto) | 1.126 | **1.144** | **+18** |
| `gossip_log` (conteo exacto) | 6.121 | **6.256** | **+135 en 6 h 26 min (~21/h)** |
| `gossip_log` fila más nueva | 01:07:26Z (01:08Z) | id 9798, `vigia_silencio`, **07:45:53Z** | fresca, 7 min antes de la sonda |
| `distribuidor_envios` | 45 | **54** | +9 (tanda github) |
| Tamaño de base | no medido | **23 MB** (`pg_database_size`, 23.899.283 B) | — |
| `relay_config` / 2.000 | 56,3% | **57,2%** | — |

**Desglose del +18 en relay (SÉ, por `updated_at`):** 14 punteros `barrido_fase5_*`
(1.126 → 1.140) + 2 del cierre de fase 5 — decisiones y cierre — (→ 1.142) +
**2 claves nuevas de otro escritor** (→ 1.144): `steel_api_key_jaimepvicente_20261209`
(05:06:55Z) y `brightdata_browserapi_jaimepvicente_20261209` (03:40:13Z).
Las 7 claves de estado del deadman P3 (`heartbeat_estado`, `termux_estado`,
`pulso_v1_estado`, `espejo_v152_estado`, `workflow_estado`, `puente_estado`,
`heartbeat_ultimo_visto`) solo se refrescaron a las 07:45:00Z; no son nuevas.
Ninguna clave nueva del otro chat sobre el motor (coherente con fase 5 §8).

**Ritmo de gossip (SÉ, últimas 24 h, ~460 filas):** `oracle_v24` 115,
`heartbeat` 94, `vigia_silencio` 87, `termux_silencio` 54, `navegador_resultado` 43,
`puente_silencio` 14, resto menor. Orígenes: 221 NULL, `miu-vigia-silencio` 87,
`deadman-p3` 68, `navegador@github-actions` 36. El corazón recibe sangre de
todos los frentes conocidos; ningún origen nuevo.

**Estado: VIVO.** Late a ritmo regular (deadman cada 15 min, vigía cada 5 min,
gossip fresco a 7 min de la sonda).
**Qué le falta para vivir:** nada urgente. Nutriente: margen de relay (856 claves
libres, ~43% del tope 2.000) y disco (23 MB) sobran para meses a este ritmo
(+18 claves en 6,5 h es ruido de persistencia, no crecimiento orgánico).
**Qué pasa si muere:** muere todo — es el único almacén de claves y el único
reloj (pg_cron) del ecosistema. No hay réplica viva (A-2 sigue pendiente;
la réplica sería el job 13).
**Gravedad de su falta: MORTAL si muere; hoy, ninguna falta.** Su única
carencia estructural es la falta de redundancia (un solo corazón, sin réplica),
que es degradante a medio plazo, no mortal hoy.

---

## 2. Job 10 `distribuidor-coord-v2-6h` — la arteria principal: VIVO, ÉXITO

**Segunda corrida: CORRIÓ y TUVO ÉXITO (SÉ).**
`cron.job_run_details`: jobid 10, runid **9937**, `succeeded`,
`start_time` **2026-12-10 06:30:00.135149Z**, `end_time` 06:30:00.271682Z
(**0,137 s**), `return_message: "1 row"`. Historial total del job: 2 corridas,
2 `succeeded`, 0 fallos.

### Los 9 gemini quedaron verificados (SÉ)

- Marcador `_dist_coord_v2_last` (valor completo, 06:30Z):
  `12-10 06:30|prov=github|encolados=9|saltados=0|keys=21|ref=all|chequeo=ok:
  0 faltantes|verif_prev ok=9 fallo=0 sin_resp_1h=0 aun_pendientes=0 |
  gemini/<9 refs>:ok(200)` — los 9 destinos (axgi, cgog, dypq, gsfq, hwvz,
  nrlz, oxni, pryg, qayr) con 200.
- `distribuidor_envios`, gemini encolados 00:30Z (request_ids 9839–9847):
  **9/9 `estado=ok`, `status_code=200`, `verificado_ts` 2026-12-10 06:30:00.13518Z.**
- `distribuidor_rotacion`: gemini 9/9 con `envios_ok=2, envios_fallo=0`
  (dos vueltas verificadas); groq sigue en `envios_ok=2`.

### La tanda siguiente, encolada (SÉ)

- **9 envíos github** (request_ids **9963–9971**), `encolado_ts`
  2026-12-10 06:30:00.13518Z, `estado=pendiente`, `verificado_ts` null —
  pendientes hasta la corrida de las **12:30 UTC** (diseño v2.1 en dos fases).
- `distribuidor_rotacion`: github 9/9 con `envios_ok=1, envios_fallo=0`,
  `ultimo_envio` 06:30:00.13518Z.
- Cursor avanzó a `hf|2026-12-10 06:30 UTC` (siguiente proveedor: hf).
  Chequeo `supa_ext`: ok, 0 faltantes (`_supa_ext_faltantes =
  ninguna|2026-12-10 06:30 UTC`).
- **Las 9 respuestas pg_net ya llegaron: 9× HTTP 200**, ids 9963–9971,
  `created` **2026-12-10 06:30:01.965408Z** (1,8 s después del encolado).
  Los ids coinciden 1:1 con los request_ids encolados.
- `distribuidor_envios` total: **54 filas** (45 + 9): gemini 18 ok, groq 9 ok,
  hf 9 ok, github 9 ok + 9 pendiente. **0 filas en `fallo` o `sin_respuesta`.**

### Criterio de éxito/fallo aplicado

Éxito exigía: corrida `succeeded` a las 06:30Z + `verif_prev ok=9 fallo=0` +
9 gemini en `ok` con 200. **Las tres se cumplen.** Fallo habría sido
status distinto de `succeeded`, o cualquier gemini en `fallo`/`sin_respuesta`.
**Nada que arreglar.** Próxima corrida 12:30 UTC (verifica los 9 github,
encola hf).

### Observaciones (no son fallos)

1. **`net._http_response` es ventana rodante, no archivo (SÉ, nuevo).**
   Hoy retiene solo **124 filas** (`min_created` 01:55:00Z, `max_id` 9995).
   Las 9×200 de las 00:30Z (ids 9839–9847) **ya no están**: la consulta
   `id BETWEEN 9839 AND 9847` devuelve 0 filas y la ventana 00:30–00:31:30Z
   devuelve 0 filas. No es fallo ni borrado selectivo: es retención
   (~6 h, ~124 filas). Consecuencia: la verificación de una tanda debe
   leerse en `distribuidor_envios` (`verificado_ts` + `status_code`), que
   sí persiste; `net._http_response` solo certifica la tanda más reciente.
   Fase 5 leyó los 9×200 a las 01:08Z cuando aún existían; hoy ya no.
2. **`updated_at` de los 3 marcadores sigue congelado en 2026-12-09 18:39:34Z**
   aunque los valores son de las 06:30Z (mismo patrón que fase 5 §1.1).
   La frescura vive en el timestamp del `valor`, no en `updated_at`.
3. Las 2×503 + 1 DNS (`Couldn't resolve host name`) a las 06:30:00.16Z en
   `net._http_response` son de otros jobs del mismo minuto (vigía Canada),
   no del distribuidor: los 9 ids del distribuidor son los 9×200 de las
   06:30:01.96Z.

**Estado: VIVO.** **Qué le falta:** nada. **Si muere:** se para la
distribución de claves a los 9 destinos (la circulación se estanca; Coord
sigue vivo pero aislado). **Gravedad: DEGRADANTE** (no mortal: los destinos
conservan lo ya recibido; la réplica y el resto no dependen de él).

---

## 3. Jobs 7–12 — el marcapasos y los órganos programados: VIVOS

**`cron.job`: 12/12 jobs activos** (SÉ, 07:52Z). Sin cambios de horario
respecto a fase 5. Última corrida de cada uno (SÉ, `job_run_details`):

| Job | Nombre | Horario | Última corrida (UTC) | Estado |
|---|---|---|---|---|
| 6 | `vigia-retorno-canada` | `*/5` | 10 dic **07:50:00Z**, runid 9967 | `succeeded` |
| 7 | `deadman-p3` | `*/15` | 10 dic **07:45:00Z**, runid 9966 | `succeeded` |
| 8 | `deadman-p3-prueba-diaria` | `0 12 * * *` | — (nunca) | PENDIENTE 12:00Z (§5) |
| 9 | `medicion-semanal` | `0 6 * * 0` | — (nunca) | 13 dic 06:00Z |
| 10 | `distribuidor-coord-v2-6h` | `30 */6` | 10 dic **06:30:00Z**, runid 9937 | `succeeded` (§2) |
| 11 | `resondeo-excluidos-semanal` | `0 5 * * 0` | — (nunca) | 13 dic 05:00Z |
| 12 | `corpus-sync-v2-6h` | `0 */6` | 10 dic **06:00:00Z**, runid 9921 | `succeeded` |

- **Job 7 (SÉ):** 53 corridas en historial, **0 fallos**, cadencia exacta
  cada 15 min (07:45, 07:30, 07:15, 07:00, 06:45Z). Matiz: el historial
  solo cubre desde 2026-12-09 18:45Z (53 × 15 min ≈ 13 h); el job existía
  antes (fase 5 lo vio correr a las 01:00Z), así que `job_run_details`
  no conserva todo el pasado del job 7 — o el job se recreó el 9 dic
  18:45Z. NO SÉ cuál de las dos; no afecta al veredicto (corre sin fallos).
- **Job 12 (SÉ):** 2 corridas, 2 `succeeded` (00:00 y 06:00Z hoy, ~0,28 s
  cada una). `gossip_log` trae 4 filas `tipo=corpus_sync_v2` en 24 h.
- **Jobs 8, 9, 11 (SÉ):** 0 filas en `job_run_details` — esperado, aún no
  es su hora. Jobs 9 y 11: primera corrida el domingo 13 dic (05:00 y
  06:00 UTC); verificación preparada en fase 5 §3, sin cambios.
- Jobs 1–5 (fuera de este encargo, solo contexto): todos `active` en
  `cron.job`; no se midió su historial.

**Estado: VIVOS.** **Qué les falta:** nada a los que corren; a 8/9/11,
solo que llegue su hora. **Si muere el job 7:** el deadman deja de
certificar silencios (termux, puente, pulso) y el corazón pierde su
vigilancia — **degradante** (Coord sigue, pero ciego). **Si muere el
job 12:** el corpus deja de sincronizarse — **carencia** (no mortal).
**Si mueren 9/11 sin correr el 13 dic:** se pierde una semana de medición
y de resondeo — **carencia**.

---

## 4. Job 6 vigía Canada + Canada: VIGÍA VIVO, ÓRGANO MUERTO

**Job 6 (SÉ):** última corrida **2026-12-10 07:50:00.084311Z**, runid 9967,
`succeeded`, ~28 ms. Historial: **370 corridas, 370 `succeeded`, 0 fallos**,
desde 2026-12-09 01:05Z (cadencia `*/5` intacta, sin huecos en las 5
últimas: 07:50, 07:45, 07:40, 07:35, 07:30Z).

**Estado del vigía (SÉ):** `vigia_canada_estado` =
`{ts: 2026-12-10T07:50:00Z, req: 9995, fase: "sonda", estado: "vigilando"}`.
Req avanzó 9863 (01:05Z) → **9995** (07:50Z): +132 sondas en ~6,75 h,
≈ 1 cada 5 min, sin interrupción. (`updated_at` de la clave sigue
congelado en 2026-12-09 01:04:59Z — mismo patrón que los marcadores del
distribuidor; la frescura vive en el `ts` del valor.)
`canada_estado_serie` **sigue sin existir** (0 filas): el enganche de
fase 5 (A-4, borrador) no se ha aplicado.

**Canada sigue caída (SÉ):** la sonda del vigía (req 9995) devolvió
**HTTP 503** a las 07:50:00.11366Z (`net._http_response` id 9995).
Es la misma señal que en fase 5 (503 a las 01:05Z). Canada lleva caída
desde el 7 dic (disco 100% + Disk IO 0%, veredicto fase 5 §4/§5) y el
reinicio del 9 dic no la restauró.

**Matiz de método (SÉ, importante):** mi GET sin clave a
`https://fxmupxpwzzxnjcscpyuw.supabase.co/rest/v1/` devolvió **401
"No API key found"**, y a la raíz 404. Eso NO es evidencia de vida:
el chequeo de autenticación precede a cualquier acceso a la base, así
que el gateway responde 401 aunque la base esté caída. La medida que
vale es el **503 autenticado del vigía**. No confundir ambas.

**Gossip del vigía (SÉ):** `vigia_silencio` cada 15 min exactos
(07:45:53, 07:30:51, 07:15:51, 07:00:53Z…; 87 filas en 24 h,
origen `miu-vigia-silencio`). El vigía escribe su silencio con regularidad.

**Estado: vigía VIVO, Canada MUERTO.** **Qué le falta a Canada para
vivir:** liberar disco / IO (poda con respaldo previo, o intervención
de plataforma) — fuera del alcance de este frente; el enganche de la
serie (A-4) solo registraría la agonía, no la curaría.
**Qué pasa si muere Canada (ya muerto):** nada nuevo hoy — el ecosistema
ya vive sin él desde el 7 dic; Coord, el distribuidor y el deadman no
dependen de Canada. Su muerte es **degradante, no mortal**: se pierden
sus 6 secretos sin origen accesible (D-2), su historial y su capacidad
de cómputo, pero el corazón sigue latiendo.
**Qué le falta al vigía:** nada; solo la serie (A-4) para que la agonía
quede registrada en `relay_config` en vez de solo en `gossip_log`.

---

## 5. Primera fila `heartbeat_vigia_prueba` (job 8, 12:00 UTC hoy): PENDIENTE

**Estado a las ~07:53Z: 0 filas** `tipo=heartbeat_vigia_prueba` en
`gossip_log` (`count=0, max_ts=null`, SÉ). Esperado: la primera corrida
del job 8 es hoy a las **12:00 UTC** y este informe cierra a las ~07:54 UTC,
4 h antes. **No se inventa el resultado.**

### Verificación exacta (copiar y pegar, desde las 12:05 UTC)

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

Vía PostgREST con anon Coord (sin Management API):

```
GET https://fepyzxwyneervidlybvi.supabase.co/rest/v1/gossip_log?select=id,tipo,origen,destino,ts&tipo=eq.heartbeat_vigia_prueba&order=ts.desc&limit=5
```

**Éxito esperado:** 1 fila gossip con `ts` 2026-12-10 12:00:0xZ,
`origen=deadman-p3`, `destino=enjambre`; 1 fila en `job_run_details`,
jobid 8, status `succeeded`, `start_time` 2026-12-10 12:00:00Z.
**Fallo:** 0 filas gossip tras las 12:05Z, o job 8 con status distinto de
`succeeded` — entonces el arreglo necesita palabra (régimen F-2, fase 5).

**Gravedad si falla:** **carencia** (es una prueba diaria de un latido
de prueba; el deadman real — job 7 — seguiría vivo). Su falta no mata
nada; solo deja sin verificar el circuito de prueba.

---

## 6. Circulación periférica (pg_net): ENFERMA — A-8 sigue vivo

Fuera del distribuidor, pg_net falla mucho (SÉ, últimas 2 h, 05:52–07:52Z,
48 respuestas en `net._http_response`):

| Código | n | % |
|---|---|---|
| 200 | 9 | 18,8% — **las 9 son del distribuidor** (06:30:01Z) |
| sin respuesta (NULL) | 21 | 43,8% — timeouts 5.000/10.000 ms, DNS |
| 503 | 16 | 33,3% — incluye las sondas del vigía a Canada |
| 401 | 2 | 4,2% |

**Ningún 200 fuera del distribuidor en 2 h.** Los destinos de esas
peticiones fallidas son NO SÉ (la tabla no guarda la URL; solo
`status_code`/`error_msg`/`created`). Es el mismo cuadro que fase 5
(A-8: 49 respuestas, 9×200, 33 sin respuesta, 7 otros en 2 h) — la
proporción de fallos se mantiene (~81% no-200) y la de sin-respuesta
sube (43,8% vs ~67% antes en 2 h; las ventanas no son idénticas, así
que la comparación es aproximada, no un empeoramiento medido).

**Estado: ENFERMO.** **Qué le falta:** diagnóstico de destinos (qué jobs
piden a dónde y por qué fallan: DNS, timeouts, 503 de Canada). **Qué pasa
si muere:** el distribuidor es inmune hoy (sus 9×200 llegan), pero
cualquier otro flujo que dependa de pg_net (vigía, resondeo, corpus)
degrada o muere. **Gravedad: DEGRADANTE** hoy (el corazón y la arteria
principal funcionan); **mortal a medio plazo** si la causa es
infraestructura compartida y no destinos externos.

---

## 7. Diagnóstico del organismo (resumen)

| Órgano | Estado | Falta | Si muere | Gravedad |
|---|---|---|---|---|
| Coord (corazón) | VIVO | nada urgente; redundancia (réplica, A-2) | muere todo | mortal si muere; hoy sin falta |
| Job 10 (arteria) | VIVO, éxito | nada | se estanca la distribución | degradante |
| Jobs 7, 12 (marcapasos) | VIVOS, 0 fallos | nada | ceguera / corpus parado | degradante / carencia |
| Job 6 (vigía) | VIVO, 370/370 | serie A-4 (registro) | nadie nota si Canada vuelve | carencia |
| Canada | MUERTO (503, req 9995, 07:50Z) | liberar disco/IO | ya muerto; nada nuevo | degradante (no mortal) |
| pg_net periférico | ENFERMO (81% no-200) | diagnóstico de destinos | otros flujos degradan | degradante hoy |
| Job 8 (prueba 12:00Z) | PENDIENTE (0 filas) | que llegue su hora | nada (job 7 sigue) | carencia |
| Termux (contexto) | MUERTO (0 filas, confirmado por Jardinero) | contacto con el teléfono | ya muerto; `termux_silencio` cada 15 min lo certifica | carencia* |

\* Termux no se re-midió en este frente (es frente B-2, fase 5 §5: 0 filas
`termux_heartbeat`); se recoge aquí solo porque el encargo lo da por muerto
y el `termux_estado` de Coord a las 07:45Z lo confirma (`SILENCIO`).

**Lo que el organismo necesita, en orden:** (1) nada urgente en el corazón;
(2) diagnóstico de pg_net periférico (A-8) antes de que arrastre otros flujos;
(3) réplica de Coord (A-2) como segundo corazón; (4) decidir el destino de
Canada (dejarlo muerto con sus 6 secretos inaccesibles, o resucitarlo);
(5) la serie del vigía (A-4) para registrar la agonía con números.

## 8. Fuentes y niveles

- Todas las cifras: Management API Coord (`fepyzxwyneervidlybvi`), sondas
  07:52–07:54 UTC 10 dic 2026, HTTP 201 en todas las consultas salvo las
  dos 400 del primer pase (`created_at` inexistente en `distribuidor_envios`,
  corregidas en el paso 2 con `encolado_ts`/`verificado_ts` — mismo error
  documentado como P5-6 en fase 5). Nivel **SÉ** en cada afirmación
  numerada; **NO SÉ** solo donde se declara (destinos de pg_net fallido,
  recreación o purga del historial del job 7).
- Fase 5 como base de comparación: relay 1.126 y gossip 6.121 a las
  01:26Z; job 10 primera corrida 00:30Z runid 9796; vigía req 9863 a las
  01:05Z. Todo re-medido, nada citado de memoria.

ρ(x) > 0. Zvvvvv.
