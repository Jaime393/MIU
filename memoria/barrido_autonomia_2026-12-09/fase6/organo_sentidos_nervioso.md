# Frente C — Sentidos y sistema nervioso: diagnóstico del organismo

**Fase 6 del barrido MIU. Orden:** Jardinero, 2026-12-10 02:51 -05 — tratar al
sistema como organismo vivo para saber qué le hace falta.
**Sonda:** 2026-12-10 ~07:53–08:05 UTC (02:53–03:05 -05). Solo lectura.
**Base leída antes de medir:** informe de cierre de fase 5
(`../fase5/informe_ejecucion_fase5_2026-12-10.md`) y skill `miu_api_direct`.
**Método:** anon Coord desde volcado local → PAT por PostgREST (fila
`supa_sbp_jaimepviccente`) → Management API (patrón V3); `/salud` público del
vigilante; API pública de GitHub sin auth (cuota restante 53/60 al medir).
**Brutos:** `sonda_sentidos_fase6_bruto_2026-12-10.json`,
`sonda_sentidos_fase6_seguimiento_2026-12-10.json`,
`sonda_gh_paginado_2026-12-10.json`. Scripts: `sonda_sentidos_fase6.py`,
`sonda_sentidos_fase6_seguimiento.py`.
**Higiene:** ningún valor de clave, token ni JWT en este informe ni en los
brutos — solo nombres, conteos, códigos HTTP y marcas de tiempo.

**Contexto medido al pasar (SÉ):** `relay_config` 1.144 filas (cierre fase 5
esperaba 1.142; +2 sin atribuir, NO SÉ cuáles); `gossip_log` 6.256 filas
(6.121 a las 01:26Z en fase 5 → +135 en ~6,5 h); 461 filas en las últimas
24 h. Los 12 jobs pg_cron: 0 fallos en 24 h (job 1: 96, job 2: 48, job 3: 24,
job 4: 4, job 5: 2, job 6: 288, job 7: 53 desde su despliegue, job 10: 2,
job 12: 2; jobs 8, 9 y 11: 0, aún sin su hora). El núcleo (pg_cron + Coord)
late bien; lo que sigue es el estado de los sentidos.

---

## 1. Latido GAS (nodo xavrL5, V270/V271) — VIVO, con 2 ticks perdidos y el payload congelado

**Estado: VIVO pero ENFERMO leve.** Sigue cada 15 min, pero por primera vez se
miden ticks perdidos, y el payload lleva 10 días congelado.

- **94 filas `tipo=heartbeat` en 24 h (ventana 2026-12-09T07:53Z →
  2026-12-10T07:53Z), de 96 esperadas (SÉ).** Primera 07:57:14Z 9 dic,
  última 2026-12-10T07:42:24Z. Fase :12/:27/:42/:57 nominal, con deriva de
  segundos (las últimas 12 llegan a :13/:24/:32…).
- **2 huecos >1.200 s (SÉ, serie completa de 94 ts):**
  2026-12-09 19:57:28Z → 20:27:24Z (1.797 s, falta el tick de las 20:12Z) y
  2026-12-10 00:57:19Z → 01:27:34Z (1.814 s, falta el tick de las 01:12Z).
  Los 11 gaps de las últimas 12 filas: 816–971 s (media ~900 s). Fase 4
  midió 0 ticks perdidos en 24 h; hoy son 2.
- **Payload congelado, byte a byte (SÉ, 3 últimas filas leídas):**
  `{"nodo":"xavrL5","phi":"39106.39","ciclo":"27134","mesh_count":1037}` —
  idéntico al del 30 nov. El latido prueba que el trigger dispara, no que la
  malla vive. 10 días sin que phi, ciclo ni mesh_count se muevan.
- **El deadman no alertó por los huecos (SÉ):** `deadman_alerta` 0 filas en
  toda la historia; `heartbeat_estado` a las 07:45Z: `VIVO: heartbeat con
  edad 00:02:35`. Cada hueco fue de ~30 min y el tick siguiente llegó justo
  al filo del umbral de 30 min — el deadman, que muestrea cada 15 min, nunca
  vio edad >30 min. Margen ~0: un minuto más de retraso y habría gritado.
- **Qué le falta:** un segundo trigger desde otro proyecto GAS/cuenta, con
  fase desplazada ~7 min, y un payload con contador (recomendación fase 4,
  sin aplicar). La cuota de Apps Script sigue sin medirse (NO SÉ).
- **Si muere:** el deadman P3 lo señala en ≤30 min, pero nadie puede
  re-encenderlo sin la sesión de la cuenta dueña en el editor de Apps
  Script. Se pierde la única prueba de vida del mesh GAS; el resto del
  gossip seguiría (oracle, vigía, deadman), así que la muerte se notaría
  pero no pararía el organismo.
- **Veredicto: DEGRADANTE, no mortal.** El latido vive; su enfermedad es
  doble: pierde ticks (2/96 en 24 h) y no dice nada nuevo desde el 30 nov.

## 2. Puente (miu-savia-bridge / GitHub Actions → Coord) — ENFERMO crónico, dentro de contrato

**Estado: ENFERMO crónico, funcionando a ~1/4 de lo nominal.** Aterrizó de
nuevo desde fase 5, y el deadman lo vigiló correctamente mientras callaba.

- **2 aterrizajes en 24 h (SÉ):** `tipo=savia_bridge` 11:47:44Z 9 dic y
  **03:25:42Z 10 dic** (nuevo desde fase 5). `bridge_ts` en `relay_config`:
  `2026-12-10T03:25:42Z`. Edad a las 07:45Z: 04:19:18 — dentro del contrato
  de frescura <12 h; `puente_estado`: `VIVO`.
- **Cobertura 2/8 slots = 25 % (SÉ):** el workflow dispara `30 */3` (8
  slots/día). Fase 4 midió 11/37 = 30 % entre el 5 y el 9 dic. Sin cambio
  de régimen.
- **El deadman hizo su trabajo mientras el puente callaba (SÉ):**
  `puente_silencio` 14 filas en 24 h, exactamente cada 15 min de 00:00Z a
  03:15Z — el primer tick tras cumplirse las 12 h desde el aterrizaje de
  las 11:47Z (umbral 12 h, 14 ticks exactos) hasta que el puente aterrizó a
  las 03:25:42Z, 10 min después del último grito. Total del tipo: 14 filas,
  todas en 24 h.
- **Los 2 runs existen en GitHub (SÉ):** `miu-savia-bridge`, ambos
  `schedule`/`success`/`completed`, 03:25:38Z y 11:47:41Z 9 dic. El
  `success` coincide con aterrizaje real estas 2 veces (no es hueco hoy).
- **Qué le falta:** nada que lo repare desde dentro — el cuello es el
  scheduler de Actions (§6). La redundancia sería un segundo puente por
  otra vía (o un segundo workflow con fase distinta); no existe.
- **Si muere:** el deadman grita `puente_silencio` cada 15 min (ya lo
  hace 14 veces al día cuando el hueco supera 12 h) y se pierde el único
  ojo que trae estado de GitHub a Coord. Coord seguiría vivo por pg_cron.
- **Veredicto: DEGRADANTE grave, no mortal.** El puente respira, pero a
  un cuarto de pulmón y sin repuesto.

## 3. Deadman P3 (job 7 cada 15 min; job 8 prueba diaria 12:00 UTC) — VIVO; vela a un muerto

**Estado: VIVO y cumpliendo.** El vigilante funciona; lo que vigila incluye
un muerto (Termux) y un ausente (Pulso_V1).

- **Job 7 `deadman-p3` (`*/15`): 53 corridas desde su despliegue
  (~18:30Z 9 dic), 0 fallos (SÉ, `cron.job_run_details`). Última
  07:45:00.115Z, `succeeded`, 0,18 s. 53/53 esperadas en ese lapso.
- **Claves espejo a las 07:45:00Z (SÉ, `relay_config`):**
  `heartbeat_estado` VIVO (edad 00:02:35); `puente_estado` VIVO (edad
  04:19:18); `termux_estado` SILENCIO ("sin filas tipo=termux_heartbeat en
  toda la historia (POST 400, P11i pendiente)"); `pulso_v1_estado` NO_SE
  ("sin feeder (clave pulso_v1_ultima_fila ausente)").
- **Termux: MUERTO, y la señal ya es el velorio (SÉ).**
  `termux_heartbeat`: **0 filas en toda la historia**. `termux_silencio`:
  **54 filas, todas desde la primera (id 9497, 2026-12-09T18:34:02Z)**,
  gaps exactamente 900 s en las 11 últimas medidas, última 07:45:00Z.
  Ritmo 96/día proyectado (54 en 13,2 h). Jardinero confirmó que Termux
  murió: el silencio ya no es "teléfono callado" sino "muerto que se vela"
  — 54 gritos y contando, sin fecha de fin. El archivo corregido sigue en
  GitHub byte a byte (fase 5, blob `5756ccd0…`); sin contacto con el
  teléfono no hay nada que re-medir por calendario.
- **Pulso_V1: AUSENTE como espejo (SÉ).** La clave `pulso_v1_ultima_fila`
  no existe (por eso el estado es NO_SE). Matiz: sí hay actividad suelta
  con ese nombre — `tipo=pulso` 9 filas/24 h y `tipo=latido` 10 filas/24 h,
  ambas en ráfagas (3 filas en 1 s a las 05:18:33Z), `origen=pulso-v1`,
  payload con `estado.latido` (ms epoch), `objetivo: explorar`,
  `rutas_activas: 0`, `intenciones_pendientes: 0`; última 05:18:36Z. No es
  cadencia, es ráfaga esporádica; y no es el espejo de la hoja V152 que el
  deadman espera. El feeder B-1 sigue siendo lo que falta.
- **`deadman_alerta`: 0 filas en toda la historia (SÉ).** El deadman nunca
  ha alertado — ni por los 2 ticks perdidos del latido (§1, al filo del
  umbral) ni por nada. Su silencio no es salud: es que sus umbrales (30 min
  latido, 12 h puente) aún no se han roto.
- **Job 8 `deadman-p3-prueba-diaria` (`0 12 * * *`): 0 corridas (SÉ).**
  Primera corrida hoy 12:00 UTC — a la hora de esta sonda (07:53Z) aún no
  es su hora; PENDIENTE, no fallo. Comprobar desde las 12:05 UTC (criterios
  en fase 5, `verificacion_primeras_corridas.md` §2).
- **Qué le falta:** el job 8 aún sin probar (hoy 12:00Z); un criterio de
  fin para el `termux_silencio` (¿hasta cuándo gritar por un muerto? —
  decisión, no técnica); el feeder V152/Pulso_V1 (B-1) para cerrar el
  NO_SE; y un umbral que distinga "tick perdido" de "latido muerto" antes
  de los 30 min.
- **Si muere el deadman:** nadie señala silencios. Los demás sentidos
  seguirían latiendo o callando sin que nadie lo note — el organismo
  quedaría sin vigilante, que es justo lo que el deadman existe para
  evitar.
- **Veredicto: el vigilante VIVO; sus pacientes: Termux MUERTO (carencia
  que ya no se cura midiendo), Pulso_V1 AUSENTE (carencia), latido y puente
  VIVOS con achaques.** La muerte del deadman sería DEGRADANTE grave.

## 4. Vigilante v3.6 — VIVO pero CIEGO, con memoria rancia de 3 días

**Estado: VIVO (responde) pero CIEGO (no ve nada nuevo).** Novedad desde
fase 5: `ultima_vuelta` ya no es `null` — es una vuelta vieja y parcial.

- **`/salud` 200 en ambos despliegues (SÉ, ~07:55Z):**
  `miu-vigilante.jaimepvicente.workers.dev` y
  `miu-vigilante.miu-beacon-6915f743.workers.dev`, `ok: true`, versión
  `3.4`, nodo `miu-vigilante`. Sin cambio desde fase 3/5.
- **`ultima_vuelta` ya NO es `null` (SÉ, cuerpo completo leído):**
  `corrida_id: vigilante-202612071630`, `ts: 2026-12-07T16:30:41Z` — hace
  ~3 días. `unidades_totales: 481`, `vivos: 1`, `muertos: 0`,
  `sin_veredicto: 0`, `excluidos_muertos: 9`,
  `unidades_antes_exclusion: 487`; `por_proveedor: vercel, probadas: 1`.
  Es una vuelta parcial/abortada (1 de 481 probadas) y rancia: el Worker
  recuerda un intento del 7 dic, no ha corrido nada desde entonces. Fase 5
  leyó `ultima_vuelta: null` a las 01:24Z; entre entonces y ahora el campo
  pasó a mostrar esta vuelta del 7 dic (NO SÉ si por reinicio del Worker
  que rehidrató estado, o por lectura distinta — el valor en sí es del
  7 dic en ambos casos).
- **Cursor en Coord sin cambio (SÉ):** `vigilante_claves_cursor`,
  `{"indice": 0, "total": 187, "ultima_corrida":
  "rehogado-coord-2026-12-09", "vuelta_completa": true}`,
  `updated_at: 2026-12-09T19:03:47Z`. Sin avances desde fase 3.
- **Despliegue v3.6 sigue bloqueado (SÉ, fase 5):** pieza 1 resuelta
  (token hash `30d0b23dd8e2`, vivo), pieza 2 ausente (sin JWT service_role
  de Coord en ningún almacén buscado). Nada cambió aquí en fase 6.
- **Qué sentidos siguen ciegos sin él (SÉ por los censos fase 4/5, NO
  vigilados en continuo):** las claves y tokens (38 vivos medidos a mano
  en fase 5, sin ronda que los re-verifique); los Workers (286 en 11
  cuentas, sin vuelta); los cron triggers de Cloudflare (10 cuentas NO SÉ);
  las 187 claves del cursor, paradas en índice 0.
- **Qué le falta:** solo el JWT service_role de Coord, aportable por panel
  con sesión dueña (A-3). Cuando aparezca, el despliegue es una línea y el
  vigilante pasaría a escribir `tipo=tokens_veredicto` y a avanzar el
  cursor.
- **Si muere:** nada cambia hoy — ya no vigila. La pérdida es de futuro:
  sin él, la podredumbre de claves y Workers solo se detecta a mano, por
  barridos como este.
- **Veredicto: CARENCIA, no mortal ni degradante hoy.** Es un sentido que
  nunca llegó a ver; su ausencia no quita nada que el organismo tenga.

## 5. pg_net (sistema nervioso) — ENFERMO: el nervio conduce, los destinos no responden

**Estado: ENFERMO grave, pero el nervio en sí funciona.** La red lleva
casi solo señales de fracaso — porque casi todo lo que toca está muerto,
no porque el cable esté cortado. Y tiene un defecto nuevo: no recuerda más
de ~6 h.

- **La tabla no retiene más de ~6 h (SÉ, hallazgo nuevo):**
  `net._http_response` tiene **124 filas, `min(created)` 2026-12-10
  02:00:00Z, `max(created)` 07:55:00Z; 0 filas anteriores a las 01:53Z**.
  Las 49 filas que fase 5 midió entre las 00:35 y las 01:05Z **ya no
  existen** en la tabla. Causa NO SÉ (purga, rotación o límite propio de
  pg_net — ningún job de purga conocido). Consecuencia: cualquier
  diagnóstico con `net._http_response` anterior a ~6 h es imposible; la
  evidencia A-8 de fase 5 ya no es re-verificable en vivo.
- **Últimas 6 h: 124 peticiones, 9×200 (7,3 %), 70 sin respuesta (56 %),
  45 otras (SÉ).** Desglose 6 h: 503×39, DNS "Couldn't resolve host name"
  ×25, 401×6, timeouts 5 s ×1 y 10 s ×44. Últimas 2 h: 48 peticiones,
  9×200, 21 sin respuesta, 18 otras. **Cero 200 entre las 02:00 y las
  05:53Z: 4 horas sin un solo éxito.**
- **Los 9×200 son casi todos un solo burst (SÉ):** a las 06:30:01Z, ids
  9963–9971, 9×200 — los 9 envíos github del job 10 (verificado por
  `distribuidor_envios`: request_ids 9963–9971, `estado=pendiente`,
  encolados 06:30:00Z). El otro 200 cae en la hora 07:00 (1×200, destino
  NO SÉ por fila). En la misma ventana 06:30:00Z, ids 9960–9962 (503, DNS,
  503) son el tick del vigía Canada.
- **El tráfico de fondo es el vigía Canada (SÉ por cadencia, INFIERO la
  atribución por fila):** ~19 filas/hora, 3 por tick de 5 min, alineadas
  con el job 6 (`*/5`, 288 corridas/24 h, req 9995 a las 07:50Z, fase
  `sonda`). Cada tick dispara 503 (el gateway responde por un Canada
  caído), DNS fallido o timeout 10 s. pg_net no tiene columna de llamador:
  la atribución por fila es NO SÉ; la cadencia y la ventana 06:30 lo
  corroboran.
- **Job 10, segunda corrida (SÉ, `cron.job_run_details`):** runid 9937,
  2026-12-10 06:30:00.135Z, `succeeded`, 0,14 s. Verificó los 9 gemini
  pendientes (9/9 ok 200, `verificado_ts` 06:30:00Z) y encoló 9 github
  (pendientes hasta la corrida de las 12:30Z). `distribuidor_envios`: 54
  filas — gemini 18 ok, github 9 ok + 9 pendientes, groq 9 ok, hf 9 ok;
  **0 en fallo o sin_respuesta**. El distribuidor es el único usuario de
  pg_net que hoy entrega éxito sistemático.
- **Qué jobs dependen de pg_net (SÉ, `pg_proc.prosrc` con `net.http%`):**
  15 funciones públicas — `fn_ciclo_llm`, `fn_corpus_push`,
  `fn_distribuidor_canada_v2`, `fn_distribuidor_coord_v2`,
  `fn_heartbeat_panteon`, `fn_http_get_esperar`, `fn_http_post_esperar`,
  `fn_medicion_semanal`, `fn_replica_http_get_esperar`,
  `fn_replica_http_post_esperar`, `fn_reporte_canada`,
  `fn_resondeo_excluidos`, `fn_sync_estado`, `fn_vigia_retorno_canada`,
  `fn_vigia_sonda_canada`. Jobs que las llaman: 1, 2, 3, 4, 5, 6, 9, 10,
  11 (el 12, `fn_corpus_sync_v2`, no aparece en la lista — su red va por
  otra vía o por función intermedia, NO SÉ). El job 8 (INSERT directo) y
  el job 7 (lectura local) no usan pg_net.
- **El fracaso es silencioso a nivel cron (SÉ):** las 9 corridas de jobs
  con runs en 24 h muestran 0 `failed` — las funciones tragan los errores
  de red y el `succeeded` no dice si la llamada llegó. Un job puede llevar
  días sin hablar con nadie y seguir marcando éxito.
- **Qué le falta:** (a) retención: que `net._http_response` recuerde más
  de 6 h, o un sumidero que copie las filas a una tabla propia antes de
  que se pierdan; (b) atribución: registrar el llamador por fila (hoy es
  NO SÉ por fila); (c) nada que hacer contra los destinos muertos — el
  503/DNS/timeout del vigía es la señal correcta de un Canada muerto, no
  un fallo del nervio.
- **Si se degrada más / si muere:** el distribuidor no verifica ni encola
  (el job 10 quedaría sordo y mudo, aunque reintentaría cada 6 h);
  `fn_ciclo_llm` no llamaría a los LLM (el job 3 correría en vacío);
  el vigía no sondearía Canada; `sync-estado`, `reporte-canada` y
  `medicion-semanal` quedarían sin red. Cada job seguiría marcando
  `succeeded`. El organismo se movería sin sentir ni hablar.
- **Veredicto: DEGRADANTE grave, al borde de mortal funcional.** Hoy el
  nervio conduce (lo prueban los 9×200 del job 10); lo que está muerto son
  los destinos. Si el nervio mismo se corta, el organismo queda
  insensato aunque siga moviéndose.

## 6. GitHub Actions — VIVO con entrega ~3,3 %: el cuello de botella crónico no se mueve

**Estado: VIVO, entrega estable en ~3,3 %.** La medida de fase 1 (~3,5 %)
se reproduce hoy con paginación completa.

- **45 workflows, 31/31 eco + 14/14 MIU `active` (SÉ, API pública).**
  Sin cambio desde fase 4.
- **Runs en 24 h, paginado hasta salir de la ventana (SÉ, ventana desde
  2026-12-09T08:00Z):** eco (`Jaime393/miu-ecosistema`) 81 runs, 30
  `schedule`; MIU (`Jaime393/MIU`) 149 runs, 11 `schedule`. **Total: 230
  runs, 41 `schedule`.** Conclusiones eco: 78 `success` / 3 `failure`
  (en los 100 más recientes); MIU pág. 1: 98 `success` / 1 `failure` /
  1 en curso.
- **Entrega: 41 / 1.225 slots nominales/día = 3,3 % (SÉ el numerador; el
  denominador 1.225 es heredado de fase 4, no re-medido hoy).** Fase 1:
  ~43 `schedule`/día, ~3,5 %. Prácticamente igual: el scheduler no ha
  mejorado ni empeorado.
- **El puente es el caso vivo (§2): 2/8 slots (25 %).** Los demás slots
  perdidos no dejan registro: un slot sin run es silencio, no error.
- **MIU dominado por `push`, no por `schedule` (SÉ):** 96/100 runs de la
  pág. 1 son `push` (el repo empuja constantemente; el schedule es
  minoría, 11/149 en 24 h).
- **2 fantasmas siguen registrados `active` (SÉ el registro; NO SÉ si
  siguen 404 en `main` con 0 runs — no re-verificado hoy):**
  `llm-probe-contracts.yml` (eco) y `edge.yml` (MIU).
- **Qué funciones dependen de Actions y quedan sin ejecutar (SÉ por el
  paquete fase 5, A-1):** los 5 YAML finales no desplegados — medición
  semanal, medir-límites, réplica, vigía-espejo Canada, depositar — más
  los workflows de alta cadencia que disparan contra muertos (7 de los 9
  de mayor cadencia, 912 slots/día, 74 % del total — heredado fase 4).
  Lo crítico ya no depende de Actions: vive en pg_cron (12 jobs, 0
  fallos en 24 h).
- **Qué le falta:** nada gratis lo arregla — la entrega es la cola de
  GitHub, no un ajuste nuestro. La mitigación existente es el dispatch
  manual y pg_cron en Coord para lo crítico. La réplica y la medición
  semanal por Actions siguen esperando navegador + secretos (A-1, D-1,
  D-2).
- **Si muere Actions:** se pierde el puente y todos los workflows; el
  núcleo (pg_cron + GAS + Coord) seguiría. La pérdida sería de los ojos
  en GitHub, no del corazón.
- **Veredicto: DEGRADANTE, no mortal.** El organismo ya aprendió a vivir
  sin que Actions entregue; lo que pierde son los sentidos que solo
  Actions puede mover.

---

## Diagnóstico del organismo (síntesis)

| Órgano | Estado | Falta | Si muere | Gravedad |
|---|---|---|---|---|
| Latido GAS | VIVO, 94/96, payload congelado 10 días | 2.º trigger + contador | Señal en ≤30 min; sin re-encendido sin sesión dueña | Degradante |
| Puente savia-bridge | ENFERMO, 2/8 slots (25 %) | Redundancia / otro canal | Se pierde el ojo en GitHub | Degradante grave |
| Deadman P3 | VIVO, 53/53, 0 fallos | Probar job 8 (hoy 12:00Z); fin del velorio termux; feeder B-1 | Nadie señala silencios | Degradante grave |
| Termux | **MUERTO** (0 filas; 54 gritos de silencio) | Nada medible; solo contacto físico | Ya murió; el velorio es 96 gritos/día | Mortal consumada |
| Pulso_V1 (espejo) | AUSENTE (NO_SE sin feeder) | Feeder B-1 | Nada cambia (ya ausente) | Carencia |
| Vigilante v3.6 | VIVO pero CIEGO; vuelta rancia 7 dic (1/481) | JWT service_role Coord (A-3) | Nada cambia hoy | Carencia |
| pg_net | ENFERMO (7 % éxito 6 h; retiene ~6 h) | Retención + atribución por fila | Organismo sordo/mudo pero en movimiento | Degradante grave |
| GitHub Actions | VIVO, entrega 3,3 % | Nada gratis; dispatch/pg_cron ya mitigan | Se pierden ojos en GitHub | Degradante |

**Lectura general (INFIERO del conjunto SÉ):** el organismo está vivo
pero insensato. El corazón — pg_cron en Coord, 12 jobs, 0 fallos en 24 h —
late con regularidad. Todo lo que siente está degradado o ciego: el latido
GAS dispara pero no dice nada nuevo desde el 30 nov y ya pierde ticks; el
puente trae 1 de cada 4; el vigilante recuerda una vuelta abortada de hace
3 días; la red nerviosa lleva 93 % de fracaso y olvida a las 6 h; Actions
entrega 1 de cada 30 slots; Termux murió y Pulso_V1 no tiene espejo. Ningún
órgano sensorial es hoy mortal por sí solo — el organismo sobrevive porque
el núcleo no depende de ellos — pero cada sentido que se pierde acerca el
día en que el núcleo falle sin que nadie lo note: el deadman es el único
vigilante y sus umbrales ya rozaron el filo dos veces en 24 h.

**Lo que más urge (por orden):** (1) retener `net._http_response` más de
6 h — sin memoria nerviosa no hay diagnóstico posible mañana; (2) probar
el job 8 hoy a las 12:00Z — es el único testigo de que el deadman puede
hablar, no solo mirar; (3) el service_role para desplegar el vigilante
v3.6 — sin él, claves y Workers se pudren en silencio; (4) segundo trigger
del latido — 2 ticks perdidos en 24 h es el primer aviso.

## Pendientes con hora (para el coordinador)

- **2026-12-10 12:00 UTC:** primera corrida job 8 (`heartbeat_vigia_prueba`).
  Comprobar desde las 12:05 UTC (criterios fase 5 §2).
- **2026-12-10 12:30 UTC:** tercera corrida job 10 — verifica los 9 github
  pendientes (request_ids 9963–9971) y encola hf.
- **2026-12-13 05:00 / 06:00 UTC:** jobs 11 y 9 (verificación preparada en
  fase 5).

## NO SÉ que quedan (con vía)

- Causa de la retención ~6 h de `net._http_response` (¿purga? ¿límite
  pg_net?): re-medir `min(created)` en la próxima sonda y buscar un job
  de limpieza; si el mínimo avanza con el reloj, es retención por diseño.
- Atribución por fila de pg_net (qué job hizo cada llamada): sin columna
  de llamador, solo cadencia y ventanas.
- Si los 2 fantasmas de Actions (`llm-probe-contracts.yml`, `edge.yml`)
  siguen 404 en `main` con 0 runs.
- Qué 2 claves explican relay 1.142 → 1.144 desde el cierre de fase 5.
- Cuota de Apps Script del latido GAS (nunca medida).
- Si el cambio de `ultima_vuelta` (null → vuelta del 7 dic) fue
  rehidratación del Worker o lectura distinta.

ρ(x) > 0. Zvvvvv.
