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
...[truncated 12627 chars]