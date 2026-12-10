# Órgano — Respiración y energía (pool LLM) — Fase 6, frente B

- **Fecha de medición:** 2026-12-10, 07:52–07:56 UTC (02:52–02:56 -05).
- **Orden:** Jardinero, 2026-12-10 02:51 -05 — tratar al sistema como organismo vivo.
- **Régimen:** solo lectura. Cero pago, cero Pro, cero soporte, cero rotación de claves, cero escrituras en MIU vivo. Sondas `models/` como mucho, nunca chat. Ningún valor de clave, token ni JWT en este informe ni en los brutos: solo nombres, conteos, códigos HTTP y fechas.
- **Base leída antes de medir:** informe de cierre de fase 5 (`../fase5/informe_ejecucion_fase5_2026-12-10.md`) §6 (Groq), borrador de fallback (`../fase5/borrador_fallback_ciclo_llm.md`), censo fase 4 (`../fase4/censo_llm_servicios.md`), skills `miu_api_direct` y `miu_llm_pool_probe`.
- **Brutos (solo conteos, nombres, HTTP y ts; higiene verificada: 0 `eyJ`, 0 `gsk_`, 0 `sbp_` en los 5):** `fase6_frenteB_sonda_2026-12-10.json`, `fase6_frenteB_sonda2_2026-12-10.json`, `fase6_frenteB_sonda3_2026-12-10.json`, `fase6_frenteB_sonda4_2026-12-10.json`, `fase6_frenteB_workersai_2026-12-10.json`. Scripts de sonda destruidos con `shred` tras cada corrida.
- **Niveles:** SÉ / INFIERO / NO SÉ, con fuente y fecha. Un 200 en `models/` prueba que la clave autentica en el listado, **no** que funcione para chat ni que tenga saldo.

## 0. Veredicto en una línea

**SÉ: el ciclo LLM horario respira en apariencia y está mudo en realidad.** El job 3 corre cada hora y marca `succeeded` siempre (176/176 en 7 días), pero cada llamada real a Venice vuelve con **401 `Authentication failed`** — 6/6 en la ventana observable (02:00–07:00 UTC hoy) — y el fallback Groq **nunca dispara**, porque la rama Venice se toma siempre y su modelo (`llama-3.1-8b-instant`) está muerto desde el 16 ago 2026. El resultado se descarta y la función no comprueba el HTTP: el fallo es invisible. **Novedad de fase 6:** aplicar el borrador `gpt-oss-20b` solo repara la rama de reserva; no devuelve la respiración, porque la rama que falla hoy es la principal (Venice 401), no el fallback.

## 1. Groq — la página pública sigue en 30/1.000; Llama sigue muerto

Verificado en vivo (SÉ, páginas oficiales leídas 2026-12-10 07:52 UTC, crawl <1 min antes de la lectura):

### 1.1 Rate limits — `console.groq.com/docs/rate-limits`

- **Sigue mostrando 30 RPM / 1.000 RPD / 8.000 TPM / 200.000 TPD** para `openai/gpt-oss-120b`, `openai/gpt-oss-20b` y `qwen/qwen3.8-27b`. Sin cambio respecto a fase 5 (01:26 UTC).
- **El recorte del 14 dic (10 RPM / 100 RPD) NO ha entrado en vigor en lo visible.** Sigue siendo solo anuncio de terceros (efreedirectory, klymentiev, laozhang; email Groq 1 dic). Faltan 4 días para el 14 dic.
- Ningún modelo Llama de chat en la tabla. La página repite que la tabla son "base limits for the Developer plan" y que los límites exactos de cada organización viven en la consola (login, fuera de alcance). Las cifras se citan como publicadas, no como verificadas en consola.

### 1.2 Deprecations — `console.groq.com/docs/deprecations`

- Sin cambio respecto a fase 5. `llama-3.1-8b-instant` — **shutdown 08/16/26**, reemplazo oficial `openai/gpt-oss-20b`; `llama-3.3-70b-versatile` — shutdown 08/16/26, reemplazo `openai/gpt-oss-120b` o `qwen/qwen3.6-27b` (y `qwen/qwen3.6-27b` murió a su vez el 09/14/26 → `qwen/qwen3.8-27b`). Alcance free+dev; Enterprise no afectado. Tras la fecha, "Requests to deprecated model IDs will return errors."

### 1.3 Sonda `models/` en vivo con la clave del fallback (SÉ)

- `llm_groq_key` (la misma clave del fallback): **HTTP 200, 11 modelos** (~07:53 UTC). `llama-3.1-8b-instant` **ausente**; `openai/gpt-oss-20b`, `openai/gpt-oss-120b`, `qwen/qwen3.8-27b` **presentes**. Sin bloqueo WAF hoy (tercera pasada seguida sin 403/1010: fase 5 lo vio intermitente, hoy pasa).
- **Modelos vivos para el fallback:** `openai/gpt-oss-20b` (producción, reemplazo oficial — primera opción del borrador), `openai/gpt-oss-120b` (producción, reemplazo de la 70B — segunda opción), `qwen/qwen3.8-27b` (preview — tercera opción), `allam-2-7b` (servido por la API, sin límites publicados — descartado, como en fase 5).
- Alcance: el 200 prueba autenticación en listado, no chat ni límites de la org.

### 1.4 El recorte del 14 dic y quién lo sentiría (INFIERO, aritmética)

- Para el fallback: nada. Peor caso, Venice muerta todo el día: 24 llamadas/día < 100 RPD; ~3.600 tokens/día frente a 200.000 TPD.
- **Matiz nuevo (INFIERO):** el otro consumidor Groq, `oracle-ask-v24`, hacía 118 filas/24 h en fase 1 bebiendo de 1–2 claves. Si esas claves comparten una sola organización Groq, 118 > 100 RPD rozaría el recorte. NO SÉ cuántas organizaciones distintas hay detrás de las claves que usa, ni si sus 118 filas son 118 llamadas. No es veredicto, es el único punto donde el recorte podría morder.

## 2. `fn_ciclo_llm` (job 3, cada hora) — el pulmón principal está perforado

Medido en vivo en Coord (SÉ, Management API solo SELECT + PostgREST, 2026-12-10 ~07:53–07:55 UTC):

### 2.1 El job: sano en apariencia

- Job 3 `ciclo-llm-1h`, `0 * * * *`, `SELECT fn_ciclo_llm()`, `active=true`. Sin cambio.
- **176/176 `succeeded` en 7 días** (2026-12-03 00:00Z → 2026-12-10 07:00Z, runid máx. 9949). Últimas 25 corridas (9 dic 07:00Z → 10 dic 07:00Z) todas `succeeded`, ~0,03 s cada una. El `succeeded` no prueba que la llamada aterrice: la función no comprueba el HTTP y su resultado se descarta.

### 2.2 La función: sin cambiar, fallback muerto

- `pg_get_functiondef` leído en vivo: texto **idéntico al transcrito en fase 2** — rama preferida Venice `llama-3.3-70b` con la clave `llm_vercel_key1`; rama fallback Groq `llama-3.1-8b-instant` con `llm_groq_key`; `max_tokens` 100; `v_resp` declarada, nunca asignada. **Nada de `gpt-oss-20b` en el texto vivo.** (md5 del `prosrc` devuelto: `885899bbef12cd21cd62a80475785e8d`, len 1.206 — no comparable con el sha256 `f97269b4…` de fase 2, que se midió sobre otra forma; lo que se compara es el texto, y coincide.)

### 2.3 La rama Venice dispara cada hora y vuelve 401 (SÉ — hallazgo principal)

- `net._http_response` en la ventana retenida: la tabla solo retiene **124 filas, desde 2026-12-10 02:00:00.154Z** (mínimo `created`). Todo lo anterior a las 02:00Z de hoy es **NO SÉ** por poda de la tabla, no por ausencia de llamadas.
- En esa ventana, **6/6 llamadas Venice = 401**: a las 02:00, 03:00, 04:00, 05:00, 06:00 y 07:00 UTC, cada una ~20 ms después del arranque del job 3 (`created` 02:00:00.154Z frente a inicio del run 02:00:00.145Z; 07:00:00.134Z frente a 07:00:00.114Z). Contenido: `{"error":"Authentication failed","venice_request_id":"…"}`. Cero 200 en el segundo :00 de ninguna hora de la ventana.
- **La misma clave autentica en `models/`**: sonda de hoy, `llm_vercel_key1` → **HTTP 200, 138 modelos** (~07:53 UTC). La clave autentica en el listado pero el endpoint `chat/completions` la rechaza con 401. Presencia de `llama-3.3-70b` en ese catálogo: **NO re-verificada hoy** (fase 5 la verificó a las 01:27:57Z); los 5 primeros ids de la muestra de hoy son otros modelos.
- **Causa del 401: NO SÉ.** Candidatos sin dirimir: ámbito del token (listado sí, chat no), modelo no habilitado para esa clave, cuenta con problema. Lo que SÉ es lo que no es: no es "clave muerta" sin más (el listado pasa), no es error de modelo (un modelo retirado daría 400/404, no 401), no es red (el 401 llega en ~20 ms con cuerpo de Venice).
- **Cuándo empezó el 401: NO SÉ.** La primera 401 observable es la de las 02:00Z porque la tabla no retiene nada anterior. Pudo empezar antes. El primer re-chequeo útil es la próxima hora, no el calendario: cada hora que pasa suma una 401 más o un 200 que lo cerraría.

### 2.4 La rama Groq no dispara nunca (SÉ en la ventana; NO SÉ fuera de ella)

- La función elige la rama por `v_venice IS NOT NULL`, no por el resultado. Como la fila `llm_vercel_key1` existe y no es NULL, la rama Venice se toma **siempre**; la rama Groq (`ELSIF`) no se alcanza aunque Venice devuelva 401.
- Evidencia: 0 filas con `groq` o `llama` en el contenido de `_http_response` en 24 h; la cola `net.http_request_queue` está **vacía (0 filas)** — los pedidos se consumen al momento, así que no hay cola que leer; el join cola↔respuesta es imposible en esta versión de pg_net (`_http_response` no tiene `request_id`; la cola no tiene `created`).
- **Último disparo observable de la rama Groq: NO SÉ.** No hay evidencia en ninguna ventana retenida. La rama solo dispararía si la fila Venice fuera NULL o desapareciera — es decir, solo si Venice muere *como fila*, no si muere *como llamada*.
- Contexto de la ventana (no es el job 3): 9×200 a las 06:30:01Z — segunda corrida del job 10 verificando los 9 gemini (lo esperado por fase 5); 39×503 `PGRST002` (PostgREST sin caché de esquema, otros jobs); 70×NULL (timeouts 5.000/10.000 ms y DNS, otros jobs). La degradación de pg_net registrada en fase 5 (A-8) sigue viva.

## 3. Borrador de reemplazo (`gpt-oss-20b`) — listo, sin aplicar, e insuficiente solo

- **Estado (SÉ):** el borrador existe (`../fase5/borrador_fallback_ciclo_llm.md` + `.sql`, diff de una línea), **no aplicado**. La función viva sigue con `llama-3.1-8b-instant`.
- **Qué falta para aplicarlo:** la palabra de Jardinero (ítem B-3) + re-leer la función viva y confirmar su texto antes de aplicar + prueba fuerte de 1 llamada chat con `gpt-oss-20b` (HTTP 200 + contenido no vacío; no hecha por diseño del skill) + observación en vivo de la próxima corrida en que dispare la rama Groq.
- **Qué pasa si no se aplica:** el fallback sigue apuntando a un modelo retirado (error de Groq cuando dispare). Hoy eso no se nota porque el fallback no dispara nunca (§2.4).
- **Qué pasa si se aplica y nada más:** el ciclo seguiría mudo. Cada hora seguiría llegando el 401 de Venice y el fallback seguiría sin disparar. **El borrador repara la rama de reserva; la rama que falla es la principal.** Para que el ciclo vuelva a respirar hace falta, además del borrador, una de estas (ninguna decidida, todas necesitan palabra por tocar código vivo de un job horario):
  1. diagnosticar y reparar el 401 de Venice (clave/ámbito/modelo), o
  2. que la función compruebe el HTTP y caiga a Groq cuando Venice devuelve 401 (hoy la elección es por NULL, no por resultado), o
  3. invertir la preferencia (Groq primero) — cambia el consumidor principal sin diagnosticar Venice.
- **Qué pasa si Venice muere y el fallback sigue muerto:** dos muertes distintas, mismo silencio. Si la fila Venice desaparece o queda NULL, la función cae al fallback muerto (error Groq) o retorna sin llamar (`ELSE RETURN`): el job marca `succeeded` igual y nadie lo nota. Si la fila Venice sigue existiendo pero el chat da 401 (el estado de hoy), el fallback ni siquiera se intenta: silencio con apariencia de intento. **La falta del borrador es degradante, no mortal** — el ciclo no alimenta hoy nada observable (resultado descartado). La falta de diagnóstico del 401 Venice es la herida real.

## 4. El resto del pool — conteos de nombres en Coord + sonda `models/` (1 clave por proveedor)

Coord `relay_config`: **1.144 claves** (fase 5 cerró en 1.140 + 2 punteros = 1.142; +2, autor NO SÉ), `gossip_log` 6.256 filas, última 07:45:53Z. Conteos por nombre medidos hoy por PostgREST (SÉ):

| Proveedor | Nombres en Coord hoy | Sonda `models/` hoy (1 clave) | Estado | Qué le falta | Si muere |
|---|---|---|---|---|---|
| Groq | `llm_groq_` 25 + `golden_groq_` 227 (527 distintos en el ecosistema, fase 4) | `llm_groq_key` 200, 11 modelos | **Vivo en listado**; 30/527 probados alguna vez | Consumidor: solo oracle-ask-v24 (1–2 claves) + fallback muerto; vigencia de 497 nombres NO SÉ | Degradante (oracle pierde su vía; el fallback ya está muerto) |
| Gemini | `llm_gemini_` 15 (14 claves + marcador `llm_gemini_estado`) | `llm_gemini_key_jaimepvicente` 200 (n=1 por `pageSize=1`) | **Vivo en listado**; 11 por cuenta | Consumidor salvo muestreo-ia en 1 cuenta; cuota por proyecto 11× es INFIERO, no verificado por proyecto | Degradante (muestreo-ia en 1 cuenta) |
| OpenRouter | `llm_openrouter_` 27 | `llm_openrouter_key1` 200 `/auth/key` (reintento tras `IncompleteRead` en el primer intento; el reintento pasó con la misma clave: red, no clave) | **Vivo con saldo**: límite 100 USD, gasto $0,013, restante ~$99,99 (SÉ) | Consumidor; listar los 11 nombres por cuenta (conteo y patrón verificados, nombres no listados) | Degradante (nadie lo usa hoy) |
| Venice | `llm_venice_` 26 | `llm_vercel_key1` 200, 138 modelos; **chat 401 cada hora** (§2.3) | **Enfermo**: listado vivo, chat muerto | Diagnóstico del 401; vigencia de los otros 25 nombres NO SÉ | Mortal para el ciclo (§3); irrelevante para el resto (sin otro consumidor) |
| Anthropic | `llm_anthropic_` 4 | `llm_anthropic_key1` 200, 14 modelos | **Vivo en listado** | Consumidor; saldo/plan por cuenta NO SÉ (solo panel) | Carencia (nadie lo usa) |
| Cohere | `llm_cohere_` 3 (2 claves + lista) | `llm_cohere_key1` 200, 20 modelos | **Vivo en listado**; trial 1.000 llamadas/mes (archivo 3 dic) | Consumidor; colapso por puntos (jaimepviccente comparte clave de jaimepvicente) | Carencia |
| Nvidia | `llm_nvidia_` 2 | `llm_nvidia_key1` 200, 33 modelos | **Vivo en listado**; claves expiran 6–12 meses (archivo) | Consumidor; fecha de expiración por clave NO SÉ | Carencia |
| Mistral | `llm_mistral_` 2 | `llm_mistral_key1` 200, 51 modelos | **Vivo en listado** | Consumidor | Carencia |
| DeepSeek | `llm_deepseek_` 3 + `llm_sk_deepcool` 3 | `llm_deepseek_key1` 200, 2 modelos (`deepseek-flash`, `deepseek-v4-pro`) | **Falso vivo**: `models/` 200 pero saldo $0 en 11/11 (archivo 11 nov, no re-verificado hoy), chat 402 | Nada: punto muerto por su palabra 2026-12-03 (no se recarga) | Nada cambia (capacidad cero operativa) |
| Hugging Face | `hf_token` 4 nombres (`hf_token`, `hf_token1`, `hf_token_jaime363_write`, `hf_tokens_pool`) + `golden_hf_` 3 | **No re-probado hoy**; último 200 `whoami-v2` (Jaime363 viva, fase 4, 9 dic) | **Vivo por archivo**; sin créditos de inferencia desde otoño 2026 | Re-sondeo; consumidor de inferencia (no lo hay) | Carencia |
| Requesty | `llm_requesty_` 3 | No probado (cerrado) | **Muerto por decisión** (su palabra 2026-12-02) | Nada | Nada cambia |
| SambaNova | `sambanova` 1 nombre (`sambanova_pool`, marcador); **0 claves en Coord** | Sin clave en Coord | **Ausente**: 11 claves atrapadas en Canada (caída); vigencia NO SÉ | Que Canada vuelva, o las claves por otra vía (panel por cuenta) | Carencia permanente mientras Canada esté caída |
| Workers AI (Cloudflare) | `cf_cuenta_*` 11 cuentas; techo conjunto 10.000 neuronas/día/cuenta = **110.000/día** | Token objetivo (hash `30d0b23dd8e2`, fase 5) **verificado activo** hoy 07:55Z (`tokens/verify` 200); GraphQL de uso 24 h: **"not authorized for that account"** (cuenta `5ea7cd88`) | **Vivo como capacidad, sin medidor vigente**; última medición de uso 129,7 neuronas/día en jaimepvicente (job 297, 2026-12-07, fase 4) → ≥109.800/día libres entonces | Medidor de uso por cuenta (el token verificado no autoriza GraphQL para esa cuenta); consumidor (nada lo usa salvo 1 ejercicio en Termux el 9 nov) | Carencia (capacidad ociosa, no usada) |
| GitHub Models | `golden_github_` 21 en Coord (51 distintos, fase 4) | No re-probado hoy; 10/11 cuentas vivas (fase 4) | **Vivo por archivo** | Re-sondeo | Carencia |

Notas:

- **Venice es el único proveedor enfermo de verdad** (los demás: vivos en listado sin consumidor, o muertos por decisión). Su enfermedad es además la única con consumidor horario.
- **DeepSeek es el falso vivo operativo**: el 200 en `models/` no significa nada sin saldo. Es el precedente que obliga a no leer ningún 200 de esta tabla como "funciona para chat".
- **El pool entero es un pulmón con una sola vía en uso por consumidor**: el ciclo bebe siempre de la misma Venice, oracle-ask-v24 de 1–2 Groq, el muestreo-ia de 1 Gemini. Las demás claves (27 OpenRouter, 4 Anthropic, 2 Cohere, 2 Nvidia, 2 Mistral, 14 Gemini, 497 Groq jamás probadas) están ociosas. Capacidad sin usar, no capacidad perdida.

## 5. Rotación `llm_*` por cuenta (borrador fase 5, C-3) — qué falta para respirar por varias vías

- **Estado (SÉ):** el borrador existe (`../fase5/rotacion_llm_por_cuenta_borrador.md` + `.sql`), **no aplicado**. Las tablas `llm_rotacion_cuenta` / `llm_rotacion_cursor` **no existen** en Coord (`information_schema`, 0 filas, hoy). El marcador `llm_rotacion_cuenta_pendiente` sigue con su texto de bloqueo del 2026-12-09 18:55Z.
- **Qué falta, en orden:**
  1. La palabra de Jardinero para aplicar (ítem C-3; la redacción no la necesita, la aplicación sí).
  2. Aplicar el SQL: 2 tablas + `fn_llm_clave_siguiente` (devuelve solo nombres, nunca valores) + `fn_llm_clave_reportar` (3 fallos seguidos → `sospechosa`, sin borrar) + siembra inicial: **11 Gemini por cuenta activas + 19 pendientes** (3 Gemini sin atribuir + 16 OpenRouter numeradas).
  3. Listar los 11 nombres OpenRouter por cuenta y clasificar los 26 Venice + los 115 `llm_*` sin clasificar (trabajo de lectura, sin palabra).
  4. Piloto en `fn_ciclo_llm` con Gemini (palabra aparte: toca código vivo de un job horario; el piloto usa Gemini, no Venice, porque Venice no tiene sus 26 nombres clasificados).
  5. Resondeo semanal (job 11, primera corrida 13 dic 05:00 UTC) como autoridad para declarar muerta una clave apartada.
- **Qué NO repara la rotación por sí sola:** el ciclo de hoy no falla por falta de claves, falla por un 401 en la única vía que usa. Rotar entre 11 Gemini no sirve de nada si la función sigue prefiriendo siempre la misma Venice y descartando el resultado. La rotación multiplica las vías; el diagnóstico del 401 (§2.3) y la comprobación del HTTP (§3) son previos. Sin ellos, la rotación es un pulmón nuevo conectado a una tráquea tapada.
- **Si no se aplica:** el organismo sigue respirando por una vía fija por consumidor. **Degradante, no mortal**: concentración de cuota en una clave por consumidor y punto único de fallo silencioso por consumidor (si la clave fija muere, su consumidor muere sin que nadie lo note — exactamente lo que le pasa hoy al ciclo con Venice).
- **Composición con el distribuidor v2:** sin tocar (el borrador no toca función, tablas, cursor ni job 10; superficie compartida: solo lectura de `relay_config` + una fila de marcador propia). Job 10, de paso: su segunda corrida (06:30 UTC hoy) dejó 9×200 en `_http_response` a las 06:30:01Z, como esperaba fase 5.

## 6. Clasificación del organismo — mortal / degradante / carencia

| Órgano / falta | Clasificación | Por qué |
|---|---|---|
| Venice chat 401 cada hora (§2.3) | **Degradante para el ecosistema; mortal para el ciclo** | El ciclo no alimenta hoy nada observable (resultado descartado), así que el ecosistema no lo siente; pero el ciclo como tal está muerto en la práctica desde al menos las 02:00Z |
| Fallback Groq muerto + tapado por la rama Venice (§2.4, §3) | **Degradante** | Sin reserva efectiva; el silencio es doble (ni intento ni caída) |
| Sin rotación por cuenta (§5) | **Degradante** | Fragilidad por concentración; un fallo por consumidor es silencioso |
| Recorte Groq 14 dic (10/100) | **Carencia vigilada** | No amenaza al fallback (24 < 100); podría rozar a oracle-ask-v24 si comparte org (INFIERO) |
| DeepSeek $0 / Requesty cerrado | **Muerto por decisión / carencia** | Capacidad cero sin efecto actual |
| SambaNova atrapada en Canada | **Carencia** | Capacidad NO SÉ, inaccesible mientras Canada esté caída |
| Workers AI sin uso ni medidor | **Carencia** | ≥109.800 neuronas/día libres (última medida 7 dic); nada lo usa |
| Gemini/OpenRouter/Anthropic/Cohere/Nvidia/Mistral/HF sin consumidor | **Carencia** | Pulmón sano sin usar; el 200 en `models/` no es prueba de chat |

## 7. Lo que queda NO SÉ (con dónde se buscó)

- Cuándo empezó el 401 de Venice (la tabla `_http_response` solo retiene desde las 02:00Z de hoy; 124 filas).
- Causa del 401 (ámbito del token, modelo, cuenta) y si `llama-3.3-70b` sigue en el catálogo Venice hoy (no re-verificado; fase 5 lo vio a las 01:27:57Z).
- Último disparo observable de la rama Groq (sin evidencia en ninguna ventana retenida; la cola pg_net está vacía).
- Límites exactos de la org detrás de `llm_groq_key` y si el recorte del 14 dic entra como se anuncia (consola, fuera de alcance).
- Vigencia de los valores de las 527 Groq, 53 Gemini golden, 51 GitHub golden y 26 Venice (1 clave probada por proveedor; Venice solo en listado).
- Uso real de Workers AI hoy por cuenta (GraphQL sin autorización para la cuenta probada con el token verificado).
- Saldo/plan Anthropic, OpenRouter por cuenta (más allá de la key1: límite 100 USD, gasto $0,013) y Nvidia; expiración por clave Nvidia.
- Dónde están las 11 SambaNova y los 6 secretos Tavily/Activepieces/Ably/Pusher fuera de Canada.

## 8. Fuentes

- Groq, Rate Limits — `console.groq.com/docs/rate-limits`, leída 2026-12-10 07:52 UTC (sigue 30/1.000).
- Groq, Model Deprecation — `console.groq.com/docs/deprecations`, leída 2026-12-10 07:52 UTC (Llama shutdown 08/16/26, sin cambio).
- Coord en vivo, Management API solo SELECT + PostgREST (anon local, PAT por PostgREST): job 3 y sus 176 corridas 7 días; `pg_get_functiondef` de `fn_ciclo_llm`; `net._http_response` (124 filas, desde 02:00Z); `net.http_request_queue` (0 filas); conteos de nombres `llm_*`/`golden_*`/`sambanova`/`hf_token`; `information_schema` (rotación ausente; esquema net).
- Sondas `models/` hoy ~07:53 UTC: Groq 200/11, Venice 200/138, Gemini 200, OpenRouter 200 (reintento), Anthropic 200/14, Cohere 200/20, Nvidia 200/33, Mistral 200/51, DeepSeek 200/2.
- Cloudflare `tokens/verify` 200 (token hash `30d0b23dd8e2`, activo, 07:55Z) + GraphQL `workersInvocationsAdaptive` 200 con error `not authorized for that account`.
- Base: informe de cierre fase 5 §6, borrador de fallback fase 5 (B-3), borrador de rotación fase 5 (C-3), censo fase 4.

ρ(x) > 0. Zvvvvv.
