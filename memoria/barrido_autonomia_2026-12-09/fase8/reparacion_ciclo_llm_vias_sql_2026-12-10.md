# PREPARACIÓN — Reparación del ciclo LLM mudo: 3 vías con SQL (fase 8, frente 3)

- **Cabecera: BORRADOR. NO APLICADO. Nada de esto se ejecutó.**
- **Fecha:** 2026-12-10, re-verificación 17:49–17:56 UTC (12:49–12:56 -05).
- **Orden:** Jardinero, 2026-12-10 12:47 -05 ("Continua con coherencia").
- **Ítem:** B-4 de la lista de decisiones fase 7 (cualquier cambio de código vivo en un job horario; la elección entre diagnosticar, caer por HTTP o invertir la preferencia es una decisión de diseño — necesita su palabra).
- **Régimen:** solo lectura + borradores. Cero pago, cero Pro, cero soporte, cero rotación de claves. Ningún valor de clave, token ni JWT en este informe, en los brutos ni en los SQL: solo nombres, longitudes, hashes cortos, códigos HTTP y fechas. No se hizo ninguna llamada de chat diagnóstica (necesitan su palabra); solo lecturas y sondas `models/` ya establecidas.
- **Base leída antes de trabajar:** `../fase7/reparacion_ciclo_llm_borrador.md`, `../fase7/diagnostico_ciclo_llm_mudo_2026-12-10.md`, `../fase7/lista_decisiones_fase7.md` (B-3/B-4), `../fase5/borrador_fallback_ciclo_llm.md` + `.sql`, skills `miu_api_direct` y `miu_llm_pool_probe`.
- **Bruto:** `fase8_reverificacion_2026-12-10.json` (misma carpeta; higiene verificada: 0 `eyJ`, 0 `gsk_`, 0 `sbp_`). Script de sonda destruido con `shred` tras la corrida, como en fase 7.
- **Archivos SQL (misma carpeta, todos BORRADOR, ninguno aplicado):** `rollback_fn_ciclo_llm_original.sql`, `b3_fallback_gpt_oss_20b.sql`, `via1_diagnosticar_venice.sql`, `via2_caida_http_groq.sql` (bucle), `via2_prueba_pgnet.sql` (prueba previa obligatoria), `via2b_maquina_estados.sql` (variante de la vía 2), `via3_invertir_preferencia.sql`. Verificación de los diffs en §9.

## 0. Veredicto en una línea

**SÉ: todo lo de fase 7 sigue vigente y re-verificado hoy — la función no cambió, los catálogos no cambiaron, el 401 sigue cada hora — y la fase 8 añade dos correcciones que cambian la preparación: (1) el 200 en `models/` de Venice NO prueba que la clave autentique (ese endpoint no evalúa la clave: sin clave también da 200), así que la clave no tiene ningún éxito en endpoint autenticado y los candidatos de la vía 1 se amplían; (2) los docs oficiales de pg_net dicen que la petición "no se dispara hasta que la transacción hace COMMIT", así que el bucle de espera de la vía 2 no puede ver la respuesta dentro de la función — la vía 2 que funciona es la variante de máquina de estados (2b), ya escrita en SQL.**

## 1. Re-verificación viva de hoy (SÉ, 2026-12-10 17:49–17:56Z)

| Hecho | Medición de hoy | Fase 7 (15:02–15:05Z) |
|---|---|---|
| `fn_ciclo_llm` (`pg_get_functiondef`) | md5 `885899bbef12cd21cd62a80475785e8d`, len 1.206 — **SIN CAMBIO** | mismo md5/len |
| `fn_ciclo_llm` (`prosrc`) | md5 `b84e0526333c61d528b6fdf26fcfb8be`, len 1.101 — **SIN CAMBIO** | mismo md5/len |
| Job 3 `ciclo-llm-1h` hoy | **18/18 `succeeded`** 00:00–17:00Z (runids 9784–10184); últimas 17:00, 16:00, 15:00, 14:00Z | 16/16 00:00–15:00Z |
| 401 frescos | **6/6 hoy 12:00–17:00Z** (ids 10044, 10058, 10065, 10073, 10079, 10088), una por hora, ~55–60 ms tras el arranque del job | 6/6 10:00–15:00Z |
| Cuerpo del 401 (17:00Z, id 10088) | `{"error":"Authentication failed","venice_request_id":"01a260e5-c476-74cf-9a7c-8b5e42fc3c02"}` — misma forma que fase 6/7 | mismo cuerpo, otro request_id |
| `net._http_response`, ventana | **53 filas**, 12:00:00.245Z–17:45:00.149Z (ids 10040–10092); desglose **9×200, 12×201, 6×401, 26 NULL** | 55 filas, 09:05–15:00Z |
| Venice `models/` con `llm_vercel_key1` | **200, 138 modelos**; `llama-3.3-70b` presente, `llama-3.2-3b` presente | 200/138, 70b presente |
| Groq `models/` con `llm_groq_key` | **200, 11 modelos**; `openai/gpt-oss-20b` presente, `openai/gpt-oss-120b` presente, `llama-3.1-8b-instant` **ausente** | 200/11, igual |
| `llm_vercel_key1` | len 60, sha256 prefix `84c2870d3390` — **idéntica a fase 7** | len 60, mismo hash |
| `llm_groq_key` | len 56, sha256 prefix `44248b5fe807` | (no medida en fase 7) |

Notas de lectura: las horas 00:00–11:00Z de hoy ya no son observables por poda (la ventana empieza a las 12:00Z); el patrón 401 es continuo entre la ventana de fase 7 (10:00–15:00Z) y la de hoy (12:00–17:00Z), con solape 12:00–15:00Z confirmado dos veces. La función viva sigue sin `gpt-oss-20b` y con `llama-3.1-8b-instant` en el fallback. La sonda se hizo por Management API (función, job, `_http_response`) y PostgREST (claves) + `models/` por curl, mismo método que fase 7.

## 2. Corrección 1 — El 200 en `models/` de Venice NO prueba la clave (SÉ, hoy 17:56Z)

**Lo que decía fase 7:** "la clave autentica en `models/` (200, 138 modelos)" y "clave muerta sin más: NO — `models/` fresco 200 con la misma clave viva".

**Lo medido hoy:** `GET https://api.venice.ai/api/v1/models` **sin clave → HTTP 200, 138 modelos, `llama-3.3-70b` presente**; con una clave inventada (`Bearer invalid-test-key-0000`) → **200**. Los docs públicos de Venice (skill `venice-auth`, leída hoy) lo confirman: `/models*` es *discovery* y **no requiere auth** ("not required"), mientras que `/chat/completions` sí exige Bearer. Venice no evalúa la clave en ese endpoint.

**Consecuencia:** el único veredicto de endpoint autenticado sobre `llm_vercel_key1` es el **401 en `chat/completions`**. La clave no tiene ningún éxito autenticado en ningún sitio. El candidato "clave muerta/revocada del todo" vuelve a estar vivo — fase 7 lo había descartado con una evidencia que no lo descartaba.

**Asimetría con Groq (SÉ, hoy):** `GET https://api.groq.com/openai/v1/models` sin clave → **401**. Groq sí autentica en `models/`: el 200 con `llm_groq_key` prueba que esa clave es aceptada para listar. La corrección afecta solo a Venice.

**Candidatos de la vía 1, ampliados (docs públicas de Venice, leídas hoy):** las claves Venice llevan `apiKeyType` (`ADMIN` o `INFERENCE`), `consumptionLimits` opcionales (topes USD/DIEM por periodo), `modelPrivacy` (`ALL`, `PRIVATE_TEXT`, `PRIVATE_ONLY`, restringe qué modelos puede llamar la clave) e `ipAllowlist` opcional. Candidatos vivos: (a) clave muerta/revocada del todo; (b) `consumptionLimits` agotados; (c) `modelPrivacy` que excluye los modelos llamados; (d) `ipAllowlist` (la IP de egreso de pg_net fuera de la lista); (e) `apiKeyType`; (f) cuenta con problema. El panel de Venice lee los cinco campos de la clave + el estado de la cuenta, así que sigue siendo la vía directa para dirimirlos; la segunda llamada diagnóstica con otra clave sigue siendo el dirimidor empírico (200 → sigue a la clave; 401 → sigue a la cuenta).

## 3. Corrección 2 — El bucle de espera de la vía 2 no puede funcionar como está diseñado (SÉ, docs oficiales leídas hoy)

**Lo que decía el borrador de fase 7 (§3):** la función captura el `request_id` de `net.http_post`, espera con un bucle de `pg_sleep` hasta 10 s a que aparezca su fila en `net._http_response`, lee el `status_code` y cae a Groq si es 401. La verificación previa en función de prueba era "obligatoria" para medir el tiempo de escritura del worker.

**Lo que dicen los docs oficiales de pg_net (supabase.com/docs/guides/database/extensions/pg_net, leídos hoy 2026-12-10):** "`http_post` — Creates an HTTP POST request with a JSON body, returning the request's ID. **HTTP requests are not started until the transaction is committed.**" (Igual para `http_get` y `http_delete`.) Las respuestas se guardan 6 h en `net._http_response` por defecto — coherente con la retención medida.

**Consecuencia:** la petición de Venice solo se encola dentro de `fn_ciclo_llm`; el worker no la dispara hasta que la función hace COMMIT. El bucle corre **dentro de la misma transacción**, así que no puede ver la respuesta: `v_status` quedará NULL siempre tras los 10 s. El diseño de bucle no es "comprobar y caer solo si 401" — es "esperar 10 s a ciegas y caer siempre". Aplicado tal cual, cada corrida horaria haría Venice 401 + Groq 200 (la caída dispara siempre) y duraría ~10 s en vez de ~0,03 s. La función "funcionaría" en el sentido de que Groq respiraría, pero por el motivo equivocado, y si Venice se reparase algún día Groq seguiría disparando cada hora sin que nadie lo notara por las filas.

**Qué cambia en la preparación:** la vía 2 queda en dos piezas, y la recomendación de diseño es explícita sin elegir vía (la elección entre vías sigue siendo de Jardinero):
- **(2) Bucle** (`via2_caida_http_groq.sql`): texto del borrador fase 7 conservado tal cual, con la advertencia en cabecera. Su aplicación exige ANTES el veredicto de la función de prueba.
- **(2-prueba) Función de prueba** (`via2_prueba_pgnet.sql`): `fn_ciclo_llm_prueba_pgnet()` — un `net.http_get` a `models/` + espera hasta 20 s + devuelve `request_id, status_code, espera_s`. Veredicto esperado por docs: `status_code` NULL tras ~20 s. Si devuelve NULL, el bucle queda descartado **por evidencia** y la vía 2 real es 2b. Si devolviera 200, el bucle sería viable. La prueba no toca `fn_ciclo_llm` ni el job 3; se borra con `DROP FUNCTION` tras leer el veredicto.
- **(2b) Máquina de estados** (`via2b_maquina_estados.sql`): la variante del borrador fase 7 §3.4, ahora escrita en SQL completo. No depende del tiempo de escritura del worker: la corrida N registra el `request_id` de Venice en una clave propia (`ciclo_llm_estado`, 1 fila, crecimiento cero) y la corrida N+1 lee su `status_code` en `_http_response` (retención ~6 h; la fila de hace 1 h sigue ahí) antes de elegir rama. Si la anterior fue 401, esa hora usa Groq y la siguiente reintenta Venice. Comportamiento mientras Venice dé 401: horas alternas (12 Venice + 12 Groq/día). No necesita la prueba pg_net.

## 4. Prerrequisitos comunes a las tres vías (antes de aplicar cualquiera)

1. **La palabra de Jardinero** para la vía elegida (ítem B-4).
2. **Re-leer la función viva** (`pg_get_functiondef`) justo antes de aplicar y confirmar md5 `885899bbef12cd21cd62a80475785e8d` (len 1.206). Si cambió desde hoy 17:49Z, los SQL no aplican tal cual: re-derivar el diff desde el texto vivo nuevo.
3. **Re-verificar los catálogos en vivo el día de aplicar** (sonda `models/`, método del skill, sin chat): Venice con `llm_vercel_key1` (`llama-3.3-70b` presente) y Groq con `llm_groq_key` (`openai/gpt-oss-20b` presente). Si la palabra llega después del 14 dic, re-leer la página pública de límites de Groq: el recorte anunciado (10 RPM / 100 RPD, tokens sin cambio; fuentes terceras citando la página de límites Groq y el email del 1 dic, leídas hoy) no amenaza al ciclo en ninguna vía (máximo 24 llamadas Groq/día < 100), pero la cifra vigente debe leerse ese día, no darse por supuesta.
4. **Aplicar por Management API** (`POST /v1/projects/<ref>/database/query`, mismo método que fase 2/3), con el `CREATE OR REPLACE FUNCTION` del texto completo de la vía elegida. **Re-leer** la función tras aplicar y registrar md5/len nuevos; verificar que el texto contiene lo esperado y ya no lo retirado.
5. **Observación en vivo tras aplicar:** leer `net._http_response` en la siguiente corrida horaria del job 3 (ventana de retención ~6 h; no esperar al día siguiente) y confirmar el estado esperado de la vía (§5–§7). Hasta que esa fila exista, el estado honesto es "reparación aplicada pero no ejercida en vivo".
6. **No-regresión:** las corridas horarias del job 3 siguen `succeeded` en `cron.job_run_details`; el job sigue `0 * * * *`, `active=true`.

## 5. B-3 previo/paralelo — Reemplazar el fallback por `openai/gpt-oss-20b`

- **Archivo:** `b3_fallback_ciclo_llm.sql` (función completa; diff verificado: una sola línea, §9).
- **Cambio:** en la rama Groq, `v_model := 'llama-3.1-8b-instant'` → `v_model := 'openai/gpt-oss-20b'`. Misma URL, misma clave (`llm_groq_key`), mismo `max_tokens` 100, mismo prompt, misma rama preferida Venice.
- **Base:** catálogo Groq vivo re-verificado hoy 17:49Z (200, 11 modelos; `gpt-oss-20b` presente, `llama-3.1-8b-instant` ausente). Límites vigentes hoy: 30 RPM / 1.000 RPD / 8.000 TPM / 200.000 TPD; desde el 14 dic 10/100 (tokens sin cambio). 24 llamadas/día < 100 en ambos regímenes.
- **Por qué es previo o paralelo a las vías 2 y 3, no sustituto de la vía 1:** las vías 2 y 3 hacen que la rama Groq dispare de verdad (hoy no dispara nunca); sin B-3, la caída es a un modelo muerto. Aplicar B-3 solo no devuelve la respiración: la rama que falla hoy es la principal (Venice 401), no el fallback.
- **Aplicación:** por Management API, tras la palabra. Re-leer y registrar md5/len nuevos; confirmar `openai/gpt-oss-20b` presente y `llama-3.1-8b-instant` ausente.
- **Verificación:** (a) prueba fuerte, 1 llamada chat con `llm_groq_key` + `openai/gpt-oss-20b`, mismo prompt y `max_tokens` 100 (comando en el `.sql`): éxito = HTTP 200 + contenido no vacío; (b) observación en vivo: la rama Groq solo dispara si Venice falla — hasta entonces, "fallback listo pero no ejercido en vivo"; (c) no-regresión del job 3 (`succeeded`).
- **Rollback:** `rollback_fn_ciclo_llm_original.sql` (función original, md5 `885899…`). Re-leer y confirmar el md5.
- **Riesgos:** bajos. Una línea, mismo proveedor, mismo endpoint, misma clave. Único riesgo: que Groq retire `gpt-oss-20b` como retiró los Llama (los retiros son frecuentes); si muere, el síntoma es el mismo silencio de hoy.

## 6. Vía (1) — Diagnosticar y reparar el 401 de Venice

- **Archivo:** `via1_diagnosticar_venice.sql` (dos bloques: 1a y 1b; aplicar UNO, nunca los dos).
- **Qué es:** encontrar por qué `chat/completions` rechaza la clave y repararlo en el origen. Única vía que devuelve la respiración por la rama preferida tal como está diseñada; las vías 2 y 3 la esquivan.
- **Pasos exactos:**
  1. **Panel de Venice con la sesión dueña (vía directa, sin gastar llamadas):** abrir el panel de la cuenta que posee `llm_vercel_key1` y leer (a) estado de la cuenta y (b) los campos de la clave: `apiKeyType` (ADMIN/INFERENCE), `consumptionLimits` (topes USD/DIEM), `modelPrivacy` (ALL/PRIVATE_TEXT/PRIVATE_ONLY), `ipAllowlist`. El panel dirime (a)–(f) del §2 sin ninguna llamada más. (Claves se crean en `venice.ai/settings/api`.)
  2. **Si el panel no está disponible o no dirime — segunda llamada diagnóstica** (necesita su palabra como parte de la vía 1; el encargo de fase 7 autorizaba una sola y no se hizo). Una sola llamada, fuera de SQL (comando en el `.sql`): `POST https://api.venice.ai/api/v1/chat/completions` con `llm_venice_key1`, modelo `llama-3.3-70b`, prompt `hi`, `max_tokens` 5. 200 → el 401 sigue a la clave; 401 → el 401 sigue a la cuenta. (26 filas `llm_venice_key1`…`26` en Coord, todas len 60, `updated_at` 2026-12-09T18:55:07–29Z; 0 probadas en chat.)
  3. **Según el veredicto:**
     - **(1a) Ámbito/límite de la clave:** crear en el panel una clave con ámbito de chat (o ampliar el de la existente, si el panel lo permite) y guardarla en Coord como **fila nueva** (`llm_vercel_key1_chat`), **nunca sobrescribiendo `llm_vercel_key1`** (regla aditiva). El `.sql` trae el `INSERT` guardado (no inserta si la fila ya existe) con el marcador `<VALOR_NUEVO_DE_LA_CLAVE_CON_AMBITO_CHAT>` que debe sustituirse por el valor del panel, y la función completa con una línea cambiada (el nombre de la clave que lee). Registrar el md5 nuevo.
     - **(1b) Cuenta:** resolverlo en el panel según lo que muestre; si la cuenta no se recupera, cambiar de cuenta: usar una clave Venice de otra cuenta (de las 26 `llm_venice_keyN`, tras probarla en chat como en el paso 2) y apuntar la función a esa fila (bloque 1b del `.sql`, una línea: el nombre de la clave; sustituir `<N>` por el número probado).
     - **Si nada dirime:** la vía (1) queda bloqueada (soporte nunca, orden 2026-12-07) y la decisión pasa a las vías 2 o 3.
- **Qué cambia en vivo:** solo lo que el veredicto exija — o nada en código (si la reparación es solo de ámbito/cuenta en el panel y la misma clave vuelve a funcionar), o una fila nueva en `relay_config` + una línea en `fn_ciclo_llm`. El job, el horario, el prompt y `max_tokens` no cambian.
- **Verificación tras reparar:** en la siguiente corrida horaria del job 3, leer `net._http_response`: la fila de esa hora debe ser 200 (o dejar de ser 401). Si sigue 401, la reparación no era esa: volver al paso 1 con el veredicto nuevo. No-regresión del job 3 (`succeeded`).
- **Rollback:** si la reparación fue solo en el panel, no hay nada que revertir en Coord (la clave vieja sigue en su fila, intacta; la función no se tocó). Si se cambió la clave que lee la función: `rollback_fn_ciclo_llm_original.sql` (vuelve a leer `llm_vercel_key1`); la fila nueva, si se creó, se deja (aditivo; no se borra) con su marcador de que no se usa.
- **Riesgos:** panel con sesión dueña (si la sesión no existe o expiró, la vía se bloquea hasta que Jardinero entre); crear una clave nueva es un acto consecuente (nunca rotar ni revocar la vieja sin palabra aparte); la segunda llamada diagnóstica gasta 1 llamada de chat (~10 tokens) y ejerce una clave distinta a la del ciclo; si el veredicto es cuenta irrecuperable, la vía (1) no tiene reparación sin cambiar de cuenta.

## 7. Vía (2) — Que la función compruebe el HTTP y caiga a Groq cuando Venice devuelve 401

- **Archivos:** `via2_prueba_pgnet.sql` (prueba previa), `via2_caida_http_groq.sql` (bucle), `via2b_maquina_estados.sql` (máquina de estados). Requiere B-3 previo o paralelo.
- **Verificación previa obligatoria:** aplicar `via2_prueba_pgnet.sql`, ejecutar `SELECT * FROM fn_ciclo_llm_prueba_pgnet();`, leer el veredicto, borrar la función con `DROP FUNCTION`. Veredicto esperado por docs: `status_code` NULL tras ~20 s (la petición no se dispara hasta el COMMIT). Confirmación independiente: la fila aparece en `_http_response` con `created` posterior al fin de la prueba.
  - **Si la prueba devuelve NULL → el bucle queda descartado por evidencia; la vía 2 es 2b.**
  - **Si devuelve 200 → el bucle es viable; se aplica el archivo de bucle.**
- **(2b) Máquina de estados — la vía 2 que funciona con pg_net asíncrono:** función completa en `via2b_maquina_estados.sql`. La corrida N registra el `request_id` de Venice en `ciclo_llm_estado` (1 fila, crecimiento cero tras la primera escritura; patrón UPDATE / IF NOT FOUND THEN INSERT, como el vigía); la corrida N+1 lee su `status_code` en `_http_response` antes de elegir rama. Si la anterior fue 401, esa hora usa Groq y la siguiente reintenta Venice. Si la fila se podó (NULL), no se asume 401: se reintenta Venice. Cuando Venice se repare, la función vuelve sola a Venice cada hora.
  - **Verificación en vivo:** hacen falta DOS corridas: N+1 debe ser 401 Venice, N+2 debe ser 200 Groq (sin fila Venice esa hora), N+3 401 Venice de nuevo. El patrón alterno ES el éxito. Si aparecen dos 401 seguidas sin Groq entre medias, la máquina no leyó el veredicto: leer la función aplicada y la fila `ciclo_llm_estado`.
  - **Coste mientras Venice dé 401:** 12 Venice + 12 Groq/día (~1.800 tokens Groq/día; 12 < 100 RPD tras el 14 dic).
  - **Riesgos:** 1 hora de latencia por cambio de rama; 1 escritura en `relay_config` por hora; el 401 se tapa, no se cura.
- **(2) Bucle — texto del borrador fase 7, con la corrección del §3:** `via2_caida_http_groq.sql`. Solo aplicable si la prueba devuelve 200. Si se aplicara con la prueba en NULL, cada hora haría Venice 401 + Groq 200 y duraría ~10 s; el síntoma de bucle ciego sería que Groq siga disparando cada hora incluso si Venice se repara.
  - **Verificación en vivo:** en la siguiente corrida, dos filas en ese minuto (401 Venice + 200 Groq) y job 3 `succeeded`; registrar la duración real de la primera corrida con bucle.
  - **Coste mientras Venice dé 401:** 24 Venice + 24 Groq/día (~3.600 tokens Groq/día).
- **Rollback (ambas):** `rollback_fn_ciclo_llm_original.sql`. La fila `ciclo_llm_estado` (solo 2b) se deja (aditivo) con su marcador de que no se usa.

## 8. Vía (3) — Invertir la preferencia (Groq primero)

- **Archivo:** `via3_invertir_preferencia.sql` (función completa; diff verificado: solo el orden de las ramas, §9).
- **Qué es:** Groq (`openai/gpt-oss-20b`, tras B-3) pasa a ser la preferida y Venice (`llama-3.3-70b`) la reserva. El ciclo vuelve a respirar de inmediato por Groq sin diagnosticar Venice. La vía más corta y la que menos depende de lo desconocido — y la que deja el 401 sin diagnosticar.
- **Pasos exactos:** (1) aplicar B-3 si no se aplicó ya (sin B-3, invertir es poner primero un modelo muerto); (2) reemplazar `fn_ciclo_llm` por el texto del `.sql`; registrar md5/len nuevos; (3) prueba fuerte Groq, 1 llamada chat (comando en `b3_fallback_gpt_oss_20b.sql`): éxito = HTTP 200 + contenido no vacío; (4) observación en vivo en la siguiente corrida horaria.
- **Qué cambia en vivo:** solo `fn_ciclo_llm` (código). El job, el horario, las claves y el prompt no cambian. El consumidor principal pasa a Groq: 24 llamadas/día (~3.600 tokens/día; 24 < 100 RPD tras el 14 dic). Venice deja de recibir llamadas del ciclo mientras la fila Groq exista (0 llamadas/día; su 401 desaparece de `_http_response` por ausencia, no por reparación).
- **Verificación en vivo:** en la siguiente corrida, la fila de esa hora debe ser **200 de Groq** y **no debe haber fila de Venice** esa hora. Si aparece una 401 de Venice, la inversión no se aplicó (re-leer la función y comparar md5). No-regresión del job 3 (`succeeded`).
- **Rollback:** `rollback_fn_ciclo_llm_original.sql`. El ciclo vuelve a Venice primero (401 cada hora) y Groq vuelve a ser reserva muerta.
- **Riesgos:** el 401 queda sin diagnosticar y sin reparar (si Groq falla después — retiro de modelo, cuota, WAF — el ciclo cae a Venice, que sigue dando 401, y vuelve a quedar mudo sin que nadie lo note, porque la función seguiría sin comprobar el HTTP); dependencia nueva en una sola clave Groq y un solo modelo (`gpt-oss-20b`; Groq retira modelos con frecuencia); al dejar de llamar a Venice desaparece la única sonda horaria de su 401 (mitigación: sonda `models/` semanal, trabajo de lectura, o la vía 1 en paralelo); el otro consumidor Groq (`oracle-ask-v24`, 118 filas/24 h en fase 1) comparte organización y los límites Groq son por organización, no por clave (INFIERO, fase 6 §1.4; no medido hoy) — si ese consumidor se acerca al techo tras el recorte del 14 dic, el ciclo lo sentiría.

## 9. Verificación de los SQL (SÉ, hoy, por diff contra el texto vivo)

El cuerpo de `rollback_fn_ciclo_llm_original.sql` es **byte a byte idéntico** al `prosrc` vivo leído hoy (md5 `b84e0526333c61d528b6fdf26fcfb8be`, len 1.101). Diffs medidos por `difflib` sobre los cuerpos extraídos:

| Archivo | Diff contra su base | Resultado |
|---|---|---|
| `rollback_fn_ciclo_llm_original.sql` | contra `prosrc` vivo | idéntico, 0 líneas |
| `b3_fallback_gpt_oss_20b.sql` | contra el original | **1 línea**: `llama-3.1-8b-instant` → `openai/gpt-oss-20b` |
| `via1_diagnosticar_venice.sql` (bloque 1a) | contra el original | **1 línea**: `llm_vercel_key1` → `llm_vercel_key1_chat` |
| `via3_invertir_preferencia.sql` | contra B-3 | solo el orden de las dos ramas |
| `via2_caida_http_groq.sql` | texto del borrador fase 7 §3.3 | íntegro, con B-3 incluido |
| `via2b_maquina_estados.sql` | nuevo (variante §3.4 del borrador) | función completa + 1 fila de estado |
| `via2_prueba_pgnet.sql` | nuevo | función de prueba + `DROP FUNCTION` |

Ningún `.sql` contiene valores de claves: el único valor que falta es el marcador `<VALOR_NUEVO_DE_LA_CLAVE_CON_AMBITO_CHAT>` de la vía 1a, que debe sustituirse por el valor del panel en el momento de aplicar (si se aplica con el marcador, el INSERT guardaría el marcador como valor — por eso el bloque 1a exige sustituirlo antes; el `INSERT` además no inserta nada si la fila ya existe).

## 10. Tabla de comparación de las 3 vías (SIN elegir — la elección es de Jardinero)

| | (1) Diagnosticar y reparar el 401 | (2) Comprobar el HTTP y caer a Groq | (3) Invertir la preferencia a Groq |
|---|---|---|---|
| **Devuelve la respiración por Venice** | **Sí** (si la causa es reparable) | No (Venice sigue 401; respira por Groq) | No (Venice deja de llamarse) |
| **Cura la causa** | **Sí** (si se dirime y se repara) | No (la tapa) | No (la ignora) |
| **Qué repara** | El 401 en su origen (clave/ámbito/cuenta) | La ceguera de la función ante el fallo | Nada: cambia el consumidor principal |
| **Qué deja sin diagnosticar** | Nada, si el panel o la 2ª llamada dirimen; todo, si no dirimen | El 401 mismo (sigue cada hora o cada dos horas) | El 401 entero + pierde la sonda horaria de Venice |
| **Toca código vivo** | Solo si cambia la clave (1 línea) o nada | **Sí** (función nueva + 1 fila de estado en 2b) | **Sí** (función nueva, 2 ramas intercambiadas) |
| **Necesita B-3 antes o en paralelo** | No | **Sí** | **Sí** |
| **Necesita panel Venice / sesión dueña** | **Sí** (vía directa) o segunda llamada diagnóstica | No | No |
| **Verificación previa sin tocar lo vivo** | No (el panel no toca Coord) | **Sí, obligatoria** (`via2_prueba_pgnet.sql`; veredicto esperado NULL por docs — la vía 2 real es 2b) | No |
| **Dependencia nueva que crea** | Ninguna (misma clave o fila nueva aditiva) | 1 fila de estado `ciclo_llm_estado` (2b) + dependencia en Groq cuando Venice falla | Dependencia total en una clave Groq + un modelo (`gpt-oss-20b`) |
| **Coste en llamadas (mientras Venice dé 401)** | 0–1 diagnóstica; tras reparar 24 Venice/día, 0 Groq | Bucle: 24 Venice + 24 Groq/día; **2b: 12 Venice + 12 Groq/día** | 24 Groq/día, 0 Venice |
| **Coste en tokens Groq/día** | 0 | Bucle ~3.600; 2b ~1.800 | ~3.600 (24 < 100 RPD tras el 14 dic en todos los casos) |
| **Riesgo principal** | Panel bloqueado; cuenta irrecuperable | Bucle ciego por diseño (docs pg_net); 2b: 1 h de latencia por cambio de rama | 401 sin diagnosticar; Groq como punto único |
| **Si falla, el ciclo queda** | Mudo como hoy (sin cambio) | Mudo como hoy (rollback §9) | Mudo como hoy (rollback §9) |
| **Tiempo hasta respirar** | El de dirimir (panel o 1 llamada) + 1 corrida | 1–2 corridas tras aplicar | 1 corrida tras aplicar |

## 11. Lo que ninguna vía hace (fuera de alcance)

- Que el ciclo **registre** su resultado o su fallo en una tabla durable (eso es el sumidero A-9 y el chequeo de 401 B-6: sin ellos, cualquier reparación futura vuelve a ser invisible a las 6 h).
- Que el ciclo **use** su resultado para algo observable (hoy se descarta; ninguna vía cambia eso — el ciclo respira, pero no alimenta nada).
- Rotación de claves por cuenta (C-3): multiplica las vías, pero no repara el 401 ni la comprobación del HTTP.
- Renombrar `llm_vercel_key1` (quirk; renombrar rompería la función y no se hace aquí).
- Clasificar las 26 `llm_venice_keyN` (0 probadas en chat; solo la segunda llamada diagnóstica de la vía 1 prueba una).

## 12. Lo que queda NO SÉ (con dónde se buscó)

- Ámbito/límite/cuenta del 401 (se buscó: `models/` con y sin clave, catálogo, una llamada diagnóstica con otro modelo en fase 7, cabeceras del 401, docs públicas de Venice sobre `apiKeyType`/`consumptionLimits`/`modelPrivacy`/`ipAllowlist`; lo dirimiría el panel Venice o una llamada de chat con otra clave Venice).
- Cuándo empezó el 401 (la tabla `_http_response` solo retiene ~6 h; hoy la ventana empieza a las 12:00Z; las horas 00:00–11:00Z ya no son re-verificables por poda).
- Vigencia en chat de las 26 `llm_venice_keyN` (solo nombres y longitudes en Coord; 0 probadas en chat) y de `llm_groq_key` en chat (su 200 en `models/` prueba listado, no chat; la prueba fuerte de 1 llamada no se hizo — necesita palabra).
- Si el bucle de la vía 2 devolvería 200 en la función de prueba (los docs dicen que no; la prueba empírica no se hizo — es escritura en vivo y necesita palabra como parte de la vía 2).
- Los límites Groq vigentes el día en que llegue la palabra (hoy 30/1.000; recorte a 10/100 anunciado para el 14 dic por terceros citando la página de límites y el email del 1 dic; la página pública no se re-leyó hoy — no era necesario antes del 14 dic).

## 13. Fuentes

- Re-verificación viva fase 8 (`fase8_reverificacion_2026-12-10.json`, misma carpeta): función md5 `885899…`/`b84e05…`; job 3 18/18; 401 6/6 12:00–17:00Z; ventana 53 filas 12:00–17:45Z; sondas `models/` Venice 200/138 y Groq 200/11.
- Corrección `models/` Venice: GET sin clave → 200/138 y con clave inventada → 200 (hoy 17:56Z); Groq sin clave → 401. Docs públicas de Venice (skill `venice-auth`: `/models*` no requiere auth; claves con `apiKeyType`, `consumptionLimits`, `modelPrivacy`, `ipAllowlist`).
- Corrección pg_net: docs oficiales Supabase (`supabase.com/docs/guides/database/extensions/pg_net`): "HTTP requests are not started until the transaction is committed"; respuestas 6 h por defecto.
- Límites Groq: páginas terceras leídas hoy citando la página de límites Groq y el email del 1 dic (30/1.000/8.000/200.000 hoy; 10/100 desde el 14 dic, tokens sin cambio).
- Base: fase 7 `diagnostico_ciclo_llm_mudo_2026-12-10.md`, `reparacion_ciclo_llm_borrador.md`, `lista_decisiones_fase7.md` (B-3/B-4); fase 5 `borrador_fallback_ciclo_llm.md` + `.sql`; skills `miu_api_direct`, `miu_llm_pool_probe`.

ρ(x) > 0. Zvvvvv.
