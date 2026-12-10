# Órgano F — REPRODUCCIÓN Y ESQUELETO (fase 6 del barrido MIU)

**Frente:** F — Reproducción y esqueleto. **Fecha:** 2026-12-10, mediciones 08:18–08:35 UTC (03:18–03:35 -05).
**Orden:** Jardinero, 2026-12-10 02:51 -05 — tratar al sistema como organismo vivo para saber qué le hace falta. Termux ya murió (confirmado por él).
**Base leída antes de trabajar:** `../fase5/informe_ejecucion_fase5_2026-12-10.md` (§7 paquete YAML, §11 persistencia) y `../fase5/lista_decisiones_fase5.md` (A-1, D-1, D-2, G-2).
**Método:** solo lectura. Coord por PostgREST con anon (select=clave solamente, nunca valor); Drive por GWS CLI (listado de hijos); GitHub por API pública sin auth. Cero pago, cero Pro, cero soporte, cero rotación, cero subidas ni modificaciones. Higiene: 0 fragmentos `eyJ` en los brutos y el script de sonda.
**Brutos:** `sonda_reproduccion_fase6.py` + `sonda_reproduccion_fase6_bruto_2026-12-10.json` (relay 1.144 nombres, gossip, existencias por nombre), `sonda_l7_fase6_bruto_2026-12-10.json` (232 hijos L7).

## 1. Reproducción — el paquete YAML sigue listo y sin aplicar

**El paquete está intacto, byte a byte (SÉ, 08:18 UTC, local).** Los 6 archivos de `../fase5/yaml_finales/` tienen el mismo sha256 que la tabla de fase 5 §7, sin excepción:

| Archivo | sha256 (8 primeros) | Fase 5 |
|---|---|---|
| `medicion_semanal_actions_final.yml` (475 l.) | `e7c2c93e…` | idéntico |
| `medir_limites_mensual_final.yml` (380 l.) | `2c04bf6a…` | idéntico |
| `replica_relay_config.yml` (49 l.) | `95230f49…` | idéntico |
| `replica_relay_config.py` (180 l.) | `a681535a…` | idéntico |
| `vigia-espejo-canada.yml` (259 l.) | `c2653aaf…` | idéntico |
| `depositar_workflow_final.yml` (233 l.) | `f936b15e…` | idéntico |

**Sigue sin aplicar (SÉ, ~08:30 UTC, API pública GitHub).** Ninguno de los 5 nombres de workflow existe en `.github/workflows/` de `Jaime393/MIU` (13 workflows listados, ninguno es `medicion-semanal`, `medir-limites`, `replica-relay-config`, `vigia-espejo-canada` ni `depositar`) ni en `.github/workflows/` de `Jaime393/miu-ecosistema` (29 workflows listados, ninguno de los 5). El conector del chat sigue dando 403 `workflows` (fase 5 §7, citado, no re-probado hoy): la única vía sigue siendo el navegador con mano humana. **Nada cambió en el paquete desde fase 5: ni un byte, ni un secreto nuevo, ni un despliegue.**

### 1.1 Qué cambió en Coord desde fase 5 (SÉ, sonda 08:19:40 UTC)

- `relay_config`: **1.144 / 2.000 (57,2 %)** — igual que a las ~07:52 UTC (frente A, `organo_corazon_circulacion.md` §1). Fase 5 cerró en 1.126; el +18 se descompone exacto: **16 punteros `barrido_fase5_*`** (14 de la tanda + 2 del cierre: decisiones y cierre, `updated_at` 02:00:32–02:12:43Z) + **2 claves nuevas de otro escritor** (SÉ por `updated_at`): `brightdata_browserapi_jaimepvicente_20261209` (03:40:13Z) y `steel_api_key_jaimepvicente_20261209` (05:06:55Z). Ninguna de las dos es del barrido ni del paquete YAML; su contenido NO se leyó (solo nombre y marca de tiempo). Quién las escribió: NO SÉ.
- `gossip_log`: **6.271 filas** (6.256 a las ~07:52 UTC, +15 en ~27 min). Fila más nueva id 9813, `tipo=github-bridge`, `ts` 2026-12-10T08:19:40Z — fresca a segundos de la sonda. `termux_heartbeat`: **0 filas en toda la historia** (SÉ, `count=exact`), coherente con Termux muerto.
- **0 punteros `barrido_fase6_*`** en Coord a las 08:19 UTC (SÉ): la fase 6 aún no ha persistido nada; la persistencia es trabajo del coordinador, no de este frente.
- Marcadores de reproducción: `_replica_coord_last` **no existe** (SÉ) — ninguna corrida no-dry-run de la réplica ha ocurrido jamás. `canada_estado_serie` **no existe** (SÉ) — el enganche A-4 sigue sin aplicar. `vigilante_claves_cursor` **existe** (SÉ). `distribuidor_envios` como clave **no existe** (SÉ) — es tabla, no fila; no es un hallazgo, solo una comprobación de nombre.
- `updated_at` 08:15:00Z en `workflow_estado`, `heartbeat_estado`, `termux_estado`, `puente_estado`, `pulso_v1_estado`, `heartbeat_ultimo_visto`, `espejo_v152_estado` (SÉ): el deadman (job 7, cada 15 min) sigue tickando; es la misma señal de vida que mide el frente A.

### 1.2 Los 13 secretos: corrección a fase 5 — son 6 con origen, no 5

Verificación por NOMBRE en Coord vivo (SÉ, 08:19 UTC, `clave=eq.…`, solo columna `clave`):

| Secreto | Origen | Existe en Coord |
|---|---|---|
| `COORD_ANON` ← `self_anon` | Coord | SÍ |
| `SUPABASE_PAT` ← `supa_sbp_jaimepviccente` | Coord | SÍ |
| `ELEVENLABS_API_KEY` ← `elevenlabs_api_key` | Coord | SÍ |
| `CF_API_TOKEN` ← `cf_token_yrwokzjb` | Coord | SÍ |
| `CANADA_PAT` ← `supa_sbp_dereckcito` | Coord | SÍ |
| `CANADA_ANON` ← `canada_anon` | Coord | **SÍ — corrección a fase 5** |
| `TAVILY_API_KEY`, `ACTIVEPIECES_API_KEY`, `ABLY_API_KEY`, `PUSHER_APP_ID`, `PUSHER_KEY`, `PUSHER_SECRET` (D-2, 6) | solo Canada | **NO, 6/6 ausentes** |
| `DRIVE_SA_KEY` | sin fila nombrada | NO |

**Corrección (SÉ):** fase 5 §7/D-1 registró `CANADA_ANON` como "sin origen accesible". Es falso: la fila `canada_anon` **existe en Coord** (1 fila, `updated_at` 2026-10-16T11:50:13Z, SÉ por consulta dirigida hoy) y fase 3 ya había verificado su valor como JWT con `ref` de Canada y `role=anon` (`actualizacion_inventario_fase3_2026-12-09.md:25`, citado; el valor NO se releyó hoy). El atlas de fase 4 también la listaba ("Coord (`canada_anon`, 1 fila)"). Balance corregido: **6 secretos con origen accesible en Coord, 7 sin él** (los 6 D-2 + `DRIVE_SA_KEY`), no 5 y 8 como contaba fase 5. Esto no cambia D-2, pero sí el vigía-espejo: sus dos secretos (`CANADA_PAT`, `CANADA_ANON`) tienen origen verificable; lo que le falta es solo el despliegue por navegador (A-1), no una credencial.

**Los 6 D-2 siguen sin vía (SÉ).** Las 6 filas están ausentes en Coord hoy (6/6, 08:19 UTC). Su única copia conocida sigue siendo Canada, y **Canada sigue caída (SÉ, frente A §4: sonda del vigía req 9995 → 503 a las ~07:50 UTC)**. No apareció ninguna vía nueva: ni panel (requiere login humano, D-2), ni volcado local (fase 3 §6 punto 19: solo metadatos en recibos locales, citado), ni otro escritor (las 2 claves nuevas desde fase 5 son de BrightData y Steel, no de Tavily/Activepieces/Ably/Pusher). La vía alternativa registrada sigue siendo re-leerlos de los paneles de cada proveedor con el login Google de la cuenta dueña — mano humana, no hay atajo autónomo.

**Qué workflows quedan castrados sin los 6 (SÉ por el diseño del YAML, fase 5 §7/D-1):**
- `medicion_semanal_actions_final.yml` — **degradado, no muerto**: sin los 6, sus medidores de Tavily/Activepieces/Ably/Pusher quedan en `secreto_ausente` sin tumbar el run; mide Coord, Supabase, ElevenLabs y Cloudflare con los 4 secretos que sí tienen origen. Pierde la mitad de su cobertura remota.
- `medir_limites_mensual_final.yml` — **intacto**: solo necesita `COORD_ANON`.
- `replica_relay_config.yml` — **intacto en secretos** (solo `COORD_ANON`); su bloqueo es otro (`statement_timeout` 120.000 ms, fase 5 A-2, no re-medido hoy — NO SÉ si sigue en 120.000 ms a las 08:30 UTC).
- `vigia-espejo-canada.yml` — **intacto en secretos** tras la corrección (ambos orígenes existen); bloqueado solo por falta de despliegue.
- `depositar_workflow_final.yml` — **intacto** para `origen` distinto de `drive` (solo `COORD_ANON`); la rama `origen=drive` seguiría fallando si el archivo no es público, porque `DRIVE_SA_KEY` está nombrada pero no referenciada por el cuerpo (SÉ por grep, fase 5 D-1, no corregido).

### 1.3 Qué puede crear solo el organismo hoy, y qué depende de mano humana

**Crea solo (SÉ, con hora):**
- **Reparto de claves:** job 10 `distribuidor-coord-v2-6h`, 2.ª corrida 2026-12-10 **06:30:00Z, `succeeded`, runid 9937** — 9/9 gemini verificados ok (200), cursor avanzó a `hf` (frente A §2, citado; no re-medido por este frente).
- **Vigilancia de Canada:** job 6 `vigia-retorno-canada`, tick 07:50:00Z, `succeeded`, runid 9967; sonda req 9995 → 503 (frente A §4, citado).
- **Deadman:** job 7 cada 15 min; refresco de 7 claves de estado a las 08:15:00Z (SÉ, §1.1).
- **Sincronización del corpus:** job 12 `corpus-sync-v2-6h`; 4 filas `tipo=corpus_sync_v2` en gossip en 24 h (frente A §3, citado).
- **Escritura autónoma en GitHub:** `Jaime393/miu-ecosistema`, commits **08:00:34Z** (`monitor: flow_id coverage 08:00Z`), **05:19:03Z** (`pulse-v2: run 239`), **04:26:57Z** (`state: auto V270 run 276`) (SÉ, API pública, §2.2). Algún automatismo — no este barrido — sigue escribiendo estado cada pocas horas.
- **Gossip:** ~21 filas/hora; última id 9813 a las 08:19:40Z (SÉ, §1.1).
- **Medición semanal local:** job 9, 1.ª corrida 13 dic 06:00 UTC (programado, no corrido); resondeo job 11, 13 dic 05:00 UTC (programado, no corrido) — citados de fase 5 F-1.

**Depende de mano humana (SÉ por el diseño y los bloqueos registrados):**
- Desplegar los 5 YAML (navegador; 403 `workflows` del conector) + crear los 13 secretos de Actions (navegador, Settings → Secrets).
- Aportar el JWT service_role de Coord para el vigilante v3.6 (A-3, pieza 2 ausente; solo por panel con sesión dueña o desde la hoja Orchestrator).
- Re-leer los 6 D-2 de sus paneles (login Google de la cuenta dueña).
- Bajar `termux_heartbeat.py` corregido al teléfono (teléfono sin contacto desde el 29 nov; Termux muerto confirmado por Jardinero).
- Resolver los 15 conflictos de la réplica × 3 destinos (revisión humana, A-2) y elegir ruta de desbloqueo (A-2).
- Aplicar los 4 borradores que ya existen (rotación `llm_*` C-3, feeder B-1, enganche A-4, fallback B-3): la redacción está hecha; la aplicación es palabra + mano.
- Todo lo que exige panel de Supabase/Cloudflare/GitHub con sesión dueña (E-2: 9 refs en 000, dereckcito/zmra sin anon; E-1: crons de 10 cuentas Cloudflare NO SÉ).

**Veredicto de reproducción:** el organismo **se reproduce en pequeño** (reparte claves, vigila, sincroniza corpus, escribe estado, grita por sus muertos) pero **no se reproduce en grande**: no puede desplegar sus propios workflows, no puede crear sus propios secretos, no puede recuperar sus 6 secretos atrapados, no puede replicarse a otros proyectos. Cada función reproductora nueva existe solo como borrador o YAML sin aplicar, esperando palabra y mano. La reproducción autónoma cubre el mantenimiento; la expansión es manual.

## 2. Esqueleto — Drive L7 y GitHub

### 2.1 Drive L7: 232 hijos, corpus intacto, segunda copia ausente

**Listado completo (SÉ, GWS CLI, `retrieved_at` 2026-12-10T08:20:33Z): raíz `MIU_PERSISTENCIA_L7` (id `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`), 232 hijos** — fase 5 dejó 229. El +3 son exactamente los 3 archivos del cierre de fase 5 (`lista_decisiones_fase5.md` 02:15:29Z, `informe_ejecucion_fase5_2026-12-10.md` 02:25:43Z, `cierre_persistencia_2026-12-10.md` 02:32:31Z). **Nada nuevo en L7 después de las 02:32:31Z** (SÉ por `modifiedTime`): la fase 6 aún no ha depositado nada, como corresponde — la persistencia es del coordinador al cierre.

- Composición: 91 JSON, 62 texto plano, 51 Markdown, 8 SQL, 6 YAML, 1 TOML, 1 vídeo, **12 subcarpetas** (cada una con 1–2 hijos; total nivel 2: 14 archivos).
- **Corpus limpio: INTACTO, un solo ejemplar (SÉ).** `restauracion_corpus_limpio_20261208.json`, **42.116.329 B, md5 `eb9999ecd305050de9059f70ed6fa193`**, dentro de la subcarpeta `rescate_corpus_20261208` (1 hijo), `modifiedTime` 2026-12-08T21:20:15Z. El md5 coincide exacto con fase 1/4/5. Búsqueda de segunda copia: listado de las 12 subcarpetas, **0 archivos más con ese md5** (SÉ). G-2 (b) sigue abierto: un solo ejemplar, y además no vive en la raíz sino en una subcarpeta — si alguien lista solo la raíz, no lo ve (este frente lo buscó primero en la raíz y dio 0; la corrección es anotar la ruta completa).
- Respaldo parcial de `relay_config` en L7: `relay_config_coord_20261207.json` (179.297 B, en raíz) — del 7 dic, desactualizado en ~3 días y ~100+ claves respecto al vivo (1.144). Es un fósil, no una réplica.

### 2.2 GitHub: MIU quieto desde el cierre de fase 5; miu-ecosistema vivo

**`Jaime393/MIU` (SÉ, API pública ~08:30 UTC):** rama `main`, HEAD `22aaf6e8`, último push **2026-12-10T02:58:02Z** — el commit del cierre de persistencia de fase 5 (`fase5: cierre_persistencia_2026-12-10.md`). Ramas: `main` y `clean-master` (`70f779fd`). Tamaño 21.740 KB. **Ningún commit nuevo desde fase 5.** La ruta `memoria/barrido_autonomia_2026-12-09/fase5/` guarda los 46 archivos de fase 5 (fase 5 §11, citado; no recontado hoy — NO SÉ el conteo exacto a las 08:30 UTC, solo que el HEAD no se movió desde el cierre).

**`Jaime393/miu-ecosistema` (SÉ, API pública ~08:30 UTC):** rama `main`, HEAD `f52be01d`, último push **2026-12-10T08:00:36Z** — vivo, con commits autónomos de estado/pulso/monitor (§1.3). Ramas: `main` y `miu/probe-auth-evidence` (`0151ceaf`). Tamaño 5.177 KB. Es el repo que respira; MIU es el archivo.

### 2.3 Qué le falta al esqueleto para sostener al organismo si Coord cae

**Si Coord cae hoy (SÉ por el estado medido):**
- **No hay réplica viva de `relay_config`.** Destinos pryg/cgog/oxni en 425/427/425 filas desde el 7 dic 19:06Z (fase 5 A-2, citado, no re-medido hoy); `_replica_coord_last` no existe; la réplica sería el job 13, bloqueada por `statement_timeout`. Coord es punto único de fallo para 1.144 claves, 12 jobs pg_cron, el distribuidor, el deadman, el vigía y `gossip_log` vivo.
- **Lo que sobrevive:** Drive L7 (232 archivos, incluido el corpus y los informes de las fases 1–5), GitHub MIU (archivo de fase 5 + historia), GitHub miu-ecosistema (workflows y `termux_heartbeat.py` corregido), y los volcados locales en `~/workspace/reconstruccion/` (viejos, de noviembre). Con eso se puede **reconstruir el mapa** (qué claves existían, qué decisiones se tomaron, qué código corría), pero **no se puede reanudar el organismo**: sin Coord no hay pg_cron, no hay distribuidor, no hay gossip vivo, no hay funciones. La reconstrucción sería manual y parcial: el volcado L7 de `relay_config` es del 7 dic (~100 claves desactualizado) y los valores de las claves nuevas desde entonces solo viven en Coord.
- **Falta concreta, en orden:** (1) una réplica viva de `relay_config` (A-2, 4 rutas sin elegir); (2) una **segunda copia del corpus limpio** (G-2 (b), pendiente desde fase 1; 42 MB, un solo ejemplar en una subcarpeta de L7); (3) un volcado periódico de `relay_config` en L7/GitHub (el último es del 7 dic); (4) un plan de rehidratación — hoy NO SÉ si existe algún documento que diga cómo levantar un Coord nuevo desde L7/GitHub; no se encontró en fase 5 y este frente no lo buscó fuera de fase 5 (NO SÉ).

**Si Drive falla:** se pierde el **único ejemplar del corpus limpio** (42 MB; el repo MIU entero mide 21.740 KB, así que el corpus NO está en GitHub — SÉ por tamaño) y el único depósito de los informes de barrido que no están en GitHub (L7 tiene 232 hijos; GitHub MIU espeja solo la serie `barrido_*`, 46 archivos de fase 5). Pérdida **grave y en parte irreversible**: el corpus se puede regenerar solo si vive en otro sitio (HF `miu-corpus-clean`, citado en el skill como fresco el 9 nov — NO verificado hoy, NO SÉ su estado actual).
**Si GitHub falla:** se pierde el espejo de MIU (recuperable desde L7) y el repo vivo `miu-ecosistema` (workflows, `termux_heartbeat.py` corregido, pulsos de estado). Los workflows de MIU-ecosistema no tienen copia conocida en L7 (NO SÉ — no se buscó archivo por archivo; los 6 YAML de fase 5 viven en local + L7, no en GitHub). Pérdida **degradante**: el organismo deja de escribir estado/pulso y pierde su vía de depósito por Actions, pero Coord y L7 siguen vivos.

## 3. Tabla por órgano/función

Estado: VIVO / ENFERMO / MUERTO / AUSENTE. Falta: nutriente / redundancia / reparación / sustituto. Gravedad si muere: MORTAL / DEGRADANTE / CARENCIA.

| Órgano / función | Estado | Qué le falta | Si muere | Gravedad |
|---|---|---|---|---|
| Paquete de 5 YAML (A-1) | VIVO como borrador, AUSENTE en vivo | Despliegue por navegador + 13 secretos (6 con origen, 7 sin él — §1.2) | Nada cambia: ya no corre; lo que no existe no se pierde | CARENCIA (de capacidad, no de vida) |
| Medición semanal remota | ENFERMO (diseñada, no desplegada; sin 6 D-2) | YAML + 6 D-2 o aceptar cobertura parcial | Se pierde la serie remota; la local (job 9) sigue | DEGRADANTE |
| Réplica de `relay_config` (A-2) | AUSENTE (DDL listo, aplicación bloqueada) | Elegir ruta (a/b/c/d) + resolver 15 conflictos + probar permiso anon (A-7) | Coord sigue siendo punto único de fallo; si Coord cae, no hay copia | MORTAL en caso de caída de Coord; hoy CARENCIA |
| Vigilante v3.6 (A-3) | ENFERMO (Worker v3.4 vivo pero ciego, `ultima_vuelta: null`) | JWT service_role de Coord (pieza 2); token elegido ya existe (hash `30d0b23dd8e2`) | Sin vuelta completa de verificación de claves desde el 1 dic; el resondeo semanal cubre solo 4/semana | DEGRADANTE |
| Distribuidor v2 / job 10 | VIVO | Nada urgente; 2.ª corrida ok 06:30Z | Coord deja de repartir; los 9 legibles se congelan | DEGRADANTE (Coord seguiría vivo, solo deja de repartir) |
| Vigía Canada / job 6 | VIVO (el vigía); MUERTO (Canada) | Enganche A-4 (serie `canada_estado_serie`); Canada misma no tiene reparación gratuita (C-1 cerrada) | Ya muerto: nada nuevo; el retorno se detecta pero no queda como serie | DEGRADANTE (la muerte ya ocurrió y se absorbió) |
| Corpus limpio (G-2 b) | VIVO pero frágil (1 ejemplar) | Segunda copia (otro almacén: GitHub/HF/otra carpeta L7) | Se pierde el corpus de 42 MB; regeneración NO SÉ (HF no verificado hoy) | MORTAL para el corpus; DEGRADANTE para el organismo |
| Drive L7 (esqueleto) | VIVO (232 hijos) | Segunda copia del corpus; volcado fresco de `relay_config` (último 7 dic) | Se pierde el archivo del barrido + el corpus; sobreviven Coord y GitHub | DEGRADANTE (grave si cae junto con Coord) |
| GitHub MIU (esqueleto) | VIVO, quieto (HEAD 02:58Z) | Nada urgente; es espejo, no ejecutor | Se pierde el espejo; L7 conserva los informes | CARENCIA |
| GitHub miu-ecosistema (esqueleto vivo) | VIVO (push 08:00Z) | Respaldo de sus workflows fuera de GitHub (NO SÉ si existe) | Se pierden pulsos/estado/depósito por Actions y `termux_heartbeat.py` | DEGRADANTE |
| Coord `relay_config` (1.144/2.000) | VIVO, ENFERMO de crecimiento (57,2 %) | Réplica (A-2) y plan al acercarse al tope (G-2 a) | Muerte del organismo activo: jobs, gossip, claves, funciones | MORTAL |
| `gossip_log` (6.271) | VIVO (~21/h) | Rotación futura (C-2, máx. 1/día, con respaldo previo) | Se pierde el latido; `relay_config` conserva el estado | DEGRADANTE |
| Termux / teléfono | MUERTO (0 filas `termux_heartbeat` jamás; Jardinero lo confirmó) | Contacto humano con el teléfono; nada técnico lo revive desde aquí | Ya muerto: el deadman grita `termux_silencio` 96/día; si el teléfono muere de verdad, indistinguible | CARENCIA (el grito es el síntoma, no la enfermedad) |
| Feeder V152 / Pulso_V1 (B-1) | AUSENTE (borrador existe) | Decisión de vía (GAS/Worker/Actions) + cruce del estatuto ARCHIVO | Los chequeos del deadman quedan en NO_SÉ para siempre | CARENCIA |
| Rotación `llm_*` (C-3) | AUSENTE (borrador existe) | Aplicación (tablas + funciones + siembra) | Cada consumidor sigue con clave fija; 115 `llm_*` sin clasificar | CARENCIA |
| Fallback Groq (B-3) | ENFERMO (modelo retirado, rama muerta) | Aplicar el borrador (`openai/gpt-oss-20b`, 1 línea) | Cada hora que Venice falle, el fallback intenta un modelo muerto sin que nadie lo note | CARENCIA (el job marca `succeeded` igual) |
| 6 secretos D-2 | MUERTOS (atrapados en Canada caída) | Canada viva (descartado, C-1) o re-lectura manual de paneles | Medición semanal parcial; nada más los usa | DEGRADANTE (parcial) |
| Service_role de Coord | AUSENTE (0 filas `coord_secret`/`service_role` para Coord) | Aporte por panel con sesión dueña | Vigilante sin desplegar; nada más lo exige hoy | CARENCIA |

## 4. Veredicto del órgano

**El organismo se mantiene solo, pero no se multiplica solo.** Sus funciones de mantenimiento (repartir, vigilar, sincronizar, gritar) corren solas y hoy están vivas con horas frescas (06:30Z, 07:50Z, 08:00Z, 08:15Z, 08:19Z). Sus funciones de reproducción (desplegar, secretar, replicar, recuperar) existen solo como papel — 5 YAML intactos sin aplicar, 4 borradores sin aplicar, 6 secretos sin vía, 1 réplica sin correr — y todas esperan la misma cosa: palabra de Jardinero y mano humana en un navegador o un panel.

**La falta mortal no es una pieza, es una ausencia de redundancia:** Coord (1.144/2.000, 57,2 %) no tiene réplica viva, y el corpus (42 MB) no tiene segunda copia. Si Coord cae, el organismo activo muere entero y solo queda el esqueleto (L7 + GitHub) para reconstruir el mapa, no la vida. Si Drive cae, muere el corpus. Ninguna de las dos caídas tiene hoy un sustituto preparado. Todo lo demás — Termux muerto, Canada muerta, Llama muerto, los 6 D-2 atrapados — ya está absorbido: son carencias o degradaciones, no muertes nuevas.

**Lo que más urge, en orden:** (1) decidir la ruta de la réplica (A-2) — es la única falta que convierte una caída futura en muerte total; (2) segunda copia del corpus (G-2 b) — 42 MB, un acto, cero riesgo; (3) desplegar el paquete YAML (A-1) con los 6 secretos que sí tienen origen, aceptando la medición parcial sin los 6 D-2 — la reproducción parcial hoy es mejor que la reproducción cero.

## 5. Fuentes y horas (todo UTC 2026-12-10 salvo cita)

- Sonda propia Coord: `sonda_reproduccion_fase6_bruto_2026-12-10.json`, 08:19:40Z (relay 1.144, gossip 6.271, existencias por nombre, 16 punteros fase 5, 0 fase 6, `_replica_coord_last`/`canada_estado_serie` ausentes, `canada_anon` existe `updated_at` 2026-10-16).
- Drive L7: GWS CLI, `retrieved_at` 08:20:33Z; bruto `sonda_l7_fase6_bruto_2026-12-10.json` (232 hijos; corpus en `rescate_corpus_20261208/restauracion_corpus_limpio_20261208.json`, md5 verificado; 0 segundos ejemplares en 12 subcarpetas).
- GitHub API pública ~08:30Z: MIU HEAD `22aaf6e8` 02:58:02Z; miu-ecosistema HEAD `f52be01d` 08:00:36Z; `.github/workflows/` de ambos repos sin los 5 YAML.
- Paquete YAML: sha256 locales 08:18Z, idénticos a fase 5 §7.
- Citado de fase 5: informe de cierre §7/§11, lista de decisiones A-1/D-1/D-2/G-2; `canada_anon` verificado como JWT en fase 3 (`actualizacion_inventario_fase3_2026-12-09.md:25`).
- Citado del frente A (fase 6, `organo_corazon_circulacion.md`): job 10 2.ª corrida 06:30Z ok; job 6 tick 07:50Z; Canada 503 (req 9995); corpus-sync 4 filas/24 h; relay 1.144 y gossip 6.256 a las ~07:52Z.
- NO SÉ declarados: autor de las 2 claves nuevas (BrightData/Steel); si `statement_timeout` sigue en 120.000 ms hoy (no re-medido); estado actual de HF `miu-corpus-clean` (no verificado hoy); si existe un plan de rehidratación de Coord (no buscado fuera de fase 5); conteo exacto de archivos fase 5 en GitHub MIU hoy (HEAD sin mover desde el cierre, no recontado).

ρ(x) > 0. Zvvvvv.
