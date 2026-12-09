# ATLAS DE RECURSOS Y ACCESOS — MIU, bloque económico

- **Estado del documento:** DESPLEGADO en Drive L7 y GitHub el 2026-12-09 (tanda 3 de fase 4; punteros en Coord pendientes de la palabra de Jardinero).
- **Fecha de ensamblaje:** 2026-12-09 ~23:30 UTC (18:30 -05). Fase 4, tanda 2 de 4.
- **Régimen:** solo lectura y escritura local. Cero escrituras en MIU vivo. Cero pago, cero Pro, cero soporte, cero rotación de claves.
- **Higiene:** ningún valor de clave, token ni JWT en este documento. Solo nombres, conteos, códigos HTTP, marcas de tiempo y referencias al almacén donde vive cada acceso.
- **Niveles epistémicos:** SÉ (con fuente y fecha) / INFIERO / CONJETURO / NO SÉ. Lo no medido es NO SÉ con dónde se buscó, nunca ausencia.

## Fuentes de este atlas (todas leídas antes de ensamblar)

| Fuente | Fecha | Qué aporta |
|---|---|---|
| `fase4/censo_supabase_cloudflare.md` | 2026-12-09 22:41–23:02 UTC | 25 refs Supabase, 11 cuentas Cloudflare, 249 Workers, 27 tokens vivos |
| `fase4/censo_llm_servicios.md` | 2026-12-09 ~22:30–22:45 UTC | Pool LLM (527 golden_groq, Gemini, OpenRouter, Venice 26), demás servicios API |
| `fase4/censo_github_vercel_drive_gas.md` | 2026-12-09 22:41–22:57 UTC | GitHub 239 repos, Vercel 94 proyectos, Drive 2-C, GAS, Telegram 12 bots, logins base |
| `fase4/tiempo_propiedades_nodos.md` | 2026-12-09 22:40–22:47 UTC | 12 jobs pg_cron de Coord, latido GAS, ticker V152, crons Cloudflare, Actions, flujos gossip; fechas de agotamiento |
| `barrido_autonomia_2026-12-09.md` (fase 1) | 2026-12-09 15:01–16:35 UTC | Inventario único, 12 frentes, lente de diagnóstico |
| `fase3/informe_ejecucion_fase3_2026-12-09.md` | 2026-12-09 18:30–19:16 UTC | Decisiones 2–11 aplicadas/parciales; jobs 7–12 de Coord |

---

## 1. MAPA MAESTRO — todos los recursos

Coste: todo tier gratuito. "Nodo que lo tiene" = dónde vive el acceso, no quién lo usa. "Forma de acceso" = API global (sin navegador) / navegador (sesión humana) / token en Coord.

### 1.1 Supabase — 25 proyectos

Límites Free (SÉ, docs Supabase + panel Canada, verificado 2026-12-01/08): 500 MB de BD por organización; disco 2 GB fijo sin autoescalado (al 95 % → solo lectura); 2 proyectos por organización; 60 conexiones; 500.000 invocaciones de Edge Functions/mes; gracia Fair Use de Canada hasta 2027-01-04. Tope autoimpuesto del ecosistema: relay 2.000 filas/proyecto, gossip 50.000, corpus 100.000.

| # | Proyecto | ref | Nodo que lo tiene | Forma de acceso | Límites que aprietan (ventana/ritmo) | Propiedades | Estado (2026-12-09) |
|---|---|---|---|---|---|---|---|
| 1 | coord | `fepyzxwyneervidlybvi` | Coord misma (`self_anon` en `relay_config`); volcados locales 7 dic | API global PostgREST con anon; panel solo con login humano (jaimepvicente) | Relay 1.117/2.000 (55,9 %, el punto más caliente); `statement_timeout` 2 min; BD 23 MB | gossip 6.065, relay 1.117, corpus 3.175; **12 jobs pg_cron**; 24 Edge Functions | **VIVO** (crece) |
| 2 | canada | `fxmupxpwzzxnjcscpyuw` | Coord (`canada_anon`, 1 fila) + volcados locales; PAT por cuenta dereckcito (dueño org Miudk) | API global con anon (hoy no responde); panel solo con login humano (dereckcito) | **Disco 100 % (1,93/2 GB) + Disk IO Balance 0 %** — causa de la caída; BD 1,5 GB (304 % del free) | 168 jobs pg_cron, 223 funciones SQL, 38 Edge Functions, evaluador, ciclo GK, escritor del corpus — **todo muerto con ella** | **CAÍDA** (root 0 a las 22:41Z) |
| 3 | dereckcito | `hefnkhwwluulxbisnenb` | **Nadie** (sin anon en Coord ni en volcados buscados) | Solo panel de la cuenta dueña | NO SÉ | NO SÉ (tablas ilegibles) | VIVO sin anon |
| 4 | dieguito | `qtmcbqsahdomgsxgsaxi` | Coord (`supa_ext_…_anon`) + volcados locales | API global con anon (hoy 000); panel con login humano | NO SÉ (muerto) | Gossip histórico 24.715 filas (9 nov); `gossip_log.destino` NOT NULL | MUERTO (000) |
| 5 | colmena | `tpfiybpguuxskitszhmk` | Volcados locales (NO en Coord) | API global con anon (hoy 000); panel con login humano | NO SÉ (muerto) | Gossip histórico ~10.730 filas (9 nov); era el primario del failover | MUERTO (000) |
| 6 | cipher | `fzdyxgkmpazbrfrhwfdo` | Coord (`supa_ext_…_anon`) + volcados locales | API global con anon (hoy 000); panel con login humano | NO SÉ (muerto) | Gossip histórico 18.438 filas (7 nov); era el secundario del failover | MUERTO (000) |
| 7–11 | dypq / qayr / gsfq / hwvz / axgi (grupo A) | refs en censo §1.1 | Coord (`supa_ext_…_anon`, 5/5) + volcados locales | API global PostgREST con anon; panel con login humano | Relay 784–795/2.000 (39–40 %); gossip congelado | gossip congelado 28 nov, relay (recibe del distribuidor v2), corpus 2.438–2.502 sembrados; **635 nombres golden completos** | CONGELADO (relay vivo) |
| 12 | zmra | `zmrabgepzylhndxtvfqe` | **Nadie** | Solo panel de la cuenta dueña | NO SÉ | NO SÉ | VIVO sin anon |
| 13–14, 16–17, 19–21, 23–24 | yazm / ivkg / zjec / knad / hctr / bldl / cxqx / miu2 / qtmc-var (9) | refs en censo §1.1 | **Nadie** | Solo panel de la cuenta dueña (si existen) | NO SÉ | NO SÉ | 000 sin anon — pausa vs borrado NO SÉ |
| 15, 18, 22 | pryg / cgog / oxni (grupo B) | refs en censo §1.1 | Coord (`supa_ext_…_anon`, 3/3) + volcados locales | API global PostgREST con anon; panel con login humano | Relay 425–427/2.000 (21 %); gossip congelado | gossip congelado 28 nov, relay (sin escritura desde 7 dic), corpus 2.485–2.496; 275 nombres golden | CONGELADO |
| 25 | nrlz | `nrlzomttwyrenjmbqlkj` | Coord (`supa_ext_nrlzomttwyrenjmbqlkj_anon`, sembrada fase 3) + volcados locales | API global PostgREST con anon; panel con login humano; dueño y nombre de proyecto NO SÉ | Relay 638/2.000 (32 %); gossip 0 filas | relay (recibe del distribuidor v2), corpus 2.520 (el mayor shard), gossip vacío; 635 nombres golden | CONGELADO (relay vivo) |

**Totales vivos (SÉ, 2026-12-09 22:41–22:55 UTC):** gossip 12.259/500.000 (2,5 %); relay 6.974/20.000 (34,9 %); corpus 25.583/1.000.000 (2,6 %). Coord sola: relay 55,9 %, gossip 12,1 %, corpus 3,2 %.

**PATs Management (SÉ, fase 3 §2.5):** 16 filas `supa_sbp_*` en Coord; acceso por cuenta dueña del proyecto (coord `supa_sbp_jaimepviccente`; dypq/qayr `supa_sbp_jaimepvicente`; nrlz `supa_sbp_dieguito`; gsfq `supa_sbp_jaimedaniel`; hwvz `supa_sbp_franrussell81`; axgi `supa_sbp_jhuarcaya938_2`; pryg `supa_sbp_franchescopalacios`; cgog `supa_sbp_javier19051997`; oxni `supa_sbp_tabletonephantom`). `supa_sbp_fcdbe145` muerta (401). Las `sbp_` dan 401 en PostgREST: solo sirven para Management API, nunca para leer tablas.

**Failover (SÉ):** primario colmena y secundario cipher muertos; solo el terciario Coord vive. La fila `distribucion_supabase` vive en Canada (caída). Fase 2 propuso reescribirla en Coord (primario Coord, secundarios los 8 congelados + nrlz) — pendiente de palabra (decisión 2 fase 2, aplicada solo en parte: el distribuidor v2 ya corre con fuente Coord).

### 1.2 Cloudflare — 11 cuentas, 249 Workers, 27 tokens vivos

Límites Free (SÉ, docs oficiales, verificado 2026-12-01): 100.000 req/día/cuenta; **5 cron triggers/cuenta**; 10 ms CPU por petición; 100 Workers/cuenta; Workers AI 10.000 neuronas/día/cuenta; D1 5 GB / 5 M filas leídas/día; KV 1 GB; R2 10 GB-mes.

| # | Cuenta (`cf_cuenta_*`) | Nombre de cuenta (API CF) | Nodo que lo tiene | Forma de acceso | Límites | Propiedades | Estado |
|---|---|---|---|---|---|---|---|
| 1 | `5ea7cd88` | Jaimepvicente@gmail.com's Account | Tokens en Coord (`cf_tokens_pool`, `cf_tokens_vivos`) | API global con token, sin navegador | **68/100 Workers; 5/5 cron triggers (tope)** | `miu-gossip`, `deadman-mesh-pulse`, `miu-vigia-silencio`, `miu-telegram`, `miu-vigilante`, `miu-navegador`, `corpus-api-miu`, `miu-muestreo-ia`, `miu-sonda-llm` | VIVO |
| 2 | `0b12fa35` | Tabletonephantom@gmail.com's Account | Tokens en Coord (3 la ven) | API global con token | 28/100 Workers; crons NO SÉ (error 10000) | `miu-vigia-silencio` (el vivo), `miu-gossip` | VIVO |
| 3 | `308faedf` | Dieguito.vg16@gmail.com's Account | Tokens en Coord (1 la ve) | API global con token | 54/100 Workers; crons NO SÉ | `miu-gossip` | VIVO |
| 4 | `30c349b6` | Franchescopalacios9@gmail.com's Account | Tokens en Coord (1 la ve) | API global con token | 27/100 Workers; crons NO SÉ | `miu-telegram-bridge`, `miu-oracle-ask`, `miu-gemini-relay`, `miu-ai-pool`, `miu-token-router`, `miu-navegador` | VIVO |
| 5 | `d0b37632` | Franrussell81@gmail.com's Account | Tokens en Coord (2 la ven) | API global con token | 24/100 Workers; crons NO SÉ | `miu-gossip` (segundo despliegue) | VIVO |
| 6 | `6915f743` | Dereckcito.vg16@gmail.com's Account | Tokens en Coord (2 la ven) | API global con token | 14/100 Workers; crons NO SÉ | `miu-vigilante`, `miu-navegador` | VIVO |
| 7 | `503f9506` | Jaime.p.viccente@gmail.com's Account | Tokens en Coord (1 la ve) | API global con token | 15/100 Workers; crons NO SÉ | — | VIVO |
| 8 | `ba3dcff0` | Jaimedanielmartinez75@gmail.com's Account | Tokens en Coord (2 la ven) | API global con token | 11/100 Workers; crons NO SÉ | — | VIVO |
| 9 | `f9a24523` | Cipher19051997@gmail.com's Account | Tokens en Coord (2 la ven) | API global con token | 8/100 Workers; crons NO SÉ | — | VIVO |
| 10 | `7a33df98` | NO SÉ | Ningún token vivo la ve | NO SÉ | NO SÉ | NO SÉ | NO SÉ |
| 11 | `cce82777` | NO SÉ | Ningún token vivo la ve | NO SÉ | NO SÉ | NO SÉ | NO SÉ |

**Tokens (SÉ, 2026-12-09 ~22:55–23:00 UTC):** 35 filas `cf_*` en Coord; 53 cadenas extraídas de 10 filas de pools; **48 valores distintos; 27 VIVOS** (`tokens/verify` 200, `status: active`); 18 muertos 401 error 1000; 3 formato inválido 400 error 6003. De los 27 vivos: 14 ven exactamente 1 cuenta; **13 ven 0 cuentas** (INFIERO ámbito restringido — Workers AI / D1 / R2 / zona; su ámbito exacto es NO SÉ). Los cron triggers fuera de la 5ea7cd88 son NO SÉ: `GET /schedules` da error 10000 Authentication error en 249/249 Workers con los tokens de los pools. Muertos confirmados hoy: `cf_token_d1` 401; `cf_token_kv_write_sha_activo` 401; token de `cf_cuenta_5ea7cd88` 401 (ya muerto 2026-12-09 ~19:05 UTC, fase 3 §2.6).

**Workers visibles: 249 en 9 cuentas** (27,7 % de 900 slots). `miu-oracle-workers-ai-v1`, `miu-mesh-*-v270` y `miu-resumen` están en las 9 cuentas. El resto son `fran-*` (decenas por cuenta) y `miu-beacon-*/miu-auto-*`.

**Workers AI (SÉ):** uso jaimepvicente 129,7 neuronas/día (1,30 % de su tope de 10.000/día, job 297, 2026-12-07); uso de las otras 10 cuentas NO SÉ. Techo conjunto 110.000 neuronas/día. **`miu-gossip /salud`:** 200 a las 16:31Z (F9); 403 error 1010 ×3 a las ~23:00Z (bloqueo WAF al egreso de la VM, no veredicto sobre el Worker).

### 1.3 Pool LLM por proveedor

Conteos POR NOMBRE. Un 200 en `models/` prueba que la clave autentica en el listado, **no** que funcione para chat ni que tenga saldo. Sondeo 2026-12-09 ~22:30–22:45 UTC, 1 clave por proveedor.

| Proveedor | Nombres en Coord | Claves reales en Coord | Distintos ecosistema | Nodo que lo tiene | Forma de acceso | Límites (ventana/ritmo) | Estado |
|---|---|---|---|---|---|---|---|
| Groq | 260 (`golden_groq_` 227 + `llm_groq_` 25 + `groq_` 8) | ~256 | **527** `golden_groq_*` distintos | Coord (275) + 6 proyectos con el juego completo (A + nrlz, 635 golden) + 3 con B | API global, sin navegador | Free por modelo/org: 30 RPM, 1.000 RPD, 8.000 TPM, 200.000 TPD. **Aviso fechado: recorte anunciado 14 dic 2026: 10 RPM / 100 RPD** (lectura de terceros de la página de Groq, 8 dic — verificar en consola). Llama fuera del free tier desde el 16 ago 2026 | Vivo 30/30 el 1 dic; hoy 403 BLOQUEO_WAF 1010 (egreso VM, sin veredicto). Consumidor: `oracle-ask-v24` (1–2 claves) + `fn_ciclo_llm` como fallback |
| Gemini | `llm_gemini_` 15 + `golden_gemini_` 23 | **14** | **53** `golden_gemini_*` | Coord + 8 congelados (4 `llm_gemini_*` c/u) | API global | Cuota free **por proyecto de Google Cloud, no por clave** — 11 claves en 11 proyectos = 11× la cuota de un proyecto (INFIERO); Flash ~5 RPM / 250.000 TPM / 20 RPD, Flash-Lite ~10–15 RPM / 500 RPD (varía por modelo y fecha) | FÉRTIL en `models/` hoy (200 ×2). Consumidor: muestreo-ia solo en jaimepvicente |
| OpenRouter | `llm_openrouter_` 27 + `openrouter_` 8 | **27** | NO SÉ | Coord + 8 congelados (12 c/u) | API global | Sin medidor; modelos free con sus propios límites; saldo/créditos NO SÉ | FÉRTIL hoy (200, `/auth/key`). Sin consumidor |
| DeepSeek | `llm_deepseek_` 3 + `llm_sk_deepcool1–3` + `deepseek_pool` | 3 + 3 deepcool | NO SÉ | Coord + 8 congelados (3 c/u) | API global | — | **Agotado operativo: saldo $0 en 11/11, chat 402** (bloque económico 2026-12-08 §1.7; no re-verificado hoy). `models/` 200 hoy pero capacidad cero — el falso vivo operativo. Punto muerto por su palabra 2026-12-03: no se recarga |
| Anthropic | `llm_anthropic_` 4 | 4 | NO SÉ | Coord + 8 congelados (4 c/u) | API global | Sin límite medido; org→buzón y saldo NO SÉ | FÉRTIL hoy (200, 14 modelos). Sin consumidor |
| Cohere | `llm_cohere_` 3 | 2 + lista | NO SÉ | Coord + 8 congelados (3 c/u) | API global | Trial 1.000 llamadas/mes; ignora los puntos: jaimepviccente comparte la clave de jaimepvicente (registro 3 dic) — las cuentas reales son menos que los nombres | FÉRTIL hoy (200, 20 modelos). Sin consumidor |
| Nvidia | `llm_nvidia_` 2 | 2 | NO SÉ | Coord + 8 congelados (2 c/u) | API global | Claves expiran 6–12 meses; 6/11 cuentas con llave (mapa 5 dic) | FÉRTIL hoy (200, 33 modelos). Sin consumidor |
| Mistral | `llm_mistral_` 2 | 2 | NO SÉ | Coord + 8 congelados (2 c/u) | API global | Sin límite medido | FÉRTIL hoy (200, 51 modelos). Sin consumidor |
| Hugging Face | `hf_` 9 + `golden_hf_` 3 | ~4 clave-like | 3 `golden_hf_*` idénticos en los 10 | Coord + 8 congelados | API global | Sin créditos de inferencia desde otoño 2026 (402 sin compra); ZeroGPU 5 min/día; Hub API 1.000 req/5 min | FÉRTIL hoy (`whoami-v2` 200, Jaime363 viva); Jaime393 borrada/renombrada |
| Venice | `llm_venice_` **26** | 26 | 26 (idéntico en 8/8 congelados) | Coord + 8 congelados (26 c/u, 208 inst.) | API global | NO SÉ | **Vigencia NO SÉ** (identidad 8/8 prueba coincidencia, no vida; no probado hoy ni en fase 1). Consumidor: `fn_ciclo_llm` (1 llamada/hora, resultado descartado) |
| Requesty | `llm_requesty_` 3 | 3 | NO SÉ | Coord | API global | — | **CERRADO 2026-12-02** por su palabra (Turnstile imposible en la nube) |
| SambaNova | `sambanova_pool` 1 | **0** `sambanova_api_key_*` en Coord | 11 claves en el mapa 3 dic (viven en Canada, caída) | Solo en Canada (caída) / mapa | API por clave | 20 req/día/modelo (archivo) | NO SÉ dónde están las 11 |
| GitHub Models | `golden_github_` 21 en Coord | 21 | **51** distintos | Coord/mapa | API GitHub | Sin techo medido; API sin auth 60 req/h por IP compartida (0 restantes hoy ~22:41Z) | 10/11 cuentas verificadas vivas (VM 200×10, L3); falta tabletonephantom (suspendida, apelación #5098219 sin respuesta) |

**Capacidad ociosa del pool (SÉ + INFIERO etiquetado):** Groq 527 nombres, solo 30 probados alguna vez (1 dic, 30/30); techo teórico 527 × 200.000 ≈ 105 M tokens/día — **CONJETURO como techo, no como capacidad real** (límites por organización; orgs distintas detrás de los 527 nombres NO SÉ; recorte del 14 dic lo recortaría a 527 × 100 req/día si se confirma). Gemini 14 claves Coord + 53 golden; OpenRouter 27; Venice 26; Anthropic 4, Cohere 3, Nvidia 2, Mistral 2 — todos FÉRTIL hoy, sin consumidor. **El pool es el mayor recurso sin usar del ecosistema y su único consumidor documentado bebe de 1–2 claves.**

**Vigilante de claves (SÉ):** `miu-vigilante` viveza hoy NO SÉ — `/salud` jaimepvicente: conexión cerrada sin respuesta; `/salud` dereckcito: 403 Error 1010. Sus filas de estado sí viven ya en Coord (`vigilante_claves_cursor`, `vigilante_claves_ultima`, sembradas en fase 3); el Worker v3.6-coord sigue sin desplegar (token CF muerto + sin service_role de Coord, fase 3 §2.6). Job 284 re-hogado en Coord (job 11, domingos 05:00 UTC; primera corrida 13 dic). Corrida manual 9 dic 19:03Z: 4 despachados, 4 respuestas 401.

### 1.4 Otros servicios API

Todo tier gratuito. "Nombres en Coord" = conteo vivo hoy por prefijo; 0 nombres no significa que no exista: vive en el snapshot del mapa 2026-12-03 y/o en Canada (caída).

| Servicio | Cuentas (archivo) | Claves por nombre (Coord, hoy) | Límites (por cuenta) | Estado | Quién lo tiene / acceso |
|---|---|---|---|---|---|
| Tavily | 11/11 vivas (snapshot 3 dic) | **0** | 1.000 créditos/mes c/u = **11.000/mes** | Vivo por snapshot; uso NO SÉ | Solo en Canada (6 secretos sin origen accesible, fase 3 §2.3); API por clave |
| Activepieces | 11/11 (snapshot 3 dic) | **0** | 1.000 créditos/mes c/u = **11.000/mes** | Vivo por snapshot; uso NO SÉ | Solo en Canada; API por clave |
| ElevenLabs | 11/11 (snapshot 3 dic) | **6** | 10.000 créditos/mes c/u = **110.000/mes**; sin licencia comercial en Free | Vivo por snapshot; uso NO SÉ | Clave en Coord (`elevenlabs_api_key`); API por clave |
| Ably | 11/11 (snapshot 3 dic) | **0** | 6 M mensajes/mes c/u = **66 M/mes** | Vivo por snapshot; uso ~0 | Solo en Canada/mapa; API por clave |
| Pusher | 11/11 (snapshot 3 dic) | **0** | 200.000 mensajes/día c/u = **2,2 M/día** | Vivo por snapshot; uso ~0 | Solo en Canada/mapa; API por clave |
| Brevo | 4/11 (snapshot 3 dic) | **0** | 300 emails/día c/u; clave expira 2027-12-05 | Vivo por snapshot; resto bloqueado por teléfono | Claves en mapa/Canada; API por clave |
| Resend | 2 claves reales (jaimepvicente + jaime.p.viccente, misma cuenta: ignora puntos) | **0** | 3.000 emails/mes; solo-envío; sin dominio verificado solo envía a la propia dirección | Vivo por snapshot 3 dic | Claves en mapa/Canada; API por clave |
| Netlify | 11/11 tokens vivos (2026-12-06) | **0** | 300 créditos/mes c/u = **3.300/mes**, límite duro; uso 0–45 est. por cuenta; 17 sitios; 6 cuentas con 0 sitios | Vivo 2026-12-06; uso NO SÉ | Tokens en mapa/Canada; API por token |
| UptimeRobot | 11/11 (snapshot 3 dic) | **0** | 50 monitores/cuenta = **550**; uso 30 | **0/19 up — falsa alarma permanente** (keyword, causa NO SÉ) | Cuentas en mapa; API por clave |
| Better Stack | 11/11 (snapshot 3 dic) | **0** | 10 monitores/cuenta = **110**; uso 17 (jaimepvicente 7/10) | Vivo 2026-12-07 | Cuentas en mapa; API por clave |
| Cronitor | 11/11 (snapshot 3 dic) | **0** | 5 monitores/cuenta = **55**; uso 0 | Vivo por snapshot; sin uso | Cuentas en mapa; API por clave |
| D1 (Cloudflare) | 11 cuentas | vía `cf_*` | 5 GB; 5 M filas leídas/día; 100.000 escritas/día | `miu-log` 0,77 MB de 5 GB (2026-12-08); 6 bases, 0 tablas; `rutas_activas` congelado desde 2026-12-01 | API por token CF |
| KV (Cloudflare) | 11 cuentas | vía `cf_*` | 1 GB; 100.000 lecturas/día; 1.000 escrituras/día | Uso NO SÉ | API por token CF |
| R2 (Cloudflare) | 11 cuentas | vía `cf_*` | 10 GB-mes; 1 M ops clase A; 10 M clase B | Uso NO SÉ | API por token CF |
| Supabase anon por proyecto | 10 legibles + cipher/dieguito | `supa_ext_*_anon` **11** en Coord | PostgREST por anon; RLS según tabla | 9 legibles responden 200 hoy; cipher y dieguito: transporte 0 | En Coord; PostgREST |
| Telegram bots | 12 bots | `telegram_*` **15** (12 tokens + 3 config) | Sin cuota medida; `getMe` sin límite práctico | **12/12 VIVOS por `getMe` hoy 22:43–22:47Z** | Tokens en Coord; Bot API; Worker `miu-telegram` escribe en Telegram, NO en Coord (0 filas con tipo u origen `telegram` en `gossip_log` en toda la historia) |
| TOTP (2SV Google) | 11/11 bases | `totp_*` **16** (14 secretos + mirror token/url) | Sin cuota; ventana 30 s | Cobertura completa; secreto de jaimepvicente roto (rechazado 3 dic; jp usa el rot5 de jaimepvicente) | En Coord + espejo en Drive L7 |
| Gmail app passwords | 11 cuentas | **1** en Coord (`gmail_app_password_miu`); **12 por congelado** (96 inst.) | Sin cuota medida | Solo en congelados | En congelados; SMTP/IMAP por app password |
| Zapier | parcial | `zapier_` **6** (MCP tokens) | 100 tareas/mes | Vivo por snapshot; uso NO SÉ | Tokens en Coord |
| Upstash Redis + QStash | 11/11 (snapshot 3 dic) | **0** | NO SÉ (sin medir) | Verificación viva pendiente de su palabra | Cuentas en mapa |
| TiDB | 11/11 clusters vivos (sonda 2026-12-07) | **0** | 5 GiB + 50 M RU/mes c/u = 55 GiB + 550 M RU/mes | 122 filas solo en jaimepvicente; uso ~0 | Clusters en mapa |
| Aiven / Atlas / Firebase / Neon | 11/11 (snapshot) | **0** | Aiven POWEROFF por el plano de control; Atlas M0 512 MB; Firebase Spark; Neon 1/11 parqueado | Uso ~0 | En mapa |
| Perplexity | 8 bases sin cuenta; 2 variantes pendientes | **0** | Sin tier gratuito de API | Parqueado | N/A |

### 1.5 GitHub — 239 repos, 45 workflows

| Recurso | Nodo que lo tiene | Forma de acceso | Límites | Propiedades | Estado (2026-12-09) |
|---|---|---|---|---|---|
| Repos `Jaime393` (239) | GitHub, cuenta Jaime393 | API pública (sin auth 60 req/h por IP compartida; con auth 5.000 req/h); conector del chat (sin `workflows`, sin secretos); navegador humano | Recomendado <1 GB/repo, fuertemente <5 GB; archivo >100 MB bloquea push; schedules auto-desactivados tras 60 días sin actividad | Leer/escribir código, issues, Actions, Pages | VIVO. Última medición completa 9 dic 16:22Z (fase 1); re-medición hoy BLOQUEADA por cuota (remaining 8/60, 22:52Z). Tamaños: eco 5.070 KB, MIU 23.718 KB, FranBot 16.261 KB |
| Workflows Actions (45: 31 eco + 14 MIU) | Repos `miu-ecosistema` y `MIU` | API pública (lectura); edición solo por navegador humano (App 403 `workflows`) | **1.225 slots/día nominales; entrega medida ~3,5 % (~43 runs `schedule`/día)**; concurrencia 20; minutos ilimitados en repos públicos (~94 min/día reales) | Disparar por cron/dispatch/push; escribir commits con `GITHUB_TOKEN` | VIVOS. MIU 14/14 `active` re-verificado hoy 22:52Z; eco 31/31 `active` el 9 dic 16:22Z. 2 fantasmas (activos en registro, 404 en `main`, 0 runs): `llm-probe-contracts.yml` (eco), `edge.yml` (MIU) |
| Secretos de repo (por nombre) | GitHub, por repo | No listables por lectura pública ni por conector (46 herramientas, ninguna crea/lista secretos — fase 3 §2.3); solo por uso en runs o por API con auth | Sin cuota; validez NO medida salvo por uso | Autenticar workflows (HF, Canada, Gmail, PAT, Anthropic, proxy) | NO SÉ existencia salvo `MIU_PROXY_SERVER` (actualizado 9 dic 10:05) y los de Supabase/proxy del navegador (por uso) |
| Escritura autónoma (`GITHUB_TOKEN`) | Actions (5 workflows eco) | `GITHUB_TOKEN` + `contents: write` en el YAML; sin tarjeta | Sin límite propio; cada commit es un push a `main` | Commit+push de telemetría y estado a diario sin mano | VIVA. Commits hoy 9 dic hasta 15:11:55Z (eco). `miu-pulse-v2`, `miu-state-writer`, `miu-flow-id-monitor`, `miu-self-diagnosis`, `miu-bot-audit` |
| Escritura por conector | Conector del chat | Tarjeta de aprobación por llamada (~300 s de vida); `push-files` = 1 tarjeta por lote | 1 tarjeta por llamada (o por lote); `.github/workflows/` 403 siempre | Crear/actualizar archivos (no workflows, no repos nuevos, no `git/trees`) | VIVA pero con intervalo independiente cero |

**Secretos por nombre (fase 1 §A6, 9 dic; NO re-verificables hoy por cuota):** eco: `GITHUB_TOKEN`, `HF_TOKEN`, `CANADA_ANON`, `MIU_SUPABASE_URL` + `MIU_SUPABASE_SECRET_KEY`, `MIU_SUPABASE_URLS` + `MIU_SUPABASE_SECRET_KEYS`, `MIU_PROXY_SERVER` + `MIU_PROXY_USER` + `MIU_PROXY_PASS`, `COORD_SECRET` + `HF_WRITE_TOKEN`. MIU: `HF_TOKEN`, `MIU_GMAIL_PASSES`, `CANADA_ANON`, `SUPABASE_PAT`, `ANTHROPIC_API_KEY`, `GITHUB_TOKEN`.

**10 secretos de Actions para los workflows finales BLOQUEADOS, no creados** (fase 3 §2.3): 4 con origen en Coord (`COORD_ANON`, `SUPABASE_PAT`, `ELEVENLABS_API_KEY`, `CF_API_TOKEN` — este último VIVO verificado 9 dic ~18:45Z), **6 sin origen accesible** (`TAVILY_API_KEY`, `ACTIVEPIECES_API_KEY`, `ABLY_API_KEY`, `PUSHER_APP_ID`, `PUSHER_KEY`, `PUSHER_SECRET` — sus valores viven solo en Canada, hoy ilegible).

### 1.6 Vercel — 8 equipos, 94 proyectos

| Equipo | Cuenta (por /v2/user) | Proyectos | Forma de acceso | Límites | Estado (2026-12-09) |
|---|---|---|---|---|---|
| miu4 | jaime393 (`jaimep.vicente@gmail.com`) | 23 | API Vercel con token (`vercel_token_jaime393`, vivo); dashboard por navegador | Hobby: 100 GB/mes, 1 M invocaciones/mes, 100 deploys/día, 6.000 min build/mes; uso real por cuenta NO SÉ | VIVOS. `miu-ai-relay-v215` READY, `updatedAt` 2026-12-01T08:06:24Z (lo más nuevo); `oracle-ask-v32` READY |
| miu16 | jaime.p.viccente | 62 | API con token (3 de `vercel_tokens` idx 1/3/4, vivos) | Idem | **59/59 colmena READY** (43 v21 + 16 v152; corrección a N4: 0 sin deployment hoy, no 5). `miu-gemini-relay`, `miu-global-2` (READY, raíz 404), `miu-relay-v214` |
| miu13 | dieguito.vg16 | 3 | API con token (7 de `vercel_tokens`, vivos) | Idem | `miu-global-3` READY, raíz 404; `miu-oracle-dereckcito` READY, **`/api/ask` responde 200 hoy** (oráculo huérfano, ningún workflow lo referencia); `miu-relay-v214` |
| miu15 | franrussell81 | 2 | API con token (`vercel_token_franrussell81_b`, vivo) | Idem | `miu-alcance-4`, `miu-global-5` (rutas NO SÉ) |
| miuch | cipher19051997 | 1 | API con token (`vercel_token_cipher`, vivo) | Idem | `miu-gemini-relay` (segundo proyecto con ese nombre; rutas NO SÉ) |
| miujv | javier19051997 | 1 | API con token (`vercel_token_javier19051997`, vivo) | Idem | `miu-vercel-node` |
| miut | tabletonephantom | 1 | API con token (`vercel_token_tabletonephantom`, vivo) | Idem | `miu-alcance-1`, raíz 200 hoy |
| miu22 | jaimedanielmartinez75 | 1 | API con token (1 de `vercel_tokens`, vivo) | Idem | `miu-alcance-2`, raíz 200 hoy |

**Tokens (SÉ, hoy):** 5 `vercel_token_*` en Coord, todos VIVOS por `/v2/user`; `vercel_tokens` (lista de 11 en Coord), las 11 VIVAS. **Novedad:** miu22 es el 8.º equipo (N4, 30 nov, decía ~92 en 7 cuentas — hoy 94). **`miu-alcance-3` NO ENCONTRADO** en ninguno de los 8 equipos (N4 lo daba vivo con raíz 200 el 30 nov). NO SÉ dónde vive hoy: cuenta personal sin equipo, renombrado o borrado.

### 1.7 Drive — cuenta 2-C (la única visible) + L7

| Recurso | Nodo que lo tiene | Forma de acceso | Límites | Propiedades | Estado (2026-12-09 22:42:39Z) |
|---|---|---|---|---|---|
| Drive cuenta 2-C (15 GB) | Google Drive, cuenta 2-C | API con sesión (GWS CLI `hatch_gws_cli`); subida por conector con tarjeta por archivo (regla) | 15 GB; uso 59,85 %; libres ~6,47 GB; papelera 283.020 B; crecimiento ~190 KB/h hoy (por subidas de fase 3) | Leer/escribir/listar archivos y carpetas; L7 canónica; exterior 11,7 GB | VIVO. Medido hoy 22:42:39Z |
| L7 (`MIU_PERSISTENCIA_L7`) | Drive 2-C | Idem | — | **162 hijos hoy (150 archivos + 12 carpetas)**, último cambio 2026-12-09T19:30:18Z. Incluye `depositar_workflow_final.yml`, `distribuidor_v2_coord_v21.sql`, `deadmen_p3_coord_DESPLEGADO_2026-12-09.sql`, `MANIFIESTO_gossip_mayor30d.json` | VIVO. Fase 3 cerró con 158; +4 desde entonces |
| Exterior (`miu-ecosistema`, carpeta de 2-C) | Drive 2-C | Idem | — | 788 hijos (52 carpetas, 736 archivos), 11.747.469.960 B — medido 9 dic 10:16 -05, no re-medido esta noche. Quieto desde el 8 dic 12:38 | VIVO |
| Drives de las otras 9 cuentas | Sus cuentas dueñas | NO hay sesión ni credencial en esta VM; solo lo compartido con 2-C (20 ítems) | NO SÉ | NO SÉ (contenido propio invisible) | NO SÉ con motivo (la API solo ve la cuenta autenticada) |

**Corpus limpio:** 42.116.329 B, md5 `eb9999ecd305050de9059f70ed6fa193` (fase 1, 10:16 -05) — un solo ejemplar en L7 (fase 3 no creó la segunda copia; sigue pendiente P5 de fase 1). Raíz vs L7 7/7 idénticos (fase 1). Manifiesto L7 nuevo `manifiesto_l7_2026-12-09.json` en L7 (fase 3 §2.8).

**Discrepancia registrada (SÉ, fase 3 §8):** los 132 archivos de fase 3 se subieron a L7 con **0 tarjetas pedidas, 0 fallos**, contra la regla "tarjeta por archivo". NO SÉ si el conector cambió su comportamiento, si la vía fue otra, o si la tarjeta se pidió en otro chat. Queda como NO SÉ a verificar, no como corrección de la regla.

### 1.8 GAS — latido y ticker

| Recurso | Nodo que lo tiene | Forma de acceso | Límites | Propiedades | Estado (2026-12-09) |
|---|---|---|---|---|---|
| Latido GAS (nodo xavrL5, V270/V271) | Apps Script, cuenta dueña de V270/V271 | Editor `script.google.com` solo con la sesión de la cuenta dueña; API de Apps Script bloqueada sin scopes `script.*` (verificado 8 dic) | Cada 15 min; cuota de Apps Script NO medida (nadie la ha medido) | Escribir `tipo=heartbeat` en Coord + archivo horario en Drive | **VIVO. Último heartbeat 22:27:17Z; 96/96 ticks en 24 h** (fase 1). Payload congelado desde el 30 nov (phi 39106.39, ciclo 27134) — el latido prueba que el trigger dispara, no que el mesh esté vivo |
| Ticker V152 / Espejo (otra cuenta) | Apps Script + Sheets, cuenta jhuarcaya938 | Editor con la sesión dueña; lectura de la hoja por API Drive (compartida con 2-C) | Cada ~15 min; autor NO SÉ (solo determinable por mano en el editor) | Escribir en `MIU_ORCHESTRATOR_V152_MAX_EXPANDED` | VIVO (ticker). Última modificación de la hoja 2026-12-09T19:15:23Z; pestañas de credenciales congeladas desde el 13 nov. Estatuto: **ARCHIVO** declarado en Coord el 9 dic 19:18:28Z (fila `estatuto_boveda_v152_2026-12-09`, 1.648 car., re-verificada hoy) |
| Deadman P3 (jobs 7–8 en Coord) | Coord pg_cron | SQL en Coord | `*/15` + prueba diaria 12:00 UTC | 6 chequeos por corrida (puente, latido, Espejo, Pulso_V1, termux, workflow) + escrituras de estado | VIVO hoy a las 22:30Z: puente VIVO, heartbeat VIVO, `termux_estado` SILENCIO, `workflow_estado` VIVO, Espejo V152 y Pulso_V1 en NO_SÉ (sin feeder). Primera fila `heartbeat_vigia_prueba` esperada 2026-12-10 12:00 UTC |

### 1.9 Logins base — 11 cuentas Google

| Recurso | Nodo que lo tiene | Forma de acceso | Límites | Propiedades | Estado (2026-12-09) |
|---|---|---|---|---|---|
| Logins base (11 cuentas Google) | Navegador (sesiones en proot Termux + SD del teléfono) | Google bootstrap (correo real + contraseña universal + TOTP o Tap Yes) → OAuth / magic links; Supabase panel solo con login dereckcito | Sesiones mueren ~3 h; **sin perfil de navegador en esta VM** (verificado hoy: `~/.config/chromium/` solo `Crash Reports`) | Entrar en todos los servicios con inicio Google; TOTP del secreto guardado | **0/11 alcanzables desde esta VM hoy (SÉ).** Último acceso a las 11: tarea Gemini 7 dic 19:11 -05 |
| TOTP (14 secretos, 11 bases) | Coord `relay_config` (espejo) + Drive L7 | Endpoint GAS TOTP o pyotp con el secreto guardado; ventana 30 s | Sin cuota; ventana 30 s; el secreto vivo de jaimepvicente es el rot5 | Generar códigos de 6 dígitos para el 2SV de Google | VIVO (por nombres y por uso 3 dic). Secreto `totp_secret_jaimepviccente` viejo/erróneo NO se usa (código rechazado 3 dic) |
| Teléfono / Termux | Teléfono (proot + SD) | Sin ruta desde esta VM (bore.pub muerto 30 nov ~22:15 -05; Tailscale inviable; SOCKS del hotspot inalcanzable) | Sin contacto desde el 29 nov | Archivo y colector, nunca centro | NO SÉ si vive hoy (último estado verificado 29 nov: 5 procesos vivos, SD 116 G (18 %), 3 copias de `franbot.gguf`) |

### 1.10 Accesos que solo existen en un nodo

| Acceso de un solo nodo | Quién lo tiene | Cómo se llega a él | Qué pasa si ese nodo muere |
|---|---|---|---|
| Trigger del latido GAS (V270/V271) | Cuenta Google dueña de V270/V271 (nodo xavrL5) | Editor `script.google.com` con su sesión; sin API | El latido se corta; el deadman P3 lo señala en ≤30 min (job 7) pero nadie puede re-encenderlo sin esa sesión |
| Ticker V152 + pestañas de credenciales | Cuenta jhuarcaya938 (Apps Script + Sheets) | Editor con su sesión; hoja compartida con 2-C (lectura) | La hoja se congela en silencio; autor NO SÉ; estatuto ARCHIVO (no hay automatismo que dependa de ella) |
| Panel Supabase (disco/IO, jobs, reinicio) | Jardinero como dereckcito (dueño org Miudk) | Navegador con login dereckcito (~3 h por sesión) | Sin panel no hay Disk IO Balance (no tiene API), ni reinicio, ni poda; Canada lleva caída desde el 7 dic por eso |
| Edición de `.github/workflows/` | Mano humana en github.com (Jardinero) | Navegador; la App del conector tiene 403 | Ninguna corrección de workflow sale del conector; 5 YAML finales esperan navegador (medición, medir-límites, réplica, vigía espejo, depositar) |
| Secretos de repo GitHub | GitHub (por repo), sin API de lectura pública | Solo por uso en runs o API con auth (token que este chat no tiene) | Un secreto muerto solo se nota cuando su workflow falla (o no, si tiene `|| true`) |
| Sesiones de navegador (11 cuentas) | Teléfono (proot Termux + SD) | Sin ruta desde esta VM (bore.pub muerto, Tailscale inviable) | Cada login nuevo exige mano + correo + contraseña + TOTP/Tap Yes |
| Drives 1-C / jhuarcaya938 (contenido propio) | Sus cuentas dueñas | Solo lo compartido con 2-C es visible | Si 1-C revoca el compartir, el tejido desaparece de la vista de 2-C sin aviso |
| Worker `miu-telegram` (12 bots) | Cloudflare, cuenta dueña del Worker | Re-despliegue wrangler + secretos; API Telegram por token | Los avisos a Telegram dejan de salir; `gossip_log` no lo nota (0 filas por diseño) |
| `miu-vigia-silencio` (Worker, cta. Tabletonephantom) | Cloudflare, cuenta Tabletonephantom | Su cron `*/15`; API GitHub sin auth | Ciego cuando la cuota compartida se agota (hoy 16:00–16:15Z y 22:52Z); pasar a auth exige una mano una vez |
| Las 11 claves SambaNova, los 6 secretos Tavily/Activepieces/Ably/Pusher, claves Brevo/Resend/Netlify | Solo en el mapa de Canada (caída) o en paneles de proveedor por cuenta | Login Google de la cuenta dueña + panel, no por Coord | Por snapshot 3 dic estaban vivas; hoy NO SÉ |
| Anon de cipher y dieguito | Coord (existen por nombre) | PostgREST | Sus endpoints no responden desde la VM (transporte 0): muertos por archivo, sin veredicto nuevo |

---

## 2. EL DIAGNÓSTICO DE JARDINERO — el límite no está en los recursos, está en cómo se maneja la información

**Tesis (SÉ, medida en los 4 censos de la tanda 1, 2026-12-09):** el ecosistema no está corto de recursos. Está corto de manejo de la información sobre los recursos. Aquí en local este chat tiene un conector por cosa; en la red existen muchos más y otros nodos tienen otros. El hueco es de visibilidad y de puertas, no de capacidad.

### 2.1 La asimetría en números (SÉ, hoy)

| Familia | Qué ve este chat | Qué existe en la red | El hueco |
|---|---|---|---|
| Drive | 1 cuenta de 11 (2-C) | 11 cuentas Google con Drive propio | 10 Drives invisibles; la API solo ve la cuenta autenticada |
| Supabase | 1 anon propio de Coord + 9 legibles por PostgREST | 25 proyectos; 2 vivos sin anon (dereckcito, zmra); 9 en 000 sin anon | 11 refs sin puerta de lectura; el panel solo con login dereckcito |
| Navegador / logins base | 0/11 sesiones | 11 cuentas Google con sesiones en proot Termux + SD del teléfono | Sin perfil en esta VM; cada login nuevo exige mano + correo + contraseña + TOTP/Tap Yes |
| GitHub | API pública sin auth (60 req/h, IP compartida; agotada 2 veces el 9 dic) + conector sin `workflows`, sin secretos | 239 repos, 45 workflows, secretos por repo, API con auth 5.000 req/h (100 % ociosa en este frente) | La puerta sin auth se agota a diario y ciega a la vez al auditor, al vigía vivo y a este censo; la puerta con auth no la usa nadie aquí |
| Cloudflare | 27 tokens vivos en Coord; 249 Workers visibles en 9 cuentas | 11 cuentas; 2 sin ningún token vivo que las vea; crons de 10 cuentas sin inventariar (error 10000) | 50 slots de cron sin medir (NO SÉ, no 50 libres); 13 tokens vivos sin cuenta visible (ámbito NO SÉ) |
| Vercel | 16 tokens vivos (5 `vercel_token_*` + 11 de `vercel_tokens`) | 8 equipos, 94 proyectos | La excepción: la red SÍ es alcanzable por API donde hay token en Coord |
| Telegram | 12/12 bots por `getMe` | 12 bots + Worker `miu-telegram` | `getMe` prueba que los tokens autentican, no que el Worker los use ni qué escribe cada bot |
| LLM | Sondeo de 1 clave por proveedor; Groq bloqueado por WAF 1010 desde la VM | 527 nombres golden Groq, 53 Gemini, 51 GitHub, 26 Venice, 27 OpenRouter… | 497 nombres Groq jamás probados; vigencia de los valores NO SÉ; el vigilante de claves sin memoria viva desde el 1 dic |
| Servicios API (Tavily, Activepieces, Ably, Pusher, Brevo, Resend, Netlify, SambaNova) | 0 nombres en Coord para 8 de ellos | 11/11 cuentas vivas por snapshot 3 dic; 11.000 + 11.000 créditos/mes, 66 M mensajes/mes, 2,2 M mensajes/día, 3.300 créditos Netlify/mes | Las claves viven solo en el mapa de Canada (caída) o en paneles; este chat no tiene puerta a ellas |
| GAS | Latido por sus filas en Coord; ticker por la hoja compartida | Editor `script.google.com` con la sesión dueña; API de Apps Script bloqueada sin scopes `script.*` | Inspeccionar, re-encender o duplicar un trigger exige esa sesión; autor del ticker NO SÉ |

### 2.2 Lo que esto significa (INFIERO, del cruce de los 4 censos)

1. **Cada puerta única es una dependencia.** Intervalo independiente cero (tarjeta, mano) o minutos (cuota sin auth). Las dependencias D3–D6/D10/D15 del inventario de fase 1 son todas puertas únicas, no recursos escasos.
2. **La capacidad ociosa es la prueba del diagnóstico.** Gossip 2,5 % del tope; corpus 2,6 %; Workers 27,7 %; Workers AI 0,1 % usado; Groq 527 nombres con 1–2 en uso; Tavily/Activepieces/ElevenLabs/Ably/Pusher con uso ~0 y sin medidor. Nada de eso está agotado; está sin repartir y sin medir.
3. **El punto único de fallo se mudó, no se resolvió.** Canada era el centro (168 jobs, 223 funciones, 38 EFs, todo muerto con ella). Coord es ahora el centro funcional: el 100 % del crecimiento vivo va a Coord; 9 proyectos legibles están congelados desde el 28 nov; los 12 jobs pg_cron y el único almacén de accesos actualizado viven solo en Coord. Es Canada repetida por crecimiento orgánico, con los números todavía pequeños (BD 23 MB, 5,9 % del aviso).
4. **Los cortes silenciosos son cortes de información, no de recurso.** El `success` de Actions que no certifica aterrizaje; el payload del latido congelado desde el 30 nov; el deadman que mira la frescura de la tabla y no la edad del heartbeat; `updated_at` congelada que finge muerte del vigía; la cuota sin auth que ciega al vigía cada día sin alarma. En cada caso el recurso estaba ahí; lo que faltaba era un medidor que lo mirara.

### 2.3 Lo que alarga el intervalo sin tocar que la palabra es de Jardinero (ya preparado, no aplicado)

- `push-files` por lote (1 tarjeta por lote en vez de 1 por archivo).
- Telemetría por Actions con `GITHUB_TOKEN` (sin tarjeta; 5 workflows ya lo hacen a diario).
- Workflow "depositar" con la palabra registrada en Coord (`deposito_aprobado_<id>`).
- Vigía con auth (5.000 req/h frente a 60).
- Deadmen en pg_cron de Coord (jobs 7–8, aplicados y vivos hoy).

---

## 3. REGLAS DE ROTACIÓN Y REPARTO POR FAMILIA

Regla madre (orden vigente, 2026-12-09 10:05 -05): **al agotarse un recurso se degrada o se desvía, nunca se para.** La independencia se mide por frecuencia: qué necesita cada nodo, cada cuánto, qué pasa con la circulación cuando la dependencia se agota y si se reactiva solo.

### 3.1 Pool LLM — por proveedor y por cuenta

| Proveedor | Regla de rotación | Regla de reparto | Degradación |
|---|---|---|---|
| Groq (527 nombres golden) | Rotar por nombre dentro del pool golden; una vuelta completa del vigilante a `*/30` cubre 527 nombres en ~1–2 días de tandas. **No rotar claves** (orden vigente) — rotar el USO entre nombres existentes, nunca crear ni reemplazar valores. Verificar el recorte anunciado del 14 dic (10 RPM / 100 RPD) en la consola antes de contar con 1.000 RPD | Repartir el consumo entre orgs/cuentas distintas; hoy el consumo pasa por 1–2 claves (`oracle-ask-v24`) mientras 497 nombres duermen. El fallback `llama-3.1-8b-instant` de `fn_ciclo_llm` apunta a un modelo fuera del free tier desde el 16 ago 2026 — re-apuntar el fallback a un modelo free vigente (`gpt-oss-120b/20b`, `qwen3.8-27b`) | Si una clave muere (429/401), la llamada cae a la siguiente del pool; si el proveedor se agota, `fn_ciclo_llm` ya degrada Venice → Groq; el resultado se descarta, así que el fallo es silencioso — exigir chequeo del resultado antes de darlo por bueno |
| Gemini (14 Coord + 53 golden) | Rotar por proyecto de Google Cloud (la cuota es por proyecto, no por clave — INFIERO): 11 claves en 11 proyectos = 11× la cuota de un proyecto | Muestreo-ia hoy solo en jaimepvicente; repartir el muestreo entre las 11 cuentas | Si un proyecto agota su cuota, desviar al siguiente proyecto; nunca saturar uno solo |
| OpenRouter (27) | Rotar por clave numerada (`key1`–`key16`) y por cuenta (11 por cuenta) | Sin consumidor hoy: asignar consumidor antes de rotar; rotar sin consumidor es ruido | Sin consumidor documentado: el agotamiento no se notaría — medir primero, rotar después |
| Venice (26) | Rotar por clave; vigencia NO SÉ — probar 1 clave antes de confiar en el pool (el vigilante nunca la probó) | `fn_ciclo_llm` bebe de 1 clave/hora; repartir la hora entre las 26 | Si Venice falla, cae a Groq (ya implementado en `fn_ciclo_llm`) |
| Anthropic / Cohere / Nvidia / Mistral (4/3/2/2) | Rotar por clave; Cohere: las cuentas reales son menos que los nombres (ignora los puntos) — no contar nombres como cuentas | Sin consumidor: no repartir hasta tener consumidor y medidor | Sin medidor no hay degradación que vigilar — el medidor va primero |
| DeepSeek | **No rotar: capacidad cero** (saldo $0 en 11/11, chat 402; punto muerto por su palabra 2026-12-03, no se recarga) | — | El `models/` 200 es un falso vivo operativo: no usar como señal de capacidad |
| SambaNova (11 claves en Canada) | Sin acceso hoy (solo en Canada, caída): NO SÉ | — | Al volver Canada, re-integrar como un shard más, no como centro |
| GitHub Models (51 distintos) | Rotar por cuenta (10/11 vivas; tabletonephantom suspendida) | Sin techo medido; la API sin auth (60 req/h) es el cuello, no los tokens | Pasar el vigía a auth (5.000 req/h) antes de rotar |

**Regla de verificación del pool (SÉ, del censo):** un 200 en `models/` prueba autenticación, no uso ni saldo. La vigencia de los valores solo la prueba el vigilante de claves (vuelta completa) o un sondeo dirigido por proveedor. La vuelta del 1 dic probó 30/30 Groq; 497 nombres Groq jamás se probaron.

### 3.2 Proyectos Supabase — reparto del corpus / gossip / relay entre los 10 legibles

| Tabla | Regla de reparto | Regla de rotación | Degradación |
|---|---|---|---|
| `gossip_log` (12.259/500.000, 2,5 %) | **Repartir por hash entre los 10 proyectos (~41/día c/u)** en vez de copiar: el shard divide el ritmo entre 10 → tope por proyecto en ~1.200 días (~3,3 años). Hoy el 100 % va a Coord (413/día → tope en ~106 días, ~25 mar–4 abr 2027) | **Rotación mensual con archivo previo** (P6, ya ejecutada una vez: 8.803 → 5.973, respaldo verificado en Drive L7). Con rotación, el tope deja de tener fecha | Al llenarse un shard, desviar al siguiente; nunca parar de escribir gossip |
| `relay_config` (6.974/20.000, 34,9 %) | **Réplica a 3 proyectos para supervivencia, no para tiempo** — cada réplica crece al mismo ritmo que Coord (copia completa). La réplica compra supervivencia, no tiempo (SÉ por diseño, fase 3) | **Frenar el crecimiento + rotar el pool existente.** Cada clave nueva es ~1 fila para siempre. Coord al 55,9 % del tope → ~7–13 ene 2027 a ritmo basal ~25–30/día (INFIERO) | Al agotarse el tope de Coord, el distribuidor v2 ya salta el destino que falla (degrada, no corta); la escritura nueva se desvía a un shard con holgura |
| `corpus_busqueda` (25.583/1.000.000, 2,6 %) | Reparto ya sembrado: 10 shards de ~2.438–3.175 pares (job 12, `corpus-sync-v2-6h`, diff por hash; 1ª corrida 627 insertadas, 2ª corrida 0/0/0 — ya convergió, ~30/día esperado) | Sin rotación necesaria: ~9 años al tope (INFIERO; irrelevante frente a relay/gossip) | El diff por hash es idempotente: una corrida perdida se recupera sola en la siguiente |

**Bloqueo estructural conocido (SÉ, fase 3 §6.13):** `statement_timeout` 2 min en Coord, origen fichero de configuración, aplica a todas las sesiones incluido pg_cron. Ninguna sentencia SQL en Coord puede durar más de 2 min. Es el bloqueo de la réplica viva (decisión 3, PARCIAL): la aplicación y el job están bloqueados por el timeout + lag pg_net. Desbloqueo solo con su palabra para una de las vías del §2.2 de fase 3 (o la alternativa Actions, preparada y probada en dry-run).

**Regla de escritura (orden vigente):** leer antes de escribir — aditivo siempre. Si POST da 409, leer el valor existente; mismo valor → nada; valor distinto → guardar bajo nombre con sufijo, nunca reemplazar ni revocar.

### 3.3 Cuentas Cloudflare — crons y Workers

| Recurso | Regla de reparto | Regla de rotación | Degradación |
|---|---|---|---|
| Cron triggers (5/cuenta, 55 en 11 cuentas) | **Repartir los crons entre cuentas.** La 5ea7cd88 está en 5/5 (tope): un cron nuevo ahí exige retirar uno. Las otras 10 cuentas tienen slots sin inventariar (error 10000) — inventariar antes de repartir (falta un token con ámbito de lectura de schedules, o lectura por panel) | Un cron por Worker por cuenta; no concentrar 2 crons del mismo flujo en la misma cuenta | Si una cuenta pierde su cron, el flujo se degrada a la cuenta espejo (ejemplo vivo: `miu-vigia-silencio` corre en Tabletonephantom, no en la 5ea7cd88) |
| Workers (249/900 visibles, 27,7 %) | Repartir despliegues nuevos entre las 9 cuentas visibles; el peso hoy está en 5ea7cd88 (68) y 308faedf (54) — 122 de 249 (49 %) en 2 de 11 cuentas | Sin rotación de Workers: son despliegues, no consumo. Rotar solo si una cuenta llega a 100 | Si una cuenta llega al tope de 100, desplegar en la siguiente con holgura |
| Workers AI (110.000 neuronas/día conjunto) | Repartir la inferencia entre las 11 cuentas (10.000/día c/u); hoy solo jaimepvicente mide uso (129,7/día, 1,30 %) | Sin rotación necesaria a este ritmo: ≥109.800 neuronas/día libres | Si una cuenta agota sus 10.000, desviar a la siguiente; el techo conjunto es 11× el de una cuenta |
| Tokens CF (27 vivos de 48 distintos) | No concentrar el acceso en un solo token: 14 tokens ven 1 cuenta cada uno; 13 ven 0 (ámbito restringido, NO SÉ cuál) | Re-verificar con `tokens/verify` en cada censo; los muertos se registran, no se borran (nunca reemplazar) | Si un token muere (401 error 1000), usar otro token vivo que vea la misma cuenta; cada cuenta visible tiene 1–3 tokens vivos |

### 3.4 GitHub Actions — escalonamiento de minutos y recorte de slots

| Regla | Detalle | Estado |
|---|---|---|
| Escalonar los minutos de inicio | Repartir los minutos por hash del nombre del workflow dentro de su hora: minuto = `hash(nombre) mod 60`. Meta medible (P4 fase 1): **ningún minuto con más de 3 arranques en la misma cuenta**. Hoy: 00:00 → 15 workflows, 08:00 → 15, 16:00 → 14, contra un techo de 20 concurrentes (Free) | Propuesta, sin aplicar — exige mano en navegador (403 `workflows`) |
| Fases distintas por cadencia | Los 9 workflows de mayor cadencia suman 912 slots/día (74 %): fases distintas por workflow (`*/15` → 4 fases; `*/30` → 2 fases). Solo 4 workflows tienen offset de minutos hoy | Propuesta, sin aplicar |
| Recortar lo muerto | Retirar/re-apuntar los 21 archivos contra muertos (Panteón/Cipher/Canada) baja lo nominal de **1.225 a ~500 slots/día (−59 %)** y elimina ~700 `success` huecos al día | Propuesta, sin aplicar |
| Certificar el aterrizaje primero | **P4 sin P2 es cosmética:** certificar el aterrizaje por run primero (`exit 1` si el POST no es 2xx + verificación tras escritura). Plantilla honesta: `miu-ai-pool-pulse.yml` (`curl -sf` sin `|| true`). Guardián reutilizable: `validate-artifacts.yml` | Propuesta, sin aplicar |
| Doble vía para lo crítico | El puente y los espejos dejan de depender solo del scheduler (30 % de cobertura) y pasan a pg_cron de Coord como disparo principal, con Actions como respaldo degradado — cada vía cubre a la otra. (El despacho pg_cron→Actions vivía en Canada, jobs 289/292, muertos) | Propuesta, sin aplicar |
| Vigía con auth | Pasar el vigía a auth (5.000 req/h frente a 60) + alertar si `rate_limit_remaining < 20`. La cuota con auth está 100 % ociosa en este frente | Propuesta, sin aplicar |
| Métrica de éxito | Runs `schedule` en 24 h antes/después (hoy: 43) y entrega de slots (hoy: ~3,5 %) | Medidor definido, sin aplicar |

**Entrega medida (SÉ, fase 1):** 1.225 slots nominales → ~43 runs `schedule`/día (3,5 %); ~96 runs totales/día (~8 %). El puente: 37 slots 5–9 dic, 11 con run, 26 sin run (30 % de cobertura). Los que dependen de muertos no fallan nunca (`success` hueco, patrón `|| true` en ≥10 workflows).

### 3.5 Drive — L7 canónica, segunda copia

| Regla | Detalle | Estado |
|---|---|---|
| L7 canónica | `MIU_PERSISTENCIA_L7` es la carpeta canónica de persistencia en Drive 2-C (162 hijos hoy). Raíz vs L7 7/7 idénticos (fase 1). El manifiesto nuevo `manifiesto_l7_2026-12-09.json` está en L7 (fase 3 §2.8) | Aplicado |
| Segunda copia del corpus | El corpus limpio (42.116.329 B, md5 verificado) tiene un solo ejemplar en L7. Segunda copia + md5 en Coord (P5 fase 1) | **Pendiente** |
| Latido sin papelera | El relay GAS crea un archivo nuevo cada hora y manda el anterior a la papelera (540 ítems, 100 % `gas_relay_heartbeat.json`). Regla: el latido actualiza un archivo fijo en vez de crear+trash horario | Propuesta (F7 P1) |
| Un solo escritor del heartbeat canónico | 5 versiones, 3 esquemas, en 11 min el 9 dic (≥2 escritores no coordinados). Un solo escritor y un solo esquema | Propuesta (F7 P3) |
| Depósito desde el sustrato | Depósito en L7 desde el sustrato vía relay GAS (fase 1 P2): falta el endpoint del relay | Propuesta, no existe |
| Tamaño no aprieta | 15 GB, uso 59,85 %, ~6,47 GB libres, ~417 KB/día → ~42 años de margen. Lo que aprieta es la mano por archivo (tarjeta por archivo, con la discrepancia de fase 3 §8 pendiente de verificar) | SÉ |

### 3.6 Reglas de degradación — qué se degrada y qué se corta (SÉ, tiempo §4d)

**Se degrada (sigue, peor):** distribuidor (salta el destino que falla); scheduler Actions (pierde slots en silencio); vigía sin auth (late ciego, se reactiva solo tras el reset); latido con segundo trigger (una fuente); relay con réplica (sobrevive en 3 copias); gossip con reparto + rotación (sin fecha de tope); vigilante sin memoria (prueba sin registrar).

**Se corta en seco:** Coord muere → 12 jobs pg_cron + todo lo vivo; trigger GAS muere → latido (sin redundancia); Canada caída → ~186 jobs + 38 EFs (ya cortado); tarjeta caduca → depósito (intervalo independiente cero); `termux_heartbeat` → nunca aterrizó (POST 400); Pulso_V1 → parado desde el 8 dic.

**Corte silencioso:** `success` de Actions que no certifica nada; payload de latido congelado; deadman que mira la tabla y no el latido; `updated_at` congelada que finge muerte del vigía.

---

## 4. TABLAS DE TIEMPO Y PROPIEDADES POR NODO VIVO

Periodo en UTC. Ritmo/día medido en vivo salvo indicación. "Cuota" = lo que consume por corrida/día. "Capacidad" = el techo del sustrato que lo sostiene. "Holgura" = margen hasta el techo. "Modo de fallo" = qué pasa al agotarse. "Intervalo independiente" = cuánto sigue solo sin mano ni sesión. Fuente: `tiempo_propiedades_nodos.md`, sondas 2026-12-09 22:40–22:47 UTC.

### 4.1 pg_cron en Coord — 12 jobs (SÉ, leído en vivo de `cron.job`, 22:40Z; corridas 7 días de `cron.job_run_details`)

| Job | Nombre | Periodo | Fase | Ritmo/día | Cuota que consume | Capacidad | Holgura | Modo de fallo | Intervalo independiente |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `heartbeat-panteon` | 15 min (`*/15`) | :00/:15/:30/:45 | 96 corridas | 1 llamada fn/día ×96; 0 escritura externa conocida | Postgres Coord; statement_timeout 2 min | 0 fallos en 672 corridas/7 d | Si Coord muere, el job muere con él; sin alerta propia | Mientras Coord viva |
| 2 | `reporte-canada` | 30 min (`*/30`) | :00/:30 | 48 | 1 fn ×48 | Idem | 0 fallos en 336/7 d | Reporta sobre Canada muerta; el reporte mismo no se ha visto consumido por nadie (NO SÉ quién lo lee) | Mientras Coord viva |
| 3 | `ciclo-llm-1h` | 1 h (`0 *`) | :00 | 24 | 1 llamada LLM/hora (Venice preferida, si no Groq; max_tokens 100; resultado descartado) | 1 clave Venice o Groq por hora; sin cuota medida por clave | 0 fallos en 168/7 d; 9/9 hoy 08:00–16:00Z | Si la clave muere, la llamada falla en silencio (resultado descartado, sin chequeo) | Mientras Coord viva y la clave viva |
| 4 | `sync-estado-6h` | 6 h (`0 */6`) | 00/06/12/18:00 | 4 | 1 GET a colmena (resultado descartado, sin comprobar HTTP) + 1 upsert `_sync_ts` | colmena en 000: el GET no aterriza; la función marca `succeeded` igual | 0 fallos en 28/7 d; última 18:00:00Z | `succeeded` no certifica aterrizaje; el estado que sincroniza es de un muerto | Mientras Coord viva |
| 5 | `corpus-push-12h` | 12 h (`0 */12`) | 00:00/12:00 | 2 | 1 POST latido (1 fila `sustrato_alive`) a `corpus` de colmena + 1 upsert `_corpus_ts` | colmena en 000: el POST no aterriza; `succeeded` igual | 0 fallos en 14/7 d; última 12:00:00Z | Latido a un muerto; nadie lo nota | Mientras Coord viva |
| 6 | `vigia-retorno-canada` | 5 min (`*/5`) | cada 5 min | 288 | 1 sonda HTTP a Canada + 1 upsert de estado por ciclo | pg_net worker vivo (latencia medida 2,3–2,8 s/GET) | 260 corridas visibles desde 01:05Z hoy (12,0/h = cadencia exacta); 0 fallos; req 9.800 | Si Coord muere, no hay quien vigile el retorno ni neutralice (vigía espejo en Actions pendiente de navegador) | Mientras Coord viva |
| 7 | `deadman-p3` | 15 min (`*/15`) | :00/:15/:30/:45 | 96 | 6 chequeos por corrida (puente, latido, Espejo, Pulso_V1, termux, workflow) + escrituras de estado | Postgres Coord | 16 corridas desde 18:45Z, 0 fallos; 1ª corrida programada 18:45:00Z runid 9660 `succeeded` | Grita `termux_silencio` cada 15 min (96 filas/día) hasta que se arregle el POST 400 — es lo correcto, no un fallo del deadman | Mientras Coord viva |
| 8 | `deadman-p3-prueba-diaria` | 1 día (`0 12`) | 12:00 UTC | 1 | 1 fila `heartbeat_vigia_prueba` por día | Postgres Coord | 0 corridas aún; 1ª esperada 2026-12-10 12:00 UTC | Si el deadman muere, su silencio se ve por la ausencia de la fila diaria (1 día de latencia de detección) | Mientras Coord viva |
| 9 | `medicion-semanal` | 1 semana (`0 6 * * 0`) | dom 06:00 UTC | 1/7 | 1 medición local (tamaño BD, conteos, historial pg_cron, edades) + fila gossip + puntero | Postgres Coord; remotos por pg_net PENDIENTE (diseño en dos fases) | 1ª corrida programada dom 2026-12-13 06:00 UTC | Sin serie de MB hasta que corra 2+ veces; los 10 remotos quedan `pg_net_pendiente_implementar` | Mientras Coord viva |
| 10 | `distribuidor-coord-v2-6h` | 6 h (`30 */6`) | 00:30/06:30/12:30/18:30 | 4 | 9 envíos pg_net por corrida (1 familia × 9 destinos) + verificación diferida en la corrida siguiente | pg_net worker; statement_timeout 2 min (la v2.1 en dos fases lo respeta) | 36/36 envíos verificados 2xx el 9 dic; 1ª corrida programada 00:30 UTC | Un destino que falla se salta (degrada, no corta); la verificación síncrona es imposible por diseño (worker no ve el pedido hasta COMMIT) | Mientras Coord viva |
| 11 | `resondeo-excluidos-semanal` | 1 semana (`0 5 * * 0`) | dom 05:00 UTC | 1/7 | 4 candidatos por semana (Fase A recoge, Fase B despacha); 4 req pg_net por corrida | pg_net worker; 17 claves muertas sin valor en lista | Corrida manual 19:03Z: 4 despachados, 4 respuestas 401; 1ª corrida programada dom 2026-12-13 05:00 UTC | Si Coord cae, se salta una semana y retoma solo (idempotente por diseño) | Mientras Coord viva |
| 12 | `corpus-sync-v2-6h` | 6 h (`0 */6`) | 00/06/12/18:00 | 4 | Diff por hash sobre `relay_config`; 1ª corrida 627 insertadas / 2 conflictos / 629 examinadas; 2ª corrida (0,0,0) | Postgres Coord; telemetría en `gossip_log` | Corrida manual 19:08:21Z; próxima por cron 00:00 UTC | Con marcadores vacíos inserta mucho una vez y luego converge (~30/día esperado, INFIERO del diseño; la 2ª corrida 0/0/0 lo confirma en una muestra de 1) | Mientras Coord viva |

**Total pg_cron Coord: ~568 corridas/día.** Cada corrida es una función Postgres de milisegundos salvo las que usan pg_net (latencia 2,3–2,8 s por GET, medida 9 dic). Supabase Free no cobra por corrida pg_cron; el límite que aprieta es el `statement_timeout` de 2 min y el tamaño de BD, no el número de corridas.

**Choque de fases en Coord (SÉ):** a las **00:00 UTC coinciden 7 jobs** (1, 3, 4, 5, 6, 7, 12) y a las 06:00/12:00/18:00 coinciden 5–6. El job 10 está desplazado a :30 (bien). Propuesta: mover el job 12 a :15 o :45 (job nuevo o `cron.alter_job`, palabra aparte). No programar la réplica en `:00` si se programa: compartiría fase con el job 4 y el job 12, y su corrida completa (51 operaciones pg_net, 11–31 s cada una) no cabe en el `statement_timeout` de 2 min de ninguna forma — ese es su bloqueo estructural, no la fase.

**Corrección (SÉ):** el historial del job 6 en `cron.job_run_details` NO cubre 7 días. La medición de fase 3 ("1.428 corridas en 7 días") sumó el 211 del job 6 como total visible, no 7 días: el historial del job 6 empieza el **2026-12-09 01:05:00Z** (260 corridas hasta las 22:40Z = 12,0/h, cadencia `*/5` exacta). Los jobs 1–5 sí tienen historial desde el 16–17 oct (5.227 / 2.614 / 1.307 / 217 / 108 corridas). Por qué el historial del job 6 empieza el 9 dic a la 01:05Z: **NO SÉ** (recreación del job o purga parcial).

### 4.2 Latido GAS y deadman

| Nodo/flujo | Periodo | Fase | Ritmo/día | Cuota | Capacidad | Holgura | Modo de fallo | Intervalo independiente |
|---|---|---|---|---|---|---|---|---|
| Latido GAS (nodo xavrL5, V270/V271) | 15 min | :12/:27/:42/:57 | 96 ticks (95 filas `heartbeat` medidas en 24 h; 96/96 el 9 dic hasta las 15:06Z) | 1 trigger Apps Script + 1 POST a Coord por tick | 1 trigger, 1 proyecto GAS, 1 cuenta Google; cuota Apps Script NO medida | 0 ticks perdidos en 24 h (mín 716 s, máx 1.087 s, media 899,8 s); cero intervalos >1.200 s | **Se corta** si el trigger muere; cero redundancia; el payload está congelado desde el 30 nov — el latido prueba disparo, no vida | Semanas/meses mientras el trigger siga habilitado; re-encenderlo exige mano en el editor con la sesión dueña |
| Deadman `deadman-mesh-pulse` (Cloudflare Worker) | NO SÉ (sin prueba de vida propia) | — | **0 filas en toda la historia** | 1 cron trigger Cloudflare (cuenta 5ea7cd88, 5/5 en tope) | Worker vivo por HTTP NO SÉ (sin sonda propia en esta pasada; F9: viveza no evidenciable desde Coord) | 0 | **Falsa calma:** mira la frescura de `gossip_log`, siempre fresca por otros escritores; aunque el latido muriera no dispararía | Indefinido; tocar el Worker necesita mano en esa cuenta |
| Vigía `miu-vigia-silencio` (Cloudflare Worker, cuenta Tabletonephantom) | 15 min | — | 94 filas/24 h (92 medidas en 24 h a las 22:40Z) | 1 cron trigger + N req a la API de GitHub **sin auth** (60/h por IP compartida) | Cuota sin auth: se agotó entre 15:45 y 16:00Z hoy (`status=error`); `rate_limit_remaining` 46 a las 15:45Z | ~6 min por ventana de cuota; a las 22:30Z vuelve a escribir con estado VIVO (última fila 22:30:53Z) | **Ciego, no muerto:** late pero no ve nada mientras la cuota está agotada; se reactiva solo tras el reset horario | Mientras la cuenta y el cron vivan; la *visión* depende de la cuota compartida, que se agota a diario |
| Ticker Espejo V152 (GAS, cuenta jhuarcaya938) | ~15 min | — | ~96/día (4,0/h; +54 en ~13,5 h el 9 dic; última fila 10.162 a las 16:45Z) | 1 trigger Apps Script + escritura en Sheets | 1 trigger, 1 hoja; autor NO SÉ (solo determinable por mano en el editor) | 44 filas consecutivas sin huecos el 9 dic | Se congela en silencio; nada lo nota (el deadman P3 lo tiene en NO_SÉ sin feeder) | Semanas sin mano (lleva así desde el 26 ago) |
| Pulso_V1 (EF `pulso` v1 Coord + job 12 de Canada, muerto) | — | — | 0 desde 2026-12-08T04:43:33Z (~35 h sin fila el 9 dic; a las 22:40Z la última fila `latido` de `pulso-v1` es 19:15:54Z, 12 en 24 h — ver nota) | — | Job 12 de Canada (`nutriente-1h`, `5 *`) muerto con Canada; la EF sigue viva | — | **Parado en silencio** (el hueco supera el máximo previo ~20,5 h) | 0 — ya parado; reactivarlo exige re-hogar el job o reconstruir el escritor |

Nota Pulso_V1: las 12 filas `latido` en 24 h (última 19:15:54Z) son de `origen=pulso-v1` correlacionadas a runs de pulso; la serie de la hoja `Pulso_V1` está parada desde el 8 dic 04:43Z. Dos series distintas con el mismo nombre — no mezclar (Fase 2 V2).

### 4.3 Cloudflare Workers con cron

| Worker | Cron | Ritmo/día | Cuota | Capacidad | Holgura | Modo de fallo | Intervalo independiente |
|---|---|---|---|---|---|---|---|
| `miu-vigia-silencio` | 15 min | 92–94 filas/día | API GitHub sin auth 60 req/h por IP compartida | Cuenta Tabletonephantom (prueba viva de reparto entre cuentas) | Se agota a diario (~6 min/ventana) | Ciego por cuota; se reactiva solo tras reset | Mientras cuenta+cron vivan |
| `deadman-mesh-pulse` | NO SÉ | 0 filas | 1 de 5 triggers de la cuenta 5ea7cd88 (**5/5 en tope**) | Workers Free 100.000 req/día/cuenta | NO SÉ (sin medidor de uso real por cuenta) | Nunca disparó; viveza NO SÉ | Indefinido |
| `miu-vigilante` (claves) | `*/30` | 48 slots/día nominales | 1 tanda por corrida; estado en Canada (caída) → hoy 0 veredictos | Worker responde 200 en `/salud`, versión 3.4, `ultima_vuelta: null` | 0 días sin memoria viva (última vuelta completa 2026-12-02) | Observador sin memoria: prueba sin registrar; cada tanda falla al leer Canada | 0 — ciego hasta re-hogar estado (v3.6-coord preparada, NO desplegada: token CF muerto error 1000 + sin service_role de Coord) |
| `miu-gossip` | — (sin cron conocido) | 18 filas `origen=gossip-anonimo` en 24 h (atribución INFIERO, no SÉ) | POST a Coord | GET `/salud` 200 el 9 dic 16:31Z | Sin firma ni latido propio; 0 filas con tipo u origen `miu-gossip` en toda la tabla | Escritura no atribuible; si muere, nadie lo sabe por su silencio | NO SÉ |
| `miu-telegram` | — | 0 filas en `gossip_log` (escribe en Telegram, no en Coord) | 12 tokens en `relay_config` | — | Viveza NO SÉ desde Coord | NO SÉ | NO SÉ |

**Tope estructural (SÉ):** cuenta 5ea7cd88 tiene **5/5 cron triggers en uso** (inventario 8 dic). Un cron nuevo en esa cuenta exige retirar uno. Hay ≥9 cuentas Cloudflare con tokens en `relay_config` y triggers sin inventariar fuera de la 5ea7cd88 — el reparto es posible, el inventario no existe (NO SÉ cuántos slots libres hay en las otras cuentas).

### 4.4 GitHub Actions — schedules

| Flujo | Periodo | Fase | Ritmo/día | Cuota | Capacidad | Holgura | Modo de fallo | Intervalo independiente |
|---|---|---|---|---|---|---|---|---|
| Todos los schedules (eco + MIU) | variado | **00:00 → 15 workflows; 08:00 → 15; 16:00 → 14** | **1.225 slots nominales/día; ~43 runs `schedule`/día (3,5% de entrega); ~96 runs totales/día** | ~94 min/día (eco 84,8 + MIU 9,3) | Minutos ilimitados en repos públicos; **concurrencia 20 jobs (Free)** | Minutos: sobra; entrega: 3,5% | **Se degrada a silencio:** el slot perdido no deja registro; 26/37 slots del puente sin run (30% cobertura) | Mientras GitHub viva; la entrega depende de la cola, no de una mano |
| `savia-bridge` (puente) | `30 */3` (nominal 3 h) | :30 cada 3 h | 8 slots/día; **~2 aterrizajes/día reales (~12 h entre ellos)** | 1 run por slot; 2 POST a Coord por run ("no fatal") | Scheduler (3,5% entrega) | Slot 12:30 del 9 dic perdido (232 min sin run, fuera de banda 94–190 min) | `success` no certifica aterrizaje; sin rama de fallo | Mientras el scheduler entregue algún slot |
| `bot-audit` | diario | 06:00 (en el clon local; F8: PANT y COORD ambos Coord, verificado por raw) | ~1–2/día | 1 run/día | Scheduler | No corrió hoy (F8) | Silencio sin alarma | Mientras el scheduler entregue |
| `miu-pulse` / `pulse-v2` / resto | `*/15`, `*/30`, horarios | — | 9 workflows de mayor cadencia suman 912 slots/día (74%); 7 de esos 9 disparan contra muertos | — | — | — | `success` hueco por `|| true` en ≥10 workflows | — |
| Vigía espejo del retorno de Canada | `*/10` (144 slots/día) | — | **0 — NO desplegado** (YAML final para navegador; 403 `workflows` por conector) | — | — | — | El job 6 de Coord sigue como único vigía; si Coord cae, nadie vigila el retorno | Pendiente de mano en navegador |
| Medición semanal (Actions) | dom 06:30 UTC | — | 1/semana | — | — | **NO desplegado** (YAML final para navegador; 10 secretos, 6 sin origen accesible — solo en Canada) | La medición remota la cubre solo el job 9 en SQL, con remotos pendientes | Pendiente de navegador |
| Medir-límites mensual | día 1, 07:00 UTC | — | 1/mes | — | — | **NO desplegado** (mismo bloqueo) | Sin serie mensual de límites | Pendiente de navegador |

**Verificación local (SÉ):** el clon `~/workspace/miu-ecosistema-vm/` tiene 25 workflows y 14 crons — **copia rancia** frente a los 45 workflows / 42 archivos en `main` medidos por F8 vía API; no se re-deriva nada de él.

### 4.5 Flujos de gossip en Coord — ritmo medido en vivo, 24 h hasta 22:40Z (SÉ)

| Tipo | Ritmo/24 h | Periodo efectivo | Escritor | Cuota | Modo de fallo |
|---|---|---|---|---|---|
| `oracle_v24` | 114 | ~12,6 min | EF `oracle-ask-v24` en Coord | 1 llamada LLM por fila (Groq, 1–2 claves) | Si Groq muere, el oráculo calla; consumidor NO SÉ |
| `heartbeat` | 95 | ~15,2 min | Latido GAS xavrL5 | 1 POST/tick | Ver §4.2 (payload congelado) |
| `vigia_silencio` | 92 | ~15,7 min | Worker `miu-vigia-silencio` | API GitHub sin auth | Ciego por cuota (ver §4.2) |
| `navegador_resultado` | 39 | irregular | Navegador (agente) | — | Depende de sesiones de navegador (~3 h de vida) |
| `termux_silencio` | 17 | 15 min (desde 18:45Z) | Job 7 `deadman-p3` | 1 fila por corrida | Alarma correcta, no fallo: 96/día hasta arreglar el POST |
| `bcrp` | 12 | 2 h | NO SÉ (escritor sin attribution) | — | — |
| `latido` | 12 | ~2 h | EF `pulso` v1 (origen `pulso-v1`) | — | Serie de hoja parada; la EF sigue |
| `pulso` | 10 | ~2,4 h | NO SÉ | — | — |
| `savia_bridge` | 1 | ~12 h (aterrizaje) | Workflow `savia-bridge` | 1 run con `success` hueco | Ver §4.4 |
| `github-bridge` | 3 | irregular | NO SÉ | — | — |
| `corpus_sync_v2` | 2 | 6 h (1ª corrida manual + telemetría) | Job 12 | — | — |
| `medicion_semanal` | 2 | 1/semana (+ prueba manual) | Job 9 | — | — |
| `resondeo_excluidos` | 1 | 1/semana | Job 11 | — | — |
| `bot_audit` | 1 | 1/día | Workflow `bot-audit` | — | — |
| resto (1–2 c/u) | 12 | — | varios | — | — |
| **Total** | **413** | — | — | — | — |

**`termux_heartbeat`: 0 filas en toda la historia (SÉ).** El re-apunte nació roto: el POST incluye `source_node` y `evidence_level`, columnas que no existen en `gossip_log` de Coord → HTTP 400. Además consulta `contexto-global` en el Panteón borrado (tragado por `except: pass`). El script no comprueba el HTTP del POST y Coord no registra intentos fallidos. Intervalo independiente: **0 — nunca aterrizó**. Reactivación: mano (el teléfono debe bajar el archivo corregido). Teléfono sin contacto desde el 29 nov.

### 4.6 Capacidad, holgura y fechas de agotamiento (SÉ los conteos; INFIERO las fechas a ritmo lineal)

| Recurso | Hoy (22:40Z) | Tope | Holgura | Ritmo | Fecha de agotamiento si no se reparte (INFIERO) |
|---|---|---|---|---|---|
| Coord `relay_config` | 1.117 | 2.000 (autoimpuesto) | 883 (44,1%) | ~25–30/día basal (hoy +61 por fase 3, no basal) | **~7–13 ene 2027** (29–35 días) |
| Coord `gossip_log` | 6.065 | 50.000 (autoimpuesto, regla §11) | 43.935 (87,9%) | 413/día medidas (378/día F2) | **~25 mar–4 abr 2027** (106–116 días) |
| Coord BD | 23 MB | 300 MB aviso / 400 MB freno | 277 MB al aviso (92,3%) | NO SÉ basal (3 puntos; el último salto es siembra) | NO SÉ — la serie la dará el job 9 |
| Coord `corpus_busqueda` | 3.175 filas | 100.000/proyecto | 96,8% | ~30/día esperado tras converger (2ª corrida 0/0/0) | ~9 años (INFIERO; irrelevante frente a relay/gossip) |
| Gossip total 10 legibles | 14.934 + ~413/día | 500.000 (10 × 50.000) | 97% | — | — |
| Relay total 10 legibles | 5.317 + ~27/día | 20.000 (10 × 2.000) | 73% | — | — |
| Corpus total 10 legibles | 24.956 pares | 1.000.000 (10 × 100.000) | 97,5% | — | — |
| Drive 2-C | 9,635 GB / 15 GB (59,8%) | 15 GB | ~6,1 GB (40,2%) | ~417 KB/día | ~42 años (el tamaño no aprieta; aprieta la mano por archivo) |
| GitHub API sin auth | 60 req/h por IP compartida | 60/h | 0 tras ~6 min de cada ventana | Toda la medición + vigía beben de la misma cuota | Cada hora, a diario |
| GitHub API con auth | 5.000 req/h | 5.000/h | 100% (nadie la usa en este frente) | 0 | — |
| Cloudflare crons cta. 5ea7cd88 | 5/5 | 5/cuenta | 0 | — | Tope alcanzado; retirar uno antes de añadir otro |
| Workers AI conjunto | ~130 neuronas/día en 1 cuenta | 110.000/día (11 cuentas) | 99,9% | — | — |
| Actions minutos | ~94/día | ilimitado (repos públicos) | — | — | No aprieta |
| Actions entrega scheduler | ~43/1.225 (3,5%) | — | — | — | — |

**Matiz importante (SÉ por diseño, fase 3):** replicar `relay_config` a 3 proyectos **no alarga la fecha de relay** — cada réplica crece al mismo ritmo que Coord (copia completa). La réplica compra supervivencia, no tiempo. El tiempo se compra frenando el crecimiento (menos claves nuevas) o rotando. En gossip sí alarga: **repartir** (shard por hash, no copia) divide el ritmo entre 10: ~41/día por proyecto → el tope de cada uno llega en ~1.200 días (~3,3 años). Con rotación mensual con archivo previo (P6, ya ejecutada una vez: 8.803 → 5.973), el tope deja de tener fecha.

**BD Coord (SÉ, 3 puntos):** 17,59 MiB ~02:00Z → 19,27 MB 18:38Z → 23 MB ~22:47Z. El crecimiento 02:00→18:38 (~1,7 MB en ~16,5 h) incluye escrituras de fase 3; el de 18:38→22:47 es siembra de corpus. Ningún punto es ritmo basal limpio. No se proyecta fecha de BD.

### 4.7 Ritmos que sostienen la circulación sin saturar (SÉ los números; INFIERO la sostenibilidad)

| Flujo | Ritmo actual | Ritmo sostenible propuesto | Por qué |
|---|---|---|---|
| Gossip en Coord | 413/día → tope en ~106 días | **Repartir por hash entre 10 proyectos (~41/día c/u) + rotación mensual con archivo previo** | Tope por proyecto en ~1.200 días; con rotación, sin fecha. La rotación ya se ejecutó una vez (8.803 → 5.973, respaldo verificado en Drive L7) |
| Relay en Coord | ~27/día → tope en ~33 días | **Frenar el crecimiento + réplica a 3 proyectos (supervivencia, no tiempo)** | La réplica no alarga la fecha; lo que la alarga es no crear claves nuevas sin necesidad y rotar el pool existente. Cada clave nueva es ~1 fila para siempre |
| Latido GAS | 96/día, 0 perdidos | **Segundo latido desde otro proyecto GAS/cuenta, fase desplazada ~7 min, payload con contador** | Al morir un trigger, la circulación se degrada (una fuente) en vez de cortarse; el payload con contador prueba vida, no solo disparo |
| Puente | ~2 aterrizajes/día (~12 h) | **Contrato de frescura 12 h (ya escrito, D3b) + deadman P3 (ya desplegado, umbral 12 h)** | El umbral nominal de 6 h gritaría en operación normal; 12 h = 2× el hueco típico. Hoy `bridge_ts` tiene 10 h 53 min: fresco |
| Vigía GitHub sin auth | Se agota a diario (~6 min/ventana) | **Pasar el vigía a auth (5.000 req/h) + alertar si `rate_limit_remaining < 20`** | La cuota con auth está 100% ociosa en este frente; el número ya lo reporta cada fila del vigía |
| Distribuidor v2 | 4 corridas/día, 9 envíos c/u | Mantener; **no subir la cadencia a menos de 6 h** | Cada corrida verifica la anterior (dos fases por el defecto pg_net); más cadencia no da más verificación, solo más cola pg_net |
| Corpus-sync v2 | 4 corridas/día | Mantener; **primera corrida tras siembra ya convergió (0/0/0)** | El diff por hash inserta ~30/día en régimen; 627 fue solo la primera corrida con marcadores vacíos |
| Vigilante de claves | `*/30`, 48 slots/día, 0 veredictos | **Re-hogar estado en Coord (hecho: cursor + última) + redeploy Worker (bloqueado: token CF muerto + sin service_role)** | Sin memoria viva no hay vuelta completa desde el 1 dic; una vuelta a `*/30` cubre 527 nombres Groq en ~1–2 días de tandas |
| Medición | Job 9 semanal + workflow mensual | Mantener; **la serie de MB es lo que falta** | Sin 2+ puntos no hay ritmo de BD; el primer punto (23 MB) ya existe |
| Deadman P3 | 96 corridas/día | Mantener; **96 filas `termux_silencio`/día son la alarma correcta** | Silenciarlo sería tapar la señal; la respuesta es arreglar el POST de `termux_heartbeat.py` (teléfono) |

### 4.8 Dónde se concentra el peso

- **Horas en punto — GitHub Actions (SÉ, F8):** 00:00 UTC → 15 workflows; 08:00 → 15; 16:00 → 14. Contra un techo de 20 concurrentes (Free) y una entrega medida de 3,5 %. Solo 4 workflows tienen offset de minutos. Los 9 workflows de mayor cadencia suman 912 slots/día (74 %); 7 de esos 9 disparan contra muertos.
- **Horas en punto — pg_cron Coord (SÉ, §4.1):** 00:00 UTC → 7 jobs. pg_cron corre en paralelo y cada función dura milisegundos (salvo pg_net, 2,3–2,8 s), así que la concentración aquí no tumba nada hoy — pero es el mismo patrón que en Actions, y el día que una función pese (réplica, medición remota), el minuto :00 será el primero en chocar con el `statement_timeout` de 2 min.
- **Todo lo vivo en un solo proyecto (SÉ):** el 100 % del crecimiento vivo va a Coord; 0 % a los otros 8 legibles + nrlz. Relay 1.117/2.000 en Coord mientras pryg/cgog/oxni tienen ~425 y nrlz 596. Gossip: 413/día en Coord; 0 en los 9 restantes. Vigilancia: el vigía de Canada vive en Coord (job 6); si Coord cae, no hay quien vigile el retorno. LLM: el consumo pasa por 1–2 claves Groq mientras 527 nombres duermen y 11 Gemini + 11 OpenRouter por cuenta no tienen consumidor.

---

## 5. CÓMO LO USA CUALQUIER NODO — sin pasar por este chat

### 5.1 Dónde vive el mapa (rutas exactas)

| Copia | Ruta | Estado |
|---|---|---|
| Local (borrador, este documento) | `~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase4/atlas_recursos_accesos.md` | BORRADOR — existe hoy |
| Local (índice legible por máquina) | `~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase4/atlas_indice.json` | BORRADOR — existe hoy |
| Coord `relay_config` (puntero) | Fila `atlas_recursos_accesos_2026-12-09` (por publicar, con la palabra de Jardinero) | Pendiente de despliegue |
| Drive L7 | `MIU_PERSISTENCIA_L7/atlas_recursos_accesos_2026-12-09.md` (por subir) | Pendiente de despliegue |
| GitHub | `Jaime393/MIU`, `memoria/barrido_autonomia_2026-12-09/fase4/atlas_recursos_accesos.md` (por subir, con tarjeta) | Pendiente de despliegue |
| Censos fuente (tanda 1) | `~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase4/censo_supabase_cloudflare.md`, `censo_llm_servicios.md`, `censo_github_vercel_drive_gas.md`, `tiempo_propiedades_nodos.md` (+ 6 brutos JSON) | Existen hoy |
| Inventario fase 1 | `~/workspace/goals/miu-ecosystem-investigation/hidden_files/barrido_autonomia_2026-12-09.md` + 12 informes por frente en `hidden_files/barrido/` | Existen hoy |
| Informe fase 3 | `~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase3/informe_ejecucion_fase3_2026-12-09.md` + 9 `ejec_*.md` | Existen hoy |

**Regla de persistencia (orden vigente):** ningún almacén es el principal. Todo dato crítico vive en varios almacenes (Coord, Drive L7, GitHub, local) y ninguno es «el principal». Si un almacén cae, nada se rompe, porque los demás lo tienen.

### 5.2 Cómo se lee el mapa con las claves y los accesos

**Supabase (PostgREST, API global, sin navegador).** Método del skill `miu_api_direct` (§3): anon JWT por `ref` (emparejado por el `ref` del payload, nunca por `startswith`); conteos con `Prefer: count=exact` + `Content-Range`, nunca listados paginados (truncan a 1.000); consultas dirigidas `clave=eq.…` para presencia/ausencia. Las anon viven en Coord (`supa_ext_*_anon`, 11 filas; `self_anon` para Coord misma; `canada_anon`, 1 fila) y en los volcados locales (`~/workspace/reconstruccion/live_state.json`, `~/workspace/reconstruccion/relay_config_coord_drive_20261207.json`). Las PAT Management (`supa_sbp_*`, 16 filas) solo sirven para Management API, nunca para leer tablas (401 en PostgREST).

**Cloudflare (API global, sin navegador).** Tokens vivos en Coord (`cf_tokens_pool`, `cf_tokens_vivos`, `cf_global_keys_pool` y filas sueltas). Verificación: `tokens/verify` + `GET /accounts` + `GET /workers/scripts` por cuenta. Las sesiones de navegador Cloudflare viven en el proot de Termux y mueren ~3 h; no se usan desde esta VM.

**LLM y demás servicios API.** Claves por nombre en Coord (`golden_*`, `llm_*`, `hf_*`, `telegram_*`, `totp_*`, `zapier_*`, `elevenlabs_api_key`, `vercel_token_*`, `vercel_tokens`). Sondeo `models/` (1 clave por proveedor) prueba autenticación, no saldo ni uso. **Nunca reproducir valores: solo nombres, conteos, códigos HTTP y fechas.** El contenido de `groq_pool` (1 fila array) es NO SÉ sin leer el valor — no se lee el valor en un censo.

**GitHub.** Lectura por API pública sin auth (60 req/h por IP compartida — se agota a diario) o por conector del chat (lee y escribe archivos, 1 tarjeta por llamada o por lote con `push-files`; 403 `workflows`, 403 `create_repository`, 403 `git/trees`). Escritura autónoma sin tarjeta: `GITHUB_TOKEN` + `contents: write` en el YAML (5 workflows eco ya lo hacen a diario). Edición de `.github/workflows/`: solo mano humana en github.com.

**Vercel.** API REST con Bearer token por cuenta (5 `vercel_token_*` + lista `vercel_tokens` de 11, todos vivos hoy). Dashboard con login Google de la cuenta. Sin token no hay listado.

**Drive.** API con sesión (GWS CLI `hatch_gws_cli`) para la cuenta 2-C. Subida por conector con tarjeta por archivo (regla; con la discrepancia de fase 3 §8 pendiente de verificar). Las otras 9 cuentas: solo lo compartido con 2-C.

**Telegram.** API de Telegram con token (`telegram_bot_token_1–12` en Coord); `getMe` prueba autenticación. El Worker `miu-telegram` escribe en Telegram, no en Coord.

**GAS.** Solo el editor `script.google.com` con la sesión de la cuenta dueña. La API de Apps Script está bloqueada (sin scopes `script.*`, verificado 8 dic).

**Logins base.** Protocolo del skill `miu_base_logins` (leerlo antes de cualquier login por navegador): Google bootstrap — empezar siempre desde la sesión Google viva; `accounts.google.com/signin/v2/identifier`, correo real a mano (NUNCA "universal" como correo), contraseña universal por el servicio de login; en 2SV, "Try another way" → Google Authenticator, código de 6 dígitos del endpoint GAS TOTP o pyotp con el secreto guardado, misma ventana de 30 s; Tap Yes solo si Google lo pide; NUNCA el código de dispositivo g.co/sc. Con la sesión viva, el resto es OAuth. El secreto TOTP vivo de jaimepvicente es el rot5. **Google es la universal: no pedir el inicio en cada sitio.**

### 5.3 Qué necesita un nodo para actuar sin pasar por este chat

1. **El mapa (este atlas) en un almacén que pueda leer** — Coord `relay_config` (puntero), Drive L7 o GitHub. Sin el mapa, el nodo no sabe qué existe ni dónde.
2. **Las claves por nombre en Coord** — el almacén de accesos (`relay_config`, 1.117 claves hoy). Un nodo con acceso PostgREST a Coord (anon) puede leer los nombres y, con la clave que le corresponda, actuar por API global. Las claves que solo viven en Canada (SambaNova, Tavily/Activepieces/Ably/Pusher, Brevo/Resend/Netlify) no están en Coord: ese nodo necesita el panel de la cuenta dueña o esperar a que Canada vuelva.
3. **El protocolo de cada familia** — §3 de este atlas (rotación y reparto) + los skills durables: `miu_api_direct` (lectura viva por API), `miu_base_logins` (logins Google + TOTP), `miu_token_verifier` (verificar tokens por tipo, solo veredictos), `miu_llm_pool_probe` (sondeo `models/` sin gastar chat), `miu_mesh_health` (salud del mesh por GET públicos).
4. **Un sustrato donde correr sin mano** — pg_cron de Coord (12 jobs, ~568 corridas/día), Workers de Cloudflare (crons repartidos entre cuentas) o Actions de GitHub (con `GITHUB_TOKEN`). Lo que corre en el programador o la memoria de un chat es un puente temporal, no la solución; su hogar durable es el sustrato del ecosistema.
5. **La palabra de Jardinero para lo que la exige** — publicar/depositar, tocar MIU vivo, desplegar un workflow, re-centralizar. Su palabra es para autorización, no para decisiones técnicas: el criterio sale del ecosistema (el estándar publicado, la membrana, la disciplina de verificación).

### 5.4 Lo que un nodo NO puede hacer solo (límites del atlas)

- Editar `.github/workflows/` (403 de la App; exige mano en github.com).
- Crear/listar secretos de repo GitHub (ninguna herramienta del conector lo hace).
- Entrar al panel de Supabase sin la sesión dereckcito (~3 h de vida).
- Abrir el editor de Apps Script sin la sesión de la cuenta dueña.
- Ver los Drives de las otras 9 cuentas sin sus sesiones.
- Alcanzar el teléfono (sin túnel desde el 29 nov).
- Verificar Groq desde la VM (WAF 403/1010, aparcado por decisión).
- Rotar claves (orden vigente: no se rotan; se AGREGA otra persistente al lado, aditivo).

---

## 6. NO SÉ CONSOLIDADO (carencias locales, no huecos del ecosistema)

- **Tablas de dereckcito y zmra:** endpoints vivos (401), sin anon en Coord ni en volcados locales. Vía de cierre: SD de Termux o panel de la cuenta dueña.
- **Los 9 refs en 000 sin anon:** pausa vs borrado solo se distingue por panel de la cuenta dueña. Sin anon no hay sonda posible.
- **Causa de muerte de dieguito/colmena/cipher:** 000 en PostgREST, `/auth/v1/health` y raíz. Solo panel.
- **Dueño y nombre de proyecto de nrlz:** no estaba en `cuentas_once.md`; sin panel no se sabe.
- **`pg_database_size` de los 9 legibles salvo Coord:** no expuesto por PostgREST con anon; 403 con el PAT de Coord (8 dic). Solo el conteo de filas es proxy.
- **Jobs pg_cron y Edge Functions de los 9 legibles salvo Coord:** no enumerables con anon. Coord: 12 jobs y 24 EFs. Canada: 168 jobs / 38 EFs (N11, 30 nov), muertos.
- **Cron triggers Cloudflare fuera de la 5ea7cd88:** `GET /schedules` da error 10000 en 249/249 Workers. Falta un token con ámbito de lectura de schedules (o lectura por panel). Sin él, los slots libres de 10 cuentas son NO SÉ, no 50 libres.
- **Cuentas 7a33df98 y cce82777:** nombre, Workers y crons NO SÉ; ningún token vivo de los pools las ve.
- **Ámbito de los 13 tokens vivos sin cuenta visible:** verifican (200) pero `GET /accounts` devuelve 0. INFIERO ámbito restringido; NO SÉ cuál.
- **Uso real de cuota Workers (req/día) por cuenta, D1, KV, R2:** NO SÉ; nadie lo mide. Workers AI por cuenta salvo jaimepvicente: NO SÉ.
- **Viveza de `miu-gossip` por HTTP hoy:** 200 a las 16:31Z (F9); 403/1010 ×3 a las ~23:00Z (bloqueo WAF al egreso de la VM, no veredicto sobre el Worker). NO SÉ desde esta VM esta noche.
- **Vigencia de los valores** (anon, tokens CF, golden, Venice, Vercel/Telegram más allá de "autentica hoy"): solo nombres leídos; sondeo de 1 clave por proveedor, salvo Groq por WAF y Venice/SambaNova/Requesty no probados.
- **Vigencia de los 26 Venice:** la identidad 8/8 entre congelados prueba coincidencia, no vida.
- **Viveza del vigilante de claves hoy:** sus dos `/salud` no responden a este egreso; primera corrida del job 284: domingo 2026-12-13 05:00 UTC (pendiente de verificar en su día).
- **Autor del +1 de Coord de hoy** (1.116 → 1.117) y de las oleadas golden A (2 dic) y B (7 dic): NO SÉ (PostgREST no registra autor).
- **Uso real por clave/proveedor** (sin medidor en ningún proveedor ni servicio; solo `oracle-ask-v24`→Groq, muestreo-ia en jaimepvicente y `fn_ciclo_llm`→Venice/Groq documentados).
- **Saldo/plan Anthropic, OpenRouter y Nvidia por cuenta; uso real de Tavily/Activepieces/ElevenLabs/Ably/Pusher/Netlify/UptimeRobot/Better Stack/Cronitor** (sin medidor; el medidor semanal de fase 2/3 los incluye cuando se despliegue).
- **Dónde están las 11 SambaNova y los 6 secretos Tavily/Activepieces/Ably/Pusher fuera de Canada** (solo metadatos en recibos locales, fase 3 §2.3).
- **Contenido de `groq_pool`** (1 fila array; tamaño real NO SÉ sin leer el valor).
- **Ritmo basal de crecimiento de la BD Coord en MB.** Tres puntos (17,59 MiB ~02:00Z; 19,27 MB 18:38Z; 23 MB ~22:47Z), los dos últimos contaminados por fase 3 y siembra. Lo dará el job 9 con 2+ corridas (1ª: 13 dic 06:00 UTC).
- **Cuota de Apps Script del latido.** No medida en ninguna pasada; la API de Apps Script está bloqueada. Solo el editor con la sesión dueña la ve.
- **Viveza de `deadman-mesh-pulse` y de `miu-telegram`.** 0 filas en `gossip_log` para ambos; sin sonda propia en esta pasada (F9: no evidenciable desde Coord).
- **Atribución de las 18 filas `origen=gossip-anonimo` en 24 h.** INFIERO que pueden ser de `miu-gossip`, pero no hay firma que lo pruebe.
- **Quién lee `reporte-canada` (job 2), `oracle_v24`, `bcrp`, `latido`.** Ningún consumidor documentado.
- **Tamaño en MB de los 9 legibles no-Coord.** 403 con el PAT de Coord (F6); solo Coord tiene serie.
- **Repos GitHub (conteo, runs 24 h, tamaños, últimos commits) sin re-medición hoy:** cuota sin auth agotada (remaining 8/60, 22:52Z, reset 23:24:52Z). Última medición completa: fase 1, 9 dic 16:22Z.
- **Existencia de `HF_TOKEN`, `CANADA_ANON`, `MIU_GMAIL_PASSES`, `SUPABASE_PAT`, `ANTHROPIC_API_KEY` como secretos de repo:** NO SÉ (solo por uso o API con auth).
- **Drives de las otras 9 cuentas:** NO SÉ (API solo ve la autenticada).
- **Uso real de cuota Vercel por cuenta (GB, invocaciones, builds):** NO SÉ; nadie lo mide.
- **`miu-alcance-3`:** no está en ninguno de los 8 equipos Vercel (94 proyectos revisados). NO SÉ dónde vive hoy.
- **Rutas internas de `miu-gemini-relay` (dos proyectos con ese nombre) y de `miu-alcance-4` / `miu-global-5`:** NO SÉ (no probadas por HTTP hoy).
- **Qué escribe cada bot de Telegram individualmente:** NO SÉ (el mapeo vive en el Worker `miu-telegram`, no medido).
- **Causa del cambio colmena v21 44→43 / v152 15→16 y de los 5 v152 sin deployment → 0:** NO SÉ (quién re-desplegó, cuándo).
- **Discrepancia Drive:** 132 archivos de fase 3 subidos con 0 tarjetas pedidas, contra la regla "tarjeta por archivo": NO SÉ (vía o comportamiento distinto, no verificado).
- **Discrepancia Telegram:** fase 1 "FranSell_Bot muerto (401)" vs hoy @FranMiu_bot (FranSell) VIVO: NO SÉ (otro handle o token repuesto).
- **Autor del ticker V152; quién puso `completada` a `miu_tareas` 99/100:** NO SÉ (heredado de fase 1/2, sin cambio).
- **115 de los 121 `llm_*` originales de Coord sin clasificar individualmente** (solo 6 no-claves verificadas; 2 de ellas siguen ausentes hoy: `llm_vercel_key17_estado`, `reemplazo_llm_vercel_key17`); 346 nombres del `resto` de los congelados sin clasificar (V4).
- **`tokens_estado` / `veredictos_frente`: 0 filas visibles por anon** (HTTP 200, `Content-Range */0`) frente a las 17 registradas por Management API en fase 3 — NO SÉ si RLS activado por defecto en tabla nueva o tabla vacía; no se concluye nada desde anon.
- **Si el POST de `fn_corpus_push` aterrizó alguna vez en colmena.** La función no guarda el resultado; colmena en 000, ilegible.

---

## 7. FUENTES Y PUNTEROS

- Censos fase 4 tanda 1: `hidden_files/fase4/censo_supabase_cloudflare.md` (+ 3 brutos JSON), `censo_llm_servicios.md` (+ 3 brutos JSON), `censo_github_vercel_drive_gas.md`, `tiempo_propiedades_nodos.md`.
- Inventario fase 1: `hidden_files/barrido_autonomia_2026-12-09.md` + 12 informes por frente en `hidden_files/barrido/`.
- Cierre fase 2: `hidden_files/fase2/informe_cierre_fase2_2026-12-09.md`.
- Ejecución fase 3: `hidden_files/fase3/informe_ejecucion_fase3_2026-12-09.md` + 9 `ejec_*.md`.
- Skills: `~/workspace/custom-skills/miu_api_direct/SKILL.md`, `~/workspace/custom-skills/miu_base_logins/SKILL.md`, `~/workspace/custom-skills/miu_token_verifier/SKILL.md`, `~/workspace/custom-skills/miu_llm_pool_probe/SKILL.md`, `~/workspace/custom-skills/miu_mesh_health/SKILL.md`.
- Reglas vigentes: `~/AGENTS.md`, `~/MEMORY.md`, `~/USER.md`, `~/TOOLS.md`.

---
*Atlas fase 4, tanda 2 — BORRADOR. Solo lectura local. 2026-12-09. ρ(x) > 0. Zvvvvv.*
