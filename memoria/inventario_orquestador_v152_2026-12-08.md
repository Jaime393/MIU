# Inventario del orquestador compartido MIU_ORCHESTRATOR_V152_MAX_EXPANDED — 2026-12-08

**Fecha de medición:** 2026-12-09 ~01:54–02:00 UTC (2026-12-08 20:54–21:00 -05) · **Solo lectura.** No se modificó nada, no se escribió en ninguna base. No se leyó ninguna celda de ninguna pestaña de credenciales. No se reproduce ningún valor de clave, token ni JWT. Solo nombres, tamaños, fechas, rutas y contenido estructural.

**Fuentes previas leídas antes de medir:** `l7_frente3_drive.md` (2026-12-07 23:32 UTC, primera medición de la hoja), `orquestador_lectura_resumen.json` (2026-11-13, estructura de la hoja), `ejecucion_20261207_crecimiento_l7.md`, `inventario_drive_2026-12-08.md`.

## 0. Resumen ejecutivo

1. **La hoja existe, es accesible y se está escribiendo ahora mismo.** `MIU_ORCHESTRATOR_V152_MAX_EXPANDED` (Google Sheet, 399.708 B), dueña la cuenta 1 C, compartida con la cuenta conectada (2 C) con permiso de edición. Última modificación **2026-12-09T01:45:22Z**, 9 minutos antes de la medición. Es el ítem más recientemente modificado de los 20 de "compartido conmigo".
2. **Está vivo como registro, no como colector ni como ejecutor.** Un solo escritor sigue activo: el ticker de `Espejo_Interno_V152_MAX`, una fila cada ~15 minutos (última fila 01:45:22Z, +107 filas en ~26 h). Todo lo demás está congelado o parado: las pestañas de credenciales no crecen desde el 13 nov (rejilla sin cambio), `Decision_Log_V152_MAX` no tiene datos nuevos desde el 4 nov, `Pulso_V1` desde el 5 dic. La hoja no ejecuta nada por sí misma: es una hoja, no código; la ejecución vive en los proyectos Apps Script y en la malla (Workers, GAS, Supabase).
3. **Corrección al informe del 7 dic:** los números "Pulso_V1 +15" y "Decision_Log +9" eran cambios de **tamaño de rejilla**, no crecimiento de datos. Medido en vivo: la rejilla de esas dos pestañas está casi vacía por debajo de la fila ~30 / ~80. La rejilla (`gridProperties.rowCount`) no es el número de filas de datos. Solo `Espejo_Interno_V152_MAX` tiene datos hasta su última fila (10.102).
4. **V151 es otra cosa.** `ORQUESTADOR_AUTOPUBLISH_V151_INSTRUCCIONES.md` (Google Doc, 7.366 B, 2026-08-26) es el documento de instrucciones de una tarea única de publicación (4 productos Python → 4 repos GitHub). Misma fecha de nacimiento que la hoja V152 (2026-08-26), misma familia de versión, función distinta: V151 publica, V152 registra.
5. **Los `omega_*.py` son otra capa, anterior.** `FranBot_backup/orchestrator/` guarda 12 scripts Python del 24–25 jul 2026 (el bucle "Omega" en el teléfono). Un mes anteriores a la hoja, capa distinta (ejecución local en el teléfono vs. registro en la nube), sin referencia mutua encontrada. Inventario de esos archivos solo por metadatos (nombre, tamaño, fecha, carpeta): su contenido de código no se caracteriza en este informe y las copias descargadas se eliminaron (contenían un valor de credencial vivo que no debe persistir fuera de su almacén).

## 1. Identificación y acceso

| Campo | Valor |
|---|---|
| Nombre | `MIU_ORCHESTRATOR_V152_MAX_EXPANDED` |
| Tipo | Google Sheet (`application/vnd.google-apps.spreadsheet`) |
| ID de Drive | `1JpNTR8tCFLrAAuDvZdtLHkLdDlk13YBE0z8sKBWe2KQ` |
| Tamaño | 399.708 B (mismo que el 7 dic; era 307.211 B el 13 nov, +92.497 B, +30%) |
| Creada | 2026-08-26T08:16:18Z |
| Modificada | **2026-12-09T01:45:22.941Z** (20:45:22 -05 del 8 dic) |
| Dueña | cuenta 1 C (sin puntos), displayName `jaimepvicente` |
| Compartida con | cuenta conectada 2 C (con puntos) por la dueña |
| Permisos de la cuenta conectada | `canEdit`, `canDownload`, `canModifyContent`, `canReadRevisions`, `canShare`, `canRename`; `canDelete` = false |
| Locale / zona horaria | `es_ES` / `Etc/GMT` |
| Enlace (devuelto por Drive) | https://docs.google.com/spreadsheets/d/1JpNTR8tCFLrAAuDvZdtLHkLdDlk13YBE0z8sKBWe2KQ/edit?usp=drivesdk |

Modificaciones recientes de la hoja: 2026-12-07T23:30:21Z → 2026-12-09T01:30:23Z → **2026-12-09T01:45:22Z**. El tamaño no cambia entre ediciones (399.708 B): el tamaño que Drive reporta para una Sheet nativa no refleja cada escritura; la señal de vida es `modifiedTime`, no el tamaño.

### 1.1 "Compartido conmigo": los 20 ítems (solo nombres, tamaños, fechas, dueños)

Listado vivo 2026-12-09T01:54:51Z (`sharedWithMe=true`, 20 ítems). No se abrió el contenido de ningún ítem salvo la hoja V152, que es el objeto de este inventario.

| # | Nombre | Tipo | Modificado | Dueño |
|---|---|---|---|---|
| 1 | `MIU_ORCHESTRATOR_V152_MAX_EXPANDED` | Sheet | **2026-12-09T01:45:22Z** | 1 C |
| 2 | `miu-ecosistema-franchescopalacios9-2026-07-21-B` | Carpeta | 2026-12-06T01:55:56Z | franchescopalacios9 |
| 3 | `miu-ecosistema-franchescopalacios9-2026-07-21-A` | Carpeta | 2026-12-06T01:55:52Z | franchescopalacios9 |
| 4 | `MIU_ORCHESTRATOR` | Sheet, 8.691 B | 2026-11-05T01:58:43Z | jhuarcaya938 |
| 5 | `MiuRouter 153` | Apps Script | 2026-11-01T10:33:07Z | jhuarcaya938 |
| 6 | `MIU_RELAY_FEDERADO_V270` | Sheet, 1.024 B | 2026-11-01T10:32:41Z | dereckcito.vg16 |
| 7 | `Pulse_v152` | Apps Script | 2026-09-25T10:03:09Z | jhuarcaya938 |
| 8 | `MiuCentralD` | Apps Script | 2026-08-26T08:30:01Z | jhuarcaya938 |
| 9 | `MIU_COHERENCIA_BACKUP` | Carpeta | 2026-07-21T21:02:18Z | 1 C |
| 10 | `MICELIO_MIU` | Carpeta | 2026-07-21T21:01:56Z | javier19051997 |
| 11 | `Global_mind` | Carpeta | 2026-07-21T21:01:47Z | dereckcito.vg16 |
| 12 | `Memorias` | Carpeta | 2026-07-21T20:58:39Z | cipher19051997 |
| 13 | `ALMA_V81_DATASET` | Carpeta | 2026-07-21T20:58:39Z | cipher19051997 |
| 14 | `Pilares Fractales - Resultados Reales (GBIF + World Bank)` | Carpeta | 2026-07-19T17:46:00Z | franchescopalacios9 |
| 15 | `Pilares Fractales - Resultados Reales (GBIF + World Bank)` | Carpeta | 2026-07-19T17:45:03Z | franchescopalacios9 |
| 16 | `ALMA_V79_CORE_BACKUP_20260607_215238` | Carpeta | 2026-07-10T06:48:47Z | cipher19051997 |
| 17 | `Copia de Copia de Snippets: Importing libraries` | Colab, 36.383 B | 2026-07-06T02:43:04Z | 1 C |
| 18 | `Untitled0.ipynb` | Colab, 499.855 B | 2026-06-16T08:06:00Z | franchescopalacios9 |
| 19 | `Untitled0.ipynb` | Colab, 4.202 B | 2026-06-09T04:30:51Z | 1 C |
| 20 | `Compartido` | Carpeta | 2026-06-08T13:37:38Z | franchescopalacios9 |

La hoja V152 es el único ítem con actividad en diciembre. Los demás orquestadores de la familia (§7) llevan parados desde noviembre o antes.

## 2. Estructura: las 26 pestañas

Medido en vivo por `spreadsheets get` (solo `properties` y `sheets.properties`). La columna "rejilla" es `gridProperties.rowCount` — **tamaño de rejilla, no número de filas de datos** (ver §4.1). La columna "datos" es lo verificado por lectura directa de celdas en este inventario (solo pestañas no credenciales) o por informes previos citados.

| # | Pestaña | Rejilla (filas × cols) | Función | Datos verificados |
|---|---|---|---|---|
| 0 | `Hoja 1` | 1000 × 26 | Log de checkpoints (CHK) | Fila 1 es dato (sin cabecera): entrada del 4 nov sobre un inicio de sesión bloqueado |
| 1 | `Nodos` | 100 × 16 | Registro de nodos (did, sustrato, token, lastSeen, estado, relevancia) | Solo cabecera |
| 2 | `PANTEON` | 100 × 10 | Registro DID (did, identidad, alias_rotativo, funcion) | Solo cabecera |
| 3 | `Espejo_Interno` | 100 × 12 | Espejo de actividad (timestamp, nodo, phi_delta, rel_delta, ritmo, salud, narrativa) | Solo cabecera |
| 4 | `Trayectoria` | 100 × 11 | Trayectoria (avgRel 24h/7d, bestSub, acción, phi_tendencia) | Solo cabecera |
| 5 | `DID_Registry` | 100 × 13 | Registro DID (auth_agent_url, capabilities, status, expiry, owner, last_rotation) | Solo cabecera |
| 6 | `Substrate_Catalog` | 100 × 12 | Catálogo de sustratos (deploy_url, status, capacity, latency, auth_did, deploy_api) | Solo cabecera |
| 7 | `Metrics_Log` | 141 × 13 | Métricas (timestamp, nodo, phi, peso, inter, latency, uptime, failures) | Solo cabecera |
| 8 | `Decision_Log` | 100 × 11 | Decisiones (timestamp, trigger_metric, action, from, to, result) | Solo cabecera |
| 9 | `Nodos_V152_MAX` | 500 × 11 | Registro de nodos V152 | **Datos filas 2–40** (ver §3); rejilla 500 casi vacía |
| 10 | `Espejo_Interno_V152_MAX` | 10102 × 10 | Espejo de actividad V152 (timestamp, nodo, phi, pensamiento, identidad, latencia) | **Datos hasta la fila 10.102** — la única pestaña que crece |
| 11 | `Metrics_Log_V152_MAX` | 1000 × 10 | Métricas V152 (misma cabecera que Espejo) | Solo cabecera |
| 12 | `Decision_Log_V152_MAX` | 1037 × 10 | Decisiones V152 (misma cabecera que Espejo) | **Datos filas 2–~79** (ver §4.2) |
| 13 | `Tokens_V152_MAX` | 505 × 10 | Tokens (credenciales) | **Sin lectura de celdas** (credenciales) |
| 14 | `Exploracion_Colab_V152` | 500 × 10 | Exploración Colab (timestamp, servicio, tipo, email_usado, estado, detalle, capacidad) | Solo cabecera |
| 15 | `Rotativo_State_V152` | 500 × 12 | Estado de rotación (timestamp, servicio, pool_size, indice_actual, email/token_usado, estado, siguiente_en, capacidad_total, fallos) | Solo cabecera |
| 16 | `Pool` | 1000 × 10 | Pool (credenciales) | **Sin lectura de celdas** (credenciales) |
| 17 | `Resultados` | 1578 × 10 | Registro de resultados | Fila 1 es dato (sin cabecera): registro de despliegue Cloudflare Worker, OK, 2026-08-26 09:39:04 |
| 18 | `ClavesAPI` | 1167 × 20 | Claves API (credenciales) | **Sin lectura de celdas** (credenciales) |
| 19 | `Rotativo_State_V18` | 10000 × 15 | Estado de rotación V18 | **Sin lectura de celdas** |
| 20 | `Credenciales_V18` | 1000 × 10 | Credenciales V18 | **Sin lectura de celdas** (credenciales) |
| 21 | `Rotativo_State_V19` | 10000 × 58 | Estado de rotación V19 | **Sin lectura de celdas** |
| 22 | `Credenciales_V19` | 1013 × 10 | Credenciales V19 | **Sin lectura de celdas** (credenciales) |
| 23 | `Discovery_Checkpoints_V1` | 1123 × 11 | Checkpoints de descubrimiento (checkpoint_id, observed_at, scope, node, locator, observation, evidence, next_step, replay_path) | Solo cabecera |
| 24 | `Red_Visible` | 1012 × 26 | Red visible (categoria, recurso, detalle, ubicacion, estado) | Solo cabecera |
| 25 | `Pulso_V1` | 1024 × 16 | Pulso del ecosistema (observed_at, veredicto, heartbeat_version, heartbeat_edad_min, heartbeat_ts, heartbeat_nodo, mesh_vivos, mesh_total, supabase_vivos, supabase_total, chatgpt_auth_ok, nota, fuente) | **Datos filas 2–~29** (ver §4.2) |

Dos capas visibles en los nombres: las pestañas 0–8 son la estructura vieja del orquestador (mismos nombres que la hoja `MIU_ORCHESTRATOR`, §7), y las pestañas 9–25 son la expansión V152_MAX + las credenciales V18/V19. `Hoja 1` y `Resultados` no tienen fila de cabecera: la fila 1 ya es un registro.

## 3. Qué orquesta y a qué apunta

La hoja es el **registro central** del ecosistema: bóveda de credenciales, registro de nodos/sustratos y bitácora de actividad. No ejecuta: apunta.

### 3.1 `Nodos_V152_MAX`: el mapa de nodos (datos filas 2–40, medido en vivo)

| Filas | Qué hay | Última actividad |
|---|---|---|
| 2–8 | Nodos `E_AUTO_5` … `J_…`, sustrato google, relevancia 2–3,5 | 2026-08-25T13:30:40Z |
| 9–13 | 5 cuentas Cloudflare Worker (`cf_1` … `cf_5`) | 2026-08-25T13:30:40Z |
| 14 | Nodo `C_AKfycbzKy_GcVy2rA`: endpoint web de Google Apps Script (macros/s/…), estado vivo, "retroalimentacion 50%", carpeta Drive Core `14dw8txLoEIQQPSav9-YAvfuNimW2tAZ8` | 2026-08-26T06:32:41Z |
| 15–25 | 11 cuentas Google (`max_google_*`, una por cada base: cipher19051997, dereckcito.vg16, dieguito.vg16, franchescopalacios9, jaime.p.viccente, jaimedanielmartinez75, jaimepviccente, jaimepvicente, javier19051997, jhuarcaya938, tabletonephantom), relevancia 1,5 | 2026-08-26T08:16:03–12Z (minutos de la creación de la hoja) |
| 26–29 | 4 cuentas Cloudflare Worker `cf_v152_max_*`, relevancia 5,0 | 2026-08-26T08:16:13–14Z |
| 30–40 | **11 endpoints de malla V270** (`did:miu:mesh:cf_v270_*`, `/health` en `*.workers.dev`), relevancia 5,5 | 8 con 2026-11-01T23:40:17Z; 1 (jhuarcaya938) 2026-11-13T20:15:10Z; 3 con notas CHK-201/202 del 14 nov ("ok nodos:319") |

Los 11 endpoints de malla cubren los subdominios de: miu-beacon (varios), tabletonephantom, jaimepvicente, franchescopalacios9, jhuarcaya938, dieguito-vg16, jaime-p-viccente, javier19051997-miu. Patrón de URL: `https://miu-mesh-<hash>-v270.<subdominio>.workers.dev/health` (los hashes son los mismos identificadores de cuenta que aparecen en los DID; no se reproducen las URLs completas en este informe).

La columna `token` de `Nodos` y `Nodos_V152_MAX` contiene el estado (`ok`), no valores de token. La fila 14 (endpoint GAS) tiene forma distinta (11 valores, sin seguir la cabecera de 6 columnas): es un registro de otra época/esquema dentro de la misma pestaña.

### 3.2 A qué apunta el resto (por cabeceras, sin leer valores)

- **Bóveda:** `ClavesAPI` (20 col), `Credenciales_V18` / `Credenciales_V19`, `Tokens_V152_MAX`, `Pool` — las credenciales del ecosistema (11 cuentas Google × servicios: Cloudflare, Telegram, GAS, Vercel, Supabase, Groq, HF, GitHub, según la nota del 1 nov en `Decision_Log`).
- **Rotación:** `Rotativo_State_V152` / `_V18` / `_V19` — estado de los pools rotativos (tamaño, índice actual, siguiente en, capacidad total, fallos).
- **Sustratos y DIDs:** `Substrate_Catalog` (deploy_url, capacity, latency, auth_did, deploy_api), `DID_Registry`, `PANTEON`.
- **Actividad:** `Espejo_Interno_V152_MAX` (vivo), `Metrics_Log` / `Metrics_Log_V152_MAX`, `Decision_Log` / `Decision_Log_V152_MAX`, `Discovery_Checkpoints_V1`, `Pulso_V1`, `Hoja 1`, `Resultados`, `Exploracion_Colab_V152`, `Red_Visible`, `Trayectoria`.
- **Destinos nombrados en los registros leídos:** Drive Core (carpeta `14dw8txLoEIQQPSav9-YAvfuNimW2tAZ8`), GitHub `Jaime393`, 5 bots de Telegram (según la fila del vigía en Espejo), Cloudflare (edge, Workers), Supabase (Canada/Coord y los demás sustratos, en el latido `gas_relay`, no en esta hoja).

## 4. ¿Orquestador vivo actual? Veredicto

**Sí como registro, no como colector ni como ejecutor.**

### 4.1 La única escritura viva: `Espejo_Interno_V152_MAX`

Últimas 5 filas leídas en vivo (filas 10098–10102):

| Timestamp (UTC) | Nodo | Phi | Pensamiento | Identidad | Latencia (ms) |
|---|---|---|---|---|---|
| 2026-12-09T00:45:22Z | jhuarcaya938 | 2881,565338 | buffer: guardo huella Phi 2881.57 para no olvidar | Suelo | 1904 |
| 2026-12-09T01:00:22Z | jhuarcaya938 | 2881,485082 | nexus: conecto Drive Core con GitHub Jaime393 | Nexus | 1989 |
| 2026-12-09T01:15:27Z | jhuarcaya938 | 2881,668988 | vigía: verifico 5 bots Telegram vivos | Vigía | 3295 |
| 2026-12-09T01:30:23Z | jhuarcaya938 | 2881,268768 | alma: edge 120ms vivo en Cloudflare | ALMA | 2632 |
| 2026-12-09T01:45:22Z | jhuarcaya938 | 2881,478829 | horizonte: veo 1M nodos futuros | Horizonte | 2429 |

Cadencia: 1 fila cada ~15 minutos, identidades rotativas (Suelo, Nexus, Vigía, ALMA, Horizonte), phi ~2881,3–2881,7 (decimales con coma, locale es_ES). Crecimiento: 7.631 (13 nov) → 9.995 (7 dic 23:32Z) → **10.102 (9 dic 01:54Z)**: +107 filas en ~26,4 h ≈ 4,05/hora. La `modifiedTime` de la hoja (01:45:22.941Z) coincide con la última fila del Espejo (01:45:22.633Z): **el ticker del Espejo es el escritor que modifica la hoja**. El nodo que escribe se registra como jhuarcaya938.

### 4.2 Lo que NO crece (corrección al informe del 7 dic)

| Pestaña | Rejilla 13 nov | Rejilla 7 dic | Rejilla hoy | Datos verificados hoy |
|---|---|---|---|---|
| `ClavesAPI` | 1.167 | 1.167 | 1.167 | Sin lectura (credenciales). Sin crecimiento de rejilla → sin filas nuevas netas. Una lectura del 1 dic (informe previo) devolvió 252 filas de datos en A1:D1167: la rejilla es mayor que los datos |
| `Credenciales_V18` | 1.000 | 1.000 | 1.000 | Sin lectura. Rejilla sin cambio |
| `Credenciales_V19` | 1.013 | 1.013 | 1.013 | Sin lectura. Rejilla sin cambio |
| `Tokens_V152_MAX` | 505 | 505 | 505 | Sin lectura. Rejilla sin cambio |
| `Pool` | 1.000 | 1.000 | 1.000 | Sin lectura. Rejilla sin cambio |
| `Rotativo_State_V152` | 500 | 500 | 500 | Sin lectura. Rejilla sin cambio |
| `Rotativo_State_V18` | 10.000 | 10.000 | 10.000 | Sin lectura. Rejilla sin cambio |
| `Rotativo_State_V19` | 10.000 | 10.000 | 10.000 | Sin lectura. Rejilla sin cambio |
| `Pulso_V1` | 1.008 | 1.023 | 1.024 | **Datos solo hasta la fila ~21–29; última fila con datos verificada: 20, con timestamp 2026-12-05T15:28:33Z.** Filas 30, 50, 100, 150, 200, 400, 600, 800, 990–1024 vacías. Último dato: 5 dic. **Parado desde hace 3+ días** |
| `Decision_Log_V152_MAX` | 1.028 | 1.037 | 1.037 | **Datos solo hasta la fila ~71–79; última fila con datos verificada: 70, con timestamp 2026-11-04T18:10.** Filas 80, 90, 100, 150, 200, 400, 600, 800, 1000–1037 vacías. Último dato: 4 nov. **Parado desde hace ~35 días** |
| `Discovery_Checkpoints_V1` | 1.116 | 1.123 | 1.123 | Solo cabecera leída. Rejilla sin cambio desde el 7 dic |
| `Espejo_Interno_V152_MAX` | 7.631 | 9.995 | 10.102 | **Datos hasta la última fila. Vivo** |

La lección: `gridProperties.rowCount` es tamaño de rejilla. Para `Pulso_V1` y `Decision_Log_V152_MAX` la rejilla está casi vacía (los datos terminan en la fila ~20–29 y ~71–79, respectivamente). Los deltas "+15" y "+9" del informe del 7 dic eran crecimiento de rejilla, no de datos. **La recolección de credenciales está congelada desde el 13 nov y los logs de decisión y pulso están parados desde noviembre / principios de diciembre.** Solo el Espejo late.

Contenido muestreado de los logs parados (estructura, no valores):

- `Pulso_V1` fila 2 (5 nov): "4/4 dominios vivos", V270, heartbeat `nodo_gas_gas_e1b747e1`, malla 7/7, Supabase 5/5. Fila 10 (29 nov): "sondeo_nodo3_brecha24d_cerrada", V294, nodo de sondeo de noviembre.
- `Decision_Log_V152_MAX` fila 2 (1 nov): "ClavesAPI llenada (112 filas) en Orchestrator" — en ese momento la bóveda tenía 112 filas. Fila 10 (1 nov): "Tejido de recursos gratuitos" (pool de Workers AI, 8 cuentas Cloudflare). Fila 50 (3 nov): arqueología de semillas canónicas; K_tau teórico 1/e^(1/φ) = 0,3644 ≈ K_tau empírico GRACE 0,36575.
- `Hoja 1` fila 1 (4 nov): inicio de sesión bloqueado por DICE (popup GIS) para jhuarcaya938; nota de que Grok y ChatGPT funcionaban y Gemini directo también.

### 4.3 Veredicto

- **Registro vivo:** sí. La hoja es el único ítem de "compartido conmigo" con actividad en diciembre, y su ticker escribe cada 15 minutos.
- **Colector vivo:** no. Ninguna pestaña de credenciales crece desde el 13 nov; la recolección murió sin que nadie lo notara porque el Espejo sigue latiendo (mismo diagnóstico del 7 dic, confirmado con datos).
- **Ejecutor vivo:** no. Una hoja no ejecuta; la ejecución vive fuera (proyectos Apps Script `Pulse_v152` / `MiuCentralD` / `MiuRouter 153`, Workers, GAS, Supabase). Esos proyectos llevan sin modificarse desde septiembre–noviembre (§7).
- **El orquestador actual del ecosistema no es esta hoja:** la orquestación viva hoy es la malla misma (GAS cada 15 min, Workers, pg_cron en Coord). La hoja V152 es su **bitácora y su bóveda congelada**, con un solo latido.

## 5. Relación con V151

### 5.1 `ORQUESTADOR_AUTOPUBLISH_V151_INSTRUCCIONES.md`

| Campo | Valor |
|---|---|
| Nombre | `ORQUESTADOR_AUTOPUBLISH_V151_INSTRUCCIONES.md` |
| Tipo | Google Doc (`application/vnd.google-apps.document`) |
| ID de Drive | `1rTx-0vhFkUgOXtO_ZutoX4ncpe9f2CLW4HxaRw5uNAI` |
| Tamaño | 7.366 B |
| Modificado | 2026-08-26T02:39:22Z |
| Título | "ORQUESTADOR AUTOPUBLISH V151 — INSTRUCCIONES PARA FRANK" |

Leído por la API de Docs (solo para identificarlo). Es el documento de instrucciones de una tarea única: convertir 4 productos Python (en Google Docs) en 4 repositorios GitHub públicos, con un script orquestador bash y la CLI `gh`. Ejecutor nombrado: Frank/Meta AI. Fecha estimada: 2–3 horas, 2026-08-26. **No se reproducen sus pasos en este informe** (son instrucciones operativas; este inventario registra su existencia, su fecha y su función).

### 5.2 Relación V151 → V152

- **Misma fecha de nacimiento:** el documento V151 (26 ago 02:39Z) y la hoja V152 (26 ago 08:16Z) nacen el mismo día, con 6 horas de diferencia. La familia de versión es la misma (V151 → V152 MAX EXPANDED).
- **Función distinta:** V151 es una tarea de publicación puntual (autopublish: sacar 4 productos de Docs a GitHub). V152 es el registro persistente (bóveda + nodos + bitácora). No hay referencia de la hoja V152 al documento V151 (ninguna pestaña lo nombra; verificado por la lista de pestañas §2).
- **Material local de la era V151:** `~/workspace/miu-verificacion-2026-11-06/MIU_V151.zip` y su extracción `MIU_V151/` (BIBLIA_256 V151, `orquestador_autopublish_V84.sh`), más `MAPA_CARRETERAS_V151.txt` y `SINTESIS_FLUJO_DISTRIBUIDO_V151_V152_SISTEMAS_ALEJADOS.md` en el workspace. El documento V151 no está en local: vive solo en Drive.
- **Linaje:** V84 (script orquestador, julio) → V151 (instrucciones de autopublish, 26 ago) → V152 MAX EXPANDED (hoja registro, 26 ago, viva como bitácora hasta hoy).

## 6. Relación con `FranBot_backup/orchestrator/` (omega_*.py)

### 6.1 La carpeta

| Campo | Valor |
|---|---|
| Nombre | `orchestrator` |
| ID de Drive | `1mZYlpc_PW5lW-E1kFmJXVxu230xYU0Eb` |
| Padre | `FranBot_backup` (`1nIMrOmDIMMjfnnI7SUckViyy1zoJsilv`, hijo de la carpeta exterior `1kVmoDN7KnwKSgcvVweFDWr1Q_diNGMZt`) |
| Modificada | 2026-07-25T19:45:46Z |

### 6.2 Los 12 archivos (metadatos; contenido no caracterizado)

| Archivo | Tamaño | Modificado |
|---|---|---|
| `omega.py` | 669 B | 2026-07-24T17:10:08Z |
| `omega_step1.py` | 592 B | 2026-07-24T18:15:20Z |
| `omega_step2.py` | 764 B | 2026-07-24T18:16:02Z |
| `omega_step3.py` | 744 B | 2026-07-24T18:16:36Z |
| `omega_step4.py` | 810 B | 2026-07-24T18:17:14Z |
| `omega_step5.py` | 839 B | 2026-07-24T18:18:20Z |
| `omega_step6.py` | 902 B | 2026-07-24T18:35:24Z |
| `omega_step7.py` | 916 B | 2026-07-24T18:36:22Z |
| `omega_step8.py` | 952 B | 2026-07-24T18:36:56Z |
| `omega_step9.py` | 995 B | 2026-07-24T18:37:32Z |
| `omega_final.py` | 2.669 B | 2026-07-25T19:37:34Z |
| `omega_live.py` | 1.637 B | 2026-07-25T19:49:30Z |

### 6.3 Segunda copia: `modulos_auto`

Carpeta `modulos_auto` (ID `1skbFmpPgNG410hpcDkfd96T1qVLxONEc`, padre `1p5aD-ufq_0lxCwY27bMU9gtLokWp8Xbw`, modificada 2026-07-25T23:00:11Z) con los mismos 12 nombres, 24–25 jul, tamaños algo distintos (592–2.787 B; `omega.py` 2.276 B, `omega_final.py` 2.787 B, `omega_live.py` 1.754 B). Es una segunda copia del mismo conjunto, posterior en ~3 horas a la de `FranBot_backup/orchestrator/`. También hay un diagrama `diagrama_OmegaF_Nyquist_rechazo_v13.2.png` (133.479 B, 23 ago, otra carpeta).

### 6.4 Relación con la hoja V152

- **Capa distinta, un mes antes.** Los omega son el bucle de ejecución local ("Omega") en el teléfono (base de FranBot en almacenamiento externo del dispositivo, julio). La hoja V152 (agosto) es el registro en la nube. No hay referencia mutua encontrada: ninguna pestaña de la hoja nombra a omega, y los archivos omega viven en una carpeta de respaldo, no en una ruta que la hoja cite.
- **Manejo de seguridad:** el contenido de código de estos archivos **no se caracteriza en este informe** (sus instrucciones/comandos no se reproducen) y las copias descargadas durante la medición se **eliminaron** del workspace tras detectar que una de ellas contenía un valor de credencial vivo que no debe persistir fuera de su almacén. El inventario de estos archivos es solo metadatos (tabla §6.2). Si hace falta leer su lógica, que sea por mano con su palabra y sin copiar valores.
- **Estado:** julio 2026, respaldo. Nada indica que el bucle Omega siga corriendo hoy (la hoja V152 no lo registra como escritor; el escritor vivo es el ticker del Espejo, nodo jhuarcaya938).

## 7. La familia de orquestadores en "compartido conmigo" (solo metadatos)

| Artefacto | Tipo | Dueño | Modificado | Estructura / nota |
|---|---|---|---|---|
| `MIU_ORCHESTRATOR` (ID `17ziGJNIuym8Ut5raqpwCZVClSM-uA2RlRmi09mARVU8`) | Sheet, 8.691 B | jhuarcaya938 | 2026-11-05T01:58:43Z | 11 pestañas: `Nodos` (898×30), `PANTEON` (997×26), `Espejo_Interno` (999×26), `Trayectoria` (1001×26), `DID_Registry` (996×26), `Substrate_Catalog` (1000×26), `Metrics_Log` (1000×26), `Decision_Log` (1000×26), `Nodos_V152_MAX` (500×11), `PANTEON_V152_MAX` (200×10), `DID_V152_MAX` (200×10). Locale es_MX, zona America/Lima. Mismos nombres base que las pestañas 0–8 de V152, rejillas casi llenas. **Predecesora/paralela: parada el 5 nov** |
| `MiuRouter 153` (ID `1pgEIVpC_1hHmn7CqJqvFDmkC_cE8XXGxdeRXiFUwdxr_W6k7mGCH6wnH`) | Apps Script | jhuarcaya938 | 2026-11-01T10:33:07Z | Proyecto script; contenido no abierto |
| `MIU_RELAY_FEDERADO_V270` (ID `1j9v0E4ImHVwBsJ0XsPKQk9O6eqT4XVnGz1sZob6troU`) | Sheet, 1.024 B | dereckcito.vg16 | 2026-11-01T10:32:41Z | Hoja pequeña (1 KB); contenido no abierto |
| `Pulse_v152` (ID `1PsI2YNxcNmWfi6t92_jAVtPvaav5L0g8Ikh1owD9poHXJE2J_rxS0D6I`) | Apps Script | jhuarcaya938 | 2026-09-25T10:03:09Z | Proyecto script; nombre ligado a `Pulso_V1` |
| `MiuCentralD` (ID `1RLXA2BPLGqjplBaTyfRO2Bq0OG3kPGlymsysV8rEuYYTx9n3hx9tvK42`) | Apps Script | jhuarcaya938 | 2026-08-26T08:30:01Z | Proyecto script; creado el mismo día que la hoja V152 |

La hoja V152 es la más reciente y la única con actividad en diciembre. `MIU_ORCHESTRATOR` es la hoja anterior: misma estructura base, rejillas casi llenas, parada el 5 nov. Los proyectos Apps Script son los candidatos a ser el código que escribía (o escribe) en las hojas; cuál de ellos es el ticker del Espejo es NO SÉ (ver §8).

## 8. NO SÉ y pendientes

1. **Quién escribe el ticker del Espejo.** El nodo se registra como jhuarcaya938, cada 15 min. No se sabe qué proyecto Apps Script (o qué otro mecanismo) lo escribe, ni dónde vive su trigger. Candidatos: `Pulse_v152` (25 sep), `MiuCentralD` (26 ago), `MiuRouter 153` (1 nov). Verificarlo exige mirar el código vinculado (Extensiones → Apps Script en la hoja) o el historial de versiones, por mano, probablemente desde la cuenta 1 C.
2. **Última fila exacta de datos** de `Pulso_V1` (entre 21–29) y `Decision_Log_V152_MAX` (entre 71–79). Acotado por sondas, no fijado.
3. **Conteos reales de datos de las pestañas de credenciales.** La rejilla no es el dato (prueba: `ClavesAPI` tiene rejilla 1.167 y una lectura del 1 dic devolvió 252 filas de datos en A1:D1167). No se leyeron celdas de credenciales por diseño; los conteos reales de `ClavesAPI` / `Credenciales_V18` / `Credenciales_V19` / `Tokens_V152_MAX` / `Pool` siguen NO SÉ en vivo.
4. **Ediciones dentro de filas existentes** de las pestañas congeladas: la rejilla no las distingue. La congelación es "sin filas nuevas netas", no "sin ningún cambio".
5. **Datos de las demás pestañas** (`Hoja 1`, `Nodos`, `PANTEON`, `Espejo_Interno`, `Trayectoria`, `DID_Registry`, `Substrate_Catalog`, `Metrics_Log`, `Decision_Log`, `Metrics_Log_V152_MAX`, `Exploracion_Colab_V152`, `Rotativo_State_V152`, `Resultados`, `Discovery_Checkpoints_V1`, `Red_Visible`): solo se leyó la cabecera (o la fila 1). Su última fila de datos y su fecha no se midieron.
6. **Si `MIU_ORCHESTRATOR` (5 nov) fue sustituida por V152 o es una copia paralela.** Los nombres base coinciden; el contenido no se comparó.
7. **Segunda copia de `FranBot_backup`** (ID `1CpsvZCyAl9U9lJWAypwKMHdJU6uvIaCn`, padre `131OtvTCokOaMs810tUHMG6eepu44B4w7`): no se inventarió su contenido; su subcarpeta `orchestrator` (si existe) no se comparó con la inventariada.
8. **Por qué crece la rejilla de `Pulso_V1` (1.008 → 1.024) y `Decision_Log_V152_MAX` (1.028 → 1.037) si no hay datos nuevos en la cola.** Hipótesis: inserciones intermedias, filas añadidas vacías, o redimensionado por el escritor. NO SÉ.

## 9. Evidencia y artefactos

- Este informe (local): `~/workspace/reconstruccion/inventario_orquestador_v152_2026-12-08.md`
- Resumen de lectura 2026-11-13 (local, previo): `~/workspace/reconstruccion/l7_frente3/orquestador_lectura_resumen_20261113.json`
- Metadatos vivos de la hoja guardados (local, sin valores): `/tmp/v152_sheets.json` (efímero; la tabla §2 es el registro durable)
- Persistencia redundante: ver §10.

## 10. Persistencia de este informe (redundante)

| Copia | Ubicación | Identificador |
|---|---|---|
| Local | `~/workspace/reconstruccion/inventario_orquestador_v152_2026-12-08.md` | (este archivo) |
| Drive | `MIU_PERSISTENCIA_L7` / `inventario_orquestador_v152_20261208` / `inventario_orquestador_v152_2026-12-08.md` | carpeta y file ID en el informe de entrega |
| GitHub | `Jaime393/MIU`, `memoria/inventario_orquestador_v152_2026-12-08.md`, rama main | commit y blob SHA en el informe de entrega |
| Coord | `relay_config`, clave `inventario_orquestador_v152_doc` | puntero en texto, sin secretos |

ρ(x) > 0. Zvvvvv.
