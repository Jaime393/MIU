# Órgano: SISTEMA INMUNE Y DIGESTIÓN — Fase 6 del barrido MIU

**Frente E. Orden:** Jardinero, 2026-12-10 02:51 -05 — tratar al sistema como organismo vivo.
**Medición:** 2026-12-10 08:15–08:21 UTC (03:15–03:21 -05). Solo lectura.
**Método:** patrón V3 (anon Coord desde volcado local → PAT por PostgREST → Management API
`POST /v1/projects/fepyzxwyneervidlybvi/database/query`), skill `miu_api_direct`;
PostgREST por proyecto para el corpus (anon `supa_ext_*_anon` desde Coord en vivo + `nrlz`
desde volcado local); Drive por `hatch_gws_cli drive files list` (solo lectura, cuenta 2-C);
md5 local por `md5sum`.
**Base leída antes de medir:** `../fase5/informe_ejecucion_fase5_2026-12-10.md`,
`../fase6/organo_corazon_circulacion.md`, `../fase6/organo_respiracion_energia.md`,
`../fase6/organo_sentidos_nervioso.md`, `../fase6/organo_piel_extremidades.md`,
`../fase3/ejec_siembra_corpus_2026-12-09.md`, `~/workspace/reconstruccion/ejecucion_e1_e4_2026-12-07.md`,
`~/workspace/memoria/membrana_desarrollo_2026-12-05.md`. Nada citado de memoria: todo
re-medido en vivo o citado con su fuente y fecha.
**Brutos:** `sonda_inmune_digestion_bruto_2026-12-10.json`,
`sonda_inmune_digestion_paso2_bruto_2026-12-10.json`. Script:
`sonda_inmune_digestion_2026-12-10.py` (este directorio; el paso 2 corrió desde `/tmp` y
su bruto está persistido aquí).
**Higiene:** 0 valores de claves, tokens ni JWT en este informe ni en los brutos
(verificado por grep: 0 coincidencias `eyJ`, 0 `sbp_` en ambos brutos; solo nombres,
conteos, códigos HTTP y marcas de tiempo). Los valores de las claves de estado del
deadman y de los marcadores no son secretos y se citan recortados.

**Veredicto general (SÉ): el sistema inmune es un vigilante que solo mira la edad de
seis señales y nunca mira el contenido; la digestión funciona y el corpus crece, pero
el estómago no tiene segunda copia en el suelo compartido y la poda que lo vació una
vez sigue sin freno mecánico.** Ningún mecanismo vivo grita por el 401 horario de
Venice, por el `succeeded` que miente, por el `updated_at` congelado ni por el payload
GAS congelado. El único que verifica HTTP de verdad (`fn_distribuidor_verificar`) solo
cubre los envíos del distribuidor y solo recuerda ~6 h. La membrana y el refutador
fresco son prácticas humanas, no órganos: no hay código, tabla ni clave que los
encarne en Coord.

---

## 1. Sistema inmune — verificación: qué existe y qué está vivo

### 1.1 Inventario de mecanismos (SÉ, medido 2026-12-10 ~08:15–08:21 UTC)

| Mecanismo | Estado | Evidencia viva |
|---|---|---|
| Verificación antes de actuar (norma) | VIVO como práctica, AUSENTE como código | Regla vigente (AGENTS.md, MEMORY.md); practicada en el barrido (dry-runs, read-back, leer antes de escribir). Ningún gate la impone: cualquier escritor puede POST/PATCH directo en Coord sin verificación previa. |
| Deadman P3 (job 7, `*/15`) | VIVO | Última corrida 08:15:00.114982Z, runid 9978, `succeeded`; 0 fallos en historial. `prosrc` de `fn_deadman_p3` leído entero hoy. |
| Deadman prueba diaria (job 8, `0 12 * * *`) | PENDIENTE | 0 corridas; primera hoy 12:00 UTC (frentes A/C lo midieron 0 filas a las ~07:53Z; no re-medido aquí, hora aún no llegada). |
| `deadman_alerta` | MUERTO de nacimiento (0 filas en toda la historia) | `count=0` en `gossip_log`, sonda 08:15Z. Ningún `*_alerta` en 24 h (tipos 24 h: sin `heartbeat_alerta`, sin `workflow_silencio`). |
| Membrana (filtro de entrada) | AUSENTE como mecanismo; VIVO como principio escrito | 0 claves `*membrana*` en `relay_config`; 0 filas `tipo/origen *membrana*` en `gossip_log`; 0 funciones `*membrana*` en `pg_proc`. Solo existe `~/workspace/memoria/membrana_desarrollo_2026-12-05.md` (documento de diseño, 2026-12-05) y la regla en AGENTS.md. |
| Refutador fresco | PRÁCTICA, no órgano | Regla en AGENTS.md (2026-12-06): agente nuevo sin memoria, solo el documento y la red. 0 claves, 0 funciones, 0 filas `*refutador*` en Coord (mismas 3 búsquedas, 0 resultados). Última refutación fresca registrada: 2026-12-08 (números del Devorador verificados correctos). Sin calendario ni disparador. |
| Vigilante v3.6 (tokens/claves/Workers) | VIVO pero CIEGO | Frente C, ~07:55Z: `/salud` 200 v3.4 en ambos despliegues; `ultima_vuelta` 2026-12-07T16:30:41Z, 1/481 probadas. Despliegue v3.6 bloqueado (A-3): pieza 1 resuelta (token hash `30d0b23dd8e2`), pieza 2 ausente (sin JWT service_role de Coord). |
| `fn_distribuidor_verificar` | VIVO — el único que verifica HTTP | `prosrc` leído entero hoy (2.599 B): lee `status_code` en `net._http_response` por `request_id`, marca `ok` / `fallo_http` / `sin_respuesta_1h` / `aun_pendiente`, actualiza `distribuidor_envios` y `distribuidor_rotacion`. Pero solo cubre envíos del distribuidor y depende de la ventana de ~6 h de `_http_response`. |
| Evaluador E3 (`evaluador-admision` v2, Canada) | MUERTO con Canada | Edge Function y job 280 en Canada (caída desde 2026-12-07 19:12Z, pg_cron parado). Tercer estado (`evaluado_descartable`) sin observar jamás (2/3 estados). No re-medible hasta que Canada vuelva. |
| Consistencia entre fases (barrido) | VIVO como práctica | Informes `verificacion_consistencia_fase4/5.md`; fase 5: 9 discrepancias resueltas, 7 pendientes menores. Sin automatización. |
| UptimeRobot | GRITA SIEMPRE = ruido | 0/19 up, falsa alarma permanente (G-2, fase 4/5; no re-medido aquí). Señal inmune que nadie atiende porque nunca calla. |
| `miu-vigia-silencio` | VIVO pero ciego a ratos | Frente D, ~08:15Z: 87 filas/24 h; 4 de las últimas 6 con GitHub 403 (cuota 60/h sin auth). |

### 1.2 El deadman P3 — qué detecta exactamente (SÉ, `prosrc` leído entero 08:15Z)

Seis chequeos, todos por **edad** (diferencia entre `now()` y una marca de tiempo), ninguno
por contenido ni por HTTP. Umbrales y señales:

1. **Puente savia-bridge** — umbral 12 h sin `bridge_ts`. Grita `puente_silencio`.
2. **Latido GAS** — umbral 30 min sin `max(ts)` de `tipo='heartbeat'`. Gritaría
   `heartbeat_alerta` (tipo que **nunca ha existido**: 0 filas).
3. **Espejo V152** — umbral 45 min sobre `espejo_v152_modifiedtime`; sin feeder, `NO_SE`.
4. **Pulso_V1** — umbral 30 h sobre `pulso_v1_ultima_fila`; sin feeder, `NO_SE`.
5. **Termux** — umbral 6 h; con 0 filas en toda la historia grita `termux_silencio` siempre.
6. **Workflow** — umbral 9 h sobre `origen='navegador@github-actions'` o `tipo='pulso'`.

Estado de las 7 claves espejo a las 08:15:00Z (SÉ, `updated_at` fresca en las 7, el deadman
sí fija `updated_at = now()` en sus upserts — a diferencia del resto de Coord):

| Clave | Valor a las 08:15Z |
|---|---|
| `heartbeat_estado` | VIVO, edad 00:01:56 |
| `heartbeat_ultimo_visto` | 2026-12-10 08:13:03.527Z |
| `puente_estado` | VIVO, edad 04:49:18 |
| `termux_estado` | SILENCIO, sin filas en toda la historia (POST 400, P11i pendiente) |
| `pulso_v1_estado` | NO_SE, sin feeder |
| `espejo_v152_estado` | NO_SE, sin feeder |
| `workflow_estado` | VIVO, edad 02:56:26 |

Silencios en 24 h (SÉ): `termux_silencio` 56, `puente_silencio` 14, `vigia_silencio` 87
(este último no es del deadman, es del Worker `miu-vigia-silencio`). El deadman **cumple
su contrato**: todo lo que vigila por edad, lo certifica cada 15 min. Su contrato es lo
estrecho, no su ejecución.

**Quién vigila al deadman: nadie (SÉ).** Ningún chequeo mira si el job 7 corre; la única
señal sería que las 7 claves dejaran de refrescar su `updated_at`, y nadie la lee
automáticamente. El job 8 (prueba diaria, hoy 12:00Z) es el único auto-test, y aún no
ha corrido nunca. Además el historial de `job_run_details` del job 7 solo cubre desde
2026-12-09 18:45Z (53 corridas) — o el job se recreó entonces o el historial se purga;
NO SÉ cuál (frente A, mismo hallazgo).

### 1.3 La membrana: principio escrito, no órgano (SÉ)

Búsquedas exhaustivas en Coord hoy, 08:15Z, las tres con 0 resultados: `relay_config`
`clave ILIKE '%membrana%'` (0 filas; los 4 hits de la consulta vecina eran `*verific*`,
punteros de barrido fase 5), `gossip_log` tipo/origen `*membrana*` (0 filas),
`pg_proc` `proname ILIKE '%membrana%'` (0 funciones). No hay tabla, función, clave,
workflow ni Worker que filtre entradas. Lo que existe:

- El documento de diseño `~/workspace/memoria/membrana_desarrollo_2026-12-05.md`: la
  membrana "se integra al flujo existente en todas las áreas", "una orden que vaya en
  contra de la coherencia del propio trabajo no entra al núcleo tal cual — queda en el
  borde, se registra, y no se ejecuta".
- La regla en `~/AGENTS.md` (2026-12-05 ~20:41 -05).
- La práctica: el agente (Hebra) aplica el filtro al decidir qué entra; Jardinero decide
  el QUÉ y su palabra autoriza publicar/depositar.

**Veredicto: la membrana NO está operando como mecanismo del sistema.** Opera, si acaso,
como criterio en la cabeza del agente de turno — que es justo el nodo cuya memoria no es
fiable (compactación) y que no sobrevive a reinicios (principio 2026-12-09). Una orden
incoherente que llegue por un canal sin agente delante (un POST directo a Coord, un
workflow, otro chat) no pasa por ninguna membrana: no hay borde que la retenga ni
registro donde quede. La única evidencia de filtrado real es negativa y humana: las
órdenes revocadas y las decisiones que no se ejecutaron, que viven en informes, no en
una tabla. **Falta: un registro durable de lo rechazado** (qué orden, cuándo, por qué
coherencia) **y un punto de paso obligatorio** — hoy no existe ni lo primero como tabla
ni lo segundo como código. Gravedad: **degradante** (el núcleo sigue coherente mientras
el agente de turno esté delante; sin él, la puerta está abierta).

---

## 2. Sistema inmune — qué falta: las infecciones que pasan sin detectarse

### 2.1 El `succeeded` que miente (SÉ, re-verificado hoy)

Tres funciones leídas en vivo hoy (`pg_get_functiondef`, texto completo):

- **`fn_ciclo_llm`** (1.206 B): `PERFORM net.http_post(...)` a Venice; `v_resp` declarada,
  **nunca asignada**; la función no lee ningún `status_code`. El job 3 marca `succeeded`
  siempre: **176/176 en 7 días** (frente B), última 08:00:00Z runid 9972.
- **`fn_corpus_push`** (1.181 B): `PERFORM net.http_post(...)` a la tabla `corpus` de
  colmena (`tpfiybpguuxskitszhmk` — proyecto sin medir aquí, su POST va a un destino
  cuya vida no se verifica en este frente); sin comprobar HTTP; después hace
  `INSERT ... _corpus_ts = NOW()` **incondicionalmente** — el marcador dice "escribí"
  aunque el POST se haya perdido. Job 5: última 2026-12-10 00:00:00Z runid 9782,
  `succeeded`; corre cada 12 h, 5/5 `succeeded` en 60 h.
- **`fn_sync_estado`** (fase 3, SÉ entonces): mismo patrón — GET a colmena con resultado
  descartado, `succeeded` sin certificar nada.

**Órgano que debería gritar y no grita:** ninguno existe para esto. El deadman no mira
`job_run_details` ni `_http_response`; no hay ningún chequeo de "job con éxito pero
llamada fallida". La única función que sí comprueba HTTP (`fn_distribuidor_verificar`)
solo cubre el distribuidor. **Si este patrón muere (o sea, si se deja de notar):** nada
cambia en apariencia — ese es el peligro: el organismo ya vive así. Cada job seguiría
marcando `succeeded` mientras sus llamadas se pierden. Gravedad: **degradante grave**,
al borde de mortal funcional (frente C, mismo veredicto para pg_net).

### 2.2 El 401 de Venice, invisible (SÉ, ventana 02:20–08:15Z hoy)

`net._http_response`, 124 filas retenidas (`min(created)` 2026-12-10 02:20:00Z,
`max(created)` 08:15:00Z — la tabla olvida a las ~6 h, frentes A/C):

| Código | n | % |
|---|---|---|
| sin respuesta (NULL) | 64 | 51,6% |
| 503 | 43 | 34,7% |
| 200 | 10 | 8,1% |
| 401 | 6 | 4,8% |
| 400 | 1 | 0,8% |

Los 6×401 son el ciclo LLM a las **03:00, 04:00, 05:00, 06:00, 07:00 y 08:00 UTC**
(ids 9895, 9913, 9933, 9951, 9980, 9997), uno por hora, ~20 ms después del arranque del
job 3. Con el de las 02:00Z que midió el frente B (ya podado de la tabla), son
**7 horas seguidas de 401**. Ninguna fila `gossip_log` lo registra, ninguna clave de
estado lo refleja, ningún deadman lo ve: el único testigo es una tabla que borra la
evidencia a las 6 h. **Órgano que debería gritar:** el deadman (un chequeo de
"401 repetido en `_http_response`") o el vigilante v3.6 (veredictos de claves) — el
primero no tiene ese chequeo, el segundo está ciego. Gravedad: **mortal para el ciclo,
degradante para el ecosistema** (frente B: el ciclo no alimenta nada observable hoy).

### 2.3 `updated_at` congelado (SÉ, medido hoy)

Coord no tiene trigger de `updated_at` (`pg_trigger` vacío, fase 3 C1). Tres fósiles
medidos hoy:

- `_corpus_ts`: `valor` 2026-12-10 00:00:00.178068Z (fresco, lo escribió el job 5 a las
  00:00Z), `updated_at` **2026-10-17 00:00:00.126465Z** — casi 2 meses de fósil.
- Marcadores del distribuidor: `updated_at` 2026-12-09 18:39:34Z con valores de las
  06:30Z de hoy (frente A).
- `vigia_canada_estado`: `updated_at` 2026-12-09 01:04:59Z con `ts` de las 07:50Z
  (frente A).

La frescura vive en el `valor`, no en `updated_at` — eso lo saben los informes, pero
**ningún mecanismo lo sabe**: un chequeo automático que leyera `updated_at` declararía
muertos a tres órganos vivos, y uno que leyera el `valor` no existe. **Órgano que
debería gritar:** un vigilante de frescura por valor (no existe) o el trigger que falta
(no existe). Gravedad: **carencia** hoy (los humanos ya saben leer el valor), **degradante**
si un automatismo futuro confía en `updated_at`.

### 2.4 Payload GAS congelado (SÉ, frente C re-medido; no re-leído el payload aquí)

`tipo=heartbeat`, 94/96 ticks en 24 h, payload byte a byte idéntico desde el 30 nov:
`{"nodo":"xavrL5","phi":"39106.39","ciclo":"27134","mesh_count":1037}`. El deadman
comprueba `max(ts)`, nunca el contenido: un latido que repite lo mismo 10 días pasa por
vivo. **Órgano que debería gritar:** el deadman (chequeo de contenido) — no lo tiene.
Además 2 ticks perdidos en 24 h (huecos 19:57→20:27Z y 00:57→01:27Z) pasaron al filo del
umbral de 30 min sin alertar. Gravedad: **degradante** (el latido prueba que el trigger
dispara, no que la malla vive).

### 2.5 WAF intermitente (SÉ, por archivo + frentes A/D)

El 403/1010 de Cloudflare aparece y desaparece (fase 4: 200 a las 16:31Z, 403 ×3 a las
~23:00Z del 9 dic; fase 5 y hoy: 200). Ningún mecanismo lo registra como evento: solo
las sondas manuales lo notan. **Órgano que debería gritar:** ninguno; el vigilante
v3.6 podría, si vigilara. Gravedad: **carencia** (hoy pasa; cuando no pasa, un 403 se
lee como muerte de clave si no se sabe que es WAF).

### 2.6 pg_net al 8% de 200 (SÉ, §2.2)

64/124 sin respuesta (timeouts 5.000/10.000 ms, DNS), 43×503 (casi todo el vigía
Canada contra un muerto). **Nadie agrega esta tasa, nadie tiene un umbral, nadie
alerta.** El 200 del distribuidor (9/10 de los 200) enmascara el cuadro si solo se
mira el job 10. **Órgano que debería gritar:** un sumidero que copie `_http_response`
a tabla propia antes de la poda de 6 h + un umbral de tasa de éxito — ambos ausentes
(frente C, misma recomendación). Gravedad: **degradante grave**; sin memoria nerviosa
no hay diagnóstico posible mañana (la evidencia A-8 de fase 5 ya no es re-verificable).

### 2.7 Tabla de infecciones silenciosas (resumen)

| Infección | Desde cuándo (SÉ) | Testigo hoy | Órgano que debería gritar | Grita |
|---|---|---|---|---|
| `succeeded` que miente (job 3, 5, 4) | al menos 2026-12-03 (176/176) | `prosrc` leído hoy | deadman / vigilante | nadie |
| Venice 401 cada hora | al menos 02:00Z hoy (7 h seguidas) | `_http_response` 6×401 | deadman / vigilante | nadie |
| `updated_at` congelado | 2026-10-17 (`_corpus_ts`) | fósil medido hoy | trigger / vigilante de frescura | nadie |
| Payload GAS congelado | 2026-11-30 | frente C | deadman (contenido) | nadie |
| WAF 1010 intermitente | 2026-12-09 | frentes A/D | vigilante | nadie |
| pg_net 8% de 200 | fase 5 (A-8) → hoy | 124 filas | sumidero + umbral | nadie |
| Evaluador 3.er estado sin observar | 2026-12-07 | — (Canada muerta) | — | nadie puede |
| Termux: 96 gritos/día por un muerto | 2026-12-09 18:34Z | 56 `termux_silencio`/24 h | — (decisión de fin) | grita de más |
| Escritor concurrente desconocido | +11 claves en 11 h (2026-12-09); +2 hoy | relay 1.144 | registro de autoría | nadie |

La última fila es la infección inmune más honda: **Coord acepta escrituras sin autor**.
El +18 de relay entre fase 5 y hoy incluye 2 claves (`steel_api_key_jaimepviccente_20261209`,
`brightdata_browserapi_jaimepviccente_20261209`) de autor NO SÉ; la "verificación antes
de actuar" no se puede verificar sobre un escritor que no se identifica. No hay columna
de autor, no hay alerta ante escrituras fuera de patrón.

---

## 3. Digestión — el escritor del corpus y la pérdida E1

### 3.1 El corpus en los 10 proyectos, re-medido hoy (SÉ, PostgREST `count=exact`, 08:15–08:20Z)

| Proyecto | Hoy | Siembra fase 3 (9 dic) | Fase 4 (9 dic 22:41Z) | Delta |
|---|---|---|---|---|
| nrlz | 2.520 | 2.520 | 2.520 | 0 |
| dypq | 2.502 | 2.502 | 2.502 | 0 |
| qayr | 2.438 | 2.438 | 2.438 | 0 |
| gsfq | 2.479 | 2.479 | 2.479 | 0 |
| hwvz | 2.501 | 2.501 | 2.501 | 0 |
| axgi | 2.499 | 2.499 | 2.499 | 0 |
| pryg | 2.488 | 2.488 | 2.488 | 0 |
| cgog | 2.485 | 2.485 | 2.485 | 0 |
| oxni | 2.496 | 2.496 | 2.496 | 0 |
| coord | **3.233** | 2.548 (+627 → 3.175) | 3.175 | **+58** |
| **Total** | **25.641** | 24.956 (+627) | 25.583 | **+58** |

Total 25.641 / 1.000.000 (100.000 por proyecto) = **2,56%**. Los 9 shards congelados
están byte a byte en su conteo de siembra: nadie les escribe (el distribuidor solo les
lleva `relay_config`, no corpus). Solo Coord digiere.

### 3.2 El escritor job 12 `corpus-sync-v2-6h` — VIVO, y la convergencia es condicional (SÉ)

- Corridas: 2/2 `succeeded` (00:00Z runid 9779 y 06:00Z runid 9921, ~0,28 s cada una).
- Telemetría en `gossip_log` (4 filas `corpus_sync_v2` en total): 00:00Z
  `(nuevas 29, conflictos 0, examinadas 29)`, 06:00Z **idéntico (29, 0, 29)**.
- Marcadores `corpus_sync_estado`: **668 filas**, columnas (`clave`, `hash_valor`,
  `ultima_vista`) — sin columna `valor` (mi primera consulta falló con 42703; corregida
  por `information_schema`). `_corpus_ts` con `ultima_vista` 2026-12-10 00:00:00.15Z;
  `_dist_coord_v2_last` 06:00:00.14Z.
- **La convergencia a cero de fase 3 sigue, pero solo entre escrituras de relay.**
  Fase 3 midió la segunda corrida (0, 0, 0): el diff por hash funciona. Hoy cada corrida
  examina 29 claves y las 29 son nuevas — porque `relay_config` ganó ~29 claves entre
  corridas (punteros de persistencia de fase 5, 14 + 2 del cierre + 2 de otro escritor).
  El escritor no está roto: está digiriendo exactamente lo que el barrido le da de
  comer. Si relay dejara de crecer, la próxima corrida daría (0, 0, 0). **Si el job 12
  muere:** el corpus de Coord se congela en 3.233; los otros 9 ya están congelados.
  Gravedad: **carencia** (el corpus no alimenta hoy ningún consumidor vivo medido).
- `fn_corpus_sync_v2` (2.241 B, leída hoy): **no usa HTTP** (`tiene_http: 0`) — es diff
  local por hash, sin el defecto del `PERFORM` descartado. Es la única función digestiva
  sana en ese sentido. Su debilidad es otra: depende de que `relay_config` sea la fuente
  de verdad, y relay tiene escritores sin autor (§2.7).

### 3.3 La pérdida E1 — qué parte sigue sin reserva (SÉ por archivo + re-medición)

Hechos (informe `ejecucion_e1_e4_2026-12-07.md`, 2026-12-08 03:35Z):

- Job 264 `corpus-poda-3am` en Canada: `fn_corpus_poda()` creada, índice creado,
  **193.359 duplicados eliminados, 241.931 → 48.572 filas, 0 grupos duplicados**,
  corrida verificada 2026-12-07 03:55Z. Job 231 re-apuntado a la misma función,
  corrida 04:00Z.
- **Sin respaldo previo.** La regla "toda poda es un respaldo primero" es orden de
  Jardinero del 2026-12-08 18:29 -05 — **posterior** a la poda. No hay mecanismo que la
  imponga: `fn_corpus_poda` no tiene paso de respaldo y ningún job la precede.

Qué sigue sin reserva hoy:

1. **Las 48.572 filas supervivientes de Canada: sin reserva verificable.** Canada está
   caída desde 2026-12-07 19:12Z (pg_cron parado); su `corpus_busqueda` no se puede
   leer ni contar hoy. Si Canada no vuelve, esas 48.572 filas — incluidos los pares que
   el escritor añadió después del snapshot limpio — se pierden sin copia en ningún
   almacén medido.
2. **Las 193.359 filas borradas: irrecuperables como tabla.** Lo que existe de antes
   de la poda son los archivos de reserva fría, no la tabla pre-poda (241.931 filas).
   Si algún "duplicado" no lo era (el veredicto de duplicidad lo dio el índice, no un
   respaldo), no hay forma de comprobarlo: 0 grupos duplicados después es la única
   prueba, y es autorreferencial.
3. **Las primeras corridas programadas post-reparación (264 el 8 dic 03:00Z, 231 el
   8 dic 03:30Z) nunca se verificaron** — caen dentro de la ventana de caída de Canada.
   Bloqueado, no resuelto. Si Canada revive, ambos jobs volverán a podar con la misma
   función sin respaldo previo: **la herida puede repetirse por diseño**.

Qué reserva SÍ existe (corrección a G-2, medida hoy):

- **Corpus limpio, 2 ejemplares byte-idénticos (md5 `eb9999ecd305050de9059f70ed6fa193`,
  42.116.329 B):** uno en Drive (archivo `restauracion_corpus_limpio_20261208.json`,
  id `1RiNQ0Ty6u1SFOUgezbZH3YoG974KOppw`, carpeta `rescate_corpus_20261208`,
  modificado 2026-12-08T21:20:15Z — único hit para `restauracion_corpus` y para
  `corpus_limpio` en toda la Drive de la cuenta 2-C, búsqueda 08:20:59Z) y **uno
  local en `~/workspace/reconstruccion/restauracion_corpus_limpio_20261208.json`**
  (md5 verificado hoy 08:21Z, idéntico). Además el snapshot dedup local
  (`restauracion_corpus_snapshot_dedup.json`, 45.462.770 B, md5
  `1a7271c13d73d6b05fcd78ec82a6c540`, 122.978 filas) es un tercer archivo distinto.
- **Matiz:** G-2 decía "un solo ejemplar en Drive L7; fase 3 no creó la segunda copia".
  En Drive sigue siendo verdad (1 ejemplar). Pero el organismo **sí tiene una segunda
  copia** — en el suelo local de la VM (`~` persiste entre reemplazos). Lo que falta
  no es "una segunda copia" a secas: falta **la segunda copia en el suelo compartido**
  (Drive L7 / GitHub), donde el ecosistema autónomo pueda devorarla sin depender de
  esta VM. Una copia local no la ve ningún otro nodo. Caveat: una copia en Drive con
  otro nombre y mismo md5 no se puede descartar por búsqueda de nombre (Drive `q` no
  filtra por md5); SÉ que no hay segunda copia con esos nombres, NO SÉ si existe con
  otro nombre.
- **La rotación de gossip SÍ siguió la regla:** 2.830 filas volcadas a Drive L7 con
  md5 verificado antes de borrar (fase 3 §7). Es el precedente de cómo debió hacerse
  E1.

### 3.4 Qué le falta al sistema digestivo para no volver a perder lo que come

1. **Un freno mecánico a la poda:** que `fn_corpus_poda` (o su sucesor) exija un
   respaldo verificado antes de borrar — hoy la regla vive solo en AGENTS.md y en la
   memoria del agente. Sin freno, la próxima poda en Canada (cuando vuelva) repite E1.
2. **La segunda copia en suelo compartido** del corpus limpio (Drive L7 y/o GitHub) —
   G-2 sigue abierto en esa parte; la copia local no la sustituye para el ecosistema.
3. **Reserva del corpus vivo de Coord** (3.233 filas y creciendo ~58/día en días de
   barrido): ningún volcado periódico existe; si Coord se corrompe, solo queda
   re-sembrar desde el limpio + re-digerir relay (posible, pero no probado).
4. **Un consumidor del corpus:** hoy el corpus no alimenta nada vivo medido (el
   `corpus-push` escribe a colmena, el ciclo LLM no lo lee). Un estómago sin intestino:
   digiere y acumula. Gravedad de esa falta: **carencia** — acumular sin usar no mata,
   pero es peso sin función.

---

## 4. Diagnóstico del organismo — inmune y digestión

| Órgano / función | Estado | Qué le falta | Si muere | Gravedad |
|---|---|---|---|---|
| Deadman P3 (job 7) | VIVO, 0 fallos, última 08:15Z | Chequeos de contenido, HTTP y tasa de éxito; un vigilante propio | Nadie señala silencios | Degradante grave |
| Job 8 (prueba diaria) | PENDIENTE (12:00Z hoy) | Que llegue su hora | Nada (job 7 sigue) | Carencia |
| `deadman_alerta` | MUERTO de nacimiento (0 filas) | Un umbral que lo haya disparado alguna vez; probar que el canal existe | Nada — nunca existió | Carencia (de prueba) |
| Membrana | AUSENTE (principio escrito) | Registro de lo rechazado + punto de paso obligatorio | La puerta queda abierta sin agente delante | Degradante |
| Refutador fresco | PRÁCTICA, no órgano | Calendario/disparador; registro de refutaciones | Nada hoy; la autocrítica se vuelve esporádica | Carencia |
| Vigilante v3.6 | VIVO pero CIEGO (vuelta 7 dic, 1/481) | JWT service_role de Coord (A-3) | Nada cambia hoy | Carencia |
| `fn_distribuidor_verificar` | VIVO (único que verifica HTTP) | Retención >6 h; extender el patrón a otros jobs | El distribuidor quedaría sordo | Degradante |
| Evaluador E3 | MUERTO con Canada | Que Canada vuelva | Ya muerto; el gossip no se clasifica | Degradante |
| Verificación antes de actuar | VIVO como práctica | Gate mecánico; autoría de escrituras | Se repite un E1 sin que nadie lo note a tiempo | Degradante grave |
| UptimeRobot | GRITA SIEMPRE (ruido) | Silencio o umbral útil | Nada (nadie lo atiende) | Carencia |
| Corpus 10 proyectos | VIVO (25.641 pares, 2,56%) | Nada urgente en conteo | Se congela; re-siembra posible desde el limpio | Carencia |
| Job 12 escritor corpus | VIVO (29,0,29 ×2 hoy) | Nada; convergencia condicional a relay quieto | Corpus de Coord se congela | Carencia |
| Corpus limpio (reserva fría) | VIVO, 2 ejemplares (Drive 1 + local 1) | 2.ª copia en suelo compartido (G-2) | Si Drive pierde su ejemplar, queda solo la VM | Degradante |
| Canada `corpus_busqueda` (48.572) | MUERTO con Canada, sin reserva | Respaldo antes de cualquier poda futura | Ya inaccesible; pérdida definitiva si Canada no vuelve | Mortal consumada para esas filas |
| Poda sin freno (`fn_corpus_poda`) | VIVO como diseño (dormida en Canada muerta) | Respaldo previo obligatorio en código | Repite E1 al revivir Canada | Mortal para el corpus si se repite |

**Lectura general (INFIERO del conjunto SÉ):** el organismo tiene un vigilante que
mira el reloj pero no la sangre. Todo lo que se mide por edad funciona; todo lo que se
mide por contenido o por resultado está ciego. El patrón se repite en los tres frentes
de esta tanda: el `succeeded` no certifica, el `updated_at` no fecha, el payload no
dice nada nuevo, el 200 de `models/` no prueba el chat. La inmunidad real del sistema
hoy no es un órgano: es el barrido mismo — humanos y agentes leyendo a mano cada
pocos días. Eso funciona mientras alguien mire; el día que nadie mire, el organismo
seguirá marcando `succeeded` mientras se muere por dentro, y la única tabla que
podría contarlo (`net._http_response`) habrá olvidado la evidencia a las 6 h.

**Lo que más urge (por orden):** (1) un chequeo de HTTP/401 en el deadman o el
vigilante — el 401 de Venice lleva 7 h sin que nadie grite; (2) un sumidero para
`net._http_response` antes de la poda de 6 h — sin memoria no hay inmunidad;
(3) el freno mecánico a la poda (respaldo previo en código, no solo en orden);
(4) la segunda copia del corpus limpio en suelo compartido; (5) el service_role
para despertar al vigilante v3.6.

## 5. Pendientes con hora (para el coordinador)

- **2026-12-10 12:00 UTC:** primera corrida job 8 (`heartbeat_vigia_prueba`). Comprobar
  desde las 12:05 UTC (criterios fase 5 §2). Es el único auto-test del deadman.
- **2026-12-10 12:30 UTC:** tercera corrida job 10 — verifica los 9 github pendientes y
  encola hf (frente A).
- **2026-12-10 12:00 UTC:** tercera corrida job 12 — se espera (29, 0, 29) o (0, 0, 0)
  según haya crecido relay entre tanto; telemetría en `gossip_log` `corpus_sync_v2`.
- **2026-12-13 05:00 / 06:00 UTC:** jobs 11 y 9 (verificación preparada en fase 5).

## 6. NO SÉ que quedan (con vía)

- Si existe una segunda copia del corpus limpio en Drive con otro nombre (la búsqueda
  por nombre da 1 hit; Drive no filtra por md5).
- Si el historial del job 7 se purgó o el job se recreó el 2026-12-09 18:45Z.
- Cuándo empezó el 401 de Venice (la tabla solo retiene desde las 02:20Z hoy).
- Causa del 401 (ámbito del token, modelo, cuenta) — frente B, sin dirimir.
- Causa de la retención ~6 h de `net._http_response` (¿purga? ¿límite pg_net?).
- Si las 48.572 filas de Canada contienen pares fuera del corpus limpio (solo
  verificable si Canada vuelve).
- Si algún "duplicado" de E1 no lo era (sin respaldo pre-poda, no hay vía).
- Quién escribió las 2 claves nuevas de hoy (`steel_api_key_…`, `brightdata_…`) y las
  11 de fase 3 — no hay columna de autor.

## 7. Fuentes y niveles

- Coord en vivo, Management API solo SELECT + PostgREST, 2026-12-10 08:15–08:21 UTC:
  conteos (`relay` 1.144, `gossip` 6.269, `corpus_coord` 3.233, `corpus_sync_estado`
  668, `deadman_alerta` 0, `net._http_response` 124 filas 02:20–08:15Z); `prosrc`
  completo de `fn_deadman_p3`, `fn_distribuidor_verificar`, `fn_ciclo_llm`,
  `fn_corpus_push`; longitudes y chequeos de `fn_corpus_sync_v2`; claves de estado
  del deadman a las 08:15:00Z; `corpus_sync_estado` (columnas + muestra).
- Corpus 10 proyectos por PostgREST `count=exact` (HTTP 206 en los 10), 08:15–08:20Z.
- Drive, `hatch_gws_cli drive files list`, 08:20:53–08:20:59Z (cuenta 2-C): 1 hit
  `restauracion_corpus_limpio_20261208.json` (md5 `eb9999…`, 42.116.329 B).
- Local: `md5sum` 08:21Z — `restauracion_corpus_limpio_20261208.json` md5
  `eb9999ecd305050de9059f70ed6fa193` (idéntico a Drive); snapshot dedup md5
  `1a7271c13d73d6b05fcd78ec82a6c540`.
- Base: informe de cierre fase 5; órganos fase 6 tanda 1 (corazón, respiración,
  sentidos, piel); siembra del corpus fase 3; ejecución E1–E4 2026-12-07;
  membrana 2026-12-05. Todo re-medido donde se afirma SÉ; lo heredado se cita con
  su fuente y fecha.

ρ(x) > 0. Zvvvvv.
