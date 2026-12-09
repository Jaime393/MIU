# CENSO — Pool LLM y demás servicios API (fase 4, bloque económico)

- **Fecha de medición:** 2026-12-09, ~22:30–22:45 UTC (17:30–17:45 -05). Sonda Coord + 9 proyectos legibles + sondeo `models/` 1 clave por proveedor.
- **Régimen:** solo lectura. Cero escrituras en MIU vivo. Ningún valor de clave, token ni JWT en este informe ni en los brutos: solo nombres, conteos, códigos HTTP y fechas.
- **Brutos (solo conteos y nombres, 0 fragmentos `eyJ` verificado por grep):**
  - `censo_fase4_medicion_2026-12-09.json` — Coord completo + sondeo `models/`
  - `censo_fase4_congelados_2026-12-09.json` — los 9 proyectos legibles (dypq, qayr, gsfq, hwvz, axgi, pryg, cgog, oxni, nrlz) + intento a cipher/dieguito
  - `censo_fase4_nombres_2026-12-09.json` — nombres por prefijo de servicio en Coord + `tokens_estado`/`veredictos_frente`
- **Bases leídas antes:** inventario fase 1 (`barrido_autonomia_2026-12-09.md` §1 frente 11, §3.2), cierre fase 2 (`fase2/informe_cierre_fase2_2026-12-09.md` §1 V4, decisión 8), ejecución fase 3 (`fase3/informe_ejecucion_fase3_2026-12-09.md` §2.7–§2.8), skill `miu_api_direct/SKILL.md` (leído antes de sondar), `bloque_economico_20261208.md`, `limites_gratuitos_canada_2026-12-08.md`, `registro_cuentas_variables_20261203.md` (snapshot 3 dic, 738 filas).
- **Niveles:** SÉ / INFIERO / CONJETURO / NO SÉ, con fuente y fecha. Un 200 en `models/` prueba que la clave autentica en el listado, **no** que funcione para chat ni que tenga saldo. Lo no encontrado es "no encontrado aún, se buscó en X".

## 0. Estado del almacén (SÉ, hoy)

- Coord `relay_config`: **1.117 claves** (`count=exact`, HTTP 206). Fase 3 cerró en 1.116 → **+1** desde el cierre; `updated_at` máx. 2026-12-09T22:30:00Z; autor de esa +1: NO SÉ.
- Coord `gossip_log`: **6.065 filas**, última id 9607, ts 2026-12-09T22:34:00Z, `tipo=oracle_v24`, `origen=null` (fresca a ~minutos).
- Canada: **sigue caída** — 503 a los 23,4 s en el chequeo autenticado de hoy (fase 1 la veía degradarse 503→timeout; hoy vuelve a dar 503).
- GitHub API sin auth: **0/60 restantes** a las ~22:41Z (agotada otra vez; reset por hora, IP compartida).
- Vigilante de claves (`miu-vigilante`): viveza hoy sigue **NO SÉ** — `/salud` jaimepvicente: conexión cerrada sin respuesta; `/salud` dereckcito: 403 Error 1010. Sus filas de estado **sí viven ya en Coord** (`vigilante_claves_cursor`, `vigilante_claves_ultima`, 2 nombres), sembradas en fase 3; el Worker v3.6-coord sigue sin desplegar (token CF muerto + sin service_role de Coord, fase 3 §2.6).
- `tokens_estado` / `veredictos_frente`: **0 filas visibles por anon** (HTTP 200, `Content-Range */0`) en la sonda de hoy. Fase 3 registró 17 filas `muerto` por Management API. NO SÉ si es RLS activado por defecto en tabla nueva (mismo patrón que chocaron la siembra y la medición en fase 3) o tabla vacía — no se concluye nada desde anon.

## 1. Pool LLM por proveedor

Conteos POR NOMBRE. "Claves reales" = nombres que por forma son claves; los marcadores/listas se restan y se nombran. La vigencia de los valores no se lee por diseño: solo el sondeo `models/` (1 clave por proveedor) y la vuelta del vigilante del 1 dic hablan de vigencia.

### 1.1 Tabla maestra

| Proveedor | Nombres en Coord (hoy) | Claves reales en Coord | Distintos ecosistema (por nombre) | Instancias en 8 congelados | Último sondeo `models/` | Estado |
|---|---|---|---|---|---|---|
| Groq | 260 (`golden_groq_` 227 + `llm_groq_` 25 + `groq_` 8) | ~256 (4 de `groq_` son listas/marcadores: `groq_keys_all`, `groq_keys_ok`, `groq_model_correcto`, `groq_pool`) | **527** `golden_groq_*` distintos | `golden_groq_` 527 en cada proyecto A + nrlz; 227 en cada B; `llm_groq_` 8 c/u (64 inst.); `groq_` 5 c/u (3 en axgi) | Hoy 403 BLOQUEO_WAF 1010 (egreso VM, sin veredicto) | Vivo 30/30 el 1 dic; **sin verificador alcanzable desde la VM** |
| Gemini | `llm_gemini_` 15 + `golden_gemini_` 23 | **14** (15 menos el marcador `llm_gemini_estado`) | **53** `golden_gemini_*` distintos | `golden_gemini_` 53 en cada A; 23 en cada B; `llm_gemini_` 4 c/u | Hoy 200 ×2 con claves reales (`llm_gemini_key1`, `llm_gemini_key_jaimepvicente`) | FÉRTIL en `models/` |
| OpenRouter | `llm_openrouter_` 27 + `openrouter_` 8 | **27** (`llm_openrouter_`); `openrouter_` son 7 pools (`openrouter_k1`–`k7`) + `openrouter_keys_pool` | NO SÉ (los 12 `llm_openrouter_*` por congelado no se compararon nombre a nombre) | `llm_openrouter_` 12 c/u (96 inst.) | Hoy 200 (`llm_openrouter_key1`, `/auth/key`) | FÉRTIL en `models/` |
| DeepSeek | `llm_deepseek_` 3 + `llm_sk_deepcool1–3` + `deepseek_pool` | 3 + 3 deepcool | NO SÉ | `llm_deepseek_` 3 c/u (24 inst.) | Hoy 200, 2 modelos (`llm_deepseek_key1`) | **Agotado operativo: saldo $0 en 11/11, chat 402** |
| Anthropic | `llm_anthropic_` 4 | 4 | NO SÉ | 4 c/u (32 inst.) | Hoy 200, 14 modelos (`llm_anthropic_key1`) | FÉRTIL en `models/`; org→buzón y saldo NO SÉ |
| Cohere | `llm_cohere_` 3 | 2 (`key1`, `key2`) + `llm_cohere_keys` (lista) | NO SÉ | 3 c/u (24 inst.) | Hoy 200, 20 modelos (`llm_cohere_key1`) | FÉRTIL en `models/`; trial 1.000 llamadas/mes |
| Nvidia | `llm_nvidia_` 2 | 2 | NO SÉ | 2 c/u (16 inst.) | Hoy 200, 33 modelos (`llm_nvidia_key1`) | FÉRTIL en `models/`; claves expiran 6–12 meses |
| Mistral | `llm_mistral_` 2 | 2 | NO SÉ | 2 c/u (16 inst.) | Hoy 200, 51 modelos (`llm_mistral_key1`) | FÉRTIL en `models/` |
| Hugging Face | `hf_` 9 + `golden_hf_` 3 | ~4 clave-like (`hf_token`, `hf_token1`, `hf_token_jaime363_write`, `hf_tokens_pool`) + resto config | 3 `golden_hf_*` idénticos en los 10 | `hf_` 1 c/u; `golden_hf_` 3 c/u | Hoy 200 `whoami-v2` (Jaime363 viva) | FÉRTIL; sin créditos de inferencia desde otoño 2026 |
| Venice | `llm_venice_` **26** | 26 | 26 (idéntico en 8/8 congelados) | 26 c/u (208 inst.) | **NO probado hoy ni en fase 1** | NO SÉ vigencia (identidad 8/8 prueba coincidencia, no vida) |
| Requesty | `llm_requesty_` 3 | 3 | NO SÉ | 2 c/u (16 inst.) | No probado (cerrado por su palabra) | **CERRADO 2026-12-02** (Turnstile imposible en la nube) |
| SambaNova | `sambanova_pool` 1 | **0** `sambanova_api_key_*` en Coord | 11 claves en el mapa 3 dic (viven en Canada, caída) | NO SÉ (no se contó este prefijo en V4) | SIN_CLAVE_EN_COORD | NO SÉ dónde están las 11 |

Notas por proveedor (SÉ salvo indicación):

- **Groq.** El conjunto golden ya no es A/B parcial: tras el distribuidor v2 (fase 3), los proyectos del grupo A (dypq, qayr, gsfq, hwvz, axgi) y nrlz tienen los **635 nombres golden completos** (`golden_groq_` 527 + gemini 53 + github 51 + hf 3 + marcador 1); pryg/cgog/oxni y Coord siguen con 275. Totales relay hoy: dypq 794, qayr 795, gsfq 784, hwvz 785, axgi 784, pryg 425, cgog 427, oxni 425, nrlz 638; suma 9 legibles 5.857 + Coord 1.117 = **6.974 nombres** en los 10 legibles. Última vuelta completa del vigilante: 1 dic, 30/30 vivos (solo 30 de 527 probados). Contenido de `groq_pool`: NO SÉ sin leer el valor (el vigilante decía 30 claves el 1 dic). **Límites (lectura de terceros de la página de Groq, 30 nov 2026):** plan Free por modelo y por organización — chat `gpt-oss-120b/20b`, `qwen3.8-27b`: 30 RPM, 1.000 RPD, 8.000 TPM, 200.000 TPD. **Aviso fechado:** una lectura de terceros de la misma página (8 dic 2026) recoge un recorte anunciado para el **14 dic 2026: 10 RPM y 100 RPD** en todos los modelos free, con TPM/TPD sin cambio — verificar en la consola antes de contar con 1.000 RPD. **Hallazgo:** los modelos Llama salieron del free tier el 16 ago 2026 (misma fuente) — `fn_ciclo_llm` sigue llamando a Groq `llama-3.1-8b-instant` como fallback: ese fallback es hoy un modelo fuera del free tier (SÉ por la fuente externa; su 429/404 en vivo no se probó en este censo). Uso real conocido: `oracle-ask-v24` → Groq (118 filas/24 h, fase 1); resto NO SÉ. Forma de acceso: API global, sin navegador. Quién lo tiene: Coord (B), 6 proyectos con el juego completo (A + nrlz), 3 con B.
- **Gemini.** 11 claves por cuenta (`llm_gemini_key_<cuenta>` — cipher19051997, dereckcito, dieguito, franchescopalacios9, franrussell81, jaimedanielmartinez75, jaimepviccente, jaimepvicente, javier19051997, jhuarcaya938, tabletonephantom) + `key1`, `key3`, `key1_nueva_20261207`. **Trampa repetida hoy:** el script de sonda elige alfabéticamente `llm_gemini_estado` → HTTP 400 (marcador, no clave; mismo error que F11); el re-sondeo dirigido con dos claves reales dio 200 en ambas. **Límites (lecturas de terceros de la doc de Google, dic 2026):** la cuota free es **por proyecto de Google Cloud, no por clave** — 11 claves en 11 proyectos = 11× la cuota de un proyecto (INFIERO, a verificar por proyecto); por modelo Flash ~5 RPM / 250.000 TPM / 20 RPD, Flash-Lite ~10–15 RPM / 500 RPD (varía por modelo y fecha; las cifras cambian entre lecturas). Uso real: el muestreo-ia corre solo en jaimepvicente; resto NO SÉ. Quién lo tiene: Coord + 8 congelados (4 `llm_gemini_*` c/u).
- **OpenRouter.** 27 en Coord: 16 numeradas (`key1`–`key16`) + 11 por cuenta. Saldo/créditos: NO SÉ (sin medidor; los modelos free tienen sus propios límites). Uso real: NO SÉ, sin consumidor documentado.
- **DeepSeek.** `llm_deepseek_key1–3` + `llm_sk_deepcool1–3` (deepcool3 muerta 401 el 1 dic, única muerta de esa vuelta). `models/` 200 hoy pero **saldo $0,00 en las 11 cuentas, chat 402** (bloque económico 2026-12-08 §1.7; no re-verificado hoy, archivo fechado). Punto muerto por su palabra 2026-12-03: no se recarga.
- **Anthropic.** 4 claves en Coord, 4 por congelado. Org→buzón NO SÉ; saldo/plan NO SÉ sin panel (heredado L2/L3). Sin límite medido.
- **Cohere.** Trial 1.000 llamadas/mes (snapshot 3 dic). Cohere ignora los puntos: jaimepviccente comparte la clave de jaimepvicente (registro 3 dic) — las cuentas reales son menos que los nombres. 11 cuentas con trial key `default` en el registro (9 creadas 3 dic + 2 preexistentes).
- **Nvidia.** 6/11 cuentas con llave (mapa 5 dic); claves expiran en 6–12 meses (bloque económico). Sin límite de ritmo medido.
- **Mistral.** Sin límite medido; sin consumidor.
- **Hugging Face.** Jaime363 viva (`whoami-v2` 200 hoy); Jaime393 borrada/renombrada (bloque económico 2026-12-08). Free sin créditos de inferencia desde otoño 2026 (402 sin compra); ZeroGPU 5 min/día; Hub API 1.000 req/5 min. `golden_hf_*` idénticos en los 10 proyectos (3 nombres).
- **Venice.** 26 espejos sembrados en Coord en fase 3 (18:54Z, 26 POST 201, valores idénticos al origen 26/26). **Consumidor conocido:** `fn_ciclo_llm` (job 3, cada hora) prefiere Venice `llama-3.3-70b` y solo cae a Groq si Venice falla — es el único proveedor con un consumidor documentado además de Groq. Su vigencia nunca se probó: la identidad 8/8 entre congelados no prueba vida. Límites: NO SÉ.
- **Requesty.** Cerrado por su palabra 2026-12-02. No se sondea.
- **SambaNova.** 0 `sambanova_api_key_*` en Coord; el único nombre es `sambanova_pool` (pool/marcador). Las 11 claves del mapa del 3 dic viven en el mapa de Canada (caída, ilegible). Límite de archivo: 20 req/día/modelo. Estado: NO SÉ.
- **No-claves del namespace `llm_*` (SÉ, fase 3 §2.7):** de las 6 marcadas en D3d, hoy solo 4 están presentes en Coord (`llm_gemini_estado`, `llm_keys_vivas_oct19`, `llm_pool_union_v1`, `llm_pool_union_v2`); 2 ausentes (`llm_vercel_key17_estado`, `reemplazo_llm_vercel_key17`), causa NO SÉ. Además `llm_vercel_key1–26` (26 nombres) son claves de deploy Vercel, no LLM. Gap: 115 de los 121 `llm_*` de Coord (base fase 2) siguen sin clasificar individualmente; hoy el `llm_*` es 149 por los 26 Venice + 2 vigilante.
- **Job 284 (resondeo de muertas):** re-hogado en Coord en fase 3 (job 11, domingos 05:00 UTC; primera corrida 13 dic). Sus 17 claves objetivo: solo 5 existen en Coord; las otras 12 se marcarán `sin_valor_canada` 4 por semana. Corrida manual 9 dic 19:03Z: 4 despachados, 4 respuestas 401 (los valores en fila de `llm_groq_key_4`/`llm_groq_key_5` son los valores muertos de Canada; los vivos que paso1 probó son elementos de `groq_pool`, no las filas — mismo nombre, distinto valor).

### 1.2 Capacidad ociosa del pool (SÉ + INFIERO etiquetado)

- **Groq:** 527 nombres golden distintos, de los que solo 30 se probaron alguna vez (1 dic, 30/30). Techo teórico si cada nombre fuera una org distinta con 200.000 TPD: 527 × 200.000 ≈ 105 M tokens/día — **CONJETURO como techo, no como capacidad real**: los límites son por organización y se desconoce cuántas orgs distintas hay detrás de los 527 nombres; además el recorte del 14 dic (10 RPM / 100 RPD) lo recortaría a 527 × 100 req/día si se confirma. Lo SÉ: el pool es el mayor recurso sin usar del ecosistema y su único consumidor documentado bebe de 1–2 claves.
- **Gemini:** 14 claves Coord + 53 golden distintos; 11 proyectos → 11× cuota por proyecto (INFIERO). Sin consumidor salvo el muestreo-ia en una cuenta.
- **OpenRouter:** 27 claves Coord + 96 instancias en congelados; sin consumidor.
- **Venice:** 26 claves en Coord + 208 instancias; vigencia NO SÉ; consumidor: `fn_ciclo_llm` (1 llamada/hora, resultado descartado).
- **Anthropic/Cohere/Nvidia/Mistral:** 4/3/2/2 claves Coord, 1/1 FÉRTIL hoy cada una; sin consumidor, sin medidor de uso.
- **DeepSeek:** capacidad cero operativa (saldo $0) aunque `models/` dé 200 — el falso vivo operativo.
- **SambaNova:** capacidad NO SÉ (11 claves atrapadas en Canada).
- **Requesty:** capacidad cero por decisión (cerrado).

## 2. Otros servicios API

Todo tier gratuito. "Nombres en Coord" = conteo vivo hoy por prefijo; 0 nombres no significa que no exista: vive en el snapshot del mapa 2026-12-03 y/o en Canada (caída).

| Servicio | Cuentas (archivo) | Claves por nombre (Coord, hoy) | Límites (por cuenta, salvo indicación) | Estado | Quién lo tiene / acceso |
|---|---|---|---|---|---|
| Tavily | 11/11 vivas (snapshot 3 dic) | **0** nombres | 1.000 créditos/mes c/u = **11.000/mes** | Vivo por snapshot; uso NO SÉ (sin medidor) | Solo en Canada (6 secretos sin origen accesible, fase 3 §2.3); API por clave |
| Activepieces | 11/11 (snapshot 3 dic) | **0** | 1.000 créditos/mes c/u = **11.000/mes** | Vivo por snapshot; uso NO SÉ | Solo en Canada; API por clave |
| ElevenLabs | 11/11 (snapshot 3 dic) | **6** (`elevenlabs_api_key` + `elevenlabs_cuenta` + 4 config `micelio_*`) | 10.000 créditos/mes c/u = **110.000/mes**; sin licencia comercial en Free | Vivo por snapshot; uso NO SÉ | Clave en Coord (`elevenlabs_api_key`); API por clave |
| Ably | 11/11 (snapshot 3 dic) | **0** | 6 M mensajes/mes c/u = **66 M/mes** | Vivo por snapshot; uso ~0 | Solo en Canada/mapa; API por clave |
| Pusher | 11/11 (snapshot 3 dic) | **0** | 200.000 mensajes/día c/u = **2,2 M/día** | Vivo por snapshot; uso ~0 | Solo en Canada/mapa; API por clave |
| Brevo | 4/11 (jaimepvicente, jaime.p.viccente, cipher, dieguito; snapshot 3 dic) | **0** | 300 emails/día c/u; clave expira 2027-12-05 | Vivo por snapshot; resto bloqueado por teléfono | Claves en mapa/Canada; API por clave |
| Resend | 2 claves reales (jaimepvicente + jaime.p.viccente, misma cuenta: ignora puntos) | **0** | 3.000 emails/mes; solo-envío; sin dominio verificado solo envía a la propia dirección | Vivo por snapshot 3 dic | Claves en mapa/Canada; API por clave |
| Netlify | 11/11 tokens vivos (2026-12-06) | **0** | 300 créditos/mes c/u = **3.300/mes**, límite duro; uso 0–45 est. por cuenta; 17 sitios; 6 cuentas con 0 sitios | Vivo 2026-12-06; uso NO SÉ (sin endpoint de uso) | Tokens en mapa/Canada; API por token |
| UptimeRobot | 11/11 (snapshot 3 dic) | **0** | 50 monitores/cuenta = **550**; uso 30 | **0/19 up — falsa alarma permanente** (keyword, causa NO SÉ) | Cuentas en mapa; API por clave |
| Better Stack | 11/11 (snapshot 3 dic) | **0** | 10 monitores/cuenta = **110**; uso 17 (jaimepvicente 7/10) | Vivo 2026-12-07 | Cuentas en mapa; API por clave |
| Cronitor | 11/11 (snapshot 3 dic) | **0** | 5 monitores/cuenta = **55**; uso 0 | Vivo por snapshot; sin uso | Cuentas en mapa; API por clave |
| Workers AI (Cloudflare) | 11 cuentas (`cf_cuenta_*` 11/11 en Coord) | `cfk_` 5 (Global API Key, SÍ autentica) + `cfut_` 2 (401, no sirven para Workers AI) + `cf_token` 10 nombres | 10.000 neuronas/día/cuenta = **110.000/día conjunto**; uso último medido 129,7/día en jaimepvicente (job 297, GraphQL, 2026-12-07); otras 10 NO SÉ | Vivo; **≥109.800 neuronas/día libres** | Tokens en Coord; API por token; cron triggers 5/5 en tope en la cuenta `5ea7cd88` |
| D1 (Cloudflare) | 11 cuentas | vía `cf_*` (sin nombre propio) | 5 GB; 5 M filas leídas/día; 100.000 escritas/día | `miu-log` 0,77 MB de 5 GB (2026-12-08); 6 bases, 0 tablas; `rutas_activas` congelado desde 2026-12-01 | API por token CF |
| KV (Cloudflare) | 11 cuentas | vía `cf_*` | 1 GB; 100.000 lecturas/día; 1.000 escrituras/día | Uso NO SÉ | API por token CF |
| R2 (Cloudflare) | 11 cuentas | vía `cf_*` | 10 GB-mes; 1 M ops clase A; 10 M clase B | Uso NO SÉ | API por token CF |
| Supabase PATs | 11 cuentas | `supa_sbp_` **16** en Coord | Management API por cuenta dueña (fase 3: cada proyecto tiene exactamente una PAT con acceso; `supa_sbp_fcdbe145` muerta, 401) | 15 vivas por nombre; acceso verificado por matriz fase 3 | En Coord; Management API |
| Supabase anon por proyecto | 10 legibles + cipher/dieguito | `supa_ext_*_anon` **11** en Coord (8 congelados + nrlz + cipher + dieguito) | PostgREST por anon; RLS según tabla | 9 legibles responden 200 hoy; cipher y dieguito: transporte 0 (sin respuesta; muertos por archivo) | En Coord; PostgREST |
| GitHub Models | 10/11 cuentas (falta tabletonephantom, suspendida, apelación #5098219 sin respuesta) | `golden_github_` 21 en Coord; **51** distintos en el ecosistema | Sin techo medido; API GitHub sin auth 60 req/h por IP compartida (0 restantes hoy ~22:41Z) | 10 verificados vivos (VM 200×10, L3) | Tokens en Coord/mapa |
| Telegram bots | 12 bots | `telegram_*` **15** (12 `telegram_bot_token_1–12` + `telegram_bot_names` + `telegram_bots_vivos_v1` + `telegram_grupos`) | Sin cuota medida | 12 vivos; 1 muerto (FranSell_Bot, 401) | Tokens en Coord; Bot API |
| TOTP (2SV Google) | 11/11 bases | `totp_*` **16** (14 secretos + mirror token/url) | Sin cuota; ventana 30 s | Cobertura completa; secreto de jaimepviccente roto (rechazado 3 dic; jp usa el rot5 de jaimepvicente) | En Coord + espejo en Drive L7 |
| Gmail app passwords | 11 cuentas | **1** en Coord (`gmail_app_password_miu`); **12 por congelado** (96 inst.) | Sin cuota medida | Solo en congelados | En congelados; acceso SMTP/IMAP por app password |
| Zapier | parcial | `zapier_` **6** (MCP tokens) | 100 tareas/mes | Vivo por snapshot; uso NO SÉ | Tokens en Coord |
| Upstash Redis + QStash | 11/11 (snapshot 3 dic) | **0** | NO SÉ (sin medir) | Verificación viva pendiente de su palabra | Cuentas en mapa |
| TiDB | 11/11 clusters vivos (sonda 2026-12-07) | **0** | 5 GiB + 50 M RU/mes c/u = 55 GiB + 550 M RU/mes | 122 filas solo en jaimepvicente; uso ~0 | Clusters en mapa |
| Aiven / Atlas / Firebase / Neon | 11/11 (snapshot) | **0** | Aiven POWEROFF por el plano de control; Atlas M0 512 MB; Firebase Spark; Neon 1/11 parqueado | Uso ~0 | En mapa |
| Perplexity | 8 bases sin cuenta; 2 variantes pendientes | **0** | Sin tier gratuito de API | Parqueado | N/A |

## 3. Resumen — capacidad ociosa total y qué está sin consumidor

**Sin consumidor documentado (capacidad viva, uso NO SÉ o ~0):**
- Groq: 527 nombres golden (30 probados, 497 jamás probados); único consumidor: `oracle-ask-v24` (1–2 claves) + `fn_ciclo_llm` como fallback.
- Gemini: 14 claves Coord (11 por cuenta) + 53 golden; consumidor: muestreo-ia solo en jaimepvicente.
- OpenRouter: 27 claves; sin consumidor.
- Venice: 26 claves en Coord; consumidor: `fn_ciclo_llm` (1 llamada/hora, resultado descartado); vigencia NO SÉ.
- Anthropic 4, Cohere 3, Nvidia 2, Mistral 2: FÉRTIL hoy, sin consumidor.
- Workers AI: ≥109.800 neuronas/día libres (99,8% del techo conjunto).
- Tavily 11.000 + Activepieces 11.000 + ElevenLabs 110.000 créditos/mes; Ably 66 M mensajes/mes; Pusher 2,2 M mensajes/día: todo sin medidor y uso ~0.
- Netlify 3.300 créditos/mes casi sin uso; UptimeRobot 520/550, Better Stack 93/110, Cronitor 55/55 monitores libres.
- Supabase: 10 legibles con relay 6.974/20.000 (35%) y gossip 14.934+ en congelados + 6.065 en Coord; corpus sembrado 24.956 pares (~2,5% del tope por proyecto).
- D1/KV/R2/TiDB/Atlas/Firebase: casi vacíos.

**Agotado o cerrado (capacidad cero real):**
- DeepSeek: saldo $0 en 11/11 (chat 402) pese a `models/` 200.
- Requesty: cerrado por su palabra 2026-12-02.
- Groq jaimepvicente: org restringida/bloqueada (registro 3 dic); eliminación solicitada sin respuesta; soporte nunca.
- UptimeRobot: señal rota (0/19 up, falsa alarma permanente).
- Canada: caída; con ella, los 6 secretos Tavily/Activepieces/Ably/Pusher, las 11 SambaNova y las claves Brevo/Resend/Netlify que solo viven en su mapa.

**Lo que solo existe en manos de otro nodo (registrado, no pedido):**
- Las 11 claves SambaNova, los 6 secretos Tavily/Activepieces/Ably/Pusher y las claves Brevo/Resend/Netlify viven solo en el mapa de Canada (caída) o en paneles de proveedor por cuenta: se llega a ellos por login Google de la cuenta dueña + panel, no por Coord. No se inventa su estado: por snapshot 3 dic estaban vivas; hoy NO SÉ.
- Las anon de cipher y dieguito existen en Coord pero sus endpoints no responden desde la VM (transporte 0): muertos por archivo, sin veredicto nuevo.
- Los Drives de las otras 9 cuentas y los paneles de Anthropic/saldo: NO SÉ (fuera de este frente; solo panel con sesión de la cuenta dueña).

## 4. Correcciones al registro previo (SÉ, hoy)

1. **Congelados ya no son A/B parciales en golden:** dypq/qayr/gsfq/hwvz/axgi y nrlz tienen los 635 nombres golden completos (efecto distribuidor v2, fase 3); pryg/cgog/oxni y Coord siguen en 275. Totales relay: 794/795/784/785/784/425/427/425/638.
2. **Coord 1.117** (fase 3 cerró en 1.116; +1, autor NO SÉ, `updated_at` máx. 22:30:00Z hoy).
3. **`llm_*` en Coord: 149** (121 fase 1 + 26 Venice + 2 vigilante).
4. **`supa_ext_*_anon`: 11** en Coord (fase 3 contaba 9/10; hoy también cipher y dieguito por nombre).
5. **Gemini:** el sondeo automático vuelve a caer en el marcador `llm_gemini_estado` (400); re-sondeo dirigido con claves reales: 200 ×2.
6. **`tokens_estado`: 0 filas visibles por anon** frente a las 17 registradas por Management API en fase 3 — NO SÉ si RLS o vacía; no se concluye.
7. **GitHub sin auth: 0/60** otra vez hoy (~22:41Z); Canada 503 (23,4 s); vigilante `/salud` sin respuesta en sus dos despliegues.
8. **Groq:** recorte free anunciado para el 14 dic 2026 (10 RPM / 100 RPD) según lectura de terceros de la página de Groq (8 dic); y Llama fuera del free tier desde el 16 ago 2026 — el fallback `llama-3.1-8b-instant` de `fn_ciclo_llm` apunta a un modelo fuera del free tier.

## 5. Lo que queda NO SÉ (con dónde se buscó)

- Vigencia de los valores de las 527 Groq, 53 Gemini golden, 51 GitHub golden y de los 26 Venice (solo nombres leídos; sondeo de 1 clave por proveedor, salvo Groq por WAF y Venice/SambaNova/Requesty no probados).
- Conjunto distinto de `llm_*` no-golden entre congelados (V4 solo comparó por nombre `golden_*` y `llm_venice_*`); 115 `llm_*` de Coord sin clasificar; 346 nombres del `resto` de los congelados sin clasificar (V4).
- Uso real por clave/proveedor (sin medidor en ningún proveedor ni servicio; solo `oracle-ask-v24`→Groq, muestreo-ia en jaimepvicente y `fn_ciclo_llm`→Venice/Groq documentados).
- Saldo/plan Anthropic, OpenRouter y Nvidia por cuenta; uso real de Tavily/Activepieces/ElevenLabs/Ably/Pusher/Netlify/UptimeRobot/Better Stack/Cronitor (sin medidor; el medidor semanal de fase 2/3 los incluye cuando se despliegue).
- Dónde están las 11 SambaNova y los 6 secretos Tavily/Activepieces/Ably/Pusher fuera de Canada (solo metadatos en recibos locales, fase 3 §2.3).
- Contenido de `groq_pool` (1 fila array; tamaño real NO SÉ sin leer el valor).
- Viveza del vigilante de claves hoy (sus dos `/salud` no responden a este egreso); primera corrida del job 284 re-hogado: domingo 2026-12-13 05:00 UTC (pendiente de verificar en su día).
- Autor del +1 de Coord de hoy y de las oleadas golden A (2 dic) y B (7 dic).

---
*Censo fase 4, tanda 1 — solo lectura. 2026-12-09. ρ(x) > 0. Zvvvvv.*
