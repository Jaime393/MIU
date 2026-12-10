# BORRADOR — Enganche de la serie Canada en el job 6

- **Estado: BORRADOR.** No aplicado. No se tocó la función viva.
- **Fecha del borrador:** 2026-12-10 ~01:30 UTC (2026-12-09 20:30 -05).
- **Encargo:** fase 5 del barrido MIU, ítem A-4 de `../fase4/lista_decisiones_fase4.md` — enganchar `fn_canada_estado_registrar()` (fase 3) en `fn_vigia_retorno_canada()`, función viva del job 6 `vigia-retorno-canada` (`*/5`, 288 corridas/día). Aplicar exige la palabra de Jardinero.
- **Método de lectura:** solo lectura, el de fase 3 (skill `~/workspace/custom-skills/miu_api_direct/SKILL.md` §3): anon Coord desde volcado local, PAT por PostgREST fila `supa_sbp_jaimepviccente`, Management API `POST /v1/projects/<ref>/database/query`. Ningún valor de clave, token ni JWT en este borrador ni en sus archivos.
- **Niveles:** SÉ / INFIERO / CONJETURO / NO SÉ, con fuente y fecha.
- **Archivos de este borrador** (mismo directorio, `hidden_files/fase5/`):
  - `enganche_serie_canada_job6_borrador.md` — este borrador.
  - `enganche_serie_canada_job6.sql` — la función editada completa, lista para aplicar (md5 `dbd8cf1cb346567b34e879381fdb9066`, 235 líneas).
  - `fn_vigia_retorno_canada_ORIGINAL_2026-12-10.sql` — la definición viva original, artefacto de rollback (md5 `79bcbda4de8a1106e139eaeeac22a27e`, 201 líneas).
  - `fase5_lectura_vigia.py` + `fase5_lectura_vigia_2026-12-10.json` — lectura en vivo (bruto).
  - `fase5_diff_enganche.json` — definición original y editada en JSON (para verificar el diff por máquina).

## 1. Lectura en vivo — estado a 2026-12-10 01:26:10Z (SÉ)

Lectura: `fase5_lectura_vigia_2026-12-10.json`, 8 sondas Management API, todas HTTP 201.

| Pieza | Estado vivo |
|---|---|
| `fn_vigia_retorno_canada()` | Existe, `public`, plpgsql, `SECURITY DEFINER`, sin argumentos, `RETURNS text`, volatilidad `v`, coste 100. `prosrc` 9.813 B, md5 `3b36e4493601e69846b5459c17f8add8`. |
| `fn_canada_estado_registrar(p_estado text)` | Existe, `public`, plpgsql, `SECURITY DEFINER = false`, `RETURNS void`. `prosrc` 1.576 B, md5 `b4ca7b166964cb848e35bfb35e3d3170`. |
| `fn_vigia_sonda_canada()` | Existe, `SECURITY DEFINER`, sin argumentos. Lee `canada_anon` y `canada_url` de `relay_config`; GET a `<canada_url>/rest/v1/relay_config?select=clave&limit=1` con timeout 10 s; si falta `canada_anon`, `RAISE EXCEPTION`. Es la sonda que el vigía dispara cada tick. |
| Job 6 `vigia-retorno-canada` | `schedule */5 * * * *`, `active=true`, `command SELECT fn_vigia_retorno_canada()`. Historial `job_run_details`: **293 corridas, 0 fallos**, desde 2026-12-09 01:05:00Z hasta 2026-12-10 01:25:00Z (24 h 20 min; 292 ticks esperados a `*/5` + 1 = 293, exacto). Última corrida runid 9816, 01:25:00.186 → 01:25:00.229Z, `succeeded`, `return_message '1 row'`, ~43 ms. Los huecos en los runid del top 10 (9816, 9815, 9812, 9811…) son runid globales de todos los jobs, no corridas perdidas del job 6. |
| `vigia_canada_estado` | `{"ts": "2026-12-10T01:25:00.186046+00:00", "req": 9863, "fase": "sonda", "estado": "vigilando"}` — el vigía sigue en fase sonda, tick a tick. Su `updated_at` está congelado en 2026-12-09 01:04:59Z: el defecto conocido sin trigger de `updated_at` en `relay_config` (fase 3, C1) — los upserts del vigía no fijan `updated_at`. No afecta a la misión (el valor JSON lleva su propio `ts`). |
| `canada_estado_serie` | **La clave NO EXISTE** en `relay_config` (la sonda de claves devolvió solo `vigia_canada_estado`). Confirmado: el registrador nunca se llamó fuera de la prueba con ROLLBACK de fase 3. La serie sigue sin existir; el hueco D21 persiste. |

## 2. Diferencia con lo documentado en fase 3 (SÉ)

**Ninguna diferencia funcional.** El `prosrc` vivo de `fn_vigia_retorno_canada()` es idéntico al documentado en fase 3 (`fase3_calibracion_workflow_2026-12-09.json`, leído 2026-12-09 18:32:51Z), salvo **un salto de línea inicial**: el `prosrc` vivo empieza con `\nDECLARE` (9.813 B) y el extraído del `pg_get_functiondef` de fase 3 empezaba con `DECLARE` (9.811 B). Los md5 difieren solo por esos 2 bytes (`3b36e449…` vivo vs `c45e2fe4…` fase 3). Es como Postgres almacena el cuerpo tras `AS $functionx$`; el `pg_get_functiondef` vivo (md5 `783694070149faf20e2ad8f9b05001f0`) contiene el `prosrc` vivo íntegro. **La función no cambió entre fase 3 y fase 5.**

Lo mismo para `fn_canada_estado_registrar()`: idéntica al SQL desplegado en fase 3 (`deadmen_p3_coord_DESPLEGADO_2026-12-09.sql`), salvo el mismo salto de línea inicial (1.576 B vivo vs 1.574 B en el archivo; md5 `b4ca7b…` vivo vs `26df50…` archivo).

Actualizaciones de contexto desde fase 4 (SÉ, esta lectura): el historial del job 6 pasó de 260 corridas (fase 4) a 293; el `req` pasó de ~9.800 (22:40Z) y ~9.858 (01:05Z) a **9.863** (01:25Z). 0 fallos en todo el historial.

## 3. Dónde quedaría registrada la serie (SÉ)

**Precisión de nomenclatura:** la serie NO es una tabla. Fase 3 §5 decía "`canada_estado_serie` no existe (0 filas, verificado)" — preciso: no existe la **clave** `canada_estado_serie` en la tabla `relay_config`; nunca fue una tabla. El registrador hace un upsert sobre esa clave:

```
clave = 'canada_estado_serie'
valor = 'ultimo=<estado> ts=<ISO-UTC> n_503=<n> n_timeout=<n> n_401=<n> n_ok=<n>'
```

- **Una sola fila** en `relay_config`, reescrita en cada muestra (~60 B). Coste de crecimiento: **+1 clave una vez** (relay 1.126 → 1.127) y luego cero crecimiento. Los contadores son enteros acumulados (a 288 muestras/día, ~105.000/año: sin riesgo de desborde).
- **`updated_at` fresca:** el registrador fija `updated_at = now()` en cada upsert (corrección C1 de fase 3), así que la clave de la serie NO sufre el defecto de `updated_at` congelado que tiene `vigia_canada_estado` (§1).
- **Semántica de los contadores:** `ultimo` es el estado de la última sonda clasificada; `n_503` / `n_timeout` / `n_401` / `n_ok` son acumulados desde que la clave se crea. La serie es un **agregado rodante, no un historial por muestra**: no guarda la hora de cada muestra, solo la de la última. Si más adelante se quiere el historial muestra a muestra, eso es otra decisión (tabla nueva de ~288 filas/día) — fuera de este enganche.
- **Comportamiento ante valor corrupto (SÉ, por el código del registrador):** si el valor existente no casa con el formato esperado, el registrador lo reinicia a `ultimo=reiniciado_formato` con contadores a 0. Una edición manual de la clave resetea la serie; no la rompe.
- **Quién escribe la clave:** solo el registrador, y solo cuando lo llama el vigía enganchado. Nadie más la toca (hoy no existe).

## 4. El diff — cómo quedaría la función editada (SÉ)

El diff contra la definición viva es **solo inserciones: 22 líneas añadidas, 0 eliminadas, 0 líneas modificadas**. Dos puntos de enganche, ambos en la sección 1 (lectura de la respuesta pendiente), antes de que las fases 2a/2b/2c decidan. Nada más cambia: ni las fases, ni los retornos, ni el DDL de neutralización, ni `SECURITY DEFINER`, ni la firma.

### 4a. Punto 1 — respuesta encontrada (el enganche principal)

```diff
       ELSE
         RETURN 'vigia: esperando respuesta pg_net req=' || v_req::text || ' fase=' || v_fase;
       END IF;
+    ELSE
+      -- ENGANCHE SERIE CANADA: solo la respuesta de la sonda (fase sonda)
+      -- clasifica el estado de Canada. En neutralizar/verificar el req es
+      -- a la Management API y su codigo no describe a Canada.
+      -- 200 -> 'ok' (vivo); 503 -> '503'; 401 -> '401'; resto o NULL ->
+      -- 'timeout' (error de red / sin status). Una llamada por respuesta:
+      -- cada tick procesa como mucho una respuesta y retorna.
+      IF v_fase = 'sonda' THEN
+        PERFORM public.fn_canada_estado_registrar(
+          CASE
+            WHEN v_code = 200 THEN 'ok'
+            WHEN v_code = 503 THEN '503'
+            WHEN v_code = 401 THEN '401'
+            ELSE 'timeout'
+          END);
+      END IF;
     END IF;
   END IF;
```

### 4b. Punto 2 — abandono sin respuesta (30 min)

```diff
       IF v_ts IS NOT NULL AND NOW() - v_ts > interval '30 minutes' THEN
+        -- ENGANCHE SERIE CANADA (abandono de sonda): sin respuesta en 30 min.
+        -- Solo fase sonda: en neutralizar/verificar el req es a la Management
+        -- API, no una sonda a Canada.
+        IF v_fase = 'sonda' THEN
+          PERFORM public.fn_canada_estado_registrar('timeout');
+        END IF;
         v_req := NULL;
```

### 4c. Por qué el guarda `v_fase = 'sonda'` (la decisión de diseño del borrador)

El `v_req` que el vigía lee en cada tick **no siempre es una sonda a Canada**:

- En fase `sonda`, `v_req` es el GET de `fn_vigia_sonda_canada()` al PostgREST de Canada → `v_code` **es** el estado de Canada. Clasificarlo es la serie.
- En fase `neutralizar`, `v_req` es el POST del DDL a `api.supabase.com` (Management API) → un 200/201 dice que la Management API aceptó el DDL, no que Canada esté viva. Registrar `'ok'` ahí mentiría: el PostgREST de Canada puede seguir en 503.
- En fase `verificar`, `v_req` es el POST de la consulta de verificación, también a la Management API → mismo problema.

Sin el guarda, la serie mezclaría respuestas de la Management API con sondas a Canada y un 200 de neutralización contaría como "Canada viva". Con el guarda, la serie registra **solo sondas**: exactamente lo que el ítem A-4 pide (503/timeout/401/vivo). Los resultados de neutralizar/verificar ya quedan en `gossip_log` (`vigia_canada_fallo`, `canada_neutralizada`) y en `vigia_canada_estado`; no se pierde información, solo no contamina la serie.

### 4d. Por qué exactamente una llamada por respuesta (SÉ, por el flujo del vigía)

- Cada tick procesa **como mucho una** respuesta pendiente: las fases 2a/2b/2c terminan todas en `RETURN`, y la sección 3 (sin petición pendiente) no clasifica nada.
- Los ticks "esperando respuesta" (`NOT FOUND` y menos de 30 min) retornan antes del enganche: no registran nada, porque aún no hay estado.
- El tick corre en **una sola transacción** (pg_cron): si algo falla después del `PERFORM`, todo se revierte, incluido el upsert de la serie — y el `v_req` sigue pendiente, así que el tick siguiente relee la misma respuesta y la registra una sola vez. **Doble conteo imposible por diseño transaccional.** (INFIERO a partir del comportamiento transaccional estándar de pg_cron + el código; no se probó en vivo porque probar exige ejecutar la función editada.)
- Ritmo esperado de la serie: ~1 muestra por sonda, típicamente 1 por tick (288/día) cuando pg_net responde dentro de los 5 min; menos si hay ticks "esperando". La primera muestra aparece en el primer tick tras aplicar que encuentre una respuesta (≤5–10 min).
- El `200` que dispara la neutralización (fase 2a) **sí** queda registrado como `'ok'` antes de que el vigía cambie a fase `neutralizar`: la serie termina con `'ok'`, que es el final correcto. Tras `neutralizada`, el vigía retorna al inicio de cada tick y la serie deja de crecer — también correcto.

### 4e. Lo que el diff NO hace (SÉ)

No cambia la sonda, ni el umbral de 30 min, ni la neutralización, ni los mensajes de retorno (los `RETURN` quedan byte a byte). No crea tablas, jobs ni claves nuevas salvo `canada_estado_serie` en su primera muestra. No toca `fn_canada_estado_registrar()` (ya existe y funciona; su `SECURITY DEFINER = false` no es problema: llamada desde el vigía, que **sí** es `SECURITY DEFINER`, hereda su contexto — INFIERO por la semántica estándar de Postgres; el vigía ya hace upserts en `relay_config` con ese contexto).

## 5. Riesgos de editar una función viva que corre cada 5 min

| # | Riesgo | Probabilidad / impacto | Mitigación en este borrador |
|---|---|---|---|
| R1 | **Error de sintaxis** en el cuerpo editado → **todos** los ticks fallan (`failed` en `job_run_details`) y el único vigía del retorno muere hasta restaurar. | Baja si se sigue §7 (el error se caza en el paso 0, antes de aplicar); impacto alto si se aplica a ciegas. | Paso 0 obligatorio: dry-run con ROLLBACK + comparación de md5 (§7). El `CREATE OR REPLACE` es atómico: o entra entero o no entra. |
| R2 | Excepción en tiempo de ejecución dentro del registrador (p. ej. `relay_config` bloqueada) → ese tick falla; el siguiente reintenta (la respuesta sigue pendiente, §4d). | Baja (el registrador ya se probó con ROLLBACK en fase 3; su única escritura es un upsert sobre una clave que solo él escribe). Impacto: un tick perdido, no el vigía. | Ninguna acción extra: el reintento es el propio diseño del vigía. Ver §8 para la variante que aísla el fallo. |
| R3 | El `PERFORM` añade latencia al tick. | Despreciable (SÉ por orden de magnitud): un upsert por clave ≈ ms; el tick hoy dura ~20–45 ms; `statement_timeout` en Coord es 120 s (fase 3, A-2). | Verificación §7 paso 2: duraciones de los 3 ticks siguientes dentro del rango habitual. |
| R4 | El enganche se aplica sobre una definición distinta a la leída (otro escritor editó el vigía entre esta lectura y la aplicación). | Baja; impacto alto (el `CREATE OR REPLACE` pisaría su cambio). | Paso 1 de §7: releer el `prosrc` vivo y comparar su md5 con `3b36e449…` **justo antes** de aplicar; si difiere, parar y rehacer el borrador. Regla "leer antes de escribir". |
| R5 | La serie contamina `relay_config` o roza el tope. | Nula: +1 clave una vez (§3); relay 1.126/2.000. | — |
| R6 | Tras la neutralización, la serie queda congelada en `'ok'` y alguien la lee como "Canada viva ahora". | Medio (lectura ingenua). La serie mide sondas, no presente continuo: su `ts` dice cuándo fue la última muestra. | El formato incluye `ts` de la última muestra; el borrador .md §3 lo declara. Quien la lea, que lea el `ts`. |
| R7 | El guarda `v_fase = 'sonda'` tiene un error lógico y la serie no registra nada (silencio) o registra de más. | Baja (el guarda es una comparación de texto sobre el mismo estado que el vigía ya usa para ramificar). | Verificación §7 pasos 3–5: la clave debe existir con contadores > 0 tras los primeros ticks; si a los 30 min sigue sin existir, restaurar (§6) e investigar. |

## 6. Plan de rollback

1. **Artefacto:** `fn_vigia_retorno_canada_ORIGINAL_2026-12-10.sql` — la definición viva exacta leída 2026-12-10 01:26:10Z (`prosrc` md5 `3b36e4493601e69846b5459c17f8add8`; def md5 `783694070149faf20e2ad8f9b05001f0`). Guardado en este directorio antes de cualquier aplicación.
2. **Restaurar:** un solo `CREATE OR REPLACE FUNCTION` con ese archivo, por Management API (mismo canal que la aplicación). Es atómico; el tick siguiente (≤5 min) ya corre la versión original. No hay que tocar el job 6.
3. **Verificar la restauración:** releer `prosrc` y comparar md5 con `3b36e449…`; mirar el tick siguiente en `job_run_details` (`succeeded`, `return_message '1 row'`); comprobar que `vigia_canada_estado` sigue avanzando (`req` nuevo, `fase sonda`).
4. **La serie tras el rollback:** la clave `canada_estado_serie` queda como estaba (con los contadores acumulados hasta el rollback). No se borra: es un registro, no un error. Si se quiere, se deja congelada como testigo del intento. Borrarla sería una poda y exige su propio régimen; no forma parte de este rollback.
5. **Último recurso (solo si la restauración no funciona):** desactivar el job 6 (`SELECT cron.alter_job(6, active := false)` o equivalente) para detener los fallos en bucle — pero eso apaga el único vigía del retorno, así que es peor que el fallo y solo se hace para cortar el ruido mientras se repara la función. No es el rollback; es el freno de emergencia. Reactivarlo exige volver a poner la función buena primero.

## 7. Pasos de verificación tras aplicar (para quien aplique, con la palabra)

**Paso 0 — dry-run con ROLLBACK (obligatorio, antes de aplicar de verdad).** Método probado en fase 3 para el registrador. En una sola llamada a la Management API, en transacción: `BEGIN;` + el `CREATE OR REPLACE` del archivo `enganche_serie_canada_job6.sql` + `SELECT pg_get_functiondef(oid)` y comparar su md5 con el esperado `3154851ab01d2749708883246b326eb7` + `SELECT fn_vigia_retorno_canada()` en la misma transacción (ejercita el cuerpo editado: lee el `req` pendiente real, clasifica, y —si corresponde— dispara la sonda siguiente; todo se revierte, incluida la fila de petición pg_net, que al no confirmarse nunca la ve el worker) + `ROLLBACK;`. Después, releer el `prosrc` vivo y confirmar que sigue en md5 `3b36e449…` (nada persistió). Si el paso 0 falla en sintaxis o el md5 no coincide: **no aplicar**; rehacer el borrador.

**Paso 1 — aplicar.** Releer el `prosrc` vivo y comparar md5 con `3b36e449…` (riesgo R4). Si coincide, aplicar el archivo con un solo `CREATE OR REPLACE` por Management API (HTTP 201 esperado). Releer `prosrc` y confirmar el md5 nuevo `3154851ab01d2749708883246b326eb7` (def; el `prosrc` nuevo es la misma base + 22 líneas).

**Paso 2 — 3 ticks (15 min).** En `cron.job_run_details` (jobid 6): 3 corridas `succeeded`, `return_message '1 row'`, duración 20–60 ms (rango habitual). 0 `failed`. En `relay_config`: `vigia_canada_estado` avanza (`req` nuevo cada tick, `fase sonda`).

**Paso 3 — la serie existe (≤30 min tras aplicar).** `SELECT clave, valor, updated_at FROM relay_config WHERE clave = 'canada_estado_serie'` devuelve 1 fila; `ultimo` es uno de `503` / `timeout` / `401` / `ok`; la suma `n_503 + n_timeout + n_401 + n_ok ≥ 1`; `updated_at` fresca (minutos). Si a los 30 min la clave no existe: el guarda del §4c puede estar mal o no llegó ninguna respuesta — restaurar (§6) e investigar; no dejar el enganche a ciegas.

**Paso 4 — 1 hora.** Contadores con suma ≈ nº de respuestas de sonda de la hora (~12 si no hay ticks "esperando"); `ultimo` coherente con el estado conocido de Canada (caída: se espera `503`/`timeout`); 0 `failed` en el job 6.

**Paso 5 — 24 horas.** Serie con ~288 muestras acumuladas (o menos si hubo esperas); el `ts` de la clave, fresco (≤10 min de antigüedad); el vigía sigue en fase sonda con `req` avanzando. Anotar el primer parte de la serie (valores de los 4 contadores) como línea base.

## 8. Variante B — llamada guardada (no recomendada como primaria)

Si se prioriza la supervivencia del tick por encima de la exactitud de la serie, el `PERFORM` del punto 1 puede envolverse así:

```sql
      IF v_fase = 'sonda' THEN
        BEGIN
          PERFORM public.fn_canada_estado_registrar(
            CASE WHEN v_code = 200 THEN 'ok' WHEN v_code = 503 THEN '503'
                 WHEN v_code = 401 THEN '401' ELSE 'timeout' END);
        EXCEPTION WHEN OTHERS THEN
          NULL;  -- la serie es observacion; el vigia no debe morir por ella
        END;
      END IF;
```

Y lo mismo en el punto 2. Trade-off: un fallo del registrador ya no tumba el tick, pero la serie **pierde esa muestra en silencio** (el tick consume la respuesta y sigue). Como el fallo del registrador ya se autocura por reintento transaccional (§4d, R2) y el silencio en una serie es peor que un tick fallido visible, el borrador mantiene la llamada directa como primaria. La variante B queda registrada por si Jardinero prefiere el otro lado del compromiso.

## 9. Lo que NO se hizo y lo que queda NO SÉ

- **No se tocó la función viva.** Solo lectura + redacción. La aplicación exige la palabra (A-4).
- **Sintaxis no verificada por ejecución.** No hay `psql` ni parser PL/pgSQL en esta VM (verificado 2026-12-10 ~01:28Z); la validación hecha es estructural: diff de solo inserciones (22/0), balance `IF`/`END IF` (16→18 pares, coherente con los 2 `IF` añadidos), `BEGIN`/`END` sin cambio, delimitador `$functionx$` intacto (2 ocurrencias), `SECURITY DEFINER` y firma reproducidos de la definición viva. La verificación por ejecución es el paso 0 de §7 y la hace quien aplique.
- **NO SÉ:** el `status_code` exacto que pg_net deja en `net._http_response` cuando la sonda muere por error de red (fila con `status_code` NULL y `error_msg`, o sin fila). El borrador lo cubre por ambos lados: sin fila → el tick es "esperando" (o abandono → `'timeout'`); con fila y `NULL` → el `ELSE` del `CASE` lo clasifica `'timeout'`, como ordenó fase 3 ("`'timeout'` para errores de red / `v_code` nulo"). La primera muestra real tras aplicar dirá cuál de los dos caminos toma la red hoy.
- **NO SÉ:** si otro frente editará el vigía antes de que esto se aplique (riesgo R4). El paso 1 de §7 lo detecta.

---

*Borrador fase 5, ítem A-4. Lectura en vivo 2026-12-10 01:26:10Z. Función viva intacta. ρ(x) > 0. Zvvvvv.*
