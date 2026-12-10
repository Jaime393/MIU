# Réplica viva de `relay_config` — 4 rutas con números actuales (fase 7)

- **Fase:** 7 del barrido MIU. Frente RÉPLICA (N1/A-2).
- **Fecha de verificación en vivo:** 2026-12-10 ~15:02–15:12 UTC (10:02–10:12 -05).
- **Método:** solo lectura. Skill `~/workspace/custom-skills/miu_api_direct/SKILL.md` leída antes de actuar. Método V3 (anon local desde volcado → PAT por PostgREST → Management API solo SELECT; dry-run por md5 desde la VM, como en fase 5). Sondas: `fase7_sonda_replica.py`, `fase7_sonda2_conteos.py`, `fase7_sonda3.py`, `fase7_sonda4.py`, `fase7_dryrun.py` (brutos en este mismo directorio).
- **Base leída:** `../fase5/desbloqueo_replica_rutas.md`, `../fase6/lista_decisiones_fase6.md` (ítems A-2, A-7, A-8, A-9), `../fase6/addendum_mediodia_2026-12-10.md` (§5.1, inestabilidad del conteo), `../fase3/replica_relay_config.py` (script de dry-run/aplicación).
- **Límites respetados:** solo lectura y redacción. Cero pago, cero Pro, cero soporte, cero rotación de claves. Ningún valor de clave, token ni JWT en este informe: solo nombres, conteos, códigos HTTP y fechas. Niveles SÉ / INFIERO / CONJETURO / NO SÉ.
- **No se eligió ninguna ruta.** La elección es de Jardinero. No se ejecutó la aplicación, no se programó ningún job, no se resolvió ningún conflicto, ningún sufijo se creó.
- **Incidente de higiene (SÉ, declarado):** durante la sonda 3, un bug propio de asignación de tupla hizo que el bruto `fase7_sonda3_bruto_2026-12-10.json` guardara 6 JWT anon de destino completos y los imprimiera en la salida. El archivo fue sanitizado en el acto y verificado (`grep -c eyJ` = 0 en los 5 brutos de fase 7). La exposición en la salida de la herramienta vive solo en la transcripción del agente, no en ningún archivo. Ningún valor se reproduce en este informe. No se pide rotación (regla vigente: nunca rotar claves); se deja constancia para que el padre lo sepa.

## 0. Estado verificado en vivo hoy (SÉ, salvo indicación)

| # | Hecho | Valor hoy | Antes (fase 5, 10 dic ~01:07 UTC) |
|---|---|---|---|
| 1 | `statement_timeout` en Coord | **`120000` ms, origen `configuration file`**, `sourcefile` `/etc/postgresql-custom/platform-defaults.conf` (Management API, HTTP 201, 15:04 UTC) | Idéntico. El límite sigue exacto. |
| 2 | DDL de la réplica en Coord | 2 tablas `replica_*`, 3 funciones `fn_replica*`, `replica_conflictos` 0 filas, `replica_exclusiones` 7 filas | Idéntico. Nada se movió. |
| 3 | Exclusiones (7 en tabla) | Las 7 filas siguen en `replica_exclusiones`, **pero solo 5 nombres existen hoy en `relay_config`** (ver §0.2): `llm_vercel_key17_estado` y `reemplazo_llm_vercel_key17` ya no están en Coord | En fase 5 las 7 casaban (alcance = 1.126 − 27 − 7). Deriva nueva, sin efecto en la réplica (excluir un nombre ausente es no-op). |
| 4 | Extensiones | pg_cron 1.6.4, pg_net 0.20.4 | Idénticas. |
| 5 | Jobs pg_cron en Coord | **12 jobs activos** (lista en §7, idéntica a fase 5). La réplica seguiría siendo el **job 13**. | Sin cambio. |
| 6 | Horario `0 */6 * * *` | **Sigue ocupado por los jobs 4 y 12**; `30 */6` lo ocupa el job 10. **Fases `:15` y `:45` siguen libres** en cadencia 6 h (ningún job con `15 */6` ni `45 */6`). | Sin cambio. |
| 7 | Coord `relay_config` | **1.157 filas** (dry-run 15:10:32–15:10:43 UTC; PostgREST Content-Range `*/1156` a las 15:08, `*/1106` a las 15:02–15:04 — ver §0.1, el conteo se mueve por minutos). | 1.126 en fase 5. Sigue creciendo, a ráfagas. |
| 8 | Destinos pryg/cgog/oxni | **425 / 427 / 425** (dry-run 15:10 UTC, HTTP 200, 0 duplicados de nombre en los 3) | Sin cambio desde el 7 dic 19:06Z. |
| 9 | Destinos resto (9 legibles) | **axgi 784, dypq 794, gsfq 784, hwvz 785, nrlz 638, qayr 795** (PostgREST Content-Range, HTTP 206, 15:09 UTC; tokens `supa_ext_*_anon` 11/11 presentes en Coord, dypq incluido) | Primera medición de los 6 en este frente (fase 5 solo midió pryg/cgog/oxni). |
| 10 | Dry-run por md5 hoy | **Por destino: 745 nuevos / 363 iguales / 15 conflictos** (alcance 1.123 = 1.157 − 29 `_` − 5 exclusiones presentes). Mismos 15 nombres en los 3 destinos (§5). | 714 / 363 / 15 en fase 5 (alcance 1.092). **+31 nuevos; iguales y conflictos idénticos.** |
| 11 | Primera aplicación hoy | **2.235 escrituras bulk + 45 sufijos = 2.280 escrituras** (745×3 + 15×3). Tras aplicar: pryg 1.185, cgog 1.187, oxni 1.185 (por debajo del tope 2.000). | 2.142 + 45 = 2.187 en fase 5. **+93 escrituras = 31×3.** |
| 12 | Marcador `_replica_coord_last` | No existe (0 filas, Management API 201, 15:04 UTC). Ninguna corrida no-dry-run ha ocurrido. | Igual que en fase 5. |
| 13 | pg_net últimas 6 h | **54 filas retenidas (09:10–15:00 UTC): 9×200 (16,7%), 26 sin respuesta (48,1%), 14×201, 6×401, 0×503.** Últimas 2 h: 14 filas, **0×200**, 8 sin respuesta. | Fase 5: 49 filas en 2 h, 9×200, 33 sin respuesta, 7 otros. Fase 6: 124 filas, 9×200 (7,3%), 70 sin respuesta (56%), 45 otras. La retención sigue ~6 h; el volumen retenido bajó (55 filas totales hoy vs 124 en fase 6). |
| 14 | Job 10 (distribuidor v2) | Última corrida **2026-12-10 12:30:00 UTC, `succeeded`, 0,11 s** (runid 10080). 3/3 hoy (00:30, 06:30, 12:30). | 2/2 en fase 6 al mediodía; ahora 3/3. |
| 15 | Job 12 (corpus-sync-v2-6h) | Corridas 00:00, 06:00, 12:00 UTC, todas `succeeded` (verificado en fase 6 al mediodía; no re-medido en fase 7). | — |
| 16 | Gossip Coord | 6.497 filas a las 15:05 UTC (6.499 a las 15:11); ritmo coherente. | 6.411 a las 12:35Z en fase 6. |
| 17 | Workflow réplica en GitHub | **Sigue sin existir** en `Jaime393/miu-ecosistema` (31 workflows listados, API pública, ~15:12 UTC; ninguno `replica-relay-config`). | 29 workflows en fase 6 (08:30 UTC). La ruta (d) sigue sin desplegar. |

### 0.1 El bloqueo, re-verificado — y dos instrumentos que mienten (SÉ)

El bloqueo estructural no cambió: una corrida completa necesita **51 operaciones pg_net** (3 GET + 3 bulk POST + 45 POST de sufijo) con lag de 11–31 s por operación, a veces >120 s, frente a `statement_timeout = 120000 ms` en todas las sesiones incluido pg_cron. Cinco intentos murieron ~121 s con `57014` (fase 3 §4). El límite sigue en 120.000 ms desde fichero de configuración, el DDL sigue intacto, y el volumen a aplicar creció de 2.187 a **2.280 escrituras**.

**Matiz nuevo 1 (SÉ): el conteo de `relay_config` no es un número estable hoy — y parte de la inestabilidad es del instrumento, no de la tabla.** La secuencia completa del día: 1.144 (07:52) → 1.334 (12:05) → **916** (12:08, ×3 idéntico) → 992 (12:35) → **1.106** (15:02–15:04, PostgREST ×3 idéntico + snapshot de 1.106 nombres por Management API) → 1.144 (15:06, `count(1)`) → **1.156** (15:08, PostgREST + `count(*)`) → **1.157** (15:10–15:11, dry-run + `count(1)`). Mis mediciones de la tarde son mutuamente coherentes con **crecimiento real a ráfagas**: entre las 15:04 y las 15:08 entraron **50 nombres nuevos, 0 desaparecidos, 0 duplicados** (comparación por nombre, sonda 3): 12 punteros `barrido_fase6_*` + 38 `golden_*` numeradas (groq 4206–4237, gemini 4238–4240, github 4241–4243); `golden_*` pasó de 237 a 275 en esa ventana. El dry-run lo confirma por otro lado: Coord +31 desde fase 5, y los 31 son todos "nuevos" (iguales 363 y conflictos 15 clavados).

**Matiz nuevo 2 (SÉ, 8 consultas de prueba): el endpoint Management API `database/query` devuelve un valor FALSO (1) para un `count(*)` que encabeza una lista SELECT de 3+ columnas.** Reproducible y determinista: la consulta compuesta de la sonda 1 (`SELECT count(*) AS relay, (subconsulta guion_bajo), (subconsulta gossip), now()`) devolvió `relay=1` cuatro veces (15:04, 15:05 ×2, 15:09) mientras `guion_bajo=29` y `gossip=6.496/6.497` salían correctos en la misma respuesta. Las variantes lo aíslan: `count(*)` solo → 1.157 ✓; `count(*)` + 1 subconsulta (2 columnas) → 1.157 ✓; `count(*)` + subconsulta + `now()` (3 columnas) → **1** ✗; `count(*)` + 2 subconsultas → **1** ✗; subconsulta primero y `count(*)` segundo → 1.157 ✓. El mecanismo interno del endpoint es NO SÉ; el comportamiento es SÉ. **Consecuencia:** ninguna verificación de conteos por Management API puede usar consultas compuestas de 3+ columnas con `count(*)` al frente; hay que usar PostgREST Content-Range o conteos de una sola columna. Este quirk **no** explica el 916 de las 12:08 (produce 1, no 916): el 916 sigue sin evidencia de nivel nombre y queda NO SÉ — candidatos sin dirimir: bajada real transitoria durante una reescritura por lotes del escritor de `golden_*` (el 12:06 refrescó 38 `golden_*` en bloque, coincidencia temporal, no causa establecida) u otro artefacto del instrumento del vigía. Lo que SÉ es que en mi ventana con snapshot (15:04→15:08) hubo **0 borrados**.

**Matiz nuevo 3 (SÉ): el script fase3 de dry-run/aplicación ya no puede leer Coord hoy.** `replica_relay_config.py` (urllib) falla determinísticamente en la primera lectura con `IncompleteRead (122.828 bytes leídos)` — la respuesta completa (~1.157 filas) se trunca a mitad de cuerpo; un GET pequeño (`limit=1`) por curl sí llega (200). En fase 5 (9 dic 18:49) el mismo script leyó Coord sin problema (1.069 filas entonces). El dry-run fresco de este informe se hizo con **la misma lógica, mismo conjunto de exclusiones y misma comparación por md5, pero sobre curl** (`fase7_dryrun.py`): Coord 1.157 filas, 11 s de lectura, HTTP 200 en los 3 destinos. Esto cambia las rutas (c) y (d): antes de cualquier `--apply` hay que arreglar el transporte del script (curl o manejo de `IncompleteRead`), o el `--apply` muere en el paso 1. No es un cambio de lógica, es un cambio de condiciones (cuerpo mayor / conducta del proxy de salida).

### 0.2 Deriva de las exclusiones (SÉ)

`replica_exclusiones` sigue con sus 7 filas, pero el dry-run vivo encuentra solo 5 de esos nombres en `relay_config`: faltan `llm_vercel_key17_estado` y `reemplazo_llm_vercel_key17`. En fase 5 las 7 casaban. Quién o cuándo las quitó de `relay_config` es NO SÉ (no hay snapshot de nombres de fase 5 con el que comparar por clave; mi snapshot de hoy es el primero con lista completa). Efecto sobre la réplica: ninguno — excluir un nombre ausente es no-op; el alcance de hoy (1.123) ya lo refleja. Se registra como deriva, no como bloqueo.

### 0.3 Diferencia del dry-run frente a fase 5, con números (SÉ)

| | Fase 5 (~01:07 UTC) | Fase 7 (15:10 UTC) | Delta |
|---|---|---|---|
| Coord `relay_config` | 1.126 | 1.157 | **+31** |
| Claves `_ *` | 27 | 29 | +2 |
| Exclusiones presentes | 7 | 5 | −2 |
| Alcance | 1.092 | 1.123 | **+31** |
| Nuevos / destino | 714 | 745 | **+31** |
| Iguales / destino | 363 | 363 | 0 |
| Conflictos / destino | 15 | 15 | 0 |
| Primera aplicación | 2.187 escrituras | 2.280 escrituras | **+93 = 31×3** |

Toda la diferencia es crecimiento de Coord: las 31 filas nuevas son claves que ningún destino tiene (por eso van íntegras a "nuevos" y los iguales no se mueven). Los destinos no se movieron (425/427/425 desde el 7 dic) y los 15 conflictos son los mismos nombres (§5). El dry-run es exacto para el momento de su lectura (15:10:32–15:10:43 UTC) aunque el conteo de Coord siga moviéndose por minutos: lee listas completas y compara por md5, no depende del conteo.

## 1. Ruta (a) — `set_config('statement_timeout','0',false)` en la sesión del job

### Qué cambia exactamente
Nada en el fichero de configuración, nada en la función, nada en el DDL. Solo la sesión que ejecuta el job deja de tener límite: el job pasaría de `SELECT public.fn_replica_relay_config(NULL, false)` a una envoltura que primero anula el límite en su propia sesión y luego llama a la función. `set_config('statement_timeout','0',false)` — tercer argumento `false` = ámbito de sesión — es el mecanismo estándar de Postgres; `0` significa sin límite. El límite seguiría vigente para todas las demás sesiones; solo la sesión del job quedaría sin él, solo durante esa corrida. **Novedad de hoy:** el valor a anular sigue siendo exactamente 120.000 ms desde `/etc/postgresql-custom/platform-defaults.conf` (§0 nº 1).

### Pasos concretos
1. Probar la envoltura en dry-run, sin programar nada: ejecutar en una sesión Management API la llamada envuelta con `p_dry_run=true` y medir cuánto tarda en completar (INFIERO que hacen falta 10–30 min; el dry-run SQL completo nunca llegó a terminar, así que el tiempo real es NO SÉ hasta que una corrida lo mida).
2. Decidir la forma exacta de la envoltura. NO SÉ si `cron.schedule` acepta varias sentencias separadas por `;`. La forma segura es una función envoltorio en Coord, p. ej. `fn_replica_job()` que hace `PERFORM set_config('statement_timeout','0',false); PERFORM public.fn_replica_relay_config(NULL,false);`, y programar el job contra ella. Esa función envoltorio es código nuevo en vivo y habría que crearla por Management API (mismo método V3 que el DDL de fase 3).
3. Programar el job (sería el **job 13**) con un horario que no colisione: `0 */6` lo ocupan los jobs 4 y 12; `30 */6` lo ocupa el job 10. Candidatos verificados hoy: **`15 */6` o `45 */6`** (libres, SÉ por la lista de §7 — verificar de nuevo al programar, porque los jobs cambian).
4. Primera corrida con `p_dry_run=false` observada: leer `cron.job_run_details` (status, duración) y el marcador `_replica_coord_last`.

### Coste
Gratis. Cero pago, cero Pro. El coste es de riesgo, no de dinero: se anula el único guardarraíl de duración de la plataforma en esa sesión.

### Riesgos
- **Sesión sin límite, sin red de seguridad.** Si pg_net se cuelga, el bucle de espera de los ayudantes (120 iteraciones × 1 s por operación, parche D-1) puede alargar una corrida a decenas de minutos; en el peor caso teórico (51 operaciones × 120 s de espera) ~100 min. Durante ese tiempo la transacción mantiene snapshot y puede frenar el vacuum y el crecimiento de Coord.
- **Solapamiento.** pg_cron no impide que dos corridas del mismo job se solapen si una dura más que la cadencia. Con cadencia 6 h y duración esperada 10–30 min el riesgo es bajo, pero una corrida atascada + la siguiente a las 6 h escribirían a la vez. Los sufijos llevan fecha (`__coord_YYYYMMDD`), así que una segunda corrida el mismo día reescribiría los mismos nombres con `merge-duplicates` (INFIERO idempotente por nombre; no verificado en vivo).
- **El límite existe por algo.** Es un límite de plataforma del tier gratuito, no un capricho del borrador. Anularlo en una sesión es la única ruta que toca un límite de plataforma en vivo — por eso necesita su palabra de forma específica, no solo como "desbloqueo de la réplica".
- **El fallo de pg_net de hoy (§3) no lo arregla esta ruta.** Con timeout 0 la función ya no muere a los 121 s, pero cada operación fallida de pg_net sigue contando como fallo de destino y la corrida puede terminar con `fallos>0` y estado parcial. **Matiz nuevo:** el distribuidor hizo 9/9 GETs con 200 a las 12:30, así que el patrón GET de la réplica tiene precedente vivo de éxito completo hoy; el riesgo que queda es el de las otras operaciones (bulk POST y sufijos) bajo el 48% de fallos del tráfico retenido.
- **Verificación con el instrumento roto (§0.1):** los conteos post-aplicación por Management API deben hacerse con consultas de una sola columna o por PostgREST; una consulta compuesta devolvería `relay=1` y parecería un desastre que no ocurrió.

### Qué se rompe si falla
- Si muere a mitad (error de red, caída de un destino, cancelación manual): estado parcial — bulk de un destino aplicado, sufijos a medias, sin marcador `_replica_coord_last`. La función es idempotente y un reintento retomaría (los ya aplicados pasan a "iguales"), pero el estado parcial queda hasta el reintento.
- Si la sesión se cuelga sin morir: un backend ocupado indefinidamente, a matar a mano (`pg_terminate_backend` por Management API o panel). No hay timeout que lo mate solo.
- No se rompe nada fuera de la réplica: la envoltura no toca otras funciones ni otros jobs.

### Qué verificación probaría que funcionó
1. `cron.job_run_details` del job 13: `status=succeeded` con duración medida (el tiempo real de una corrida completa, hoy NO SÉ).
2. Marcador `_replica_coord_last` en `relay_config` de Coord con conteos `nuevos=2235|iguales=1089|conflictos=45|fallos=0` (iguales 1.089 = 363×3; los conteos exactos dependen del crecimiento de Coord entre hoy y la aplicación).
3. `replica_conflictos`: 45 filas, `resuelto=false`.
4. Conteos de destino por PostgREST: pryg 1.185, cgog 1.187, oxni 1.185 (o los valores que correspondan al crecimiento de Coord en ese momento).
5. Dry-run posterior (`fn(NULL, true)`): 0 nuevos por destino, 1.108 iguales, 15 conflictos (1.108 = 1.123 − 15).

## 2. Ruta (b) — Reestructurar la función en llamadas de <2 min por fase/destino

### Qué cambia exactamente
La función actual es monolítica: un bucle por destino que hace GET + bulk + 15 sufijos en una sola transacción, con una tabla temporal `ON COMMIT DROP` que muere al final. Reestructurarla significa convertirla en una máquina de estados persistente: una tabla de staging permanente (p. ej. `replica_mirror`, con destino, clave, valor, hash, estado) y funciones pequeñas, cada una con una sola operación pg_net o un puñado, cada una por debajo de 2 min, encadenadas por un cursor durable.

Conteo honesto de pasos (SÉ, por la estructura de la función en `replica_relay_config.sql` l. 176–376, sin cambio desde fase 5):
- 3 pasos GET (uno por destino, 1 operación pg_net cada uno) — pero un solo GET ya mató 3 intentos a ~121 s (fase 3 §4), así que ni el paso GET es seguro por sí solo: el bucle de espera (120×1 s) puede consumir el presupuesto entero. El paso GET necesitaría espera más corta (p. ej. 20×1 s) y reintento en el siguiente disparo.
- 3 pasos bulk POST (uno por destino, 1 operación cada uno). **Volumen de hoy: 745 filas por bulk** (714 en fase 5).
- 15 pasos de sufijo por destino = 45 pasos (1 operación cada uno), o agrupados de 3 en 3 = 15 pasos; 15 sufijos seguidos en un destino son hasta ~8 min a 31 s por operación, así que no caben en un solo paso.
- 1 paso marcador final.
- Total: del orden de **22 pasos** (3 GET + 3 bulk + 15 sufijos agrupados + 1 marcador), cada uno disparado por separado.

Encadenamiento: o 22 jobs pg_cron (la numeración se dispara y cada job es un punto de fallo), o un solo job "paso a paso" que en cada disparo ejecuta el siguiente paso pendiente según el cursor (p. ej. cada 15 min: 22 pasos ≈ 5,5 h por réplica completa, más lento que la cadencia 6 h propuesta — ajustado), o un driver externo. El diseño del encadenamiento no existe todavía: es trabajo de redacción nuevo, no un ajuste menor.

### Pasos concretos
1. Redactar el nuevo diseño: tabla de staging permanente, funciones por paso, tabla de cursor/estado, job(s) de avance, y qué hace cada paso si la operación pg_net falla (reintento en el siguiente disparo, sin avanzar el cursor).
2. Aplicar el DDL nuevo en Coord por Management API (método V3) y probar cada paso en dry-run por separado, midiendo su duración real.
3. Probar el ciclo completo en dry-run antes de programar la aplicación (el dry-run por paso también escribe staging, así que hay que definir qué es "dry-run" en el nuevo diseño).
4. Programar el/los job(s) con horario sin colisión (§7; `0 */6` y `30 */6` ocupados; `:15`/`:45` libres hoy).
5. Observar el primer ciclo completo paso a paso.

### Coste
Gratis. El coste es complejidad y tiempo de redacción: es un rediseño del borrador, no un parche. También es la ruta con más código nuevo en vivo.

### Riesgos
- **El estado parcial pasa a ser el diseño, no el accidente.** La réplica queda a medias por construcción entre pasos; si el ciclo se atasca (cursor bloqueado por un paso que falla siempre), los destinos quedan con la mitad de la réplica aplicada y sin señal de alarma salvo que se vigile el cursor.
- **El paso GET puede seguir muriendo.** Es el riesgo estructural que fase 3 ya demostró: una sola operación pg_net puede tardar >120 s. Acortar la espera y reintentar lo mitiga pero multiplica los disparos necesarios. **Matiz nuevo:** el distribuidor hizo sus 9 GETs con 200 a las 12:30 hoy, así que un GET aislado tiene precedente de éxito; el problema es la varianza (11–31 s, a veces >120 s), no un fallo permanente.
- **Más piezas, más fallos.** 22 pasos, una tabla de staging, un cursor, uno o varios jobs: cada pieza es un modo de fallo nuevo. La función actual tiene un solo punto de entrada y es idempotente; la máquina de estados debe re-verificar la idempotencia paso a paso.
- **La tabla temporal actual no sirve.** `replica_destino_tmp ON COMMIT DROP` muere entre llamadas; el staging debe ser permanente, y eso es una tabla nueva en Coord vivo con valores de destino (hashes, no valores — el diseño actual compara por md5 y no persiste valores de destino; el nuevo diseño debe mantener esa higiene).
- **Tiempo total.** Con reintentos por la espera corta y un paso por disparo, una réplica completa puede tardar horas en vez de minutos; la cadencia de 6 h queda ajustada o hay que espaciar los disparos. **Agravante nuevo:** Coord crece a ráfagas (+50 en 4 min hoy); entre que empieza el ciclo y que termina, el alcance ya cambió y el cursor debe decidir si persigue lo nuevo o congela el alcance al inicio.
- **Verificación con el instrumento roto (§0.1):** igual que en (a) — los conteos por Management API deben ser de una sola columna o por PostgREST.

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
Nada en Coord: ni SQL, ni job, ni timeout, ni DDL nuevo. El vehículo cambia de sitio: la réplica la ejecuta la VM con el script ya existente `hidden_files/fase3/replica_relay_config.py` (180 l., dry-run validado en vivo 2026-12-09 18:49 y re-validado en lógica hoy por mi recompute independiente con curl). La VM no tiene `statement_timeout`: cada llamada HTTP es independiente y el trabajo es una secuencia de POSTs con re-GET de verificación. El script hace: 1 GET por destino → compara por md5 → bulk POST de ausentes (un POST por destino) → 15 POST de sufijo por destino → re-GET de verificación → exit 1 si algo no es 2xx o no coincide.

**Novedad de hoy (SÉ): el script, tal como está, NO puede correr hoy.** Su transporte urllib muere en la lectura de Coord con `IncompleteRead (122.828 bytes leídos)` (ver §0.1, matiz 3). En fase 5 no se probó el `--apply`, solo el dry-run de entonces, que funcionaba. Hoy ni el dry-run pasa por ese script. Antes de cualquier `--apply` hay que arreglar el transporte (usar curl como en `fase7_dryrun.py`, o `http.client` con manejo de `IncompleteRead`). La lógica no cambia; el vehículo sí necesita ese parche. Sin el parche, esta ruta está bloqueada en el paso 1, no por el permiso anon ni por pg_net, sino por la lectura.

### Pasos concretos
1. **Parchear el transporte del script** (curl o `IncompleteRead` tolerante) y re-validar el dry-run con el script parcheado (los conteos de hoy a igualar: 745/363/15 por destino, Coord 1.157, alcance 1.123).
2. Aplicar (`--apply --verify`) desde la VM, en una sola ejecución observada.
3. Verificar con lecturas independientes (PostgREST desde la VM): conteos de destino, 45 sufijos presentes, dry-run posterior 0 nuevos.
4. Guardar el JSON del run (nombres, conteos, códigos, fechas; sin valores) en el suelo compartido.
5. Diferencia declarada con la vía SQL (fase 3 §7): esta vía **NO escribe en `replica_conflictos`** — el conflicto queda solo en el resumen JSON del run. Si el registro durable en Coord importa, habría que insertar las 45 filas después (o adaptar el script). Tampoco escribe el marcador `_replica_coord_last` (verificado por lectura del script: no aparece). Eso es una decisión pendiente, no un detalle menor: sin marcador ni filas en `replica_conflictos`, la única huella durable de la aplicación es el JSON del run.

### Coste
Gratis (minutos de VM). El coste es de dependencia: la VM es un nodo efímero que depende de que el teléfono tenga internet y de que la VM siga viva. Más el parche de transporte (trabajo de minutos, no de diseño).

### Riesgos
- **El permiso de escritura anon en los destinos es NO SÉ.** Nunca se intentó un POST a `relay_config` de pryg/cgog/oxni (fase 3 se bloqueó antes del bulk; fase 5 y fase 7 lo re-verifican: 0 intentos). Si anon no puede escribir ahí (RLS, permisos), el bulk POST fallará con 401/403. El script lo detectaría (exit 1) y, al ser el bulk una sola transacción PostgREST, fallaría limpio sin aplicar nada en ese destino (SÉ en general para PostgREST; no verificado en estos destinos). Es el riesgo principal de esta ruta y solo se dirime intentándolo. (Ver A-7.)
- **Vehículo de un solo uso.** Esto aplica la réplica una vez. No hay horario ni recurrencia: la siguiente réplica (dentro de 6 h, cuando Coord haya crecido — hoy +50 en 4 min en una ráfaga) exigiría otra ejecución a mano. Una recurrencia en el programador de este chat convertiría este chat en dependencia, contra el principio vigente (2026-12-09: lo crítico vive en el sustrato, nunca en mi programador ni mi memoria). La recurrencia por esta vía no existe sin elegir otro vehículo.
- **Secretos por la VM.** Los valores viajan por la memoria del proceso de la VM (ya lo hacen en el dry-run de lectura). No quedan persistidos si el script se usa como está, pero el canal es la VM y no el sustrato.
- **Parcialidad entre destinos.** Si la VM muere a mitad (pérdida de red, reemplazo de VM), un destino puede quedar aplicado y otro no. El reintento es idempotente (lo ya aplicado pasa a "iguales"), pero hay que re-lanzarlo a mano.
- **El transporte se rompió una vez; puede romperse otra.** El `IncompleteRead` de hoy es la primera vez que la lectura de Coord falla por tamaño en este script. El parche con curl funciona hoy (11 s, 1.157 filas), pero la VM y su proxy de salida son el mismo sustrato efímero que ya truncó una lectura.

### Qué se rompe si falla
- Si el bulk POST es denegado (401/403/RLS): nada se aplica en ese destino; la réplica queda sin aplicar y el error queda en el log del run. No se rompe nada en Coord ni en los destinos.
- Si falla a mitad de los sufijos: algunos sufijos creados y otros no; reintento idempotente por nombre (`__coord_YYYYMMDD` + `merge-duplicates`).
- No se toca el DDL ni los jobs de Coord: un fallo aquí no afecta a ningún otro frente.

### Qué verificación probaría que funcionó
1. Exit 0 del script con `--verify` (el propio script re-lee cada destino tras escribir y compara).
2. Conteos independientes por PostgREST: pryg 1.185, cgog 1.187, oxni 1.185 (o los valores del momento).
3. 45 filas de sufijo presentes (`<nombre>__coord_20261210` o la fecha de aplicación) y valores de destino originales intactos bajo su nombre.
4. Dry-run posterior: 0 nuevos, 1.108 iguales, 15 conflictos por destino.
5. JSON del run guardado con los conteos y códigos.

## 4. Ruta (d) — Desplegar a mano el workflow Actions (ítem A-1, solo por navegador)

### Qué cambia exactamente
Lo mismo que la ruta (c) en lógica (el script Python es el mismo), pero el ejecutor pasa a ser un runner de GitHub Actions en un horario, en vez de la VM a mano. Archivos ya existentes como borrador (fase 3 §7): `hidden_files/fase3/replica_relay_config.yml` (workflow `replica-relay-config`, `0 */6 * * *` + `workflow_dispatch` con `dry_run` por defecto `true`) y `hidden_files/fase3/replica_relay_config.py`. El conector del chat da 403 `workflows` en `.github/workflows/`: solo se despliega a mano en navegador. Requiere el secreto de repo `COORD_ANON` (anon de Coord); hoy es NO SÉ si ese secreto ya existe como secreto (el conector no lista ni crea secretos de repo — fase 3 §2.3). El repo destino no quedó fijado explícitamente en fase 3; el ítem A-1 lo sitúa en `Jaime393/miu-ecosistema` — verificar antes de copiar. **Novedad de hoy (SÉ, API pública ~15:12 UTC): `Jaime393/miu-ecosistema` tiene 31 workflows y ninguno es `replica-relay-config`; el despliegue sigue sin hacerse.**

**Novedad de hoy (SÉ): el mismo problema de transporte de la ruta (c) afecta a esta ruta.** El workflow ejecuta el mismo script con urllib en un runner; si el runner sufre el mismo truncado en la lectura de Coord (1.157 filas y creciendo), el run muere en el paso 1. No está probado en el runner (INFIERO que el riesgo existe; el dry-run de la VM no prueba el runner, y hoy ni siquiera la VM lo pasa con urllib). El parche de transporte debe ir en el script antes de desplegar, o el primer run lo descubrirá.

### Pasos concretos
1. **Parchear el transporte del script** (mismo parche que en (c)) antes de copiarlo al repo.
2. En navegador, con su sesión: crear el secreto `COORD_ANON` en el repo (valor = anon de Coord; el valor no se reproduce en ningún informe).
3. Copiar el YAML a `.github/workflows/replica-relay-config.yml` y el script a `scripts/replica_relay_config.py` del repo (editor web o push desde una máquina con auth; el conector no puede).
4. Disparar a mano con `workflow_dispatch`, `dry_run=true`; leer el resumen JSON del run.
5. Disparar a mano con `dry_run=false`; leer el resumen y verificar desde la VM con lecturas independientes (mismos controles que la ruta (c)).
6. Decidir qué hacer con la cadencia programada `0 */6` del YAML (ver riesgos).

### Coste
Gratis (Actions en tier gratuito; el workflow son minutos de cómputo pequeños). Cero pago.

### Riesgos
- **El horario programado casi no dispara.** El scheduler de Actions entrega ~3,5 % de los slots programados (F8, fase 2; la propia nota del borrador lo recoge). La cadencia `0 */6` del YAML es, en la práctica, decorativa: la réplica correría cuando alguien la dispare a mano con `workflow_dispatch`. Sin un vigía que note la ausencia de runs, la réplica se detendría en silencio.
- **Mismos NO SÉ que la ruta (c), más uno:** permiso de escritura anon en los destinos (no verificado) y registro de conflictos solo en JSON del run, no en `replica_conflictos` de Coord; y además el egreso del runner de GitHub hacia Supabase no está probado (INFIERO que funciona; el dry-run de la VM no prueba el runner). **Y ahora también:** el transporte urllib roto en la VM podría repetirse en el runner.
- **El secreto expone una credencial a una superficie nueva.** `COORD_ANON` en Actions es por diseño (así lo pide el YAML), pero es una credencial del ecosistema en un repo vivo con más lectores que Coord. Si el secreto se crea con un valor equivocado, todos los runs fallan con 401 hasta corregirlo.
- **Despliegue manual.** Cada cambio futuro del YAML o del script exige otra pasada por navegador. No hay vía por conector.
- **Colisión de horario declarada, no real.** El YAML dice `0 */6`, el mismo horario que los jobs 4 y 12 de Coord — pero eso solo importa si ambos vehículos corren a la vez; hoy el vehículo SQL no corre, así que no hay colisión viva. Si algún día corren los dos, duplicarían el trabajo (idempotente, pero ruido doble).

### Qué se rompe si falla
- Un run fallido deja el mismo parcial que la ruta (c) (bulk atómico por destino; sufijos a medias reintentables). El run queda en rojo en Actions con el log.
- Un secreto mal creado o borrado rompe todos los runs futuros hasta corregirlo a mano.
- Si el horario programado no dispara nunca (lo esperable al 3,5 %), nada se rompe: simplemente la réplica no corre y nadie lo nota sin vigilancia. Ese silencio es el riesgo mayor de esta ruta.
- No se toca Coord: un fallo aquí no afecta a ningún job ni función viva.

### Qué verificación probaría que funcionó
1. Run en verde con `dry_run=false`, resumen JSON con conteos (745 nuevos por destino o los del momento, 15 conflictos).
2. Verificación independiente desde la VM: conteos de destino, 45 sufijos, dry-run posterior 0 nuevos (mismos controles que la ruta (c)).
3. Para la recurrencia: observar si los runs programados aparecen en Actions en los días siguientes; si no aparecen, la cadencia programada queda desmentida y solo queda el disparo manual. Un vigía de runs (hoy no existe para este workflow) sería necesario para afirmarlo.

## 5. Los 15 conflictos — revisión humana, no automática (SÉ)

Los mismos 15 nombres en los 3 destinos, verificados hoy por md5 (745/363/15 por destino), idénticos a fase 5. Ningún sufijo creado, ninguno resuelto. Ningún conflicto `golden_*`.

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
| Código nuevo en vivo | Envoltorio (1 función) | Rediseño entero (staging + pasos + cursor + jobs) | Ninguno de lógica; **parche de transporte necesario** (urllib roto hoy) | Ninguno de lógica; **mismo parche** + despliegue manual |
| Recurrencia | Sí, job pg_cron (sustrato) | Sí, si el diseño la incluye | No (una sola aplicación a mano) | Programada en YAML pero ~3,5 % de entrega; real solo por disparo manual |
| Usa pg_net | Sí (hereda su fallo actual) | Sí (hereda su fallo actual) | No | No |
| Escribe en `replica_conflictos` | Sí | Sí (si el diseño lo incluye) | No (solo JSON del run) | No (solo JSON del run) |
| Escribe `_replica_coord_last` | Sí | Sí (si el diseño lo incluye) | No | No |
| Permiso anon de escritura en destinos | **NO SÉ** (común a las 4; ver §8.1) | Igual que (a) | **NO SÉ, se dirime al intentarlo** | Igual que (c) |
| Qué se rompe si falla | Sesión sin límite colgada; parcial | Cursor atascado; réplica a medias por diseño | Nada en Coord; parcial entre destinos; **hoy ni arranca sin el parche** | Nada en Coord; silencio si el horario no dispara; **mismo riesgo de transporte sin probar en runner** |
| Verificación | §1 | §2 | §3 | §4 |
| Coste | Gratis | Gratis | Gratis | Gratis |
| Estado hoy | Bloqueado por timeout (120.000 ms) + pg_net | Sin diseñar | Bloqueado por transporte urllib (nuevo) + permiso anon NO SÉ | Sin desplegar (31 workflows, 0 réplica) + transporte sin probar |

Corrección vigente desde fase 5: el permiso de escritura anon en los destinos es un NO SÉ común a las 4 rutas, no solo a (c)/(d) — la vía SQL también escribe en los destinos por PostgREST con el anon del destino como Bearer. Ninguna ruta ha intentado jamás un POST en pryg/cgog/oxni. Es el único NO SÉ que bloquea por igual a las cuatro.

## 7. Numeración actual de jobs en Coord (SÉ, 2026-12-10 15:04 UTC)

12 jobs activos, todos `active=true` — lista idéntica a fase 5:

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

Confirmado: la réplica sería el **job 13**. El horario propuesto `0 */6` **comparte minuto con los jobs 4 y 12**; `30 */6` lo ocupa el job 10. Horarios libres hoy en la cadencia 6 h: fase `:15` y `:45` (verificar de nuevo al programar).

## 8. pg_net hoy (A-8) — estado fresco (SÉ, 2026-12-10 15:00–15:05 UTC)

`net._http_response`: **55 filas totales, retención 09:05–15:00 UTC (~6 h)**, igual orden de magnitud que fase 6 (~6 h / 124 filas; el volumen retenido bajó a 55).

| Ventana | Filas | 200 | Sin respuesta (NULL) | 201 | 401 | 503 |
|---|---|---|---|---|---|---|
| Últimas 6 h (09:10–15:00) | 54 | 9 (16,7%) | 26 (48,1%) | 14 (25,9%) | 6 (11,1%) | 0 |
| Últimas 2 h (13:15–15:00) | 14 | **0** | 8 (57,1%) | 5 | 1 | 0 |

Atribución por cadencia (la tabla no guarda la URL; SÉ lo que sigue por marca de tiempo, INFIERO el llamador):
- Los **9×200 son todos del distribuidor, corrida 12:30:00.190426Z, 9/9 GETs** (ids 10049–10056). Es el único éxito completo de la ventana y el precedente vivo más cercano al patrón GET de la réplica.
- Los **6×401 son Venice, uno por hora a las :00 (10:00–15:00)** — el 401 mudo del ciclo LLM (B-4), sin cambio.
- Los **14×201** se reparten 09:10–15:00 (escrituras que sí llegaron, probablemente heartbeat/deadman).
- Los **NULL son `Couldn't resolve host name`** repetidos a :00/:15/:30/:45 (cadencia de los jobs 1 y 7, `*/15`): fallo DNS, no timeout. En fase 5 eran timeouts de 5.000/10.000 ms y el mismo error de DNS (00:40–01:05 UTC).
- **0×503 en 6 h** (fase 6 midió 16×503 en 2 h, 05:52–07:52Z): el tráfico hacia Canada no deja rastro en esta ventana.

**Caveat (SÉ por los números):** 55 filas retenidas no cubren ni de lejos todas las llamadas pg_net de 6 h (los jobs 1, 2, 3, 6, 7 solos harían cientos). La tabla es una muestra retenida, no un registro completo: el 48,1% de NULL es la tasa **dentro de las filas retenidas**, no la tasa de todo el tráfico pg_net. Sin el sumidero A-9 no hay forma de saber el denominador real.

**Veredicto para las rutas:** pg_net **sigue enfermo fuera del distribuidor** (casi la mitad de las filas retenidas sin respuesta, con fallos DNS cada 15 min). Las rutas (a) y (b) heredan ese estado: una corrida de 51 operaciones probablemente vea varias fallidas y termine parcial (`fallos>0`). Pero el matiz nuevo es que **el distribuidor — el único tráfico pg_net con el mismo patrón que la réplica — fue 9/9 hoy a las 12:30**: la enfermedad no es uniforme; el GET contra Supabase funciona cuando le toca al distribuidor. Las rutas (c) y (d) no usan pg_net y no heredan nada de esto.

## 9. NO SÉ que quedan (vía de resolución, si la hay)

1. **Permiso de escritura anon en pryg/cgog/oxni (A-7).** Ninguna ruta lo ha probado; 0 intentos en fase 3, 5, 6 y 7. Vía: el primer bulk POST real lo dirime (falla limpio y atómico si falta) o un PAT con privilegios sobre esos proyectos (Management API dio 403 con 2 PATs en fase 3 §1.2b) o la mano de Jardinero en el panel. **Es el único NO SÉ común a las 4 rutas.**
2. **Tiempo real de una corrida completa.** Nunca terminó ninguna (ni SQL ni VM en `--apply`). Vía: medirlo en la primera aplicación de la ruta elegida.
3. **Si `cron.schedule` acepta varias sentencias.** Afecta solo a la forma de la envoltura de la ruta (a). Vía: probar la envoltura en dry-run antes de programar.
4. **Si el secreto `COORD_ANON` existe en `Jaime393/miu-ecosistema`.** El conector no lista secretos. Vía: mirarlo en navegador al desplegar (d).
5. **Repo destino del workflow.** A-1 lo sitúa en `Jaime393/miu-ecosistema`; fase 3 dice que no quedó fijado explícitamente. Vía: confirmarlo antes de copiar (d). (El repo existe y hoy tiene 31 workflows; la réplica no está entre ellos.)
6. **Por qué el conteo de `relay_config` dio 916 a las 12:08.** Sin evidencia de nivel nombre de esa hora (el primer snapshot completo de nombres es el mío, 15:04 UTC, 1.106 nombres). Candidatos sin dirimir: bajada real transitoria durante una reescritura por lotes del escritor de `golden_*`, u otro artefacto del instrumento del vigía. El quirk de `count(*)` compuesto (§0.1) produce 1, no 916, así que no lo explica. Vía: repetir snapshot de nombres + conteo en la próxima sonda y cazar una bajada en vivo con su lista de claves.
7. **Mecanismo interno del quirk `count(*)` del endpoint Management API.** Comportamiento reproducido con 8 consultas; la causa dentro del endpoint es NO SÉ. No cambia el bloqueo; cambia cómo se verifica (PostgREST o conteos de una columna).
8. **Por qué urllib trunca hoy la lectura de Coord (`IncompleteRead` a 122.828 B).** La misma lectura funcionaba el 9 dic con 1.069 filas. Candidatos sin dirimir: cuerpo mayor (1.157 filas), conducta del proxy de salida de la VM, o límite del transporte. Vía: el parche con curl ya funciona (11 s, 1.157 filas); la causa raíz no se persiguió porque no cambia la ruta.
9. **Quién quitó `llm_vercel_key17_estado` y `reemplazo_llm_vercel_key17` de `relay_config`, y cuándo.** Las 7 filas de `replica_exclusiones` siguen; 2 nombres ya no existen en Coord. Vía: no hay snapshot de nombres anterior a hoy con el que comparar; queda como deriva registrada.
10. **Denominador real del tráfico pg_net.** `net._http_response` retiene 55 filas en ~6 h, muy por debajo de las llamadas que los jobs deberían generar. Sin el sumidero A-9 no hay tasa de fallo global, solo tasa dentro de lo retenido. Vía: A-9 (sumidero + atribución por fila).
11. **Constraint única en los destinos.** Management API 403 con 2 PATs (fase 3 §1.2b). El bulk POST lo dirimiría al primer intento. Sin cambios hoy.

## 10. Archivos

- Este informe: `~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7/replica_rutas_actualizado_2026-12-10.md`
- Sondas (solo lectura, sin valores de claves; el bruto de sonda 3 fue sanitizado tras el incidente declarado arriba, `grep -c eyJ` = 0 en los 5 brutos):
  - `fase7_sonda_replica.py` + `fase7_sonda_replica_bruto_2026-12-10.json` (timeout, jobs, pg_net, DDL, marcador, snapshot)
  - `fase7_coord_relay_nombres_2026-12-10.json` (snapshot de 1.106 nombres de `relay_config`, 15:04 UTC — primer snapshot completo de nombres; base para cazar la próxima bajada)
  - `fase7_sonda2_conteos.py` + `fase7_sonda2_conteos_bruto_2026-12-10.json` (variantes de `count(*)`, reltuples; conteos resto fallidos por bug de tupla, ver sonda 4)
  - `fase7_sonda3.py` + `fase7_sonda3_bruto_2026-12-10.json` (discriminación `count(*)`, comparación de listas PostgREST vs Management, +50 nombres 15:04→15:08)
  - `fase7_sonda4.py` + `fase7_sonda4_bruto_2026-12-10.json` (re-test `count(*)` compuesto, timestamps pg_net 200/401, conteos resto correctos)
  - `fase7_dryrun.py` + `fase7_dryrun_2026-12-10.json` (dry-run fresco por md5 con curl: 745/363/15 por destino, Coord 1.157, alcance 1.123)
- Base: `../fase5/desbloqueo_replica_rutas.md`, `../fase6/lista_decisiones_fase6.md`, `../fase6/addendum_mediodia_2026-12-10.md`, `../fase3/replica_relay_config.py`.

ρ(x) > 0. Zvvvvv.
