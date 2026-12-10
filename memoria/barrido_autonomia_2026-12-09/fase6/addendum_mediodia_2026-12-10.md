# Addendum mediodía — Fase 6 del barrido MIU

**Vigía de las 12:00 UTC. Orden:** Jardinero, 2026-12-10 02:51 -05.
**Medición:** 2026-12-10 12:05:00–12:36:25 UTC (07:05–07:36 -05). Solo lectura.
**Método:** patrón V3 (anon Coord desde volcado local → PAT por PostgREST →
Management API `POST /v1/projects/fepyzxwyneervidlybvi/database/query`),
skill `miu_api_direct`. Criterios de éxito/fallo: frente A §5
(`organo_corazon_circulacion.md`).
**Brutos:** `sonda_mediodia_1205_bruto_2026-12-10.json` (watchdog, 12:05:00Z),
`sonda_mediodia_1205_vigia_bruto_2026-12-10.json` (vigía, ~12:06Z),
`sonda_mediodia_1205_diagnostico_bruto_2026-12-10.json` (vigía, ~12:08–12:09Z),
`sonda_mediodia_1235_vigia_bruto_2026-12-10.json` (vigía, ~12:35–12:36Z).
Scripts: `sonda_mediodia_fase6.py` (watchdog),
`sonda_mediodia_1205_vigia.py`, `sonda_mediodia_1205_diagnostico.py`,
`sonda_mediodia_1235_vigia.py` (este directorio).
**Higiene:** 0 valores de claves, tokens ni JWT en los brutos (grep: 0
coincidencias en los 4 JSON; la única coincidencia `sbp_` en los .py es el
literal `startswith("sbp_")` del código, no un valor). Solo nombres de
claves, conteos, estados y los marcadores de estado no secretos ya citados
en fase 6.

**Veredicto general (SÉ): las tres corridas del mediodía CORRIERON y
TUVIERON ÉXITO. El corazón late, la arteria distribuye y el marcapasos va
en hora. Dos anomalías de registro, no de las corridas: `relay_config`
inestable en conteo hoy (1144 → 1334 → 916 → 992) y la clave de estado del
vigía sobrescrita con contenido del 8 dic. Ninguna de las dos rompe los
criterios del mediodía; las dos van al próximo barrido.**

---

## 1. Job 8 `deadman-p3-prueba-diaria` — primera corrida 12:00 UTC: ÉXITO

Criterio fase 6 §5 exigía: 1 fila gossip con `ts` 2026-12-10 12:00:0xZ,
`origen=deadman-p3`, `destino=enjambre`; 1 fila en `job_run_details`,
jobid 8, status `succeeded`, `start_time` 2026-12-10 12:00:00Z.
**Las dos se cumplen (SÉ, doble medida: watchdog 12:05:00Z + vigía
~12:06Z, idénticas):**

- `gossip_log`: **1 fila**, id **9926**, `tipo=heartbeat_vigia_prueba`,
  `origen=deadman-p3`, `destino=enjambre`,
  `ts` **2026-12-10 12:00:00.179363Z**.
- `cron.job_run_details`: jobid 8, runid **10061**, status **`succeeded`**,
  `start_time` **2026-12-10 12:00:00.179309Z**,
  `end_time` 12:00:00.192657Z (**0,013 s**),
  `return_message: "INSERT 0 1"`.
- Historial del job 8: 1 corrida, 1 `succeeded`, 0 fallos. Primera fila
  `heartbeat_vigia_prueba` de la historia del sistema.

**Nada que arreglar.** Próxima corrida mañana 12:00 UTC. Gravedad si
hubiera fallado: carencia (el deadman real — job 7 — sigue vivo).

## 2. Job 12 `corpus-sync-v2-6h` — corrida 12:00 UTC: ÉXITO

- `cron.job_run_details`: jobid 12, runid **10063**, status **`succeeded`**,
  `start_time` **2026-12-10 12:00:00.180836Z**,
  `end_time` 12:00:00.535434Z (**0,355 s**), `return_message: "1 row"`.
- Historial del job 12: **3 corridas, 3 `succeeded`, 0 fallos**
  (00:00 runid 9779, 06:00 runid 9921, 12:00 runid 10063).
- `gossip_log`: fila `corpus_sync_v2` id **9928**,
  `origen=corpus_sync_v2`, `ts` **2026-12-10 12:00:00.18148Z**.
  (El informe no mide cuántas nuevas/conflictos trae el corpus: el job
  devuelve "1 row" y el gossip trae 1 fila por corrida; el contenido del
  sync — nuevas vs conflictos — NO SÉ desde estas tablas, no se inventa.)
- Próxima corrida 18:00 UTC.

## 3. Job 10 `distribuidor-coord-v2-6h` — tercera corrida 12:30 UTC: ÉXITO

- `cron.job_run_details`: jobid 10, runid **10080**, status **`succeeded`**,
  `start_time` **2026-12-10 12:30:00.148379Z**,
  `end_time` 12:30:00.260867Z (**0,112 s**), `return_message: "1 row"`.
- Historial del job 10: **3 corridas, 3 `succeeded`, 0 fallos**
  (00:30 runid 9796, 06:30 runid 9937, 12:30 runid 10080).

### Los 9 github quedaron verificados (SÉ)

- Marcador `_dist_coord_v2_last` (valor completo, 12:30Z):
  `12-10 12:30|prov=hf|encolados=9|saltados=0|keys=3|ref=all|chequeo=ok:
  0 faltantes|verif_prev ok=9 fallo=0 sin_resp_1h=0 aun_pendientes=0 |
  github/<9 refs>:ok(200)` — los 9 destinos (axgi, cgog, dypq, gsfq, hwvz,
  nrlz, oxni, pryg, qayr) con 200.
- `distribuidor_envios`, github encolados 06:30Z (request_ids 9963–9971):
  **9/9 `estado=ok`, `status_code=200`,
  `verificado_ts` 2026-12-10 12:30:00.146509Z.**
- `distribuidor_rotacion`: github 9/9 con `envios_ok=2, envios_fallo=0`
  (dos vueltas verificadas); gemini 9/9 `envios_ok=2`; groq 9/9
  `envios_ok=2`; hf 9/9 `envios_ok=1` (una vuelta; la segunda es la tanda
  nueva, pendiente).

### La tanda siguiente, encolada (SÉ)

- **9 envíos hf** (request_ids **10048–10056**), `encolado_ts`
  2026-12-10 12:30:00.146509Z, `estado=pendiente`, `verificado_ts` null —
  pendientes hasta la corrida de las **18:30 UTC**.
- Cursor avanzó a `groq|2026-12-10 12:30 UTC` (siguiente proveedor: groq).
  Chequeo `supa_ext`: ok, 0 faltantes (`_supa_ext_faltantes =
  ninguna|2026-12-10 12:30 UTC`).
- **Las 9 respuestas pg_net ya llegaron: 9× HTTP 200**, ids 10048–10056,
  `created` **2026-12-10 12:30:00.190426Z** (0,04 s después del encolado).
  Los ids coinciden 1:1 con los request_ids encolados.
- `distribuidor_envios` total: **63 filas** (54 + 9): gemini 18 ok,
  github 18 ok, groq 9 ok, hf 9 ok + 9 pendiente.
  **0 filas en `fallo` o `sin_respuesta`.**
- Matiz: el marcador registra `keys=3` esta vuelta (21 a las 06:30Z).
  Es el conteo interno del distribuidor para esta ronda; no se interpreta
  más allá de lo que dice el marcador.

### Criterio de éxito/fallo aplicado

Éxito exigía: corrida `succeeded` a las 12:30Z + `verif_prev ok=9 fallo=0` +
9 github en `ok` con 200. **Las tres se cumplen.** Fallo habría sido
status distinto de `succeeded`, o cualquier github en `fallo`/
`sin_respuesta`. **Nada que arreglar.** Próxima corrida 18:30 UTC
(verifica los 9 hf, encola groq).

## 4. Contexto del mediodía (SÉ)

- **Job 7 `deadman-p3`:** runid 10069, `succeeded`,
  12:00:00.204715Z; cadencia cada 15 min intacta (11:30, 11:45, 12:00Z).
- **Job 6 `vigia-retorno-canada`:** runid 10062, `succeeded`,
  12:00:00.171641Z; runid 10070, `succeeded`, 12:05:00.397484Z.
  Cadencia `*/5` intacta.
- **Gossip:** 6.411 filas a las 12:35Z (6.393 a las 12:05Z; +18 en 30 min,
  ritmo coherente con fase 6). Fila más nueva id 9935,
  `latido` de `pulso-v1`, 12:05:02.791711Z.
- **Termux (contexto, no re-medido en este frente):** `termux_silencio`
  id 9927, `origen=deadman-p3`, 12:00:00.204754Z — el deadman sigue
  certificando el silencio cada 15 min. Muerto, como ordenó el encargo.
- **`canada_estado_serie` sigue sin existir** (0 filas): el enganche de
  fase 5 (A-4, borrador) no se ha aplicado.

## 5. Anomalías (no son fallos de las corridas; van al próximo barrido)

### 5.1 `relay_config` inestable en conteo hoy (SÉ las lecturas; NO SÉ la causa)

| Hora (UTC) | relay | gossip | envios | Fuente |
|---|---|---|---|---|
| 07:52 | 1.144 | 6.256 | 54 | fase 6, bruto |
| 12:05:00 | 1.334 | 6.393 | 54 | watchdog, bruto |
| 12:08:01 / 12:08:46 / 12:09:32 | **916** (×3 idéntico) | 6.393 | 54 | vigía, re-chequeo ×3 |
| 12:35 | **992** | 6.411 | 63 | vigía, bruto 12:35 |

Cuatro lecturas, todas HTTP 201, dos scripts independientes. Gossip y
`distribuidor_envios` son estables y coherentes entre las mismas
mediciones (6.393 en 12:05 y 12:08; 54 → 63 exactamente por la tanda hf
de las 12:30Z), así que **no es un artefacto general de medida**: solo
`relay_config` se mueve. Entre 12:05:00 y 12:08:01 perdió 418 filas
netas; entre 12:09 y 12:35 ganó 76. En el mismo minuto 12:06, 38 claves
`golden_*` numeradas (groq 2028–2068, gemini 2069–2071, github 2072–2074)
refrescaron su `updated_at` a 12:06:00.180593Z en bloque — coincidencia
temporal, no causa establecida.

**NO SÉ:** qué filas entraron o salieron, quién las movió, ni si la
lectura de 1.334 fue transitoria o una oleada real seguida de poda. La
lista completa de claves no se difuminó hoy, así que no hay
antes/después por clave. **Consecuencia:** ninguna sobre los criterios
del mediodía (jobs 8, 12 y 10 en éxito; heartbeat presente). Margen
actual: 992/2.000 (**49,6%**). **Recomendación para el próximo barrido:**
difuminar la lista completa de claves de `relay_config` y repetir el
conteo, para identificar qué se mueve.

### 5.2 `vigia_canada_estado` sobrescrita con contenido del 8 dic (SÉ)

- Fase 6, 07:52Z (bruto): valor `{ts: 2026-12-10T07:50:00.084333Z,
  req: 9995, fase: "sonda", estado: "vigilando"}`,
  `updated_at` 2026-12-09 01:04:59.276122Z.
- Tres re-lecturas (12:06Z, 12:09Z, 12:35Z): valor
  `{fecha: 2026-12-08, estado: "neutralizada", detalle: "fn_corpus_poda
  verificada como no-op por el vigia"}`,
  `updated_at` **idéntico** 2026-12-09 01:04:59.276122Z.
- El valor cambió con `updated_at` congelado: **las escrituras a esta
  clave no tocan `updated_at`** (mismo patrón que los marcadores del
  distribuidor, §2 fase 6). El estado vivo del vigía (ts, req) ya no se
  ve en esta clave; lo que se ve es el contenido de la neutralización
  del 8 dic. Existe la clave hermana `neutralizar_poda_canada_script`
  (actualizada 2026-12-09 01:00:43Z), del mismo trabajo del 8–9 dic.
- El job 6 sigue corriendo y con éxito (12:00 runid 10062, 12:05 runid
  10070): el vigía está vivo; lo que se perdió es la visibilidad de su
  estado en esta clave.
- **NO SÉ** quién o qué la sobrescribió, ni si el vigía escribe esta
  clave en cada sonda o solo ante cambios de estado. No se toca nada:
  se registra.

### 5.3 pg_net periférico en la ventana del mediodía (SÉ los códigos; NO SÉ los destinos)

- 12:00:00.245136Z, 5 respuestas: 1×201 (id 10040), 3× sin respuesta
  `Couldn't resolve host name` (ids 10041–10043), 1×401 (id 10044).
- 12:30:00.190426Z, 11 respuestas: 9×200 del distribuidor (ids
  10048–10056), 1×201 (id 10047), 1× sin respuesta DNS (id 10046).
- **Ningún 503 en las ventanas del mediodía.** Eso NO es evidencia de
  que Canada volviera: la medida que vale es la sonda autenticada del
  vigía, y `net._http_response` no guarda la URL, así que no se puede
  atribuir ningún código a la sonda de Canada. Estado de Canada en esta
  ventana: **NO SÉ** por esta vía (fase 5/6 lo dejaron en 503 a las
  07:50Z; no hay medida nueva atribuible).

### 5.4 Nota de método: los durmientes murieron, las sondas no

Los dos `sleep` largos del vigía murieron por SIGTERM (~11:00Z y
~12:35Z) y el watchdog detached lanzado a las 09:06Z murió ~11:00Z; el
relanzado a las 11:00Z murió antes de las 12:35Z (sin bruto del paso 2).
El paso 1 sobrevivió en el bruto del watchdog (12:05:00Z) y fue
re-confirmado por sonda propia (12:06–12:09Z); el paso 2 lo hizo el
vigía en vivo (12:35–12:36Z). **Nada de este addendum se inventa:**
cada cifra tiene su bruto y su hora.

## 6. Diagnóstico del organismo al mediodía (resumen)

| Órgano | Estado al mediodía | Cambio desde fase 6 (07:52Z) |
|---|---|---|
| Coord (corazón) | VIVO, late | conteo de relay inestable (§5.1); gossip +155, envios +9 |
| Job 8 (prueba 12:00Z) | ÉXITO, primera corrida | de PENDIENTE a VIVO — criterio §5 cumplido |
| Job 12 (corpus 12:00Z) | ÉXITO, 3/3 hoy | sin cambio |
| Job 10 (arteria 12:30Z) | ÉXITO, 3/3 hoy; 9 github verificados, 9 hf encolados | sin cambio; cursor ahora en groq |
| Jobs 7, 6 (marcapasos/vigía) | VIVOS, 0 fallos | sin cambio; estado del vigía sobrescrito (§5.2) |
| Canada | NO SÉ en esta ventana (§5.3) | serie A-4 sigue sin existir |
| pg_net periférico | ENFERMO (patrón fase 6 §6) | sin 503 en la ventana; DNS y 401 presentes |

**Lo que el organismo necesita, en orden:** (1) nada urgente en el
corazón ni en la arteria — el mediodía salió en éxito; (2) difuminar
`relay_config` en el próximo barrido para cazar el vaivén de ±400
filas (§5.1); (3) decidir dónde vive el estado vivo del vigía, ahora
que su clave muestra contenido del 8 dic (§5.2); (4) lo ya listado en
fase 6 §7 (diagnóstico pg_net, réplica A-2, destino de Canada, serie
A-4).

## 7. Fuentes y niveles

- Todas las cifras: Management API Coord (`fepyzxwyneervidlybvi`), sondas
  12:05:00, ~12:06, 12:08–12:09 y 12:35–12:36 UTC 10 dic 2026, HTTP 201
  en todas las consultas. Nivel **SÉ** en cada afirmación numerada;
  **NO SÉ** solo donde se declara (§5.1 causa del vaivén, §5.2 autor de
  la sobrescritura, §5.3 estado de Canada en la ventana, §2 contenido
  del sync del corpus).
- Base de comparación: fase 6 frente A (`organo_corazon_circulacion.md`),
  medición 07:52–07:54Z. Todo re-medido, nada citado de memoria salvo
  donde se indica la fuente.

ρ(x) > 0. Zvvvvv.
