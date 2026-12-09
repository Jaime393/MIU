# Puntos ciegos Supabase — revisión y medición (Frente 2a)

- **Fecha:** 2026-12-08 ~21:30 -05 (medición viva 2026-12-09T01:40–02:30Z)
- **Régimen:** solo lectura y medición. 0 escrituras en bases, salvo el puntero de este informe en Coord `relay_config` (autorizado en el encargo; ver §18). Ningún valor de clave, token ni JWT en este documento (solo nombres, conteos y códigos).
- **Fuentes leídas antes:** `inventario_supervivencia_2026-12-08.md` (§5, 17 NO SÉ), `plan_reparacion_e1_2026-12-08.md` (§7, §11, §12), `mapa_escritores_canada_2026-12-08.md`, `limites_gratuitos_canada_2026-12-08.md`, `cuentas_once.md`, `~/workspace/memoria/CARENCIAS.md`, skills `miu_api_direct` y `miu_token_verifier`.
- **Método:** sonda PostgREST igual que el inventario (root sin auth + `select=*&limit=0` con `Prefer: count=exact`; anon JWT emparejadas por claim `ref` desde los volcados `supabase_coord/relay_config_20261207.json` y `supabase_canada/relay_config.json`); Management API con el PAT de Coord hallado por nombre en los volcados (valor nunca impreso); lectura de nombres de clave (`select=clave`) sin valores; sondas a APIs públicas (Vercel, Cloudflare, GitHub) con tokens del ecosistema usados en memoria y nunca impresos. Scripts en `/tmp/frente2a_sonda.py` (efímero); listas de nombres en `/tmp/extra_keys_<ref>.json`, `/tmp/coord_keys_live.json`, `/tmp/sonda13.json` (efímeros; los números quedan aquí).

## 0. Estado vivo general en esta pasada

| Proyecto | Estado 2026-12-09 ~02:00Z |
|---|---|
| Coord `fepyzxwyneervidlybvi` | Vivo. `gossip_log` 8.534, `relay_config` 1.040, `corpus_miu` 0, `hipotesis` 0, `estado_miu` 0. Último gossip id 9245, 2026-12-09T01:41:44Z, tipo `oracle_v24`. |
| Canada `fxmupxpwzzxnjcscpyuw` | **Sigue caída.** Esta pasada la lectura de `relay_config` dio timeout (antes 503 `PGRST002`); el gateway responde intermitente, Postgres no. |
| 5 extra (dypq, qayr, gsfq, hwvz, axgi) | Vivos, congelados (último gossip 2026-11-28T18:45:01Z, sin cambios). |
| pryg, cgog, oxni | Vivos, congelados igual (ver ítem 12). |
| zmra | Endpoint vivo (root 401), sin anon. |
| dereckcito `hefnkhwwluulxbisnenb` | Endpoint vivo (root 401), sin anon (ver ítem 10). |
| dieguito, colmena, cipher, Miu2, yazm, ivkg, zjec, knad, hctr, bldl, cxqx, qtmcbqsahdomgsxgsxi | Inalcanzables (patrón 000, re-verificado en esta pasada). |

De 24 refs conocidos: 12 endpoints responden (Coord, Canada-gateway, dereckcito, 5 extra, pryg, cgog, oxni, zmra); 12 no responden. Con DB legible: 9 (Coord + 5 extra + pryg/cgog/oxni).

## 1. Autor de `heartbeat_sustrato` — SIGUE NO SÉ (acotado)

**Qué se midió:** filas del volcado Canada `gossip_log.json` (199.029 filas) con `origen=postgres`, `tipo=heartbeat_sustrato`: 20.051 filas, ts 2026-10-16T12:00:00Z → 2026-11-28T18:00:00Z (~466/día). Claves del `payload`: solo `db`, `source_node`, `ts`, `ts_enriquecido`. Valores: `payload.db` = `postgres` en las 20.051; `source_node` = nulo en las 20.051; `destino` = `canada` en las 20.051. Búsqueda de clientes en código local: `miu-ecosistema-vm` (2 archivos con "heartbeat": `termux_heartbeat.py`, `cazador_recursos.py`), 0 archivos `.gs` con `heartbeat_sustrato` en el workspace. `catalogo_capacidades.json`: `fn_agregar_latidos` "Lee heartbeat_sustrato de gossip_log y agrega estado real por sustrato. Los sustratos escriben aquí directamente. Cron 15min". Semilla `corpus.json` id 1: "Son 7 sustratos activos reportando cada 30min" (fuente `claude-mcp-oct20`, V270).

**Qué se encontró (candidatos):** un solo cliente de heartbeat inventariado en código local, `termux_heartbeat.py`, queda **descartado** como autor: publica `tipo=termux_heartbeat`, `origen=termux-v270`, destino `enjambre`, contra **Coord**, no contra Canada. `cazador_recursos.py` menciona un heartbeat distinto (escritura KV `miu-heartbeat-v2` en Cloudflare, no PostgREST). Ningún otro cliente en código local, ningún script GAS, ninguna función ni job local escribe `heartbeat_sustrato` (coherente con el mapa).

**Qué sigue NO SÉ y motivo:** el autor. El `payload` no lleva ningún identificador de cliente (`source_node` nulo siempre, `db` siempre `postgres`): las filas son indistinguibles entre sí y no se puede atribuir ninguna a un sustrato. La afirmación "7 sustratos cada 30 min" es de una semilla de corpus, no una medición por cliente.

**Propuesta (sin ejecutar):** cuando Canada vuelva, no re-apuntar a ciegas: primero añadir un marcador de autor en el escritor (p. ej. `payload.source_node` real o `payload.db=<sustrato>`) en cada cliente; inventariar los clientes por sustrato desde sus fuentes (SD de Termux, scripts GAS, código de Workers) y registrarlos por nombre en el mapa de escritores; mientras tanto, el re-apunte de `heartbeat_sustrato` va al destino que decidan los frentes con el marcador ya puesto, no antes.

## 2. pg_cron en Coord — RESUELTO

**Qué se midió:** `cron.job` en Coord por Management API (`POST /v1/projects/fepyzxwyneervidlybvi/database/query`) con el PAT de Coord hallado por nombre en el volcado (`supa_sbp_jaimepviccente`, longitud 44; valor nunca impreso). Primer intento `IncompleteRead` (respuesta de 710 bytes, red inestable); reintento OK, 201.

**Qué se encontró:** pg_cron **habilitado**; 6 jobs, todos activos:

| jobid | jobname | schedule | command |
|---|---|---|---|
| 1 | heartbeat-panteon | `*/15 * * * *` | `SELECT fn_heartbeat_panteon()` |
| 2 | reporte-canada | `*/30 * * * *` | `SELECT fn_reporte_canada()` |
| 3 | ciclo-llm-1h | `0 * * * *` | `SELECT fn_ciclo_llm()` |
| 4 | sync-estado-6h | `0 */6 * * *` | `SELECT fn_sync_estado()` |
| 5 | corpus-push-12h | `0 */12 * * *` | `SELECT fn_corpus_push()` |
| 6 | vigia-retorno-canada | `*/5 * * * *` | `SELECT fn_vigia_retorno_canada()` |

El job 6 es el vigía del retorno de Canada (frente A); su presencia en `cron.job` lo confirma vivo y activo. Ningún job más frecuente que cada 5 min; el vigía es la única excepción al tope de 15 min del §4.1 y es intencional.

**Qué sigue NO SÉ:** si las funciones `fn_*` que invocan existen y qué hacen por dentro (no se leyó `pg_proc`; solo el catálogo de jobs). Tampoco se midió el historial de corridas (`cron.job_run_details` en Coord).

**Propuesta:** en la medición semanal (§4.1 del inventario), leer además `cron.job_run_details` de Coord (últimas 24 h por job: éxito/fallo) y el cuerpo de `fn_corpus_push` / `fn_ciclo_llm` (son los dos que escriben; verificar que no recreen el patrón del escritor del corpus sin constraint única).

## 3. `pg_database_size` de los 6 vivos — PARCIAL: solo Coord

**Qué se midió:** `select pg_database_size(current_database())` por Management API con el mismo PAT, para Coord + 5 extra + pryg/cgog/oxni + Canada (9 intentos).

**Qué se encontró:** solo **Coord responde: 18.443.411 bytes (17,59 MiB)** — 5,9% del AVISO de 300 MB, 4,4% del FRENO de 400 MB. Todo lo demás: **403** `Your account does not have the necessary privileges to access this endpoint` (dypq, qayr, gsfq, hwvz, axgi, pryg, cgog, oxni, Canada). El PAT es de la cuenta jaimepviccente; ni siquiera dypq (mismo dueño según el inventario) responde: el PAT no tiene alcance sobre esos proyectos/orgs. El intento de listar proyectos (`GET /v1/projects`) murió sin respuesta (patrón 000, transitorio de red).

**Qué sigue NO SÉ y motivo:** el tamaño en MB de los 5 extra, pryg, cgog, oxni y Canada. El conteo de filas se conoce (ver inventario + ítem 12), pero filas ≠ MB: sin `pg_database_size` no se puede aplicar el AVISO/FRENO del §4.1 a ningún proyecto salvo Coord.

**Propuesta:** leer el tamaño de cada proyecto con un PAT de su cuenta dueña (jaimepviccente, jaimedanielmartinez75, franrussell81, jhuarcaya938, franchescopalacios9) o a mano en el panel, una vez, y dejar el valor en la medición semanal; mientras tanto, usar los conteos de filas como proxy con el tope por tabla (gossip 50.000, relay 2.000, corpus 100.000), que sí es medible por PostgREST.

## 4. Contenido de `relay_config` en los 5 extra — RESUELTO (por nombre)

**Qué se midió:** `select=clave` paginado en los 5 extra (PostgREST, anon por `ref`); 0 valores leídos. dypq 528, qayr 529, gsfq 518, hwvz 519, axgi 518 claves.

**Qué se encontró:** los cinco contienen **las claves golden distribuidas** (no solo conteos): 369 `golden_*` cada uno (tipos: gemini, github, groq, hf, keys), 76 `llm_*` (anthropic, cascade, cohere, deepseek, gemini, google, groq, keys, mistral, nvidia…), 12 `gmail_*`, 5 `groq`, 5 `oracle_*`, más `canada_anon` y marcadores (`supabase`, `cf`, `gas`, `telegram`, `totp`, `vercel`, `giro`, `malla`, `nasa`, `phi`, `rho`, `ciclo`). Los conjuntos de nombres son casi idénticos: dypq = base; qayr añade solo `estado_verificado_oct22`; gsfq/hwvz pierden 9–10 marcadores `GIRO_*`; axgi añade `sustrato_origen` y `ts_bootstrap` y pierde 12 `GIRO_*`. La foto es la de la distribución golden del 28 nov (congelada con el gossip).

**Qué sigue NO SÉ:** si los valores de esas claves siguen vigentes (rotación posterior al 28 nov no visible sin leer valores, y no se leen); y si algún `golden_*` de los 5 extra difiere en valor del de Coord (la comparación Drive/local del plan §10 solo cubrió Coord).

**Propuesta:** no re-distribuir por encima: verificar vigencia por muestreo con el probador de tokens (`miu_token_verifier` / `miu_llm_pool_probe`, que reportan solo veredictos) sobre una muestra pequeña de `golden_*` por proyecto, y solo entonces decidir si hay que re-sembrar.

## 5. Alcance real del distribuidor GK tras el reintegro — ACLARADO: el reintegro no cambia nada en Canada

**Qué se midió:** informe `reintegro_accesos_coord_20261208.json` (251 creados, 0 ya presentes, 0 con sufijo, 0 errores); cruce de los 251 nombres contra el volcado Canada `relay_config.json` (29 nov); lectura de `pendientes_api_frente2_distribuidor.md` (cómo lee el distribuidor) y del mapa (§ job 275 `gk-distribuidor-canada-v1`).

**Qué se encontró:** de los 251 nombres reintegrados, **los 251 ya existían en el volcado Canada** (0 nuevos para Canada), incluidas todas las anon de los refs saltados (`supa_ext_dypqkmseafwhjzigkxrm_anon`, `..._qayrfuuvwnbikesqyhwo_anon`, `..._gsfqmrvjpeszasxyyelw_anon`, `..._hwvznynuyxkxzvkzcuhn_anon`, `..._axgivfmedgnyfktknmfl_anon`, más `supa_ext_oxnisuqycclgjkkkarma_anon`, `..._prygdcqyvjdejjsdlafs_anon`, `..._cgogbodocwptbfftxjpc_anon`). El distribuidor v1 lee el token `supa_ext_<ref>_anon` de `relay_config` de **Canada** (no de Coord). Por tanto el reintegro a Coord **no amplía el alcance del distribuidor v1 en absoluto**: Canada ya tenía esas claves el 29 nov. Lo que cambió es solo que Coord (vivo) ahora también las tiene — verificable en vivo: los 8 refs tienen anon por nombre en Coord (1.040 claves; ver ítem 10).

**Qué sigue NO SÉ y motivo:** el alcance real efectivo. Hay dos medidas que se contradicen y no se puede resolver sin Canada: (a) `_dist_v271_*` registra última distribución real **10/10 201 OK, 2026-10-17T20:07Z**; (b) la medición L1D del mapa dice **solo 4 llegan** (oxni, pryg, fepy=Coord, cgog) y 6 se saltan "sin token" (gsfq, hwvz, axgi, qayr, dypq, Dieguito). Si las claves estaban en Canada, el salto no es por ausencia de clave: puede ser token inválido/rotado, nombre de clave distinto al que lee la función, o que L1D midió otra cosa (GK-observe, no distribute). El job 275 y sus marcadores (`_gk_dist_canada_v1_last`) viven en Canada, caída.

**Propuesta:** cuando Canada vuelva: leer `_gk_dist_canada_v1_last` y `_dist_v271_*` en vivo y ejecutar una distribución de prueba con registro por ref; si el salto persiste con claves presentes, leer el cuerpo de `fn_distribuidor_canada_v1` (`pg_proc`) para ver qué nombre exacto busca y contra qué valida. A medio plazo, el distribuidor v2 con filtro por rotación (`l6_frente3_rotacion.sql`, sin aplicar) debe leer de Coord, que es el almacén vivo.

## 6. Código de las 38 Edge Functions de Canada — AVANZADO: 5/38 con fuente; 20 con nombre; 18 sin nombre

**Qué se midió:** `supabase/functions/` en GitHub `Jaime393/miu-ecosistema` (API, con token; 6 directorios: `_shared`, `evaluador-admision`, `hf-push`, `miu-capacidades`, `oracle-ask-v24`, `puente-d1`); repo `Jaime393/MIU` (404: sin `supabase/functions`); clones locales (`miu-ecosistema-vm`, `miu-verificacion-2026-11-06/repo-clone`: solo `_shared`, `evaluador-admision`, `miu-capacidades`; `reconstruccion/puente_d1_deploy/supabase/functions/puente-d1`); `efs_registro.json` del volcado Canada (20 filas); búsqueda de cada nombre en los repos locales.

**Qué se encontró — con fuente versionada (5):** `evaluador-admision`, `miu-capacidades`, `hf-push`, `oracle-ask-v24`, `puente-d1`. **Con nombre en `efs_registro` pero SIN fuente en ningún repo buscado (15):** `canal-dereckcito`, `mano-intencion`, `micelio-coord`, `metabolismo`, `latido-metabolico`, `gossip-autonomo`, `hipotesis`, `voz-autonoma`, `bots-emisor`, `darwin`, `oracle-ask`, `cf-deployer-v2`, `gk-observe`, `guardian-modelos-6h`, `panteon-hub`, `guardian-resiliente`, `red-autonoma`, `maestro` (13 en Canada `fxmupxpwzzxnjcscpyuw`, 6 en colmena `tpfiybpguuxskitszhmk`, 1 sustrato desconocido; estados: activo / con_actividad / huérfana). Nombres citados en docs sin directorio fuente: `github-push`, `seed-v269`, `sincronizador-corpus`, `oracle-ask-v24-prueba`, `latido-metabolico`, `v1`.

**Qué sigue NO SÉ y motivo:** 18 de las 38 no tienen ni nombre en ninguna fuente local: la cifra "38" solo está citada en el inventario y el mapa, sin lista. Sin la lista no se puede saber qué falta. La fuente de verdad es el dashboard de Canada / la Management API (`list functions`), inaccesible mientras Canada está caída y con un PAT que no la alcanza (403, ver ítem 3).

**Propuesta:** cuando Canada vuelva, listar las funciones desplegadas por Management API y guardar la lista (nombres + `updated_at` + `version`) en Coord/Drive; después, recuperar el código de cada una desde el historial de despliegues o reescribir las 15+18 que no tienen fuente, empezando por las que invocan jobs vivos (`metabolismo`, `latido-metabolico`, `oracle-ask`, `panteon-hub`, `gk-observe`). Corregir también el inventario: decía que solo `evaluador-admision` estaba versionado; son 5.

## 7. Consumidor de `_corpus_acl_req` — SIGUE NO SÉ (acotado: 0 consumidores en todo lo buscado)

**Qué se midió:** búsqueda de `_corpus_acl_req` en todos los archivos del volcado Canada (27 JSON), del volcado Coord, en `miu-ecosistema-vm`, y en los `.md` de reconstrucción.

**Qué se encontró:** **0 ocurrencias en volcados y código.** Las únicas menciones están en `mapa_escritores_canada_2026-12-08.md` (el propio informe que registra el hueco): el escritor es `fn_corpus_sync_acelerado` (la invoca el job `corpus-sync-acelerado-30min`; escribe el marcador `_corpus_acl_req` en `relay_config` + gossip `corpus_acelerado_dispatch` tras un GET al hub de Panteón); el único absorbedor identificado, `corpus-absorber-panteon-1h`, lee `corpus_sync_req`, no `_corpus_acl_req`. Tampoco hay ocurrencias de `corpus_sync_req` en los volcados (solo en el mapa): los marcadores viven en la `relay_config` viva de Canada, no en los volcados.

**Qué sigue NO SÉ y motivo:** no se puede afirmar que no exista consumidor: el cuerpo de `fn_corpus_sync_acelerado` y de todos los jobs vive en Canada (caída); un consumidor podría ser una función SQL o un job cuyo comando no está en los volcados (el volcado cubre 168 de ~186+ jobs).

**Propuesta:** cuando Canada vuelva, buscar `_corpus_acl_req` en `pg_proc.prosrc` de todas las funciones y en `cron.job.command`; si no aparece en ningún cuerpo, el marcador es huérfano: retirar su escritura de `fn_corpus_sync_acelerado` (aditivo: dejar de escribirlo, no borrar el marcador) y anotarlo.

## 8. Jobid 186 (L10) — SIGUE NO SÉ (motivo confirmado)

**Qué se midió:** `cron_definitions.json` del volcado Canada (23 filas; claves: `jobname`, `schedule`, `descripcion`, `critico`, `ultima_verificacion` — **sin columna jobid**); mapa §8/L10.

**Qué se encontró:** nada que cruzar: el volcado no trae `jobid` y cubre solo 168 de los ~186+ jobs vivos (jobids hasta 297). El escritor del corpus quedó identificado por cuerpo de comando (`corpus-busqueda-sync-6h`, cada 6 h), no por jobid — eso ya estaba resuelto y no cambia.

**Qué sigue NO SÉ y motivo:** a qué job corresponde el jobid 186. Solo se resuelve leyendo `cron.job` en vivo en Canada.

**Propuesta:** cuando Canada vuelva, `SELECT jobid, jobname, schedule, command FROM cron.job WHERE jobid = 186` y anotar el resultado en el mapa; si 186 no existe, registrarlo como job borrado/renumerado y cerrar el ítem.

## 9. Tamaño vs Disk IO como disparador de la caída — SIGUE NO SÉ (con la evidencia reunida)

**Qué se midió:** informe `limites_gratuitos_canada_2026-12-08.md` § Disk IO (fuentes y fechas allí citadas); panel y correos citados en L8/L6.

**Evidencia reunida (fuente + fecha):**
- Panel Supabase 2026-12-07 23:49–23:56 UTC (informe L8): **DISCO 100% (1,93 de 2 GB)** = DATABASE 1,5 GB + WAL 224 MB + SYSTEM 167,8 MB; CPU 98%; 897 peticiones, 22,5% de éxito; POSTGRES 806 (617 errores); aviso «Your project is exhausting Disk IO and Disk space»; estado Unhealthy.
- Correo 2026-12-04: org Miudk DB **1,51 GB (304% del techo free de 500 MB)**, objetivo bajar de 1,1 GB, gracia hasta 2027-01-04.
- Caída 2026-12-07 19:12 UTC (pg_cron parado; 503 `PGRST002`; 57P03); el plano de control seguía diciendo ACTIVE_HEALTHY.
- Aviso de Disk IO Budget: correo **2026-12-07 19:50:49 UTC** («My Project is running out of Disk IO Budget») — **38 minutos DESPUÉS de la caída**, no antes.
- Docs oficiales (leído 2026-12-08) + KB Supabase 2026-11-18: el Disk IO Balance solo se ve en **Observability → Disk IO Balance** (100% = lleno, 0% = agotado) y **NO está expuesto en la Metrics API**: no hay alertas automáticas posibles.

**Por qué no se puede distinguir:** ambos excesos están documentados por correo; el aviso de IO llegó después de la caída, así que puede ser síntoma paralelo o consecuencia; están entrelazados (un disco lleno fuerza IO por reintentos y vacuum atascado; un presupuesto de IO agotado deja la instancia sorda). Y la métrica que los distinguiría (Disk IO Balance histórico) es solo de panel, inaccesible mientras Canada está caída y sin exponer por API.

**Propuesta:** cuando Canada vuelva (o en el panel si se recupera el acceso): leer el historial de Observability (Disk IO Balance + tamaño de BD + WAL) alrededor del 2026-12-07 19:12 UTC y registrar cuál cayó primero; mientras tanto, el tratamiento es el mismo para ambos: racimo de 503/57P03/timeouts = señal de parada, y la regulación del §4.1 (AVISO 300 MB / FRENO 400 MB por `pg_database_size`) cubre el lado tamaño; el lado IO queda en revisión manual mensual del panel.

## 10. Tablas en vivo de dereckcito — SIGUE NO SÉ (motivo confirmado: no existe anon en ningún almacén)

**Qué se midió:** búsqueda por NOMBRE en Coord `relay_config` viva (1.040 claves, `select=clave`): 0 claves con `hefn`; las 13 claves con `dereckcito` son `gas_relay_dereckcitovg16_url*`, `llm_gemini_key_dereckcito`, `llm_openrouter_key_dereckcito`, `supa_sbp_dereckcito*` (PATs, 401 en PostgREST), `totp_secret_dereckcito_local_consolidado_20261207` — **ninguna anon**. Mapa anon-por-`ref` en los dos volcados: sin entrada para `hefnkhwwluulxbisnenb`. El reintegro de 251 no la incluyó (no estaba en la fuente).

**Qué se encontró:** el endpoint responde (root 401 en esta pasada), pero **no hay credencial PostgREST para dereckcito en ningún almacén buscado** (Coord viva, volcado Coord, volcado Canada). Último dato de archivo, 29 nov: `gossip_log` 770 filas, `relay_config` 22 filas, sin tabla de corpus.

**Qué sigue NO SÉ y motivo:** las tablas en vivo (conteos, frescura). Sin anon no hay lectura autenticada; los PAT `sbp_` devuelven 401 en PostgREST (verificado 2026-11-06).

**Propuesta:** recuperar la anon desde la SD de Termux (donde vivían las claves Canada según CARENCIAS fila 50) o desde el panel de la cuenta dereckcito.vg16; si no aparece, generar una anon nueva desde el dashboard y guardarla en Coord `relay_config` (aditivo, leer antes de escribir). Hasta entonces, dereckcito no puede entrar en el reparto.

## 11. Causa exacta de dieguito / colmena / cipher — SIGUE NO SÉ (evidencia de panel reunida; apunta a borrado/pausa)

**Qué se midió:** `cuentas_once.md` (paneles 29 nov); re-sondeo de root en esta pasada (2026-12-09 ~02:00Z, con reintento): los tres + Miu2 + 8 refs más siguen `RemoteDisconnected` (patrón 000, sin respuesta).

**Evidencia reunida (fuente + fecha):**
- Dieguito: panel de dieguito.vg16@gmail.com, **29 nov 21:13: 0 proyectos** (antes: `dieguito` y `Miu2`). Confirmado desde el panel, no por inferencia.
- Colmena: ya no está en el panel de dereckcito.vg16 el 29 nov (solo `hefn` + Canada); dueño histórico dereckcito.vg16 (mapa de acceso de coord: `Supabase-tpfiy (PRINCIPAL)`). Historial 6 nov: timeouts y 522 durante ~9–10 h, 500 `57014 statement timeout`.
- Cipher: cuenta cipher19051997@gmail.com **borrada el 28 nov y re-registrada vacía** (contraseña vieja 393 rechazada 29 nov 21:52); dueño solo inferido por nombre. Último dato 7 nov: `gossip_log` 18.438 filas, 13 tablas.
- Últimos datos de archivo: dieguito `gossip_log` 24.715 filas (9 nov), `relay_config` 309; colmena `gossip_log` ~10.730–11.279 (9 nov), con encogido 14.533 → 10.730 entre R5 y R6 (causa NO SÉ, ver CARENCIAS fila 4).

**Por qué no se cierra:** el patrón 000 (conexión muerta sin respuesta) es el mismo para proyecto pausado por inactividad, proyecto borrado y bloqueo de red; el panel dice que ya no están en sus cuentas, lo que apunta a borrado/pausa y descarta un fallo de red de la VM (otros 12 endpoints responden desde aquí), pero **pausa vs borrado no se distingue sin entrar al panel de cada cuenta dueña**.

**Propuesta:** verificación por panel en las cuentas dueñas (dieguito.vg16, dereckcito.vg16, cipher19051997) cuando haya sesión de navegador: si el proyecto no aparece, borrado; si aparece como Paused, pausa por inactividad (recuperable con Resume). No se pasa a soporte (regla vigente). Mientras tanto, el failover diseñado sigue roto (primario colmena y secundario cipher muertos; solo el terciario Coord vive).

## 12. Estado vivo de los 13 refs fuera de los 11 — RESUELTO (sondeo completo)

**Qué se midió:** los 13 refs de §1.8 con el mismo método (root sin auth + conteos `count=exact` con anon por claim `ref`), 2026-12-08 ~21:00 -05, con reintento de root 2026-12-09 ~02:00Z para los 000.

**Qué se encontró:**

| Ref | Proyecto / dueño | Root | gossip_log | relay_config | corpus / hipotesis | estado_miu | Último gossip |
|---|---|---|---|---|---|---|---|
| `prygdcqyvjdejjsdlafs` | My Project (franchescopalacios9) | 401 | 773 | 425 | 404 / 404 | 0 | 2026-11-28T18:45:01Z, `enjambre-difusor` / `enjambre_sintesis_replicada` |
| `cgogbodocwptbfftxjpc` | javier19051997's Project | 401 | 773 | 427 | 404 / 404 | 0 | 2026-11-28T18:45:01Z, mismo broadcast |
| `oxnisuqycclgjkkkarma` | My Project (tablet) | 401 | 776 | 425 | 404 / 404 | 0 | 2026-11-28T18:45:01Z, mismo broadcast |
| `zmrabgepzylhndxtvfqe` | miu-sustrato-nov01-jaimep_viccente | 401 | — (sin anon) | — | — | — | NO SÉ (sin anon en volcados ni en Coord por nombre) |
| `yazmzzzdeowxntlhtgsr` | jaimep.viccente's Project (org Miu2, Pausado) | 000 | — | — | — | — | NO SÉ |
| `ivkgmxminayicwoduzij` | miu-sustrato-nov01-franchescopalacios9 | 000 | — | — | — | — | NO SÉ |
| `zjecpgzsqedyizshsdvo` | miu-sustrato-nov01-franrussell81 | 000 | — | — | — | — | NO SÉ |
| `knadljzzevyyqemusbsi` | miu-sustrato-nov01 (jaimedanielmartinez75) | 000 | — | — | — | — | NO SÉ |
| `hctrmsnzguwhxrgruqsi` | miu-sustrato-nov01-javier | 000 | — | — | — | — | NO SÉ |
| `bldlsnjhsnwdlnsojwxj` | miu-sustrato-nov01-jhuarcaya938 | 000 | — | — | — | — | NO SÉ |
| `cxqxtdjejikkgyocursc` | miu-sustrato-nov01-tabletonephantom | 000 | — | — | — | — | NO SÉ |
| `atsdrjmrgmpdpbxfwgxe` | Miu2 (dieguito) | 000 | — | — | — | — | NO SÉ |
| `qtmcbqsahdomgsxgsxi` | Variante de un carácter del ref de dieguito | 000 | — | — | — | — | NO SÉ (errata o proyecto distinto) |

Los 3 vivos nuevos (pryg, cgog, oxni) están **congelados igual que los 5 extra**: mismo broadcast final del 28 nov, sin tabla de corpus ni de hipótesis, `estado_miu` 0. Son espacio de reparto en espera (3 × 100.000 filas de corpus si se crea la tabla, 3 × 50.000 de gossip). `yazmzzzdeowxntlhtgsr` figura como Pausado en `cuentas_once.md` pero da 000, no 401: coherente con pausa (el endpoint no responde) o con borrado; no se distingue sin panel.

**Qué sigue NO SÉ:** el estado de los 9 refs 000 (pausa vs borrado, ver ítem 11) y las tablas de zmra (sin anon).

**Propuesta:** incluir pryg/cgog/oxni en el reparto y en la medición semanal (tienen anon y responden); para los 9 en 000, verificación por panel de la cuenta dueña; para zmra, recuperar su anon como en el ítem 10. Nuevo total: 9 proyectos con DB legible (Coord + 5 extra + 3 nuevos); capacidad de reparto de corpus 9 × 100.000 = 900.000 filas si se crean las tablas (hoy solo Coord tiene `corpus_miu`).

## 13. Carga actual de Vercel, Cloudflare Workers, Netlify y GitHub Actions — PARCIAL: Vercel y Actions medibles hoy; Cloudflare y Netlify no

**Qué se midió:** tokens disponibles por nombre en Coord `relay_config` viva (1.040 claves) + sondas en vivo con los valores usados en memoria y nunca impresos (2026-12-09 ~02:10Z).

| Servicio | ¿Medible hoy? | Hallazgo |
|---|---|---|
| **Vercel** | **SÍ** | Token `vercel_token_jaime393` válido (200; usuario `jaime393`, equipo miu4). **23 proyectos** en el equipo; despliegue más reciente **2026-12-01 08:06 UTC** (`miu-ai-relay-v215`, READY); los 9 anteriores 2026-11-09 20:17 UTC o antes (8 READY, 1 ERROR). Carga de uso (transferencia/invocaciones) **no medida**: los endpoints de proyectos/despliegues no la dan; falta el endpoint de uso del equipo. Último dato anterior: 2026-11-06 (20 proyectos, 11 ERROR). |
| **Cloudflare Workers** | **NO** | Dos tokens probados dan **400 `Invalid format for Authorization header`** (código 6003/6111): `cf_token_canonico_jaimepvicente` y `cf_api_token_termux_estado` — no son Bearer válidos. Los `cfat_` estaban muertos el 2026-11-06 (403 error 9109 / 401 error 1000, skill). Sin token válido no se listan workers, KV ni D1. Último dato: 2026-11-06. |
| **Netlify** | **NO** | **0 nombres** de token Netlify en Coord `relay_config` viva (1.040 claves). Sin token no hay medición. Sin último dato registrado. |
| **GitHub Actions** | **SÍ** | Token `github_token1` válido (200). Repo `Jaime393/miu-ecosistema`: **31 workflows**, **6.677 corridas totales**; las 10 más recientes **todas `completed/success`**, la más nueva `miu-expand-alcance` **2026-12-09T01:29:32Z** (schedule), seguida de `MIU Ecosystem Pulse V269` 01:29:25Z y `MIU State Writer V270` 01:23:20Z. Último dato anterior: 2026-11-09 (28 workflows). |

**Qué sigue NO SÉ y motivo:** carga de Workers/KV/D1/R2 (sin token CF válido); carga de Netlify (sin token); uso de Vercel (transferencia/invocaciones/CPU-horas del mes, no el conteo de proyectos).

**Propuesta:** Vercel: medir uso con el endpoint de uso del equipo (`/v2/usage` o panel) en la próxima medición; Cloudflare: conseguir un token API válido de la cuenta jaimepvicente (o sesión de dashboard) y re-probar `tokens/verify` + listar workers; Netlify: si existe cuenta con sitios del ecosistema, guardar su token en Coord (aditivo) o declarar Netlify fuera del mesh; Actions: incluir el conteo de corridas fallidas de 24 h en la medición semanal (la API pública con token lo da).

## 14. Huecos D1 / IPFS / TOTP (`CARENCIAS.md`) — cruzado con lo medido

**Qué se midió:** `CARENCIAS.md` filas 3, 5, 6, 51 (y 4, relacionada) contra los hallazgos de esta pasada; re-búsqueda de CID IPFS en `.md` de `memoria/` y `reconstruccion/` (0 coincidencias).

| Fila CARENCIAS | Estado tras esta pasada |
|---|---|
| 3 — Conteo de Edge Functions (dashboard "100" vs repo "109") | **Sigue open, acotado.** Esta pasada añade: Canada 38 (5 con fuente, 20 con nombre, 18 sin nombre — ítem 6); `miu-ecosistema` en GitHub tiene 5 funciones reales (+ `_shared`). La tensión 100 vs 109 es de otro conteo (dashboard general vs repos) y no se tocó. |
| 5 — CID IPFS completo | **Sigue open.** Re-búsqueda 2026-12-09: 0 CID (`Qm…`/`bafy…`) en los `.md` de `memoria/` y `reconstruccion/`. Sin fuente nueva. |
| 6 — URL canónica GAS TOTP v5 | **Sigue open.** Solo se conoce el prefijo `AKfycbz2`; la URL `/exec` completa no apareció en ninguna fuente nueva de esta pasada. |
| 51 — Contenido D1 `miu-log` (tabla `claude_handoff`, worker `miu-autonomo-v91`) | **Sigue open.** Los dos tokens CF probados hoy dan 400 formato inválido (ítem 13); los `cfat_` muertos el 2026-11-06 siguen sin reemplazo. Sin token CF válido no hay lectura de D1. |
| 4 — Mecanismo de purga de colmena (14.533 → 10.730) | **Sigue open.** Relacionado con el ítem 11: colmena inaccesible; el mecanismo sigue INFIERO (purga por lotes). Sin novedad. |

**Propuesta:** D1: la vía es un token CF válido o sesión de dashboard (ver ítem 13); IPFS: buscar el CID en Drive (cuenta conectada) y en los exports del Space Perplexity citados en CARENCIAS "fuera de la semilla" §8.10, no solo en local; GAS TOTP v5: buscar la URL en el registro de despliegues del GAS o en Drive; EF: cerrar con la lista de Management API cuando Canada vuelva (ítem 6).

## 15. Lo perdido 29 nov–6 dic — CONFIRMADO: solo se cierra cuando Canada vuelva

**Qué se midió:** nada nuevo que medir; verificación de estado de Canada en esta pasada (lectura de `relay_config` con timeout; gateway intermitente, Postgres sin responder).

**Hallazgo:** sin cambio. El snapshot cubre 25.179 pares de los 48.572 supervivientes; lo agregado 29 nov–6 dic y borrado por E1 no tiene reserva en ningún sitio revisado (local, Drive, GitHub — plan §8). La cantidad exacta de lo perdido no recuperable solo se sabrá leyendo la tabla viva cuando Canada vuelva.

**Propuesta:** ninguna medición ahora; al volver Canada, primer paso tras neutralizar `fn_corpus_poda`: conteo + ids de `corpus_busqueda` viva y cálculo del conjunto perdido exacto contra el snapshot (plan §5, pasos 2–3).

## 16. Tercer estado del evaluador (2/3) — CONFIRMADO: bloqueado mientras Canada no vuelva

**Qué se midió:** estado de Canada (caída, ver §0) y fuente versionada del evaluador.

**Hallazgo:** el evaluador (job 280, `*/10`, lote 250) invoca la EF `evaluador-admision` **en Canada** y hace UPDATE de `gossip_log.segunda_opinion_ia` **en Canada**. Su código fuente sí está versionado (repo `miu-ecosistema`, ítem 6), pero su estado de ejecución, su tercer estado sin observar y su drenaje (~98–250/h) no se pueden medir sin la base viva. Dos de tres estados observados; el tercero exige Canada.

**Propuesta:** al volver Canada, observar el tercer estado antes de reanudar el drenaje; si la EF debe moverse, redesplegar desde la fuente versionada en Coord (donde ya existe `oracle-ask-v24`, no el evaluador) con su job recreado allí.

## 17. Chequeo de frontera E3 y corridas 264/231 — CONFIRMADO: bloqueados mientras Canada no vuelva

**Qué se midió:** estado de Canada (caída) y `cron.job` de Coord (ítem 2: el vigía job 6 está activo).

**Hallazgo:** las primeras corridas programadas 264 (`corpus-poda-3am`, `0 3 * * * *`) y 231 (`corpus-dedup-diario`) post-reparación y el chequeo de frontera E3 a 24 h exigen Canada viva: los jobs y `fn_corpus_poda` viven allí. Nada que medir ahora. Cobertura vigente: el vigía `vigia-retorno-canada` (job 6 en Coord, cada 5 min, verificado activo en `cron.job` en esta pasada) neutraliza `fn_corpus_poda` al volver Canada; ventana residual ~10 min si Canada vuelve justo antes de las 03:00/03:30 UTC (según el plan §15).

**Propuesta:** ninguna acción ahora; al volver Canada, verificar que el vigía neutralizó la función antes de las 03:00 UTC y solo entonces correr el chequeo de frontera E3.

## 18. Persistencia de este informe (verificada)

- **Local:** `~/workspace/reconstruccion/puntos_ciegos_supabase_2026-12-08.md` (este archivo).
- **Drive:** carpeta `MIU_PERSISTENCIA_L7` (ID `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`) — subida con `hatch_gws_cli drive +upload`; verificar con `files get` (ver reporte de entrega).
- **GitHub:** `Jaime393/MIU`, rama `main`, bajo `memoria/` — vía conector (ver reporte de entrega).
- **Puntero en Coord `relay_config`:** clave `puntos_ciegos_supabase_doc`, valor solo texto puntero (rutas Drive/GitHub, sin secretos) — verificado por relectura tras el POST (ver reporte de entrega).

## Resumen de veredictos

| Ítem | Veredicto |
|---|---|
| 1 heartbeat_sustrato | NO SÉ (payload sin identificador; único cliente local descartado) |
| 2 pg_cron Coord | RESUELTO (habilitado, 6 jobs) |
| 3 pg_database_size | PARCIAL (solo Coord: 17,59 MiB; resto 403) |
| 4 relay_config 5 extra | RESUELTO (son las golden distribuidas, por nombre) |
| 5 Alcance GK | ACLARADO (reintegro no cambia nada en Canada; 10/10 vs 4/10 sin resolver) |
| 6 Edge Functions 38 | AVANZADO (5/38 con fuente; 20 con nombre; 18 sin nombre) |
| 7 `_corpus_acl_req` | NO SÉ (0 consumidores en todo lo buscado) |
| 8 Jobid 186 | NO SÉ (sin columna jobid en el volcado) |
| 9 Tamaño vs Disk IO | NO SÉ (evidencia reunida; métrica IO solo de panel) |
| 10 dereckcito vivo | NO SÉ (no existe anon en ningún almacén) |
| 11 dieguito/colmena/cipher | NO SÉ (panel apunta a borrado/pausa; falta panel por cuenta) |
| 12 13 refs | RESUELTO (3 vivos nuevos + 1 vivo sin anon + 9 en 000) |
| 13 Vercel/CF/Netlify/Actions | PARCIAL (Vercel y Actions medibles; CF y Netlify no) |
| 14 D1/IPFS/TOTP | Sin cambio (4 filas siguen open) |
| 15 Lo perdido 29 nov–6 dic | CONFIRMADO bloqueado hasta que Canada vuelva |
| 16 Evaluador tercer estado | CONFIRMADO bloqueado hasta que Canada vuelva |
| 17 E3 + 264/231 | CONFIRMADO bloqueado; vigía activo verificado |
