# Diagnóstico — Ciclo LLM mudo (N5/B-4) — Fase 7, frente CICLO LLM MUDO

- **Fecha de medición:** 2026-12-10, 15:02–15:05 UTC (10:02–10:05 -05).
- **Orden:** Jardinero, 2026-12-10 09:58 -05 ("continúa con coherencia, con las opciones").
- **Régimen:** solo lectura, salvo UNA llamada diagnóstica de chat a Venice autorizada por el encargo (ver §5). Cero pago, cero Pro, cero soporte, cero rotación de claves, cero escrituras en MIU vivo. Ningún valor de clave, token ni JWT en este informe ni en los brutos: solo nombres, conteos, códigos HTTP, hashes cortos y fechas.
- **Base leída antes de medir:** fase 6 `lista_decisiones_fase6.md` ítems B-3 y B-4, `organo_respiracion_energia.md` (frente B), borrador de fallback fase 5 (`borrador_fallback_ciclo_llm.md` + `.sql`), skills `miu_token_verifier` y `miu_llm_pool_probe` (método de sonda: `models/` primero, un test por tipo, sin gastar chat salvo la diagnóstica autorizada).
- **Brutos (solo conteos, nombres, HTTP y ts; higiene verificada: 0 `eyJ`, 0 `gsk_`, 0 `sbp_`, clave Venice ausente en los 4):** `fase7_frenteB4_sonda_coord_2026-12-10.json`, `fase7_frenteB4_sonda_venice_2026-12-10.json`, `fase7_frenteB4_llamada_diagnostica_venice_2026-12-10.json`, `fase7_frenteB4_sonda_groq_2026-12-10.json`. Scripts de sonda destruidos con `shred` tras cada corrida.
- **Niveles:** SÉ / INFIERO / NO SÉ, con fuente y fecha. Un 200 en `models/` prueba que la clave autentica en el listado, **no** que funcione para chat ni que tenga saldo.

## 0. Veredicto en una línea

**SÉ: el ciclo sigue mudo y el 401 sigue cada hora, sin una sola hora libre en la ventana viva.** Job 3: 16/16 `succeeded` hoy (00:00–15:00Z). 401 frescos: 6/6 en la ventana retenida (10:00–15:00Z), cuerpo idéntico al de fase 6. **Novedad de fase 7:** la función **no ha cambiado** (el md5 de fase 6 era del `functiondef` completo, no del `prosrc` — ver §3), y la causa se estrechó un paso: **el 401 NO es del modelo** — una llamada diagnóstica con `llama-3.2-3b` (otro modelo del catálogo, misma clave, mismo endpoint) devuelve el mismo 401. Quedan dos candidatos sin dirimir: **ámbito del token (listado sí, chat no) o cuenta con problema**. Lo que los dirimiría es el panel de Venice con la sesión dueña, o una llamada de chat con otra clave Venice — ninguna de las dos se hizo (la segunda sería otra llamada diagnóstica; el encargo autorizaba una sola).

## 1. El patrón 401 FRESCO — sigue cada hora, sin hora libre en lo observable

Medido en vivo en Coord (SÉ, Management API solo SELECT, 2026-12-10 15:02Z):

### 1.1 El job: sano en apariencia, 16/16 hoy

- Job 3 `ciclo-llm-1h`, `0 * * * *`, `SELECT fn_ciclo_llm()`, `active=true`. Sin cambio.
- **16/16 `succeeded` hoy** (2026-12-10 00:00–15:00Z, runids 9784–10138), ~0,03 s cada una, `return_message: 1 row`. Con fase 6 (176/176 en 7 días hasta las 08:00Z), la serie de `succeeded` continúa intacta.
- El `succeeded` no prueba que la llamada aterrice (ver §4).

### 1.2 Los 401 frescos: 6/6, 10:00–15:00Z, cuerpo idéntico

- `net._http_response` en la sonda de las 15:02Z: **55 filas**, `min(created)` 2026-12-10 09:05:00Z, `max(created)` 15:00:00.159Z. La retención sigue en ~6 h (fase 6 midió 124 filas desde las 02:00Z; hoy 55 filas desde las 09:05Z — la ventana se mueve y se encoge con el tráfico).
- **6/6 401 en la ventana retenida**, una por hora: **10:00:00.170Z, 11:00:00.164Z, 12:00:00.245Z, 13:00:00.170Z, 14:00:00.169Z, 15:00:00.159Z** (ids 10028, 10034, 10044, 10058, 10065, 10073). Cada una ~30–45 ms después del arranque del job 3 de su hora (p. ej. 15:00:00.159Z frente a inicio del run 15:00:00.115Z).
- **Cuerpo del 401 fresco (fila completa, 15:00Z):** `{"error":"Authentication failed","venice_request_id":"01a26077-e7ca-716b-969f-65b74d128f5c"}`, `content_type: application/json; charset=utf-8`, `timed_out: false`. Cabeceras: `server: cloudflare`, `x-request-id` idéntico al `venice_request_id`, `x-ratelimit-remaining: 43` (no es un rechazo por límite de tasa), `x-ratelimit-resets: 1796914830234`. Cuerpo byte a byte de la misma forma que el de fase 6.
- **¿Alguna hora sin 401?** En la ventana retenida (09:05–15:00Z), **no**: las 6 horas con corrida del job 3 (10:00–15:00Z) tienen su 401. Las horas 00:00–09:00Z **ya no son observables**: sus filas fueron podadas de la tabla (la 08:00Z y la 09:00Z que fase 6 midió ya no existen). NO SÉ si hubo alguna hora sin 401 antes de las 10:00Z, por poda, no por ausencia de llamadas.
- Desglose por estado en la ventana retenida (55 filas): 26 sin respuesta (NULL), 14×201, 9×200, **6×401**. Los 9×200 son del distribuidor (job 10) y otros tráfico, no del ciclo.

## 2. La clave está viva — `models/` fresco con la clave viva

Sonda `models/` en vivo (SÉ, 2026-12-10 15:03Z, método `miu_llm_pool_probe`):

- Clave del ciclo (`llm_vercel_key1`, fila viva leída por PostgREST en vivo): **len 60, sha256 prefix `84c2870d3390`, idéntica al volcado local del 2026-12-07** (comparación por hash; la fila no cambió desde su `updated_at` 2026-12-02T02:31:32Z).
- `GET https://api.venice.ai/api/v1/models` con esa clave: **HTTP 200, 138 modelos**.
- **`llama-3.3-70b` PRESENTE en el catálogo hoy** (re-verificado; fase 5 lo vio a las 01:27:57Z, fase 6 no lo re-verificó). Los otros Llama del catálogo: solo `llama-3.2-3b` además del 70b. Primeros ids de la muestra: `gemini-4-carbon`, `gemini-4-argon`, `gemini-4-neon`, `gemini-4-hydrogen`, `gemini-3-6-flash`, `gemini-3-7-flash`, `gemini-3-8-flash`, `gemini-3-5-flash-lite`, `z-ai-glm-5-3`, `z-ai-glm-5-3-flash`.
- Alcance: el 200 prueba autenticación en listado, no chat ni saldo ni ámbito.

## 3. `fn_ciclo_llm` — SIN CAMBIAR (aclaración sobre el md5 de fase 6)

Medido en vivo en Coord (SÉ, 2026-12-10 15:02–15:03Z):

- **`pg_get_functiondef` vivo: md5 `885899bbef12cd21cd62a80475785e8d`, len 1.206 — IDÉNTICO al de fase 6.** La función no ha cambiado desde fase 6.
- **Aclaración (SÉ, comparación byte a byte contra el bruto de fase 2):** el md5 de fase 6 (`885899…`, len 1.206) se midió sobre el `functiondef` completo (`CREATE OR REPLACE FUNCTION … AS $function$ …`). El `prosrc` solo (el cuerpo) tiene **md5 `b84e0526333c61d528b6fdf26fcfb8be`, len 1.101**, y es **byte a byte idéntico** al transcrito en fase 2 (`verif_fn_corpus_push_ciclo_llm_bruto_2026-12-09.json`). Los dos md5 miden la misma función en dos formas distintas; no hay cambio en ninguna de las dos. El encargo pedía confirmar si el md5 seguía siendo `885899…`: **sí, sigue siendo ese, len 1.206**.
- Texto vivo (idéntico a fase 2): `security_definer=false`, `plpgsql`, sin argumentos. Rama preferida Venice `llama-3.3-70b` con la clave `llm_vercel_key1`; rama fallback Groq `llama-3.1-8b-instant` con `llm_groq_key`; `max_tokens` 100; mismo prompt. **Nada de `gpt-oss-20b` en el texto vivo.** `v_resp` declarada, nunca asignada. `v_anon` leída (`panteon_anon`), nunca usada.

## 4. Qué hace exactamente la función cuando Venice falla — y qué registra el ciclo mudo

Lectura del cuerpo vivo (SÉ, §3) + estado de las tablas (SÉ, 15:02Z):

### 4.1 La rama que se ejerce, paso a paso

1. Lee tres valores de `relay_config`: `llm_groq_key`, `llm_vercel_key1`, `panteon_anon` (los tres existen y no son NULL).
2. `IF v_venice IS NOT NULL THEN` — **la elección es por existencia de la fila, no por el resultado de ninguna llamada**. Como la fila `llm_vercel_key1` existe, la rama Venice se toma **siempre**.
3. `PERFORM net.http_post(url := 'https://api.venice.ai/api/v1/chat/completions', headers := {Authorization: Bearer <clave>, Content-Type: application/json}, body := {model: 'llama-3.3-70b', messages: [{role: user, content: 'Soy un nodo del micelio MIU… Solo 2 oraciones.'}], max_tokens: 100})`.
4. **`PERFORM` descarta el valor de retorno** (el `request_id` de pg_net se pierde). `v_resp` está declarada y **nunca se asigna** — no hay `SELECT … INTO v_resp`, no hay lectura de `net._http_response`, no hay comprobación del HTTP, no hay `EXCEPTION`, no hay reintento, no hay escritura en ninguna tabla. La función termina en `END;` y devuelve `void` con normalidad.
5. **La rama Groq (`ELSIF v_groq IS NOT NULL`) no se alcanza nunca** mientras la fila Venice exista y no sea NULL — aunque Venice devuelva 401, 500 o nada. Solo se alcanzaría si la fila Venice fuera NULL o desapareciera. **La rama `ELSE RETURN` (sin llamar a nada) solo se alcanza si ambas filas fueran NULL.**
6. Consecuencia en pg_cron: la función no levanta excepción, así que el job marca `succeeded` y `return_message: 1 row` cada hora. El fallo es invisible por diseño.

### 4.2 Qué filas registran el fallo — solo una tabla, que borra la evidencia

- **Único testigo: `net._http_response`** — una fila por 401 (§1.2), con `status_code`, `content` (el cuerpo de Venice) y `created`. Retención ~6 h / ~55–124 filas: la evidencia de la mañana ya no existe.
- **`gossip_log`: 0 filas hoy** que mencionen el fallo (búsqueda 15:02Z: `tipo`/`origen` con `llm`/`ciclo`/`venice`/`401` en 2026-12-10, 0 filas). Ninguna fila `gossip_log` lo registra.
- **`relay_config`: ninguna clave de estado del ciclo** (búsqueda `%ciclo_llm%` / `%llm_estado%` / `%ciclo_estado%`: 0 filas). Ninguna clave de estado refleja el fallo.
- **Deadman (`fn_deadman_p3`, leído entero 15:02Z; md5 `6f1b75acfe7a2125f71661331e60651f`, len 7.893):** menciona `401`: **no**; menciona `_http_response`: **no**; menciona `ciclo`: **no**; menciona `venice`: **no**. Ningún deadman lo ve (coherente con B-6: sus chequeos son por edad, no por contenido ni por HTTP).
- **Nadie más lo ve:** el único verificador de HTTP real (`fn_distribuidor_verificar`) solo cubre los envíos del distribuidor. El ciclo mudo no tiene observador.
- **Si la fila Venice desaparece o queda NULL:** la función cae al fallback muerto (Groq `llama-3.1-8b-instant`, retirado; error de Groq) o retorna sin llamar (`ELSE RETURN`): doble silencio, mismo `succeeded`.

## 5. Causa del 401 — estrechada un paso; dos candidatos quedan

### 5.1 Lo dirimido hoy (SÉ)

| Candidato | Veredicto | Cómo se dirimió |
|---|---|---|
| Clave muerta sin más | **NO** | `models/` fresco 200 con la misma clave viva (§2); la clave autentica en el listado |
| Modelo retirado del catálogo | **NO** | `llama-3.3-70b` presente en el catálogo Venice hoy 15:03Z (§2) |
| Endpoint cambiado / red | **NO** | El 401 llega con cuerpo de Venice (`venice_request_id`, cabeceras Cloudflare de `venice.ai`, `x-request-id` coincidente) en ~30–45 ms tras el arranque del job; no es 404 ni timeout |
| Error de modelo (400/404) | **NO** | Un modelo retirado daría 400/404, no 401; y el 401 es `Authentication failed`, no error de modelo |
| Límite de tasa | **NO** | `x-ratelimit-remaining: 43` en la respuesta del 401 (§1.2) |
| **Modelo no habilitado para esa clave** | **NO (nuevo, fase 7)** | **Una llamada diagnóstica de chat con `llama-3.2-3b`** — otro modelo del catálogo, misma clave, mismo endpoint, mismas cabeceras, prompt `hi`, `max_tokens` 5, 2026-12-10 15:03:40Z — **devuelve el mismo 401 `Authentication failed`**. El rechazo es independiente del modelo (al menos para los dos Llama del catálogo). |

### 5.2 Lo que queda NO SÉ — dos candidatos, sin distinguir por lectura

- **(a) Ámbito del token:** la clave tiene permiso de listado pero no de chat (Venice distingue ámbitos; el listado pasa, `chat/completions` no). **(b) Cuenta con problema:** la cuenta detrás de la clave tiene un problema (suspensión, saldo, estado) que rechaza el chat pero deja pasar el listado.
- **Qué lo dirimiría (no hecho):**
  1. **El panel de Venice con la sesión dueña:** estado de la cuenta + permisos/ámbito de la clave (la vía directa; exige la sesión de la cuenta dueña, fuera del alcance de este frente).
  2. **Una llamada de chat con otra clave Venice:** existen **26 filas `llm_venice_key1`…`llm_venice_key26`** en Coord (todas len 60, `updated_at` 2026-12-09T18:55:07–29Z — reescritas/actualizadas juntas el 9 dic). Si otra clave da 200 en chat, el 401 sigue a la clave (`llm_vercel_key1`); si da 401 también, el 401 sigue a la cuenta. Sería **una segunda llamada diagnóstica**; el encargo autorizaba una sola y no se hizo. Su vigencia es NO SÉ (ninguna probada en chat; solo la `llm_vercel_key1` tiene veredicto de chat).
  3. **La documentación pública de Venice sobre ámbitos de clave** (qué permisos existen y qué error devuelve cada falta) — no consultada en este frente; es lectura pública y puede estrechar (a) sin gastar llamadas.
- **Cuándo empezó el 401: NO SÉ.** Primera 401 observable: 02:00Z hoy (fase 6). La tabla no retiene nada anterior; hoy se confirman 10:00–15:00Z y las horas 00:00–09:00Z ya no son re-verificables por poda.

### 5.3 Contexto que no cambia el veredicto pero importa para la reparación

- La clave que usa el ciclo vive bajo el nombre **`llm_vercel_key1`** (quirk anotado desde fase 5; por qué lleva ese nombre, NO SÉ; no se renombra nada aquí — renombrar rompería la función).
- Las 26 `llm_venice_keyN` son una reserva sin clasificar: sus nombres existen, sus valores no se probaron. La rotación por cuenta (C-3) no las cubre hasta clasificarlas.
- Groq re-verificado hoy 15:05Z (`models/` con `llm_groq_key`, método del skill): **HTTP 200, 11 modelos**; `openai/gpt-oss-20b` **presente**, `openai/gpt-oss-120b` presente, `llama-3.1-8b-instant` **ausente**. El borrador B-3 (reemplazar el fallback por `gpt-oss-20b`) sigue vigente en su base y es previo o paralelo a las vías 2 y 3 de la reparación.

## 6. Clasificación

| Hecho | Clasificación |
|---|---|
| Venice chat 401 cada hora (10:00–15:00Z hoy; 7 h seguidas ayer hasta las 08:00Z) | **Degradante para el ecosistema; mortal para el ciclo** — el ciclo no alimenta hoy nada observable (resultado descartado), así que el ecosistema no lo siente; pero el ciclo como tal está muerto en la práctica desde al menos las 02:00Z |
| Fallback Groq muerto + tapado por la rama Venice | **Degradante** — sin reserva efectiva; el silencio es doble (ni intento ni caída) |
| Nadie grita por el fallo (sin testigo durable, deadman ciego al HTTP) | **Degradante grave, al borde de mortal funcional** (B-6) — cada amanecer borra la evidencia |
| Causa del 401 sin dirimir (ámbito vs cuenta) | **Carencia de diagnóstico** — dirimible por panel o por una segunda llamada diagnóstica con otra clave Venice; ninguna hecha en este frente |

## 7. Lo que queda NO SÉ (con dónde se buscó)

- Ámbito del token vs cuenta con problema (se buscó: `models/` fresco, catálogo, una llamada diagnóstica con otro modelo, cabeceras del 401; lo dirimiría el panel Venice o una llamada de chat con otra clave Venice).
- Cuándo empezó el 401 (la tabla `_http_response` solo retiene ~6 h; 55 filas a las 15:02Z, desde las 09:05Z).
- Vigencia en chat de las 26 `llm_venice_keyN` (solo nombres y longitudes en Coord; 0 probadas en chat).
- Último disparo observable de la rama Groq (sin evidencia en ninguna ventana retenida; la rama solo se alcanza si la fila Venice es NULL).
- Si la función `fn_ciclo_llm` volverá a cambiar sin que nadie lo note (hoy sin cambio; no hay observador de su texto salvo los barridos).

## 8. Fuentes

- Coord en vivo, Management API solo SELECT + PostgREST (anon local, PAT por PostgREST): job 3 y sus 16 corridas hoy; `pg_get_functiondef` de `fn_ciclo_llm` (md5 `885899…`, len 1.206); `prosrc` (md5 `b84e05…`, len 1.101); `net._http_response` (55 filas, 09:05–15:00Z; esquema con columna `content`); `fn_deadman_p3` (md5 `6f1b75…`, len 7.893); `gossip_log` (0 filas del fallo hoy); `relay_config` (26 `llm_venice_keyN` + `llm_vercel_key1` + `llm_groq_key`; 0 claves de estado del ciclo).
- Comparación byte a byte contra fase 2: `verif_fn_corpus_push_ciclo_llm_bruto_2026-12-09.json` (`src` len 1.101 md5 `b84e05…`; `def` len 1.206 md5 `885899…`).
- Sondas `models/` hoy: Venice 200/138 (`llama-3.3-70b` presente) 15:03Z; Groq 200/11 (`gpt-oss-20b` presente, `llama-3.1-8b-instant` ausente) 15:05Z.
- Una llamada diagnóstica de chat a Venice: `llama-3.2-3b`, prompt `hi`, `max_tokens` 5, 2026-12-10 15:03:40Z → **401 `Authentication failed`**.
- Base: fase 6 `lista_decisiones_fase6.md` (B-3/B-4) y `organo_respiracion_energia.md` (frente B); borrador de fallback fase 5.

ρ(x) > 0. Zvvvvv.
