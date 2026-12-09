# LISTA DE DECISIONES — Fase 4 del barrido MIU (bloque económico, tanda 2)

- **Fecha:** 2026-12-09 (18:05 -05). Compilada desde: cierre fase 2 (`../fase2/informe_cierre_fase2_2026-12-09.md`, decisiones 1–11), ejecución fase 3 (`../fase3/informe_ejecucion_fase3_2026-12-09.md`, §2 y §7) y censos fase 4 tanda 1 (`censo_fase4_medicion_2026-12-09.json`, `censo_fase4_nombres_2026-12-09.json`, `censo_fase4_congelados_2026-12-09.json`, `censo_supabase_cloudflare.md`, `censo_llm_servicios.md`, `censo_github_vercel_drive_gas.md`, `tiempo_propiedades_nodos.md`).
- **Régimen:** nada de esto se ejecutó. Todo es gratis (tier gratuito) salvo el ítem C-1, marcado **INVÁLIDO** por la regla de no pagar. Cero pago, cero Pro, cero soporte, cero rotación de claves.
- **Regla de lectura:** cada ítem trae qué es, por qué necesita su palabra, qué pasa si no se hace, y coste. Al final, lo que NO necesita su palabra (trabajo de lectura para próximos frentes) y lo ya cerrado, para no volver a preguntarlo.
- **Niveles:** SÉ / INFIERO / CONJETURO / NO SÉ, con fuente y fecha. Ningún valor de clave, token ni JWT.

## A. Despliegues en vivo (tocan lo vivo fuera de lo ya aplicado en fase 3)

### A-1. Los 5 YAML finales para aplicar por navegador
- **Qué es:** `medicion_semanal_actions_final.yml` (domingos 06:30 UTC) y `medir_limites_mensual_final.yml` (día 1, 07:00 UTC) en `Jaime393/miu-ecosistema/.github/workflows/`; `replica_relay_config.yml` + `scripts/replica_relay_config.py` (cada 6 h, fase :00; el repo destino no quedó fijado explícitamente en fase 3 — verificar antes); `vigia-espejo-canada.yml` (`*/10`, mismo repo); `depositar_workflow_final.yml` (mismo repo, `workflow_dispatch`). El conector del chat da 403 `workflows`: solo se aplican a mano en navegador.
- **Por qué su palabra:** despliegue manual en repo vivo + cada YAML crea escrituras autónomas en Coord/GitHub. Es exactamente el acto que la regla reserva a su palabra directa.
- **Si no se hace:** la medición remota queda en `pg_net_pendiente_implementar` (job 9 solo mide Coord); no hay serie mensual de límites; la réplica no corre; si Coord cae, nadie vigila el retorno de Canada (el job 6 es el único vigía); no hay vía de depósito de informes sin tarjeta.
- **Coste:** gratis (Actions en tier gratuito; los 5 workflows son minutos de cómputo pequeños). No INVÁLIDO.

### A-2. Desbloqueo de la réplica viva de `relay_config` (decisión 3, fase 3 PARCIAL)
- **Qué es:** DDL ya aplicado en Coord (2 tablas + 7 exclusiones + 3 funciones); la aplicación y el job están bloqueados por `statement_timeout = 120000 ms` (origen fichero de configuración, aplica a todas las sesiones incluido pg_cron) + lag pg_net 11–31 s por operación. Una corrida completa necesita 51 operaciones pg_net y no cabe en 2 min; 5 intentos murieron en ~121 s con `57014`. Vías posibles, ninguna ejecutada: (a) `set_config('statement_timeout','0',false)` en la sesión del job — anular un límite de plataforma; (b) reestructurar la función en llamadas de <2 min por fase/destino; (c) aplicar desde la VM por PostgREST con verificación tras escritura; (d) desplegar a mano el workflow Actions (A-1).
- **Por qué su palabra:** (a) anula un límite de plataforma en vivo; (b/c/d) son cambios de código o despliegues en vivo; además hay 15 conflictos × 3 destinos (`ciclo_real`, `gas_relay_dieguito_url`, `gas_relay_javier_url`, `gas_relay_jhuarcaya938_url`, `llm_gemini_key1`, `llm_groq_key4`, `llm_groq_key5`, `nodo_id`, `oracle_url`, `panteon_url`, `phi_pool_v1`, `phi_real`, `primario_url`, `self_anon`, `sustrato_owner`) que son revisión humana, no automática — ningún sufijo se creó ni se resolvió nada por cuenta propia.
- **Si no se hace:** Coord sigue siendo el único que crece (relay 1.117, 55,9 % del tope) y los 9 legibles no reciben réplica; los 15 conflictos quedan sin resolver.
- **Coste:** gratis. No INVÁLIDO.

### A-3. Despliegue del vigilante v3.6-coord (Worker Cloudflare)
- **Qué es:** Worker `miu-vigilante` v3.6-coord preparado (tsc OK) pero NO desplegado. Bloqueos verificados 2026-12-09 ~19:05 UTC y re-confirmados en el censo: (1) el token CF de la fila `cf_cuenta_5ea7cd88` está muerto (`tokens/verify` 401 error 1000); (2) no existe JWT service_role de Coord en Coord ni en local (la única service_role hallada es la de colmena). Estado del Worker vivo: dos despliegues responden 200 en `/salud`, versión 3.4, `ultima_vuelta: null` — vivo pero ciego: cada tanda falla al leer Canada. El estado del vigilante ya vive en Coord (cursor + última, fase 3); la vuelta se reinicia desde 0. Objetivo, no requisito: ampliar a los 527 nombres `golden_groq_*` (no ~260).
- **Por qué su palabra:** desplegar un Worker en vivo en una cuenta Cloudflare + elegir qué token vivo de los pools usar (hay 27 vivos en Coord) + conseguir un service_role de Coord (solo por panel, sesión suya) son tres actos consecuentes. Usar un token de pool sin su palabra sería disponer de una credencial del ecosistema para un despliegue nuevo.
- **Si no se hace:** sin memoria viva no hay vuelta completa de verificación de claves desde el 1 dic; el resondeo semanal (job 11) cubre solo 4 excluidos por semana, no los 527 Groq; la viveza de `miu-vigilante` hoy sigue NO SÉ (sus dos `/salud` no responden a este egreso: jaimepvicente conexión cerrada, dereckcito 403 error 1010).
- **Coste:** gratis (Workers en tier gratuito; 249/900 slots visibles usados). No INVÁLIDO.

### A-4. Enganche de la serie Canada en el job 6
- **Qué es:** `fn_canada_estado_registrar()` ya existe en Coord (fase 3) pero no está enganchada: exige editar `fn_vigia_retorno_canada()`, función viva del job 6 `vigia-retorno-canada` (`*/5`, 288 corridas/día, 0 fallos, req 9.800). El job 6 sigue como vigía primario del retorno; el vigía espejo (A-1) es solo el respaldo.
- **Por qué su palabra:** editar una función viva que corre cada 5 min. Un error ahí rompe el único vigía del retorno de Canada.
- **Si no se hace:** no hay serie de estados de Canada en Coord; el retorno se detecta pero no queda registrado como serie.
- **Coste:** gratis. No INVÁLIDO.

### A-5. Reescritura del failover en Coord (fila `distribucion_supabase`)
- **Qué es:** el failover dice primario colmena, secundario cipher — ambos muertos (000); solo el terciario Coord vive. La fila `distribucion_supabase` vive en Canada (caída, ilegible). Fase 2 propuso reescribirla en Coord: primario Coord, secundarios los 8 congelados + nrlz. El distribuidor v2 ya corre con fuente Coord (job 10), pero la fila de failover no se reescribió.
- **Por qué su palabra:** cambia la topología declarada del ecosistema (quién es primario). Es decisión de arquitectura, no de ejecución.
- **Si no se hace:** cualquier lector del failover sigue creyendo que colmena/cipher son primario/secundario; la realidad (Coord primario de hecho) no queda declarada.
- **Coste:** gratis. No INVÁLIDO.

### A-6. Vigía de GitHub con autenticación
- **Qué es:** la API pública de GitHub sin auth estaba agotada al medir (0 restantes de 60 req/h por IP compartida, censo 22:41–22:52Z; reset 23:24:52Z). La vía propuesta es vigía con auth (5.000 req/h). Repos, runs y tamaños del censo se citan de fase 1 (16:22Z) sin re-medición por esa cuota.
- **Por qué su palabra:** usar un token GitHub del ecosistema para llamadas autenticadas continuas cambia el patrón de acceso (de anónimo a autenticado) y gasta cuota de una cuenta.
- **Si no se hace:** los censos de GitHub siguen limitados a 60 req/h compartidas y se agotan a mitad de medición.
- **Coste:** gratis. No INVÁLIDO.

## B. Cambios de código en vivo

### B-1. Feeder V152 / Pulso_V1 (el deadman los tiene en NO_SÉ)
- **Qué es:** no existe ningún feeder que alimente las claves espejo que lee el deadman P3 (`espejo_v152_modifiedtime`, `pulso_v1_ultima_fila`). El deadman P3 aplicado (jobs 7–8) marca `espejo_v152_estado` y `pulso_v1_estado` como NO_SE. La hoja sigue viva (ticker cada ~15 min en `Espejo_Interno_V152_MAX`, credenciales congeladas desde el 13 nov); Pulso_V1 parado desde el 2026-12-08 04:43:33Z (última fila 25). El autor del ticker sigue NO SÉ (solo determinable por mano en el editor de Apps Script).
- **Por qué su palabra:** construir un feeder es un escritor nuevo en Coord vivo (upserts periódicos) + lectura continua de la hoja V152. Además la bóveda V152 fue declarada ARCHIVO (fase 3): un feeder la vuelve a leer de forma automatizada, lo que roza el estatuto — el estatuto dice que ningún automatismo depende de la bóveda, no que nadie la lea, pero el cruce lo decide él.
- **Si no se hace:** los dos chequeos del deadman quedan en NO_SÉ para siempre; si el Espejo o Pulso_V1 mueren de verdad, nadie grita.
- **Coste:** gratis. No INVÁLIDO.

### B-2. Arreglo del POST de `termux_heartbeat.py` (teléfono)
- **Qué es:** 0 filas `termux_heartbeat` en toda la historia (SÉ, re-verificado en el censo). El re-apunte nació roto: el POST incluye `source_node` y `evidence_level`, columnas que no existen en `gossip_log` de Coord → HTTP 400; además consulta `contexto-global` en el Panteón borrado (tragado por `except: pass`); el script no comprueba el HTTP del POST y Coord no registra intentos fallidos. El archivo corregido existe (6 borradores de la decisión 11 llegaron durante el cierre de fase 3, sin informe todavía). Reactivación: el teléfono debe bajar el archivo corregido. Teléfono sin contacto desde el 29 nov (bore.pub muerto el 30 nov; Tailscale inviable — tumba el VPN que da internet a la tablet; SOCKS 192.168.43.1:9999 inalcan
zable desde la VM (IP privada del hotspot del teléfono; la VM no tiene salida directa y el proxy de salida tampoco llega a esa IP — TOOLS.md, 2026-11-30 ~22:32 -05).
- **Por qué su palabra:** el archivo corregido existe, pero reactivarlo exige que el teléfono baje el archivo, y el teléfono es su dispositivo, sin contacto desde el 29 nov; además el deadman gritará `termux_silencio` cada 15 min hasta entonces, y silenciarlo sería tapar la señal — la respuesta es arreglar el POST, no silenciar el deadman (fase 3 §2.5).
- **Si no se hace:** el deadman sigue gritando `termux_silencio` cada 15 min (96 filas/día de ruido en `gossip_log`); 0 filas `termux_heartbeat` para siempre; si el teléfono muere de verdad, nadie lo distingue del silencio actual.
- **Coste:** gratis. No INVÁLIDO.

### B-3. Fallback de `fn_ciclo_llm` (Groq `llama-3.1-8b-instant` fuera del free tier)
- **Qué es:** `fn_ciclo_llm` (job 3 `ciclo-llm-1h`, `0 * * * *`, active=true) dispara 1 llamada LLM/hora: preferida Venice `llama-3.3-70b`; si no, Groq `llama-3.1-8b-instant`, `max_tokens` 100; el resultado se descarta (`v_resp` declarada, nunca asignada) (fase 2 V3, SÉ). El fallback apunta hoy a un modelo fuera del free tier de Groq desde el 16 ago 2026 (lectura de terceros de la página de Groq, 30 nov 2026; su 429/404 en vivo no se probó en el censo — censo_llm_servicios.md, P10). La función no escribe en ninguna tabla; últimas 9 corridas 08:00–16:00Z del 9 dic, todas `succeeded`.
- **Por qué su palabra:** cambiar el fallback (o quitarlo y dejar solo Venice) es cambiar código en vivo de un job que corre cada hora; el modelo de reemplazo es una elección de proveedor.
- **Si no se hace:** cada hora la función intenta un modelo fuera del free tier (el 429/404 no se probó; el `succeeded` de pg_cron no certifica que la llamada aterrice — la función no comprueba el HTTP, mismo patrón que `fn_corpus_push`); el ciclo sigue sin aportar nada, porque su resultado se descarta hoy.
- **Coste:** gratis (Venice en free; el fallback fuera de tier no se cobra, simplemente no sirve). No INVÁLIDO.

## C. Borrados y rotaciones

### C-1. Canada Pro — **INVÁLIDA** por la regla de no pagar (ya cerrada en fase 3)
- **Qué es:** subir Canada a Pro, la única vía que cambia disco 100% / IO 0%. Gracia Fair Use hasta 2027-01-04. **CERRADA por descarte en fase 3** (fila durable `canada_pro_descartada_2026-12-09` en Coord, POST 201, read-back 1 fila, `updated_at` 2026-12-09T19:16:01Z): orden de Jardinero 2026-12-09 13:29 -05 — el ecosistema no tiene dinero, no se paga nada; Canada muerta para planificar; si vuelve sola, no re-centralizar (fase 3 §5). Se registra aquí solo para no reabrirla.
- **Por qué su palabra:** no la necesita — ya la dio (descarte definitivo). Ningún frente la vuelve a proponer.
- **Si no se hace:** nada — ya está cerrada. Si Canada vuelve sola, vuelve como un shard más entre 9.
- **Coste:** **INVÁLIDO** — sería pago. No se ejecuta.

### C-2. Futuras rotaciones de `gossip_log`
- **Qué es:** el primer ciclo se completó en fase 3 (§2.5): conjunto `ts < 2026-11-09T19:00:00Z`, **2.830 filas**, volcado local en 3 ventanas + manifiesto con md5, subida a Drive L7 4/4 verificada, borrado solo tras esa verificación en 6 lotes ≤500; gossip de Coord 8.803 → 5.973. Próximo ciclo: máx. una vez por día.
- **Por qué su palabra:** borrar, aunque sea con respaldo previo verificado, es acto consecuente (fase 2 decisión 6, P6). La regla "toda poda es un respaldo primero" (AGENTS.md, 2026-12-08) exige volcado → extracción → verificación → borrado en lotes ≤500.
- **Si no se hace:** `gossip_log` de Coord vuelve a crecer sin rotación (6.065 filas en el censo de fase 4, 12,1% del tope de 50.000; el crecimiento lo alimenta el flujo normal).
- **Coste:** gratis. No INVÁLIDO.

### C-3. Rotación `llm_*` por cuenta
- **Qué es:** BLOQUEADA sin borrador aplicable (fase 3 §2.7, SÉ): la fila durable `llm_rotacion_cuenta_pendiente` registra el bloqueo; `l6_frente3_rotacion.sql` no contiene ninguna rotación `llm_*`; el distribuidor v2 (D1a) la deja explícitamente como extensión pendiente; el inventario fase 1 P3 (F11) la propone como extensión sin borrador propio. La rotación por proveedor del distribuidor v2 ya está aplicada y verificada; no se tocó.
- **Por qué su palabra:** la redacción del borrador NO necesita su palabra (trabajo de lectura y escritura para próximos frentes); la APLICACIÓN sí — es un cambio de código en vivo que reescribe qué clave usa cada cuenta.
- **Si no se hace:** las `llm_*` siguen rotando solo por proveedor; 115 de 121 siguen sin clasificar individualmente (fase 3 §2.7; censo fase 4).
- **Coste:** gratis. No INVÁLIDO.

## D. Secretos

### D-1. Los 13 secretos de Actions para los 5 YAML
- **Qué es:** 13 nombres distintos de secretos que los 5 YAML finales necesitan (fase 3 §2.3/§2.6/§2.8, §7). Para medición semanal/mensual, 10 secretos: 4 con origen en Coord (`COORD_ANON` de la fila `self_anon`; `SUPABASE_PAT` de `supa_sbp_jaimepviccente`, probada 2026-12-09; `ELEVENLABS_API_KEY`; `CF_API_TOKEN` de `cf_token_yrwokzjb`, vivo verificado ~18:45Z) + 6 sin origen accesible (D-2). Para la réplica, `COORD_ANON` (mismo nombre). Para el vigía espejo, `CANADA_PAT` + `CANADA_ANON`. Para depositar, `COORD_ANON` (mismo nombre) + `DRIVE_SA_KEY` (solo si `origen=drive`). Ninguno creado: `github list-tools` devuelve 46 herramientas y ninguna crea, actualiza ni lista secretos de repo (fase 3 §2.3) — solo se crean a mano en navegador.
- **Por qué su palabra:** crear secretos en un repo vivo con valores del ecosistema es un acto consecuente; cada secreto expone una credencial a Actions.
- **Si no se hace:** los 5 YAML no corren aunque se desplieguen (A-1): la medición remota, la réplica, el vigía espejo y el depósito quedan sin credenciales.
- **Coste:** gratis. No INVÁLIDO.

### D-2. Los 6 secretos sin origen accesible
- **Qué es:** `TAVILY_API_KEY`, `ACTIVEPIECES_API_KEY`, `ABLY_API_KEY`, `PUSHER_APP_ID`, `PUSHER_KEY`, `PUSHER_SECRET` — sus valores viven solo en Canada (guardados por stdin 2026-12-03/04, solo metadatos en los recibos locales; fase 3 §6 punto 19), hoy ilegible (503/000). Vía alternativa: re-leerlos de los paneles de cada proveedor con el login Google de la cuenta dueña.
- **Por qué su palabra:** re-leerlos de los paneles exige su login (sesión suya en navegador); inventarlos o sustituirlos por otros valores rompería los servicios que los usan.
- **Si no se hace:** los workflows que los usan (medición semanal/mensual) corren sin Tavily/Activepieces/Ably/Pusher, o no corren.
- **Coste:** gratis. No INVÁLIDO.

## E. Paneles y accesos

### E-1. Dos cuentas Cloudflare sin token vivo + cron triggers NO SÉ en 10 cuentas
- **Qué es:** 11 cuentas `cf_cuenta_*` confirmadas en vivo en Coord (censo fase 4, 2026-12-09). Dos no las ve ningún token vivo: `7a33df98` y `cce82777` (0 tokens vivos; nombre, Workers y crons NO SÉ). Cron triggers: `GET /workers/scripts/{id}/schedules` devolvió error 10000 Authentication error en 249/249 Workers — los tokens de los pools listan scripts pero no tienen ámbito para leer schedules; solo se conocen los de `5ea7cd88` (5/5, tope, inventario 8 dic). Las otras 10 cuentas son NO SÉ en crons.
- **Por qué su palabra:** ver esas 2 cuentas y leer los crons exige un token con ámbito suficiente — crearlo o pedirlo es un acto en su cuenta Cloudflare; además el tope es 5 cron triggers por cuenta y la 5ea7cd88 ya está en 5/5.
- **Si no se hace:** 2 cuentas siguen invisibles y los crons de 10 cuentas siguen NO SÉ; nadie sabe cuántos cron triggers reales hay ni si queda hueco.
- **Coste:** gratis. No INVÁLIDO.

### E-2. dereckcito/zmra vivos sin anon + 9 refs en 000 + dueño de nrlz NO SÉ
- **Qué es:** censo fase 4 (2026-12-09): dereckcito (`hefnkhwwluulxbisnenb`) y zmra (`zmrabgepzylhndxtvfqe`) responden 401 — VIVOS sin anon en Coord ni en volcados; sin anon no hay sonda posible, solo panel de la cuenta dueña. 9 refs en 000 sin anon — yazm, ivkg, zjec, knad, hctr, bldl, cxqx, miu2, qtmc-var — pausa vs borrado NO SÉ, solo distinguible por panel de la cuenta dueña. Dueño y nombre de proyecto de nrlz: NO SÉ (no estaba en `cuentas_once.md`; sin panel no se sabe). nrlz vive congelado (relay 638/2.000, corpus 2.520, gossip 0) y recibe del distribuidor v2.
- **Por qué su palabra:** distinguir pausa de borrado y recuperar el anon exige entrar al panel con su login; borrar o dar por muertos esos 9 refs sin verificar sería decidir sobre proyectos que quizá solo están pausados.
- **Si no se hace:** los 9 refs quedan en 000 sin veredicto; dereckcito y zmra siguen vivos pero sin sonda; el dueño de nrlz sigue NO SÉ.
- **Coste:** gratis. No INVÁLIDO.

### E-3. Las 11 claves SambaNova atrapadas en Canada
- **Qué es:** 0 `sambanova_api_key_*` en Coord; el único nombre es `sambanova_pool` (pool/marcador). Las 11 claves del mapa del 3 dic viven en el mapa de Canada (caída, ilegible). Límite de archivo: 20 req/día/modelo. Estado: NO SÉ dónde están las 11 (censo_llm_servicios.md; atlas §199). Al volver Canada, se re-integran como un shard más, no como centro.
- **Por qué su palabra:** recuperarlas exige esperar a Canada o entrar a los paneles de proveedor con su login; sembrar valores que no se pueden verificar sería inventar.
- **Si no se hace:** SambaNova sigue con capacidad NO SÉ (11 claves fuera de alcance); el ecosistema no cuenta con ese proveedor.
- **Coste:** gratis. No INVÁLIDO.

## F. Vigilancia programada

### F-1. Primeras corridas de los jobs 9, 10 y 11
- **Qué es:** job 10 `distribuidor-coord-v2-6h` (`30 */6 * * *`): primera corrida tras fase 3, 10 dic 00:30 UTC. Job 11 `resondeo-excluidos-semanal` (`0 5 * * 0`): primera corrida domingo 13 dic 05:00 UTC (verificado `date -d 2026-12-13` → Sunday). Job 9 medición semanal: primera corrida 13 dic 06:00 UTC (fase 3 §2.4/§2.6/§7). Las corridas mismas NO necesitan su palabra: ya están programadas y activas.
- **Por qué su palabra:** no la necesitan para correr; SÍ para el arreglo si alguna falla — cada job es código en vivo en Coord, y el arreglo es un cambio en vivo con el mismo régimen que A-4.
- **Si no se hace (si fallan y no se arreglan):** el distribuidor deja de repartir (Coord vuelve a ser el único que crece); el resondeo no confirma los 4 muertos; la medición semanal no registra su segunda semana.
- **Coste:** gratis. No INVÁLIDO.

### F-2. Primera fila `heartbeat_vigia_prueba`
- **Qué es:** primera fila esperada 10 dic 12:00 UTC (1 fila/día; el borrador deadmen §4(a) que decía "4 filas tras 1 h" es imposible — fase 3 §6 punto 18). Es la prueba de vida del vigía (deadman P3, jobs 7–8).
- **Por qué su palabra:** la fila misma no necesita palabra (ya programada); el arreglo sí, si no llega — mismo régimen que F-1.
- **Si no se hace (si no llega y no se arregla):** el deadman no tiene prueba de vida del vigía; la señal de silencio pierde su referencia.
- **Coste:** gratis. No INVÁLIDO.

## G. Censos fase 4

### G-1. Recorte Groq anunciado para el 14 dic
- **Qué es:** lectura de terceros de la página de Groq (8 dic 2026) recoge un recorte anunciado para el 14 dic 2026: 10 RPM y 100 RPD en todos los modelos free, TPM/TPD sin cambio (censo_llm_servicios.md; verificación_consistencia P10). No verificado en consola. El techo teórico del pool (527 nombres × 200.000 TPD) es CONJETURO, no capacidad real: los límites son por organización y se desconoce cuántas orgs distintas hay detrás de los 527 nombres.
- **Por qué su palabra:** verificarlo en la consola de Groq es entrar con su login; y si se confirma, seguir contando con 1.000 RPD sería planificar sobre un límite muerto — la planificación de cuota del pool es decisión suya.
- **Si no se hace:** se sigue contando con 30 RPM / 1.000 RPD y el pool se planifica con más capacidad de la real a partir del 14 dic.
- **Coste:** gratis. No INVÁLIDO.

### G-2. Coord al 55,9% del tope + segunda copia del corpus limpio + UptimeRobot 0/19
- **Qué es:** tres hallazgos del censo fase 4 (2026-12-09): (a) Coord relay 1.117/2.000 (**55,9%**), el punto más caliente del censo; el resto de legibles, entre 21% y 40% (censo_supabase_cloudflare.md §1.3). (b) Corpus limpio: 42.116.329 B, md5 `eb9999ecd305050de9059f70ed6fa193` — un solo ejemplar en Drive L7; fase 3 no creó la segunda copia; sigue pendiente P5 de fase 1 (censo_github_vercel_drive_gas.md:158). (c) UptimeRobot 0/19 up — falsa alarma permanente (keyword, causa NO SÉ); 11/11 cuentas, 30 monitores de 550 (censo_llm_servicios.md:84,121).
- **Por qué su palabra:** (a) el tope de 2.000 es autoimpuesto — qué hacer al acercarse (rotar, replicar, subir el tope) es decisión de arquitectura; (b) la segunda copia es un depósito en Drive L7; (c) arreglar o aceptar la falsa alarma es decidir sobre una señal de vigilancia.
- **Si no se hace:** Coord sigue creciendo hacia el tope sin plan; el corpus limpio sigue con un solo ejemplar (si L7 pierde ese archivo, no hay segunda copia); UptimeRobot sigue gritando 0/19 y su señal no sirve.
- **Coste:** gratis. No INVÁLIDO.

## Cerradas (no se preguntan)

- **Canada Pro** — CERRADA por descarte en fase 3 (fila durable `canada_pro_descartada_2026-12-09`; orden Jardinero 2026-12-09 13:29 -05; ver C-1).
- **Requesty** — CERRADO por su palabra 2026-12-02 (Turnstile imposible en la nube; censo_llm_servicios.md). Capacidad cero por decisión; no se sondea.
- **DeepSeek no-recarga** — punto muerto por su palabra 2026-12-03: saldo $0 en 11/11, chat 402; no se recarga. El `models/` 200 es un falso vivo operativo.
- **No re-centralizar Canada** — si vuelve sola, vuelve como un shard más entre 9 (fase 3; orden 2026-12-09 13:29 -05).
- **Groq aparcado** — decisión vigente de las 11:00 del 2026-12-09 (Turnstile bloquea la VM; ruta externa o saltar). PENDIENTE y no prioritario (fase 3 §2.10/§7).
- **Estatuto V152 ARCHIVO** — declarado en fase 3 (fila durable `estatuto_boveda_v152_2026-12-09`, relay 1.114 → 1.115); nada se borró ni se tocó en la hoja.

## No necesitan su palabra (trabajo de lectura para próximos frentes)

- Clasificar 115 `llm_*` de Coord sin clasificar individualmente + 346 nombres del `resto` de los congelados sin clasificar (V4; fase 3 §7; censo fase 4).
- Verificar `tokens_estado` 0 filas visibles por anon (HTTP 200, `Content-Range */0`) frente a las 17 registradas por Management API en fase 3 — NO SÉ si RLS activado por defecto en tabla nueva o tabla vacía; no se concluye nada desde anon (censo_llm_servicios.md:19; verificación_consistencia P5). Vía: Management API con PAT (como fase 3 §2.6) o `DISABLE ROW LEVEL SECURITY` + GRANT a anon.
- Leer el manifiesto de absorción previo (fase 2, `manifiesto_absorcion.md`) antes de redactar el siguiente.
- Verificar la discrepancia Drive: 132 archivos subidos a L7 en fase 3 con 0 tarjetas pedidas (la regla dice 1 por archivo) y 20/20 con 0 tarjetas en la tanda 3 de fase 4 (despliegue_drive_github_ejecucion.md §1) — dos observaciones del mismo patrón; queda por entender por qué el `+upload` no pide tarjeta.
- Redactar el borrador de la rotación `llm_*` por cuenta (la redacción no necesita palabra; la aplicación sí — ver C-3).

---

*Lista completada en el cierre de fase 4, 2026-12-09: 21 ítems pendientes de palabra (A 6 + B 3 + C 3 + D 2 + E 3 + F 2 + G 2) + cerradas + trabajo de lectura sin palabra. Completada desde el corte de B-2 (línea 55, "inalcan"); la línea 56 era un marcador de truncado pegado en el archivo, no contenido — eliminada al completar. Nada de esto se ejecutó. ρ(x) > 0. Zvvvvv.*