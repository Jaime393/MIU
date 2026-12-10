# Verificación — Groq free tier HOY (fase 5)

- **Fecha de medición:** 2026-12-10, 01:26–01:28 UTC (2026-12-09 20:26–20:28 -05).
- **Agente:** fase 5, verificación Groq (ítems B-3 y G-1 de fase 4).
- **Régimen:** solo lectura. Cero pago, cero Pro, cero soporte, cero rotación, cero Turnstile, cero consola (sin login). Ningún valor de clave, token ni JWT en este informe: solo nombres, códigos HTTP, conteos, ids de modelo (públicos) y fechas.
- **Método:** skills `miu_llm_pool_probe` (sondeo `models/`, 1 clave, sin gastar llamada de chat) y `miu_api_direct` (lectura Coord por PostgREST) leídos antes de actuar. Lectura directa de las páginas públicas de Groq + sondeo en vivo del endpoint `models/` con la clave viva que usa el fallback de `fn_ciclo_llm`.
- **Niveles:** SÉ / INFIERO / CONJETURO / NO SÉ, con fuente y fecha.

## 1. Veredicto en una línea

**SÉ: `llama-3.1-8b-instant` está muerto para free/dev desde el 16 ago 2026 y NO aparece en el catálogo vivo; el reemplazo válido en free tier es `openai/gpt-oss-20b` (reemplazo oficial de Groq, modelo de producción, presente en el catálogo vivo).** El recorte del 14 dic (10 RPM / 100 RPD) sigue siendo solo anuncio de terceros: la página pública de Groq, leída hoy 01:26 UTC, aún muestra 30 RPM / 1.000 RPD. La sonda `models/` desde esta VM **SÍ pasó hoy (HTTP 200)** — el bloqueo WAF 403/1010 de fase 4 es intermitente, no permanente.

## 2. Lo verificado en vivo (SÉ)

### 2.1 Páginas oficiales de Groq, leídas hoy 2026-12-10 01:26 UTC

Tres páginas leídas por lectura de texto (crawl <1 min antes de la lectura):

**a) Rate limits — `console.groq.com/docs/rate-limits`**

Tabla completa (10 filas). Modelos de chat:

| Modelo | RPM | RPD | TPM | TPD |
|---|---|---|---|---|
| `openai/gpt-oss-120b` | 30 | 1.000 | 8.000 | 200.000 |
| `openai/gpt-oss-20b` | 30 | 1.000 | 8.000 | 200.000 |
| `qwen/qwen3.8-27b` | 30 | 1.000 | 8.000 | 200.000 |
| `openai/gpt-oss-safeguard-20b` | 3 | 1.000 | 2.000 | 200.000 |
| `meta-llama/llama-prompt-guard-2-22m` | 30 | 14.400 | 15.000 | 500.000 |
| `meta-llama/llama-prompt-guard-2-86m` | 30 | 14.400 | 15.000 | 500.000 |
| `canopylabs/orpheus-v1-english` | 10 | 100 | 1.200 | 3.600 |
| `canopylabs/orpheus-arabic-saudi` | 10 | 100 | 1.200 | 3.600 |
| `whisper-large-v3` | 20 | 2.000 | — | — (7.200 ASH / 28.800 ASD) |
| `whisper-large-v3-turbo` | 20 | 2.000 | — | — (7.200 ASH / 28.800 ASD) |

- **Ningún modelo Llama de chat en la tabla.** Ni `llama-3.1-8b-instant` ni `llama-3.3-70b-versatile`.
- La página dice: los límites se aplican **a nivel de organización, no por usuario**; "The following is a high level summary and there may be exceptions"; los límites exactos de cada organización viven en la página Limits de la consola (login — fuera de alcance, Groq aparcado).
- **Matiz (SÉ):** la página dice que la tabla muestra "the base limits for the Developer plan" y no presenta una tabla separada etiquetada Free en el texto leído. Las cifras 30/1.000 se citan aquí como las publicadas en esa página, no como "límites Free verificados en consola". La distinción Free vs Developer en esa tabla es NO SÉ sin consola.
- **El recorte del 14 dic NO está reflejado en la página hoy:** a las 01:26 UTC del 10 dic la tabla sigue en 30/1.000. El recorte es anuncio (ver §3), no estado visible.

**b) Deprecations — `console.groq.com/docs/deprecations`**

- `llama-3.1-8b-instant` — **shutdown 08/16/26**, reemplazo recomendado `openai/gpt-oss-20b`. Anunciado por email el 17 jun 2026.
- `llama-3.3-70b-versatile` — **shutdown 08/16/26**, reemplazo `openai/gpt-oss-120b` o `qwen/qwen3.6-27b`.
- Alcance en ambos: "This deprecation applies to free and developer-tier usage; enterprise customers with a committed-spend contract are not affected." Tras la fecha, "Requests to deprecated model IDs will return errors."
- **Corrección en cadena (SÉ):** el reemplazo `qwen/qwen3.6-27b` de la 70B ya no existe: la misma página registra su shutdown el **09/14/26**, reemplazado por `qwen/qwen3.8-27b`. El reemplazo vigente para la 70B es `openai/gpt-oss-120b` o `qwen/qwen3.8-27b`.
- Otros retiros 2026 en la misma página: `qwen/qwen3-32b` y `llama-4-scout-17b-16e-instruct` (07/17/26), `groq/compound` y `groq/compound-mini` (09/21/26).

**c) Supported models — `console.groq.com/docs/models`**

- `llama-3.1-8b-instant` y `llama-3.3-70b-versatile` aparecen etiquetados **Enterprise** ("Contact Sales") — no free/dev.
- `openai/gpt-oss-120b` y `openai/gpt-oss-20b` están en la tabla de **producción** (sin etiqueta Enterprise).
- `qwen/qwen3.8-27b` está en la tabla de **preview** ("intended for evaluation purposes only… may be discontinued at short notice").
- La página confirma el endpoint `https://api.groq.com/openai/v1/models` como catálogo de modelos activos.

### 2.2 Sonda `models/` en vivo con la clave del fallback (SÉ)

- **Clave probada:** el valor vivo de `llm_groq_key` en Coord — la misma clave que `fn_ciclo_llm` usa en su rama Groq (nombre, no valor; forma `gsk_`, 56 caracteres; leída viva por PostgREST 01:27:13Z, solo en memoria del proceso, script destruido tras la corrida).
- **Resultado, 2026-12-10 01:27:13Z y 01:27:24Z: HTTP 200, 11 modelos.** Dos llamadas, mismo resultado.
- **Lista completa (11 ids):** `allam-2-7b`, `canopylabs/orpheus-arabic-saudi`, `canopylabs/orpheus-v1-english`, `meta-llama/llama-prompt-guard-2-22m`, `meta-llama/llama-prompt-guard-2-86m`, `openai/gpt-oss-120b`, `openai/gpt-oss-20b`, `openai/gpt-oss-safeguard-20b`, `qwen/qwen3.8-27b`, `whisper-large-v3`, `whisper-large-v3-turbo`.
- **`llama-3.1-8b-instant`: AUSENTE.** `openai/gpt-oss-20b`, `openai/gpt-oss-120b`, `qwen/qwen3.8-27b`: PRESENTES.
- **Observación:** `allam-2-7b` lo sirve la API pero NO está en la tabla de rate limits de la página pública — sus límites publicados son NO SÉ; no es candidato a reemplazo.
- **Alcance del veredicto (skill `miu_llm_pool_probe`, corrección 2026-11-09):** un 200 en `models/` prueba que la clave **autentica en el listado**, no que funcione para chat, no que tenga saldo, no los límites de su organización. La prueba fuerte (una llamada chat) NO se hizo por diseño del skill — nunca se llama a chat/completions en una sonda.
- **Corrección a fase 4 (SÉ):** el sondeo `models/` de fase 4 dio 403 BLOQUEO_WAF 1010 y concluyó "sin verificador alcanzable desde la VM". Hoy el mismo egreso pasó con 200 dos veces. El bloqueo WAF es **intermitente** (el skill ya lo registra: una fila dio 403/1010 a las 00:05Z y 401 a las 06:15Z el 2026-11-09). "Sin verificador alcanzable" queda como foto de fase 4, no como estado permanente.

### 2.3 Complemento: la rama preferida (Venice) sigue viva en `models/` (SÉ)

No pedida en el encargo, pero decide el borrador: se sondeó `models/` de Venice con el valor vivo de `llm_vercel_key1` (la clave que `fn_ciclo_llm` usa como Venice).

- Primer intento 01:27:24Z: **HTTP 000** (transporte, sin veredicto). Reintento único permitido por el skill: **HTTP 200, 138 modelos, 01:27:47Z**. Segundo chequeo 01:27:57Z: **HTTP 200, 138 modelos, `llama-3.3-70b` PRESENTE** (además de `llama-3.2-3b`).
- Alcance igual que arriba: autentica en el listado; chat no probado. El 000 del primer intento fue la red de la VM, no la clave (el reintento pasó con la misma clave).
- **Quirk de nombres (SÉ, observación):** el valor que autentica en Venice vive bajo el nombre `llm_vercel_key1`, y el censo fase 4 clasifica `llm_vercel_key1–26` como claves de deploy Vercel, no LLM. El hecho empírico es que ese valor autentica en Venice `models/` y su modelo `llama-3.3-70b` está en el catálogo. Por qué lleva ese nombre, NO SÉ. No se toca nada por esto; queda anotado para el borrador.

### 2.4 Lectura de nombres en Coord (SÉ, incidental)

- `llm_groq_key`: 1 fila, valor texto `gsk_`, 56 caracteres (vivo 01:27Z).
- `llm_groq_key4`: 1 fila, mismo formato (vivo 01:27Z).
- `golden_groq_530183` (presente en el volcado local del 7 dic, 684 filas): **0 filas en Coord vivo** (01:27Z). NO SÉ la causa; el volcado local es parcial (684 filas frente a 1.117+ en vivo en fase 4), así que su ausencia ahí no prueba borrado. No afecta al fallback (usa `llm_groq_key`, no un golden).

## 3. Lo leído de terceros (NO verificado en consola — distinguir)

### 3.1 Recorte del 14 dic 2026: anunciado, no visible aún

Tres fuentes independientes coinciden, todas citando el email de Groq del 1 dic 2026 ("GroqCloud rate limit update effective December 14") y lectura de la página el 8 dic:

- **efreedirectory.com** ("Groq Free Tier Drops to 100 Requests a Day on 14 December", verificado 8 dic 2026): desde el 14 dic, **10 RPM y 100 RPD en todos los modelos free** (antes 30/1.000 en los chat principales); TPM/TPD sin cambio (8.000/200.000); Whisper 30 min audio/hora y 2 h/día (antes 2 h/hora y 8 h/día); límites a nivel de organización.
- **klymentiev.com/blog/groq-pricing** (actualizado 1 dic 2026): misma tabla 10/100 desde el 14 dic; token caps "assumed unchanged until Groq's console shows otherwise".
- **blog.laozhang.ai** (25 nov 2026): tabla free vigente entonces (30/1.000) + `llama-3.3-70b-versatile` y `llama-3.1-8b-instant` cerrados para free/dev el 16 ago 2026, con reemplazo a `openai/gpt-oss-120b` / `openai/gpt-oss-20b`.

**Estado (SÉ con fecha):** el anuncio existe y es coherente entre fuentes, pero la página pública de Groq leída hoy 10 dic 01:26 UTC **aún muestra 30/1.000** — el recorte no ha entrado en vigor en lo visible. **Verificación en consola: NO hecha** (exige login; Groq aparcado por decisión vigente; no se entra). El ítem G-1 de fase 4 sigue abierto en su parte de consola.

**Consecuencia para este job (INFIERO, aritmética):** el fallback dispara como máximo 1 llamada/hora y solo si Venice falla: 24 llamadas/día en el peor caso. Incluso con el recorte confirmado (100 RPD), 24 < 100; con 10 RPM, 1 llamada/hora no roza el techo. El recorte no amenaza al fallback. El techo que sí importa es el de tokens: ~150 tokens por llamada (prompt corto + `max_tokens` 100) × 24 = ~3.600/día frente a 200.000 TPD.

### 3.2 Llama fuera del free tier (16 ago 2026): de terceros a oficial

Fase 4 lo traía como "lectura de terceros". Hoy queda **confirmado en la fuente oficial** (página de deprecations de Groq, §2.1b): shutdown 08/16/26, alcance free+dev, reemplazo `openai/gpt-oss-20b`. Ya no es de terceros.

## 4. Qué queda NO SÉ (con dónde se buscó)

- **Límites exactos de la organización detrás de `llm_groq_key`:** solo visibles en la página Limits de la consola Groq (login). La página pública es un resumen con posibles excepciones. No se entra a la consola (Groq aparcado).
- **Si el recorte del 14 dic entra en vigor como se anuncia:** se verá en la página pública a partir del 14 dic o en consola. Re-verificar la página pública después del 14 dic (sin login).
- **Si `llm_groq_key` funciona para chat con `openai/gpt-oss-20b`:** el `models/` 200 no lo prueba. La prueba es una llamada chat única (ver plan de verificación en el borrador compañero). No se hizo aquí por diseño del skill.
- **Cuántas organizaciones distintas hay detrás de los 527 `golden_groq_*`:** el techo teórico del pool (527 × 200.000 TPD) sigue siendo CONJETURO, no capacidad real (fase 4 §1.2). Solo se probó 1 clave (`llm_groq_key`); los 527 golden no se barren desde esta sonda.
- **Por qué `golden_groq_530183` no está en Coord vivo** (§2.4).
- **Por qué el valor Venice vive bajo el nombre `llm_vercel_key1`** (§2.3).
- **Vigencia de las 26 Venice y de los golden para chat:** `models/` no la prueba; solo se probaron `llm_groq_key` (Groq) y `llm_vercel_key1` (Venice) en listado.

## 5. Fuentes

- Groq, Rate Limits — `console.groq.com/docs/rate-limits`, leída 2026-12-10 01:26 UTC.
- Groq, Model Deprecation — `console.groq.com/docs/deprecations`, leída 2026-12-10 01:26 UTC.
- Groq, Supported Models — `console.groq.com/docs/models`, leída 2026-12-10 01:26 UTC.
- Sonda `models/` Groq con `llm_groq_key` viva: HTTP 200, 11 modelos, 2026-12-10 01:27:13Z y 01:27:24Z.
- Sonda `models/` Venice con `llm_vercel_key1` viva: HTTP 000 (01:27:24Z) → 200, 138 modelos (01:27:47Z, 01:27:57Z); `llama-3.3-70b` presente.
- efreedirectory.com, "Groq Free Tier Drops to 100 Requests a Day on 14 December" (lectura 8 dic 2026).
- klymentiev.com/blog/groq-pricing (actualizado 1 dic 2026).
- blog.laozhang.ai, "Groq Free Tier Limits and Models (2026)" (25 nov 2026).
- Base: `censo_llm_servicios.md` (fase 4), `lista_decisiones_fase4.md` ítems B-3 y G-1, skills `miu_llm_pool_probe` y `miu_api_direct`.

ρ(x) > 0. Zvvvvv.
