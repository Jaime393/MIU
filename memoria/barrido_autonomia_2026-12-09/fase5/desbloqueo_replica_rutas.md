# Desbloqueo de la réplica viva de `relay_config` — 4 rutas, sin elegir

- **Fase:** 5 del barrido MIU. Agente de desbloqueo de la réplica.
- **Fecha de verificación en vivo:** 2026-12-10 ~01:06–01:15 UTC (2026-12-09 20:06–20:15 -05).
- **Método de verificación:** solo lectura. Skill `~/workspace/custom-skills/miu_api_direct/SKILL.md` leída antes de actuar. Método V3 (fase 2/3): anon de Coord desde volcado local → PAT por PostgREST (fila `supa_sbp_jaimepviccente`) → Management API solo con `SELECT`. Dry-run por md5 desde la VM (valores solo en memoria del proceso). Sondas: `/tmp/fase5_verif_2026-12-10.json`, `/tmp/fase5_verif2_2026-12-10.json` (scripts en `/tmp/fase5_verif.py`, `/tmp/fase5_verif2.py`).
- **Base leída:** `../fase4/informe_ejecucion_fase4_2026-12-09.md`, `../fase4/lista_decisiones_fase4.md` (ítem A-2), `../fase3/ejec_replica_relay_2026-12-09.md`, `../fase2/replica_relay_config.sql` (376 l.), `../fase3/replica_relay_config.yml` + `../fase3/replica_relay_config.py` (180 l.).
- **Límites respetados:** solo lectura y redacción. Cero pago, cero Pro, cero soporte, cero rotación de claves. Ningún valor de clave, token ni JWT en este informe: solo nombres, conteos, códigos HTTP y fechas. Niveles SÉ / INFIERO / CONJETURO / NO SÉ.
- **No se eligió ninguna ruta.** La elección es de Jardinero. No se ejecutó la aplicación, no se programó ningún job, no se resolvió ningún conflicto, ningún sufijo se creó.

## 0. Estado verificado en vivo hoy (SÉ, salvo indicación)

| # | Hecho | Valor hoy | Antes |
|---|---|---|---|
| 1 | `statement_timeout` en Coord | **`120000` ms, origen `configuration file`** (Management API, HTTP 201, 2026-12-10 ~01:07 UTC) | Idéntico (fase 3, 2026-12-09 ~18:41 UTC). El límite sigue exacto. |
| 2 | DDL de la réplica en Coord | 2 tablas `replica_*`, 3 funciones `fn_replica*`, `replica_conflictos` 0 filas, `replica_exclusiones` 7 filas | Idéntico (fase 3). Nada se movió. |
| 3 | Exclusiones (7) | `golden_keys_estado_oct24`, `llm_gemini_estado`, `llm_keys_vivas_oct19`, `llm_pool_union_v1`, `llm_pool_union_v2`, `llm_vercel_key17_estado`, `reemplazo_llm_vercel_key17` | Idénticas. |
| 4 | Extensiones | pg_cron 1.6.4, pg_net 0.20.4 | Idénticas. |
| 5 | Jobs pg_cron en Coord | **12 jobs activos** (lista en §7). La réplica sería el **job 13**, no el 10. | Fase 3 decía job 10 (entonces había 9 + 2 en camino). Hoy hay 12. |
| 6 | Horario `0 */6 * * *` | **Ya ocupado por DOS jobs: job 4 `sync-estado-6h` y job 12 `corpus-sync-v2-6h`** | Fase 3 solo registraba la colisión con el job 4. Hoy hay una segunda colisión. |
| 7 | Coord `relay_config` | **1.126 filas** (Content-Range `0-0/1126`, PostgREST 200) | 1.069 el 2026-12-09 18:49 UTC; 1.117 en fase 4. Sigue creciendo. |
| 8 | Destinos | pryg 425, cgog 427, oxni 425 (PostgREST 200, anons `supa_ext_*_anon` 3/3 vivos) | Sin cambio desde el 7 dic 19:06Z. |
| 9 | Dry-run por md5 hoy | **Por destino: 714 nuevos / 363 iguales / 15 conflictos** (alcance 1.092 = 1.126 − 27 `_ *` − 7 exclusiones). Mismos 15 nombres en los 3 destinos. | 673/337/15 el 9 dic 18:32; 683/337/15 el 9 dic 18:49. El volumen crece con Coord. |
| 10 | Primera aplicación hoy | **2.142 escrituras bulk + 45 sufijos = 2.187 escrituras** (714×3 + 15×3). Tras aplicar: pryg 1.154, cgog 1.156, oxni 1.154 filas (por debajo del tope 2.000). | 2.019 + 45 = 2.064 el 9 dic. |
| 11 | Marcador `_replica_coord_last` | No existe (0 ocurrencias en el volcado vivo). Ninguna corrida no-dry-run ha ocurrido. | Igual que en fase 3. |
| 12 | pg_net últimas 2 h | 49 respuestas: **9×200, 33 sin respuesta (`status_code` NULL), 7 con otro código**. Últimas filas: timeouts de 5.000/10.000 ms y `Couldn't resolve host name` (00:40–01:05 UTC). Cola `net.http_request_queue` vacía (0). | Fase 3 midió lag 11–31 s por operación (11–31 s en intentos 1–2; >120 s en intentos 3–5). Hoy el worker sigue vivo pero con alta tasa de fallo reciente. |
| 13 | Job 10 (distribuidor v2) | Última corrida **2026-12-10 00:30:00 UTC, `succeeded`, 0,14 s**. Primera corrida tras fase 3 (prevista F-1, 10 dic 00:30 UTC). | — |
| 14 | Job 12 (corpus-sync-v2-6h) | Última corrida 2026-12-10 00:00:00 UTC, `succeeded`, 0,29 s. | Nuevo desde fase 3. |
| 15 | Gossip Coord | Última fila id 9658, `oracle_v24`, 2026-12-10T01:07:26Z. Coord vivo y escribiendo. | — |

### 0.1 El bloqueo, re-verificado (SÉ)

Una corrida completa necesita **51 operaciones pg_net** (3 GET + 3 bulk POST + 45 POST de sufijo) con lag de 11–31 s por operación, a veces >120 s, frente a `statement_timeout = 120000 ms` en todas las sesiones incluido pg_cron. Cinco intentos murieron ~121 s con `57014` (fase 3 §4). Nada de eso cambió hoy: el límite sigue en 120.000 ms desde fichero de configuración, el DDL sigue intacto, y el volumen a aplicar creció de 2.064 a 2.187 escrituras.

**Matiz nuevo de hoy (SÉ):** la tasa de fallo reciente de pg_net es alta (33/49 sin respuesta en 2 h). Los destinos de esas peticiones fallidas son NO SÉ — `net._http_response` no guarda la URL pedida en las columnas leídas, y esas filas pertenecen probablemente a otros jobs (vigía de Canada y demás), no a la réplica. No se afirma que el lag de la réplica haya empeorado; se afirma que el worker que la réplica necesita está hoy fallando mucho en otro tráfico. Las rutas (a) y (b), que dependen de pg_net, heredan ese estado; las rutas (c) y (d) no usan pg_net.

**Matiz nuevo de hoy (SÉ):** ni siquiera la división por destino basta por sí sola. Los intentos 4–6 de fase 3 fueron dry-runs SQL **por destino** (`fn('pryg'/'cgog'/'oxni', true)`) y murieron igual a ~121 s en el **primer GET** de cada destino. Un solo GET puede tardar >120 s. Cualquier ruta SQL debe contar con que una sola operación pg_net puede agotar el presupuesto entero.

## 1. Ruta (a) — `set_config('statement_timeout','0',false)` en la sesión del job

### Qué cambia exactamente
Nada en el fichero de configuración, nada en la función, nada en el DDL. Solo la sesión que ejecuta el job deja de tener límite: el job pasaría de `SELECT public.fn_replica_relay_config(NULL, false)` a una envoltura que primero anula el límite en su propia sesión y luego llama a la función. `set_config('statement_timeout','0',false)` — tercer argumento `false` = ámbito de sesión, no de transacción — es el mecanismo estándar de Postgres para esto; el valor `0` significa sin límite. El límite de plataforma seguiría vigente para todas las demás sesiones; solo la sesión del job quedaría sin él, solo durante esa corrida.

### Pasos concretos
1. Probar la envoltura en dry-run, sin programar nada: ejecutar en una sesión Management API la llamada envuelta con `p_dry_run=true` y medir cuánto tarda en completar (INFIERO que hacen falta 10–30 min; el dry-run SQL completo nunca llegó a terminar, así que el tiempo real es NO SÉ hasta que una corrida lo mida).
2. Decidir la forma exacta de la envoltura. NO SÉ si `cron.schedule` acepta un comando con varias sentencias separadas por `;` — pg_cron ejecuta el comando como una sola sentencia en muchos despliegues. La forma segura es una función envoltorio en Coord, p. ej. `fn_replica_job()` que hace `PERFORM set_config('statement_timeout','0',false); PERFORM public.fn_replica_relay_config(NULL,false);`, y programar el job contra ella. Esa función envoltorio es código nuevo en vivo y habría que crearla por Management API (mismo método V3 que el DDL de fase 3).
3. Programar el job (sería el **job 13**, no el 10) con un horario que no colisione: `0 */6` está ocupado por los jobs 4 y 12; `30 */6` lo ocupa el job 10. Candidato a verificar en el momento: `15 */6` o `45 */6` (hoy libres, SÉ por la lista de §7 — verificar de nuevo al programar, porque los jobs cambian).
4. Primera corrida con `p_dry_run=false` observada: leer `cron.job_run_details` (status, duración) y el marcador `_replica_coord_last`.

### Coste
Gratis. Cero pago, cero Pro. El coste es de riesgo, no de dinero: se anula el único guardarraíl de duración de la plataforma en esa sesión.

### Riesgos
- **Sesión sin límite, sin red de seguridad.** Si pg_net se cuelga, el bucle de espera de los ayudantes (120 iteraciones × 1 s por operación, parche D-1) puede alargar una corrida a decenas de minutos; en el peor caso teórico (51 operaciones × 120 s de espera) ~100 min. Durante ese tiempo la transacción mantiene snapshot y puede frenar el vacuum y el crecimiento de Coord.
- **Solapamiento.** pg_cron no impide que dos corridas del mismo job se solapen si una dura más que la cadencia. Con cadencia 6 h y duración esperada 10–30 min el riesgo es bajo, pero una corrida atascada + la siguiente a las 6 h escribirían a la vez. Los sufijos llevan fecha (`__coord_YYYYMMDD`), así que una segunda corrida el mismo día reescribiría los mismos nombres con `merge-duplicates` (INFIERO idempotente por nombre; no verificado en vivo).
- **El límite existe por algo.** Es un límite de plataforma del tier gratuito, no un capricho del borrador. Anularlo en una sesión es la única ruta que toca un límite de plataforma en vivo — por eso necesita su palabra de forma específica, no solo como "desbloqueo de la réplica".
- **El fallo de pg_net de hoy (§0.1) no lo arregla esta ruta.** Con timeout 0 la función ya no muere a los 121 s, pero cada operación fallida de pg_net sigue contando como fallo de destino y la corrida puede terminar con `fallos>0` y estado parcial.

### Qué se rompe si falla
- Si muere a mitad (error de red, caída de un destino, cancelación manual): estado parcial — bulk de un destino aplicado, sufijos a medias, sin marcador `_replica_coord_last`. La función es idempotente y un reintento retomaría (los ya aplicados pasan a "iguales"), pero el estado parcial queda hasta el reintento.
- Si la sesión se cuelga sin morir: un backend ocupado indefinidamente, a matar a mano (`pg_terminate_backend` por Management API o panel). No hay timeout que lo mate solo.
- No se rompe nada fuera de la réplica: la envoltura no toca otras funciones ni otros jobs.

### Qué verificación probaría que funcionó
1. `cron.job_run_details` del job 13: `status=succeeded` con duración medida (el tiempo real de una corrida completa, hoy NO SÉ).
2. Marcador `_replica_coord_last` en `relay_config` de Coord con conteos `nuevos=2142|iguales=1089|conflictos=45|fallos=0` (iguales 1.089 = 363×3; los conteos exactos dependen del crecimiento de Coord entre hoy y la aplicación).
3. `replica_conflictos`: 45 filas, `resuelto=false`.
4. Conteos de destino por PostgREST: pryg 1.154, cgog 1.156, oxni 1.154 (o los valores que correspondan al crecimiento de Coord en ese momento).
5. Dry-run posterior (`fn(NULL, true)`): 0 nuevos por destino, 1.077 iguales, 15 conflictos (1.077 = 1.092 − 15).

## 2. Ruta (b) — Reestructurar la función en llamadas de <2 min por fase/destino

### Qué cambia exactamente
La función actual es monolítica: un bucle por destino que hace GET + bulk + 15 sufijos en una sola transacción, con una tabla temporal `ON COMMIT DROP` que muere al final. Reestructurarla significa convertirla en una máquina de estados persistente: una tabla de staging permanente (p. ej. `replica_mirror`, con destino, clave, valor, hash, estado) y funciones pequeñas, cada una con una sola operación pg_net o un puñado, cada una por debajo de 2 min, encadenadas por un cursor durable.

Conteo honesto de pasos (SÉ, por la estructura de la función en `replica_relay_config.sql` l. 176–376):
- 3 pasos GET (uno por destino, 1 operación pg_net cada uno) — pero un solo GET ya mató 3 intentos a ~121 s (§0.1), así que ni el paso GET es seguro por sí solo: el bucle de espera (120×1 s) puede consumir el presupuesto entero. El paso GET necesitaría espera más corta (p. ej. 20×1 s) y reintento en el siguiente disparo.
- 3 pasos bulk POST (uno por destino, 1 operación cada uno).
- 15 pasos de sufijo por destino = 45 pasos (1 operación cada uno), o agrupados de 3 en 3 = 15 pasos; 15 sufijos seguidos en un destino son hasta ~8 min a 31 s por operación, así que no caben en un solo paso.
- 1 paso marcador final.
- Total: del orden de **22 pasos** (3 GET + 3 bulk + 15 sufijos agrupados + 1 marcador), cada uno disparado por separado.

Encadenamiento: o 22 jobs pg_cron (la numeración se dispara y cada job es un punto de fallo), o un solo job "paso a paso" que en cada disparo ejecuta el siguiente paso pendiente según el cursor (p. ej. cada 15 min: 22 pasos ≈ 5,5 h por réplica completa, más lento que la cadencia 6 h propuesta — ajustado), o un driver externo. El diseño del encadenamiento no existe todavía: es trabajo de redacción nuevo, no un ajuste menor.

### Pasos concretos
1. Redactar el nuevo diseño: tabla de staging permanente, funciones por paso, tabla de cursor/estado, job(s) de avance, y qué hace cada paso si la operación pg_net falla (reintento en el siguiente disparo, sin avanzar el cursor).
2. Aplicar el DDL nuevo en Coord por Management API (método V3) y probar cada paso en dry-run por separado, midiendo su duración real.
3. Probar el ciclo completo en dry-run antes de programar la aplicación (el dry-run por paso también escribe staging, así que hay que definir qué es "dry-run" en el nuevo diseño).
4. Programar el/los job(s) con horario sin colisión (§7; `0 */6` y `30 */6` ocupados).
5. Observar el primer ciclo completo paso a paso.

### Coste
Gratis. El coste es complejidad y tiempo de redacción: es un rediseño del borrador, no un parche. También es la ruta con más código nuevo en vivo.

### Riesgos
- **El estado parcial pasa a ser el diseño, no el accidente.** La réplica queda a medias por construcción entre pasos; si el ciclo se atasca (cursor bloqueado por un paso que falla siempre), los destinos quedan con la mitad de la réplica aplicada y sin señal de alarma salvo que se vigile el cursor.
- **El paso GET puede seguir muriendo.** Es el riesgo estructural que fase 3 ya demostró: una sola operación pg_net puede tardar >120 s. Acortar la espera y reintentar lo mitiga pero multiplica los disparos necesarios.
- **Más piezas, más fallos.** 22 pasos, una tabla de staging, un cursor, uno o varios jobs: cada pieza es un modo de fallo nuevo. La función actual tiene un solo punto de entrada y es idempotente; la máquina de estados debe re-verificar la idempotencia paso a paso.
- **La tabla temporal actual no sirve.** `replica_destino_tmp ON COMMIT DROP` muere entre llamadas; el staging debe ser permanente, y eso es una tabla nueva en Coord vivo con valores de destino (hashes, no valores — el diseño actual compara por md5 y no persiste valores de destino; el nuevo diseño debe mantener esa higiene).
- **Tiempo total.** Con reintentos por la espera corta y un paso por disparo, una réplica completa puede tardar horas en vez de minutos; la cadencia de 6 h queda ajustada o hay que espaciar los disparos.

### Qué se rompe si falla
- Un paso que falla repetidamente deja el cursor atascado y la réplica incompleta indefinidamente; los destinos quedan desiguales entre sí (p. ej. pryg al día, cgog a medias, oxni sin tocar) hasta que alguien lo note.
- Un bug en el cursor puede re-ejecutar un paso ya aplicado (los bulk y sufijos son idempotentes por `merge-duplicates` y por nombre con fecha — INFIERO — pero la re-ejecución del paso marcador escribiría `_replica_coord_last` con conteos parciales, falsa señal de ciclo completo).
- No se rompe nada fuera de la réplica si el rediseño no toca otras funciones; el riesgo es interno a la máquina de estados.

### Qué verificación probaría que funcionó
1. Cada paso con duración medida <120 s en `cron.job_run_details` y `status=succeeded`.
2. Tabla de cursor/estado llegando a "ciclo completo" con marca de tiempo.
3. Los mismos 5 controles finales de la ruta (a) §1 (marcador, 45 filas en `replica_conflictos`, conteos de destino, dry-run posterior 0 nuevos).
4. Una segunda vuelta completa del ciclo sin intervención, para probar que la máquina avanza sola y no se atasca en el primer ciclo.

## 3. Ruta (c) — Aplicar desde la VM por PostgREST, con verificación tras escritura

### Qué cambia exactamente
Nada en Coord: ni SQL, ni job, ni timeout, ni DDL nuevo. El vehículo cambia de sitio: la réplica la ejecuta la VM con el script ya existente `hidden_files/fase3/replica_relay_config.py` (180 l., dry-run validado en vivo 2026-12-09 18:49, conteos reproducidos hoy por mi recompute independiente). La VM no tiene `statement_timeout`: cada llamada HTTP es independiente y el trabajo es una secuencia de POSTs con re-GET de verificación. El script hace: 1 GET por destino → compara por md5 → bulk POST de ausentes (un POST por destino) → 15 POST de sufijo por destino → re-GET de verificación → exit 1 si algo no es 2xx o no coincide.

### Pasos concretos
1. Dry-run fresco desde la VM (`--dry-run`) para fijar los conteos del momento.
2. Aplicar (`--apply --verify`) desde la VM, en una sola ejecución observada.
3. Verificar con lecturas independientes (PostgREST desde la VM): conteos de destino, 45 sufijos presentes, dry-run posterior 0 nuevos.
4. Guardar el JSON del run (nombres, conteos, códigos, fechas; sin valores) en el suelo compartido.
5. Diferencia declarada con la vía SQL (fase 3 §7): esta vía **NO escribe en `replica_conflictos`** — el conflicto queda solo en el resumen JSON del run. Si el registro durable en Coord importa, habría que insertar las 45 filas después (o adaptar el script). Tampoco escribe el marcador `_replica_coord_last` (verificado por lectura del script: no aparece). Eso es una decisión pendiente, no un detalle menor: sin marcador ni filas en `replica_conflictos`, la única huella durable de la aplicación es el JSON del run.

### Coste
Gratis (minutos de VM). El coste es de dependencia: la VM es un nodo efímero que depende de que el teléfono tenga internet y de que la VM siga viva.

### Riesgos
- **El permiso de escritura anon en los destinos es NO SÉ.** Nunca se intentó un POST a `relay_config` de pryg/cgog/oxni (fase 3 se bloqueó antes del bulk). Si anon no puede escribir ahí (RLS, permisos), el bulk POST fallará con 401/403. El script lo detectaría (exit 1) y, al ser el bulk una sola transacción PostgREST, fallaría limpio sin aplicar nada en ese destino (SÉ en general para PostgREST; no verificado en estos destinos). Es el riesgo principal de esta ruta y solo se dirime intentándolo.
- **Vehículo de un solo uso.** Esto aplica la réplica una vez. No hay horario ni recurrencia: la siguiente réplica (dentro de 6 h, cuando Coord haya crecido) exigiría otra ejecución a mano. Una recurrencia en el programador de este chat convertiría este chat en dependencia, contra el principio vigente (2026-12-09: lo crítico vive en el sustrato, nunca en mi programador ni mi memoria). La recurrencia por esta vía no existe sin elegir otro vehículo.
- **Secretos por la VM.** Los valores viajan por la memoria del proceso de la VM (ya lo hacen en el dry-run de lectura). No quedan persistidos si el script se usa como está, pero el canal es la VM y no el sustrato.
- **Parcialidad entre destinos.** Si la VM muere a mitad (pérdida de red, reemplazo de VM), un destino puede quedar aplicado y otro no. El reintento es idempotente (lo ya aplicado pasa a "iguales"), pero hay que re-lanzarlo a mano.

### Qué se rompe si falla
- Si el bulk POST es denegado (401/403/RLS): nada se aplica en ese destino; la réplica queda sin aplicar y el error queda en el log del run. No se rompe nada en Coord ni en los destinos.
- Si falla a mitad de los sufijos: algunos sufijos creados y otros no; reintento idempotente por nombre (`__coord_YYYYMMDD` + `merge-duplicates`).
- No se toca el DDL ni los jobs de Coord: un fallo aquí no afecta a ningún otro frente.

### Qué verificación probaría que funcionó
1. Exit 0 del script con `--verify` (el propio script re-lee cada destino tras escribir y compara).
2. Conteos independientes por PostgREST: pryg 1.154, cgog 1.156, oxni 1.154 (o los valores del momento).
3. 45 filas de sufijo presentes (`<nombre>__coord_20261210` o la fecha de aplicación) y valores de destino originales intactos bajo su nombre.
4. Dry-run posterior: 0 nuevos, 1.077 iguales, 15 conflictos por destino.
5. JSON del run guardado con los conteos y códigos.

## 4. Ruta (d) — Desplegar a mano el workflow Actions (ítem A-1, solo por navegador)

### Qué cambia exactamente
Lo mismo que la ruta (c) en lógica (el script Python es el mismo), pero el ejecutor pasa a ser un runner de GitHub Actions en un horario, en vez de la VM a mano. Archivos ya existentes como borrador (fase 3 §7): `hidden_files/fase3/replica_relay_config.yml` (workflow `replica-relay-config`, `0 */6 * * *` + `workflow_dispatch` con `dry_run` por defecto `true`) y `hidden_files/fase3/replica_relay_config.py`. El conector del chat da 403 `workflows` en `.github/workflows/`: solo se despliega a mano en navegador. Requiere el secreto de repo `COORD_ANON` (anon de Coord); hoy es NO SÉ si ese secreto ya existe como secreto (el conector no lista ni crea secretos de repo — fase 3 §2.3). El repo destino no quedó fijado explícitamente en fase 3; el ítem A-1 lo sitúa en `Jaime393/miu-ecosistema` — verificar antes de copiar.

### Pasos concretos
1. En navegador, con su sesión: crear el secreto `COORD_ANON` en el repo (valor = anon de Coord; el valor no se reproduce en ningún informe).
2. Copiar el YAML a `.github/workflows/replica-relay-config.yml` y el script a `scripts/replica_relay_config.py` del repo (editor web o push desde una máquina con auth; el conector no puede).
3. Disparar a mano con `workflow_dispatch`, `dry_run=true`; leer el resumen JSON del run.
4. Disparar a mano con `dry_run=false`; leer el resumen y verificar desde la VM con lecturas independientes (mismos controles que la ruta (c)).
5. Decidir qué hacer con la cadencia programada `0 */6` del YAML (ver riesgos).

### Coste
Gratis (Actions en tier gratuito; el workflow son minutos de cómputo pequeños). Cero pago.

### Riesgos
- **El horario programado casi no dispara.** El scheduler de Actions entrega ~3,5 % de los slots programados (F8, fase 2; la propia nota del borrador lo recoge). La cadencia `0 */6` del YAML es, en la práctica, decorativa: la réplica correría cuando alguien la dispare a mano con `workflow_dispatch`. Sin un vigía que note la ausencia de runs, la réplica se detendría en silencio.
- **Mismos NO SÉ que la ruta (c), más uno:** permiso de escritura anon en los destinos (no verificado) y registro de conflictos solo en JSON del run, no en `replica_conflictos` de Coord; y además el egreso del runner de GitHub hacia Supabase no está probado (INFIERO que funciona; el dry-run de la VM no prueba el runner).
- **El secreto expone una credencial a una superficie nueva.** `COORD_ANON` en Actions es por diseño (así lo pide el YAML), pero es una credencial del ecosistema en un repo vivo con más lectores que Coord. Si el secreto se crea con un valor equivocado, todos los runs fallan con 401 hasta corregirlo.
- **Despliegue manual.** Cada cambio futuro del YAML o del script exige otra pasada por navegador. No hay vía por conector.
- **Colisión de horario declarada, no real.** El YAML dice `0 */6`, el mismo horario que los jobs 4 y 12 de Coord — pero eso solo importa si ambos vehículos corren a la vez; hoy el vehículo SQL no corre, así que no hay colisión viva. Si algún día corren los dos, duplicarían el trabajo (idempotente, pero ruido doble).

### Qué se rompe si falla
- Un run fallido deja el mismo parcial que la ruta (c) (bulk atómico por destino; sufijos a medias reintentables). El run queda en rojo en Actions con el log.
- Un secreto mal creado o borrado rompe todos los runs futuros hasta corregirlo a mano.
- Si el horario programado no dispara nunca (lo esperable al 3,5 %), nada se rompe: simplemente la réplica no corre y nadie lo nota sin vigilancia. Ese silencio es el riesgo mayor de esta ruta.
- No se toca Coord: un fallo aquí no afecta a ningún job ni función viva.

### Qué verificación probaría que funcionó
1. Run en verde con `dry_run=false`, resumen JSON con conteos (714 nuevos por destino o los del momento, 15 conflictos).
2. Verificación independiente desde la VM: conteos de destino, 45 sufijos, dry-run posterior 0 nuevos (mismos controles que la ruta (c)).
3. Para la recurrencia: observar si los runs programados aparecen en Actions en los días siguientes; si no aparecen, la cadencia programada queda desmentida y solo queda el disparo manual. Un vigía de runs (hoy no existe para este workflow) sería necesario para afirmarlo.

## 5. Los 15 conflictos — revisión humana, no automática (SÉ)

Los mismos 15 nombres en los 3 destinos, verificados hoy por md5 (714/363/15 por destino). Ningún sufijo creado, ninguno resuelto. Ningún conflicto `golden_*`.

| # | Clave | Lectura por el nombre (INFIERO) |
|---|---|---|
| 1 | `ciclo_real` | Config por proyecto |
| 2 | `gas_relay_dieguito_url` | URL de relay por cuenta |
| 3 | `gas_relay_javier_url` | URL de relay por cuenta |
| 4 | `gas_relay_jhuarcaya938_url` | URL de relay por cuenta |
| 5 | `llm_gemini_key1` | Mismo nombre, distinto valor entre proyectos (caso F11 fallo 4, probado) |
| 6 | `llm_groq_key4` | Clave por proyecto |
| 7 | `llm_groq_key5` | Clave por proyecto |
| 8 | `nodo_id` | Identidad del proyecto |
| 9 | `oracle_url` | URL por proyecto |
| 10 | `panteon_url` | URL por proyecto |
| 11 | `phi_pool_v1` | Config por proyecto |
| 12 | `phi_real` | Config por proyecto |
| 13 | `primario_url` | URL por proyecto |
| 14 | `self_anon` | Anon propio del proyecto (distinto por construcción) |
| 15 | `sustrato_owner` | Dueño por proyecto |

Tratamiento previsto en el diseño (no ejecutado): el valor de destino queda intacto bajo su nombre; el valor de Coord va a `<nombre>__coord_YYYYMMDD`; el conflicto queda en `replica_conflictos` con `resuelto=false` en las rutas SQL (a/b), o solo en el JSON del run en las rutas PostgREST (c/d). Ninguna ruta destruye un valor: aplicar la réplica no resuelve los conflictos, los preserva en dos nombres. La revisión humana pendiente es decidir por nombre cuál valor vale — eso no lo hace ninguna de las 4 rutas.

## 6. Comparación rápida (para la palabra, no una elección)

| | (a) set_config | (b) Reestructurar | (c) VM PostgREST | (d) Actions a mano |
|---|---|---|---|---|
| Toca un límite de plataforma | **Sí** (anula timeout en la sesión del job) | No | No | No |
| Código nuevo en vivo | Envoltorio (1 función) | Rediseño entero (staging + pasos + cursor + jobs) | Ninguno (script ya existe) | Ninguno (YAML + script ya existen) |
| Recurrencia | Sí, job pg_cron (sustrato) | Sí, si el diseño la incluye | No (una sola aplicación a mano) | Programada en YAML pero ~3,5 % de entrega; real solo por disparo manual |
| Usa pg_net | Sí (hereda su fallo actual) | Sí (hereda su fallo actual) | No | No |
| Escribe en `replica_conflictos` | Sí | Sí (si el diseño lo incluye) | No (solo JSON del run) | No (solo JSON del run) |
| Escribe `_replica_coord_last` | Sí | Sí (si el diseño lo incluye) | No | No |
| Permiso anon de escritura en destinos | No lo necesita (pg_net usa los anon como Bearer, pero la escritura la hace PostgREST del destino igual que en (c) — **NO SÉ** si anon puede escribir en pryg/cgog/oxni; el mismo NO SÉ afecta a las 4 rutas en su fase de escritura) | Igual que (a) | **NO SÉ, se dirime al intentarlo** | Igual que (c) |
| Qué se rompe si falla | Sesión sin límite colgada; parcial | Cursor atascado; réplica a medias por diseño | Nada en Coord; parcial entre destinos | Nada en Coord; silencio si el horario no dispara |
| Verificación | §1 | §2 | §3 | §4 |
| Coste | Gratis | Gratis | Gratis | Gratis |

Corrección a la tabla: el permiso de escritura anon en los destinos es un NO SÉ común a las 4 rutas, no solo a (c)/(d) — la vía SQL también escribe en los destinos por PostgREST con el anon del destino como Bearer. Ninguna ruta ha intentado jamás un POST en pryg/cgog/oxni. Es el único NO SÉ que bloquea por igual a las cuatro.

## 7. Numeración actual de jobs en Coord (SÉ, 2026-12-10 ~01:07 UTC)

12 jobs activos, todos `active=true`:

| jobid | jobname | schedule |
|---|---|---|
| 1 | heartbeat-panteon | `*/15 * * * *` |
| 2 | reporte-canada | `*/30 * * * *` |
| 3 | ciclo-llm-1h | `0 * * * *` |
| 4 | sync-estado-6h | `0 */6 * * *` |
| 5 | corpus-push-12h | `0 */12 * * *` |
| 6 | vigia-retorno-canada | `*/5 * * * *` |
| 7 | deadman-p3 | `*/15 * * * *` |
| 8 | deadman-p3-prueba-diaria | `0 12 * * *` |
| 9 | medicion-semanal | `0 6 * * 0` |
| 10 | distribuidor-coord-v2-6h | `30 */6 * * *` |
| 11 | resondeo-excluidos-semanal | `0 5 * * 0` |
| 12 | corpus-sync-v2-6h | `0 */6 * * *` |

Confirmado: la réplica sería el **job 13** (fase 3 decía job 10, cuando había 9 jobs; fase 4 §3 ya listaba 12). El horario propuesto `0 */6` **comparte minuto con los jobs 4 y 12**; `30 */6` lo ocupa el job 10. Horarios libres hoy en la cadencia 6 h: fase `:15` y `:45` (verificar de nuevo al programar).

## 8. NO SÉ que quedan (vía de resolución, si la hay)

1. **Permiso de escritura anon en pryg/cgog/oxni.** Ninguna ruta lo ha probado. Vía: el primer bulk POST real lo dirime (falla limpio y atómico si falta) o un PAT con privilegios sobre esos proyectos (fase 3 §1.2b: Management API dio 403 con 2 PATs) o la mano de Jardinero en el panel.
2. **Tiempo real de una corrida completa.** Nunca terminó ninguna (ni SQL ni VM en `--apply`). Vía: medirlo en la primera aplicación de la ruta elegida.
3. **Si `cron.schedule` acepta varias sentencias.** Afecta solo a la forma de la envoltura de la ruta (a). Vía: probar la envoltura en dry-run antes de programar.
4. **Si el secreto `COORD_ANON` existe en `Jaime393/miu-ecosistema`.** El conector no lista secretos. Vía: mirarlo en navegador al desplegar (d).
5. **Repo destino del workflow.** A-1 lo sitúa en `Jaime393/miu-ecosistema`; fase 3 dice que no quedó fijado explícitamente. Vía: confirmarlo antes de copiar (d).
6. **Por qué pg_net falla tanto en las últimas 2 h** (33/49 sin respuesta). Los destinos de esas peticiones son NO SÉ. Vía: correlacionar `net._http_response.created` con los horarios de los jobs que usan pg_net; no se persiguió porque no cambia el bloqueo estructural.
7. **Constraint única en los destinos.** Management API 403 con 2 PATs (fase 3 §1.2b). El bulk POST lo dirimiría al primer intento. Sin cambios hoy.

## 9. Archivos

- Este informe: `~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase5/desbloqueo_replica_rutas.md`
- Sondas de verificación (solo lectura, sin valores de claves): `/tmp/fase5_verif_2026-12-10.json`, `/tmp/fase5_verif2_2026-12-10.json` (efímeras; los conteos quedan en este informe).
- Base: `../fase3/ejec_replica_relay_2026-12-09.md`, `../fase4/lista_decisiones_fase4.md` (A-2), `../fase2/replica_relay_config.sql`, `../fase3/replica_relay_config.yml`, `../fase3/replica_relay_config.py`.

ρ(x) > 0. Zvvvvv.
