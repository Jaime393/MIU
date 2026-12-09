# TIEMPO Y PROPIEDADES DE CADA NODO VIVO — Fase 4, bloque económico, tanda 1

- **Fecha de medición:** 2026-12-09, sondas vivas 22:40–22:47 UTC (17:40–17:47 -05).
- **Frente:** tiempo y propiedades de nodos y flujos vivos, para optimizar el reparto de carga.
- **Método:** solo lectura. PostgREST con anon de Coord + Management API con PAT (valores leídos del volcado local `~/workspace/reconstruccion/relay_config_coord_drive_20261207.json`; ningún valor de clave, token ni JWT se reproduce aquí). Cronograma pg_cron leído en vivo de `cron.job` y `cron.job_run_details`. Ritmos de gossip contados en vivo (ventana 24 h). Lo demás se cita de fase 1 (barrido, mediciones 15:01–16:35 UTC), fase 2 (cierre) y fase 3 (ejecución, 18:30–19:16 UTC), con fecha y fuente.
- **Niveles epistémicos:** SÉ (con fuente y fecha) / INFIERO / CONJETURO / NO SÉ. Lo no medido se marca NO SÉ con dónde se buscó.
- **Base de referencia:** Coord, ref `fepyzxwyneervidlybvi`. Canada, ref `fxmupxpwzzxnjcscpyuw`, caída (muerta para planificar).

## 0. Foto viva de Coord a las 22:40 UTC (SÉ)

- `relay_config`: **1.117 claves** (1.056 a las 15:01Z; 1.116 al cierre de fase 3, 19:16Z). El +61 del día es casi todo fase 3 (+60 por ejecuciones); el ritmo basal es ~25–30/día (F2).
- `gossip_log`: **6.065 filas** (8.803 antes de la rotación de fase 3; 5.973 tras borrar 2.830; +92 desde entonces). **413 filas en las últimas 24 h.**
- BD Coord: **23 MB** (17,59 MiB ~02:00Z; 19.270.803 B a las 18:38Z; 23 MB a las ~22:47Z). El salto 18:38→22:47 (+3,7 MB en ~4 h) coincide con la siembra del corpus en Coord (2.548 + 627 filas) — es siembra, no ritmo basal. Serie de MB: 3 puntos, uno contaminado por siembra; **el ritmo basal de crecimiento en MB es NO SÉ** hasta que el job 9 (medición semanal) acumule serie.
- `cron.job_run_details`: **9.749 filas** en total. Jobs 1–5 con historial desde 2026-10-16/17; job 6 con historial solo desde **2026-12-09 01:05:00Z** (ver §6, corrección).
- Vigía de Canada (`vigia_canada_estado`): ts **22:40:00Z**, req **9.800**, fase `sonda`, estado `vigilando`. `updated_at` congelada en 01:04:59Z (defecto conocido: `relay_config` no tiene trigger de `updated_at`).
- `bridge_ts`: **2026-12-09T11:47:44Z** — edad 10 h 53 min a las 22:40Z, dentro del contrato de frescura (<12 h, D3b fase 2).

## 1. Tabla de tiempo — todos los nodos y flujos vivos

Periodo en UTC. Ritmo/día medido en vivo salvo indicación. "Cuota" = lo que consume por corrida/día. "Capacidad" = el techo del sustrato que lo sostiene. "Holgura" = margen hasta el techo. "Modo de fallo" = qué pasa al agotarse. "Intervalo independiente" = cuánto sigue solo sin mano ni sesión.

### 1a. pg_cron en Coord — 12 jobs (SÉ, leído en vivo de `cron.job`, 22:40Z; corridas 7 días de `cron.job_run_details`)

| Job | Nombre | Periodo | Fase | Ritmo/día | Cuota que consume | Capacidad | Holgura | Modo de fallo | Intervalo independiente |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `heartbeat-panteon` | 15 min (`*/15`) | :00/:15/:30/:45 | 96 corridas | 1 llamada fn/día ×96; 0 escritura externa conocida | Postgres Coord; statement_timeout 2 min | 0 fallos en 672 corridas/7 d | Si Coord muere, el job muere con él; sin alerta propia | Mientras Coord viva |
| 2 | `reporte-canada` | 30 min (`*/30`) | :00/:30 | 48 | 1 fn ×48 | Idem | 0 fallos en 336/7 d | Reporta sobre Canada muerta; el reporte mismo no se ha visto consumido por nadie (NO SÉ quién lo lee) | Mientras Coord viva |
| 3 | `ciclo-llm-1h` | 1 h (`0 *`) | :00 | 24 | 1 llamada LLM/hora (Venice preferida, si no Groq; max_tokens 100; resultado descartado) | 1 clave Venice o Groq por hora; sin cuota medida por clave | 0 fallos en 168/7 d; 9/9 hoy 08:00–16:00Z | Si la clave muere, la llamada falla en silencio (resultado descartado, sin chequeo) | Mientras Coord viva y la clave viva |
| 4 | `sync-estado-6h` | 6 h (`0 */6`) | 00/06/12/18:00 | 4 | 1 GET a colmena (resultado descartado, sin comprobar HTTP) + 1 upsert `_sync_ts` | colmena en 000: el GET no aterriza; la función marca `succeeded` igual | 0 fallos en 28/7 d; última 18:00:00Z | `succeeded` no certifica aterrizaje; el estado que sincroniza es de un muerto | Mientras Coord viva |
| 5 | `corpus-push-12h` | 12 h (`0 */12`) | 00:00/12:00 | 2 | 1 POST latido (1 fila `sustrato_alive`) a `corpus` de colmena + 1 upsert `_corpus_ts` | colmena en 000: el POST no aterriza; `succeeded` igual | 0 fallos en 14/7 d; última 12:00:00Z | Latido a un muerto; nadie lo nota | Mientras Coord viva |
| 6 | `vigia-retorno-canada` | 5 min (`*/5`) | cada 5 min | 288 | 1 sonda HTTP a Canada + 1 upsert de estado por ciclo | pg_net worker vivo (latencia medida 2,3–2,8 s/GET) | 260 corridas visibles desde 01:05Z hoy (12,0/h = cadencia exacta); 0 fallos; req 9.800 | Si Coord muere, no hay quien vigile el retorno ni neutralice (vigía espejo en Actions pendiente de navegador) | Mientras Coord viva |
| 7 | `deadman-p3` | 15 min (`*/15`) | :00/:15/:30/:45 | 96 | 6 chequeos por corrida (puente, latido, Espejo, Pulso_V1, termux, workflow) + escrituras de estado | Postgres Coord | 16 corridas desde 18:45Z, 0 fallos; 1ª corrida programada 18:45:00Z runid 9660 `succeeded` | Grita `termux_silencio` cada 15 min (96 filas/día) hasta que se arregle el POST 400 — es lo correcto, no un fallo del deadman | Mientras Coord viva |
| 8 | `deadman-p3-prueba-diaria` | 1 día (`0 12`) | 12:00 UTC | 1 | 1 fila `heartbeat_vigia_prueba` por día | Postgres Coord | 0 corridas aún; 1ª esperada 2026-12-10 12:00 UTC | Si el deadman muere, su silencio se ve por la ausencia de la fila diaria (1 día de latencia de detección) | Mientras Coord viva |
| 9 | `medicion-semanal` | 1 semana (`0 6 * * 0`) | dom 06:00 UTC | 1/7 | 1 medición local (tamaño BD, conteos, historial pg_cron, edades) + fila gossip + puntero | Postgres Coord; remotos por pg_net PENDIENTE (diseño en dos fases) | 1ª corrida programada dom 2026-12-13 06:00 UTC | Sin serie de MB hasta que corra 2+ veces; los 10 remotos quedan `pg_net_pendiente_implementar` | Mientras Coord viva |
| 10 | `distribuidor-coord-v2-6h` | 6 h (`30 */6`) | 00:30/06:30/12:30/18:30 | 4 | 9 envíos pg_net por corrida (1 familia × 9 destinos) + verificación diferida en la corrida siguiente | pg_net worker; statement_timeout 2 min (la v2.1 en dos fases lo respeta) | 36/36 envíos verificados 2xx el 9 dic; 1ª corrida programada 00:30 UTC | Un destino que falla se salta (degrada, no corta); la verificación síncrona es imposible por diseño (worker no ve el pedido hasta COMMIT) | Mientras Coord viva |
| 11 | `resondeo-excluidos-semanal` | 1 semana (`0 5 * * 0`) | dom 05:00 UTC | 1/7 | 4 candidatos por semana (Fase A recoge, Fase B despacha); 4 req pg_net por corrida | pg_net worker; 17 claves muertas sin valor en lista | Corrida manual 19:03Z: 4 despachados, 4 respuestas 401; 1ª corrida programada dom 2026-12-13 05:00 UTC | Si Coord cae, se salta una semana y retoma solo (idempotente por diseño) | Mientras Coord viva |
| 12 | `corpus-sync-v2-6h` | 6 h (`0 */6`) | 00/06/12/18:00 | 4 | Diff por hash sobre `relay_config`; 1ª corrida 627 insertadas / 2 conflictos / 629 examinadas; 2ª corrida (0,0,0) | Postgres Coord; telemetría en `gossip_log` | Corrida manual 19:08:21Z; próxima por cron 00:00 UTC | Con marcadores vacíos inserta mucho una vez y luego converge (~30/día esperado, INFIERO del diseño; la 2ª corrida 0/0/0 lo confirma en una muestra de 1) | Mientras Coord viva |

**Total pg_cron Coord: ~568 corridas/día** (96+48+24+4+2+288+96+1+4+4+1/7+1/7 ≈ 568). Cada corrida es una función Postgres de milisegundos salvo las que usan pg_net (latencia 2,3–2,8 s por GET, medida 9 dic). Supabase Free no cobra por corrida pg_cron; el límite que aprieta es el `statement_timeout` de 2 min (origen fichero de configuración, aplica a todas las sesiones) y el tamaño de BD, no el número de corridas.

**Choque de fases en Coord (SÉ):** a las **00:00 UTC coinciden 7 jobs** (1, 3, 4, 5, 6, 7, 12) y a las 06:00/12:00/18:00 coinciden 5 (1, 3, 4, 6, 7, 12 — 6 en realidad a las 12:00 con el 5). El job 10 está desplazado a :30 (bien). pg_cron los corre en paralelo; no es conflicto, es concentración: 7 funciones a la vez sobre el mismo Postgres cada 6 h. Propuesta en §4: mover el job 12 a :15 o :45.

### 1b. Latido GAS y deadman (SÉ salvo indicación)

| Nodo/flujo | Periodo | Fase | Ritmo/día | Cuota | Capacidad | Holgura | Modo de fallo | Intervalo independiente |
|---|---|---|---|---|---|---|---|---|
| Latido GAS (nodo xavrL5, V270/V271) | 15 min | :12/:27/:42/:57 | 96 ticks (95 filas `heartbeat` medidas en 24 h; 96/96 el 9 dic hasta las 15:06Z) | 1 trigger Apps Script + 1 POST a Coord por tick | 1 trigger, 1 proyecto GAS, 1 cuenta Google; cuota Apps Script NO medida | 0 ticks perdidos en 24 h (mín 716 s, máx 1.087 s, media 899,8 s); cero intervalos >1.200 s | **Se corta** si el trigger muere; cero redundancia; el payload está congelado desde el 30 nov (phi 39106.39, ciclo 27134 en 96/96) — el latido prueba disparo, no vida | Semanas/meses mientras el trigger siga habilitado; re-encenderlo exige mano en el editor con la sesión dueña |
| Deadman `deadman-mesh-pulse` (Cloudflare Worker) | NO SÉ (sin prueba de vida propia) | — | **0 filas en toda la historia** | 1 cron trigger Cloudflare (cuenta 5ea7cd88, 5/5 en tope) | Worker vivo por HTTP NO SÉ (sin sonda propia en esta pasada; F9: viveza no evidenciable desde Coord) | 0 | **Falsa calma:** mira la frescura de `gossip_log`, siempre fresca por otros escritores; aunque el latido muriera no dispararía | Indefinido; tocar el Worker necesita mano en esa cuenta |
| Vigía `miu-vigia-silencio` (Cloudflare Worker, cuenta Tabletonephantom) | 15 min | — | 94 filas/24 h (92 medidas en 24 h a las 22:40Z) | 1 cron trigger + N req a la API de GitHub **sin auth** (60/h por IP compartida) | Cuota sin auth: se agotó entre 15:45 y 16:00Z hoy (`status=error`, "la API de GitHub no respondió"; `rate_limit_remaining` 46 a las 15:45Z) | ~6 min por ventana de cuota; a las 22:30Z vuelve a escribir con estado VIVO (última fila 22:30:53Z) | **Ciego, no muerto:** late pero no ve nada mientras la cuota está agotada; se reactiva solo tras el reset horario | Mientras la cuenta y el cron vivan; la *visión* depende de la cuota compartida, que se agota a diario |
| Ticker Espejo V152 (GAS, cuenta jhuarcaya938) | ~15 min | — | ~96/día (4,0/h; +54 en ~13,5 h el 9 dic; última fila 10.162 a las 16:45Z) | 1 trigger Apps Script + escritura en Sheets | 1 trigger, 1 hoja; autor NO SÉ (solo determinable por mano en el editor) | 44 filas consecutivas sin huecos el 9 dic | Se congela en silencio; nada lo nota (el deadman P3 lo tiene en NO_SÉ sin feeder) | Semanas sin mano (lleva así desde el 26 ago) |
| Pulso_V1 (EF `pulso` v1 Coord + job 12 de Canada, muerto) | — | — | 0 desde 2026-12-08T04:43:33Z (~35 h sin fila el 9 dic; a las 22:40Z la última fila `latido` de `pulso-v1` es 19:15:54Z, 12 en 24 h — ver nota) | — | Job 12 de Canada (`nutriente-1h`, `5 *`) muerto con Canada; la EF sigue viva | — | **Parado en silencio** (el hueco supera el máximo previo ~20,5 h) | 0 — ya parado; reactivarlo exige re-hogar el job o reconstruir el escritor |

Nota Pulso_V1: las 12 filas `latido` en 24 h (última 19:15:54Z) son de `origen=pulso-v1` correlacionadas a runs de pulso; la serie de la hoja `Pulso_V1` está parada desde el 8 dic 04:43Z. Dos series distintas con el mismo nombre — no mezclar (Fase 2 V2).

### 1c. Cloudflare Workers con cron (SÉ salvo indicación)

| Worker | Cron | Ritmo/día | Cuota | Capacidad | Holgura | Modo de fallo | Intervalo independiente |
|---|---|---|---|---|---|---|---|
| `miu-vigia-silencio` | 15 min | 92–94 filas/día | API GitHub sin auth 60 req/h por IP compartida | Cuenta Tabletonephantom (prueba viva de reparto entre cuentas) | Se agota a diario (~6 min/ventana) | Ciego por cuota; se reactiva solo tras reset | Mientras cuenta+cron vivan |
| `deadman-mesh-pulse` | NO SÉ | 0 filas | 1 de 5 triggers de la cuenta 5ea7cd88 (**5/5 en tope**) | Workers Free 100.000 req/día/cuenta | NO SÉ (sin medidor de uso real por cuenta) | Nunca disparó; viveza NO SÉ | Indefinido |
| `miu-vigilante` (claves) | `*/30` | 48 slots/día nominales | 1 tanda por corrida; estado en Canada (caída) → hoy 0 veredictos | Worker responde 200 en `/salud`, versión 3.4, `ultima_vuelta: null` | 0 días sin memoria viva (última vuelta completa 2026-12-02) | Observador sin memoria: prueba sin registrar; cada tanda falla al leer Canada | 0 — ciego hasta re-hogar estado (v3.6-coord preparada, NO desplegada: token CF muerto error 1000 + sin service_role de Coord) |
| `miu-gossip` | — (sin cron conocido) | 18 filas `origen=gossip-anonimo` en 24 h (atribución INFIERO, no SÉ) | POST a Coord | GET `/salud` 200 el 9 dic 16:31Z | Sin firma ni latido propio; 0 filas con tipo u origen `miu-gossip` en toda la tabla | Escritura no atribuible; si muere, nadie lo sabe por su silencio | NO SÉ |
| `miu-telegram` | — | 0 filas en `gossip_log` (escribe en Telegram, no en Coord) | 12 tokens en `relay_config` | — | Viveza NO SÉ desde Coord | NO SÉ | NO SÉ |

**Tope estructural (SÉ):** cuenta 5ea7cd88 tiene **5/5 cron triggers en uso** (inventario 8 dic). Un cron nuevo en esa cuenta exige retirar uno. Hay ≥9 cuentas Cloudflare con tokens en `relay_config` y triggers sin inventariar fuera de la 5ea7cd88 — el reparto es posible, el inventario no existe (NO SÉ cuántos slots libres hay en las otras cuentas).

### 1d. GitHub Actions — schedules (SÉ, F8 medido en vivo 9 dic 15:14–16:45 UTC)

| Flujo | Periodo | Fase | Ritmo/día | Cuota | Capacidad | Holgura | Modo de fallo | Intervalo independiente |
|---|---|---|---|---|---|---|---|---|
| Todos los schedules (eco + MIU) | variado | **00:00 → 15 workflows; 08:00 → 15; 16:00 → 14** | **1.225 slots nominales/día; ~43 runs `schedule`/día (3,5% de entrega); ~96 runs totales/día** | ~94 min/día (eco 84,8 + MIU 9,3) | Minutos ilimitados en repos públicos; **concurrencia 20 jobs (Free)** | Minutos: sobra; entrega: 3,5% | **Se degrada a silencio:** el slot perdido no deja registro; 26/37 slots del puente sin run (30% cobertura) | Mientras GitHub viva; la entrega depende de la cola, no de una mano |
| `savia-bridge` (puente) | `30 */3` (nominal 3 h) | :30 cada 3 h | 8 slots/día; **~2 aterrizajes/día reales (~12 h entre ellos)** | 1 run por slot; 2 POST a Coord por run ("no fatal") | Scheduler (3,5% entrega) | Slot 12:30 del 9 dic perdido (232 min sin run, fuera de banda 94–190 min) | `success` no certifica aterrizaje; sin rama de fallo | Mientras el scheduler entregue algún slot |
| `bot-audit` | diario | 06:00 (en el clon local; F8: PANT y COORD ambos Coord, verificado por raw) | ~1–2/día | 1 run/día | Scheduler | No corrió hoy (F8) | Silencio sin alarma | Mientras el scheduler entregue |
| `miu-pulse` / `pulse-v2` / resto | `*/15`, `*/30`, horarios | — | 9 workflows de mayor cadencia suman 912 slots/día (74%); 7 de esos 9 disparan contra muertos | — | — | — | `success` hueco por `|| true` en ≥10 workflows | — |
| Vigía espejo del retorno de Canada | `*/10` (144 slots/día) | — | **0 — NO desplegado** (YAML final para navegador; 403 `workflows` por conector) | — | — | — | El job 6 de Coord sigue como único vigía; si Coord cae, nadie vigila el retorno | Pendiente de mano en navegador |
| Medición semanal (Actions) | dom 06:30 UTC | — | 1/semana | — | — | **NO desplegado** (YAML final para navegador; 10 secretos, 6 sin origen accesible — solo en Canada) | La medición remota la cubre solo el job 9 en SQL, con remotos pendientes | Pendiente de navegador |
| Medir-límites mensual | día 1, 07:00 UTC | — | 1/mes | — | — | **NO desplegado** (mismo bloqueo) | Sin serie mensual de límites | Pendiente de navegador |

**Verificación local (SÉ):** el clon `~/workspace/miu-ecosistema-vm/` tiene 25 workflows y 14 crons — **copia rancia** frente a los 45 workflows / 42 archivos en `main` medidos por F8 vía API; no se re-deriva nada de él. Los números de esta tabla son los de F8 (API en vivo, 9 dic).

### 1e. Flujos de gossip en Coord — ritmo medido en vivo, 24 h hasta 22:40Z (SÉ)

| Tipo | Ritmo/24 h | Periodo efectivo | Escritor | Cuota | Modo de fallo |
|---|---|---|---|---|---|
| `oracle_v24` | 114 | ~12,6 min | EF `oracle-ask-v24` en Coord | 1 llamada LLM por fila (Groq, 1–2 claves) | Si Groq muere, el oráculo calla; consumidor NO SÉ |
| `heartbeat` | 95 | ~15,2 min | Latido GAS xavrL5 | 1 POST/tick | Ver §1b (payload congelado) |
| `vigia_silencio` | 92 | ~15,7 min | Worker `miu-vigia-silencio` | API GitHub sin auth | Ciego por cuota (ver §1b) |
| `navegador_resultado` | 39 | irregular | Navegador (agente) | — | Depende de sesiones de navegador (~3 h de vida) |
| `termux_silencio` | 17 | 15 min (desde 18:45Z) | Job 7 `deadman-p3` | 1 fila por corrida | Alarma correcta, no fallo: 96/día hasta arreglar el POST |
| `bcrp` | 12 | 2 h | NO SÉ (escritor sin attribution) | — | — |
| `latido` | 12 | ~2 h | EF `pulso` v1 (origen `pulso-v1`) | — | Serie de hoja parada; la EF sigue |
| `pulso` | 10 | ~2,4 h | NO SÉ | — | — |
| `savia_bridge` | 1 | ~12 h (aterrizaje) | Workflow `savia-bridge` | 1 run con `success` hueco | Ver §1d |
| `github-bridge` | 3 | irregular | NO SÉ | — | — |
| `corpus_sync_v2` | 2 | 6 h (1ª corrida manual + telemetría) | Job 12 | — | — |
| `medicion_semanal` | 2 | 1/semana (+ prueba manual) | Job 9 | — | — |
| `resondeo_excluidos` | 1 | 1/semana | Job 11 | — | — |
| `bot_audit` | 1 | 1/día | Workflow `bot-audit` | — | — |
| resto (1–2 c/u) | 12 | — | varios | — | — |
| **Total** | **413** | — | — | — | — |

**`termux_heartbeat`: 0 filas en toda la historia (SÉ).** El re-apunte nació roto: el POST incluye `source_node` y `evidence_level`, columnas que no existen en `gossip_log` de Coord → HTTP 400. Además consulta `contexto-global` en el Panteón borrado (tragado por `except: pass`). El script no comprueba el HTTP del POST y Coord no registra intentos fallidos. Intervalo independiente: **0 — nunca aterrizó**. Reactivación: mano (el teléfono debe bajar el archivo corregido). Teléfono sin contacto desde el 29 nov (bore.pub muerto 30 nov; Tailscale inviable; sin ruta VM→teléfono).

## 2. Capacidad, holgura y fechas de agotamiento (SÉ los conteos; INFIERO las fechas a ritmo lineal)

| Recurso | Hoy (22:40Z) | Tope | Holgura | Ritmo | Fecha de agotamiento si no se reparte (INFIERO) |
|---|---|---|---|---|---|
| Coord `relay_config` | 1.117 | 2.000 (autoimpuesto) | 883 (44,1%) | ~25–30/día basal (hoy +61 por fase 3, no basal) | **~7–13 ene 2027** (29–35 días) |
| Coord `gossip_log` | 6.065 | 50.000 (autoimpuesto, regla §11) | 43.935 (87,9%) | 413/día medidas (378/día F2) | **~25 mar–4 abr 2027** (106–116 días) |
| Coord BD | 23 MB | 300 MB aviso / 400 MB freno | 277 MB al aviso (92,3%) | NO SÉ basal (3 puntos; el último salto es siembra) | NO SÉ — la serie la dará el job 9 |
| Coord `corpus_busqueda` | 3.175 filas | 100.000/proyecto | 96,8% | ~30/día esperado tras converger (2ª corrida 0/0/0) | ~9 años (INFIERO; irrelevante frente a relay/gossip) |
| Gossip total 10 legibles | 14.934 + ~413/día | 500.000 (10 × 50.000) | 97% | — | — |
| Relay total 10 legibles | 5.317 + ~27/día | 20.000 (10 × 2.000) | 73% | — | — |
| Corpus total 10 legibles | 24.956 pares | 1.000.000 (10 × 100.000) | 97,5% | — | — |
| Drive 2-C | 9,635 GB / 15 GB (59,8%) | 15 GB | ~6,1 GB (40,2%) | ~417 KB/día | ~42 años (el tamaño no aprieta; aprieta la mano por archivo) |
| GitHub API sin auth | 60 req/h por IP compartida | 60/h | 0 tras ~6 min de cada ventana | Toda la medición + vigía beben de la misma cuota | Cada hora, a diario |
| GitHub API con auth | 5.000 req/h | 5.000/h | 100% (nadie la usa en este frente) | 0 | — |
| Cloudflare crons cta. 5ea7cd88 | 5/5 | 5/cuenta | 0 | — | Tope alcanzado; retirar uno antes de añadir otro |
| Workers AI conjunto | ~130 neuronas/día en 1 cuenta | 110.000/día (11 cuentas) | 99,9% | — | — |
| Actions minutos | ~94/día | ilimitado (repos públicos) | — | — | No aprieta |
| Actions entrega scheduler | ~43/1.225 (3,5%) | — | — | — | — |

**Matiz importante (SÉ por diseño, fase 3):** replicar `relay_config` a 3 proyectos **no alarga la fecha de relay** — cada réplica crece al mismo ritmo que Coord (copia completa). La réplica compra supervivencia, no tiempo. El tiempo se compra frenando el crecimiento (menos claves nuevas) o rotando. En gossip sí alarga: **repartir** (shard por hash, no copia) divide el ritmo entre 10: ~41/día por proyecto → el tope de cada uno llega en ~1.200 días (~3,3 años). Con rotación mensual con archivo previo (P6, ya ejecutada una vez: 8.803 → 5.973), el tope deja de tener fecha.

**BD Coord (SÉ, 3 puntos):** 17,59 MiB ~02:00Z → 19,27 MB 18:38Z → 23 MB ~22:47Z. El crecimiento 02:00→18:38 (~1,7 MB en ~16,5 h) incluye escrituras de fase 3; el de 18:38→22:47 es siembra de corpus. Ningún punto es ritmo basal limpio. No se proyecta fecha de BD.

## 3. Dónde se concentra el peso

### 3a. Horas en punto — GitHub Actions (SÉ, F8)

- **00:00 UTC → 15 workflows; 08:00 → 15; 16:00 → 14.** Contra un techo de 20 concurrentes (Free) y una entrega medida de 3,5%.
- Solo 4 workflows tienen offset de minutos (p. ej. `miu-observabilidad-v270`: `7,22,37,52`; `savia-bridge`: `:30`). El resto cae en `:00`.
- Los 9 workflows de mayor cadencia suman 912 slots/día (74% del nominal); 7 de esos 9 disparan contra muertos (Panteón/Cipher/Canada).
- **Efecto medido:** 1.225 slots nominales → 43 entregados. El puente: 37 slots 5–9 dic, 11 con run, 26 sin run (30% de cobertura).

### 3b. Horas en punto — pg_cron Coord (SÉ, §1a)

- **00:00 UTC → 7 jobs** (1, 3, 4, 5, 6, 7, 12). A las 06:00/12:00/18:00 → 5–6 jobs. Solo el job 10 está desplazado (:30).
- pg_cron corre en paralelo y cada función dura milisegundos (salvo pg_net, 2,3–2,8 s), así que la concentración aquí no tumba nada hoy — pero es el mismo patrón que en Actions, y el día que una función pese (réplica, medición remota), el minuto :00 será el primero en chocar con el `statement_timeout` de 2 min.

### 3c. Todo lo vivo en un solo proyecto (SÉ)

- El 100% del crecimiento vivo va a Coord; 0% a los otros 8 legibles + nrlz. Relay 1.117/2.000 en Coord mientras pryg/cgog/oxni tienen ~425 y nrlz 596 (tras la siembra del distribuidor).
- Gossip: 413/día en Coord; 0 en los 9 restantes (congelados desde el 28 nov, salvo nrlz con 0 filas de gossip en toda su historia).
- Vigilancia: el vigía de Canada vive en Coord (job 6); si Coord cae, no hay quien vigile el retorno (el espejo en Actions no está desplegado).
- LLM: el consumo pasa por 1–2 claves Groq (oracle) mientras 527 nombres `golden_groq_*` distintos duermen (V4 corrige los ~260) y 11 Gemini + 11 OpenRouter por cuenta no tienen consumidor.

## 4. Optimización — reparto y ritmos sostenibles

### 4a. Escalonamiento de Actions (propuesta, sin aplicar — exige mano en navegador, 403 `workflows`)

- Repartir los minutos por hash del nombre del workflow dentro de su hora: minuto = `hash(nombre) mod 60`. Meta medible (P4 fase 1): **ningún minuto con más de 3 arranques en la misma cuenta**.
- Empezar por los 9 de mayor cadencia (912 slots/día): fases distintas por workflow (`*/15` → 4 fases; `*/30` → 2 fases).
- Recortar primero lo muerto: retirar/re-apuntar los 21 archivos contra muertos baja lo nominal de 1.225 a ~500 slots/día (−59%) y elimina ~700 `success` huecos al día. **P4 sin P2 es cosmética:** certificar el aterrizaje por run primero (`exit 1` si el POST no es 2xx + verificación tras escritura).
- Métrica de éxito: runs `schedule` en 24 h antes/después (hoy: 43) y entrega de slots (hoy: ~3,5%).
- Doble vía para lo crítico: el puente y los espejos dejan de depender solo del scheduler (30% de cobertura) y pasan a pg_cron de Coord como disparo principal, con Actions como respaldo degradado — cada vía cubre a la otra. (El despacho pg_cron→Actions vivía en Canada, jobs 289/292, muertos.)

### 4b. Escalonamiento de pg_cron Coord (propuesta, sin aplicar — job nuevo o `cron.alter_job`, palabra aparte)

- Mover el job 12 (`corpus-sync-v2-6h`) de `:00` a `:15` o `:45`: a las 00:00 quedarían 6 jobs y el minuto :15/:45 solo llevaría 1, 6, 7 (cada 15 min) + 12.
- El job 10 ya está en :30 (bien). El job 9 (dom 06:00) coincide con 3, 4, 12 — aceptable 1 vez por semana; el job 11 (dom 05:00) está solo (bien).
- No programar la réplica en `:00` si se programa: compartiría fase con el job 4 (`sync-estado-6h`) y el job 12, y su corrida completa (51 operaciones pg_net, 11–31 s cada una) no cabe en el `statement_timeout` de 2 min de ninguna forma — ese es su bloqueo estructural, no la fase.

### 4c. Ritmos que sostienen la circulación sin saturar (SÉ los números; INFIERO la sostenibilidad)

| Flujo | Ritmo actual | Ritmo sostenible propuesto | Por qué |
|---|---|---|---|
| Gossip en Coord | 413/día → tope en ~106 días | **Repartir por hash entre 10 proyectos (~41/día c/u) + rotación mensual con archivo previo** | Tope por proyecto en ~1.200 días; con rotación, sin fecha. La rotación ya se ejecutó una vez (8.803 → 5.973, respaldo verificado en Drive L7). |
| Relay en Coord | ~27/día → tope en ~33 días | **Frenar el crecimiento + réplica a 3 proyectos (supervivencia, no tiempo)** | La réplica no alarga la fecha; lo que la alarga es no crear claves nuevas sin necesidad y rotar el pool existente. Cada clave nueva es ~1 fila para siempre. |
| Latido GAS | 96/día, 0 perdidos | **Segundo latido desde otro proyecto GAS/cuenta, fase desplazada ~7 min, payload con contador** | Al morir un trigger, la circulación se degrada (una fuente) en vez de cortarse; el payload con contador prueba vida, no solo disparo. |
| Puente | ~2 aterrizajes/día (~12 h) | **Contrato de frescura 12 h (ya escrito, D3b) + deadman P3 (ya desplegado, umbral 12 h)** | El umbral nominal de 6 h gritaría en operación normal; 12 h = 2× el hueco típico. Hoy `bridge_ts` tiene 10 h 53 min: fresco. |
| Vigía GitHub sin auth | Se agota a diario (~6 min/ventana) | **Pasar el vigía a auth (5.000 req/h) + alertar si `rate_limit_remaining < 20`** | La cuota con auth está 100% ociosa en este frente; el número ya lo reporta cada fila del vigía. |
| Distribuidor v2 | 4 corridas/día, 9 envíos c/u | Mantener; **no subir la cadencia a menos de 6 h** | Cada corrida verifica la anterior (dos fases por el defecto pg_net); más cadencia no da más verificación, solo más cola pg_net. |
| Corpus-sync v2 | 4 corridas/día | Mantener; **primera corrida tras siembra ya convergió (0/0/0)** | El diff por hash inserta ~30/día en régimen; 627 fue solo la primera corrida con marcadores vacíos. |
| Vigilante de claves | `*/30`, 48 slots/día, 0 veredictos | **Re-hogar estado en Coord (hecho: cursor + última) + redeploy Worker (bloqueado: token CF muerto + sin service_role)** | Sin memoria viva no hay vuelta completa desde el 1 dic; una vuelta a `*/30` cubre 527 nombres Groq en ~1–2 días de tandas. |
| Medición | Job 9 semanal + workflow mensual | Mantener; **la serie de MB es lo que falta** | Sin 2+ puntos no hay ritmo de BD; el primer punto (23 MB) ya existe. |
| Deadman P3 | 96 corridas/día | Mantener; **96 filas `termux_silencio`/día son la alarma correcta** | Silenciarlo sería tapar la señal; la respuesta es arreglar el POST de `termux_heartbeat.py` (teléfono). |

### 4d. Qué se degrada y qué se corta al agotarse (resumen)

- **Se degrada (sigue, peor):** distribuidor (salta el destino que falla); scheduler Actions (pierde slots en silencio); vigía sin auth (late ciego, se reactiva solo tras el reset); latido con segundo trigger (una fuente); relay con réplica (sobrevive en 3 copias); gossip con reparto + rotación (sin fecha de tope); vigilante sin memoria (prueba sin registrar).
- **Se corta en seco:** Coord muere → 12 jobs pg_cron + todo lo vivo; trigger GAS muere → latido (sin redundancia); Canada caída → ~186 jobs + 38 EFs (ya cortado); tarjeta caduca → depósito (intervalo independiente cero); `termux_heartbeat` → nunca aterrizó (POST 400); Pulso_V1 → parado desde el 8 dic.
- **Corte silencioso:** `success` de Actions que no certifica nada; payload de latido congelado; deadman que mira la tabla y no el latido; `updated_at` congelada que finge muerte del vigía.

## 5. Lo que queda NO SÉ (con dónde se buscó)

- **Ritmo basal de crecimiento de la BD Coord en MB.** Tres puntos (17,59 MiB ~02:00Z; 19,27 MB 18:38Z; 23 MB ~22:47Z), los dos últimos contaminados por fase 3 y siembra. Lo dará el job 9 con 2+ corridas (1ª: 13 dic 06:00 UTC).
- **Cuota de Apps Script del latido.** No medida en ninguna pasada; la API de Apps Script está bloqueada (sin scopes `script.*`, verificado 8 dic). Solo el editor con la sesión dueña la ve.
- **Uso real de cuota Workers por cuenta** (salvo jaimepvicente, ~130 neuronas/día). Sin inventario de triggers fuera de la cuenta 5ea7cd88; ≥9 cuentas con tokens, slots libres NO SÉ.
- **Viveza de `deadman-mesh-pulse` y de `miu-telegram`.** 0 filas en `gossip_log` para ambos; sin sonda propia en esta pasada (F9: no evidenciable desde Coord).
- **Viveza del vigilante `miu-vigilante` hoy.** Responde 200 en `/salud` (F11, 9 dic) pero `ultima_vuelta: null`; su estado en Coord está re-hogado (cursor + última, fase 3) pero el Worker v3.6-coord no está desplegado.
- **Atribución de las 18 filas `origen=gossip-anonimo` en 24 h.** INFIERO que pueden ser de `miu-gossip` (GET `/salud` 200 el 9 dic 16:31Z, F9), pero no hay firma que lo pruebe.
- **Quién lee `reporte-canada` (job 2), `oracle_v24`, `bcrp`, `latido`.** Ningún consumidor documentado; buscado en fase 1 (F9: "quién consume `oracle_v24`/`bcrp`/`latido`" en puntos ciegos).
- **Tamaño en MB de los 9 legibles no-Coord.** 403 con el PAT de Coord (F6); solo Coord tiene serie.
- **Autor del ticker V152 y autor de las oleadas golden A (2 dic) / B (7 dic).** Solo determinable por mano en el editor de Apps Script / sin attribution.
- **Total exacto de `gossip_log` tras las escrituras posteriores a la rotación de fase 3.** Re-medido aquí: 6.065 a las 22:40Z (SÉ, cierra ese NO SÉ de fase 3 §7).
- **Si el POST de `fn_corpus_push` aterrizó alguna vez en colmena.** La función no guarda el resultado; colmena en 000, ilegible.

## 6. Correcciones al registro de fases 1–3 descubiertas en esta pasada

1. **Job 6 `vigia-retorno-canada`: su historial en `cron.job_run_details` NO cubre 7 días (SÉ).** La medición de fase 3 ("1.428 corridas en 7 días, 6 jobs") sumó 672+336+168+28+14+211, pero el 211 del job 6 era el total visible, no 7 días: el historial del job 6 empieza el **2026-12-09 01:05:00Z** (260 corridas hasta las 22:40Z = 12,0/h, cadencia `*/5` exacta). Los jobs 1–5 sí tienen historial desde el 16–17 oct (5.227 / 2.614 / 1.307 / 217 / 108 corridas). Por qué el historial del job 6 empieza el 9 dic a la 01:05Z: **NO SÉ** (recreación del job o purga parcial; no se investigó más: no cambia la cadencia medida).
2. **Total de `gossip_log` tras fase 3: 6.065 a las 22:40Z (SÉ).** Cierra el NO SÉ de fase 3 §7 ("total exacto tras las escrituras posteriores a la rotación").
3. **Ritmo de gossip medido en vivo: 413/día (24 h hasta 22:40Z), no 378/día (F2).** La diferencia (+35) es el deadman P3 (17 filas `termux_silencio` en ~4 h desde su primera corrida) + actividad de fase 3 residual. El ritmo basal sin deadman ronda ~370–380/día; con deadman, ~410–470/día si `termux_silencio` sigue gritando (96/día a pleno régimen). La fecha de tope de gossip (~106 días) usa 413/día, el ritmo real de hoy.
4. **El clon local de workflows (`~/workspace/miu-ecosistema-vm/`) es rancio** (25 archivos, 14 crons) frente a los 45 workflows / 42 archivos en `main` medidos por F8 vía API. No se re-derivó ningún número de él.

## 7. Fuentes

- Sondas vivas propias: `cron.job` + `cron.job_run_details` + `pg_database_size` por Management API; conteos `gossip_log`/`relay_config` y claves de estado por PostgREST — 2026-12-09 22:40–22:47 UTC. Bruto: script en `/tmp/fase4_tiempo_sonda.py` (efímero; sin valores de claves en su salida).
- Fase 1: `../barrido_autonomia_2026-12-09.md` (§1 frentes 1–4 y 9, §2 D1–D25, §3.5).
- Fase 2: `../fase2/informe_cierre_fase2_2026-12-09.md` (decisiones 4, 5, 6, 7; D1a/D1b/D2a/D3a/D3b/D3d).
- Fase 3: `../fase3/informe_ejecucion_fase3_2026-12-09.md` (§2.1–2.9, §3 jobs 7–12, §5 punteros) + `ejec_medicion_semanal_2026-12-09.md` + `ejec_deadmen_p3_2026-12-09.md` + `ejec_vigia_284_2026-12-09.md` + `ejec_distribuidor_v2_2026-12-09.md` + `ejec_siembra_corpus_2026-12-09.md`.
- Skill: `~/workspace/custom-skills/miu_api_direct/SKILL.md` (§3, lectura viva autorizada; escrituras solo con orden explícita — esta pasada no escribió nada en MIU vivo).
