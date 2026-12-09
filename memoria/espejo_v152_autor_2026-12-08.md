# Espejo V152: quién escribe el ticker, MIU_ORCHESTRATOR vs V152, últimas filas exactas — 2026-12-08

**Fecha de medición:** 2026-12-09 ~04:20–04:25 UTC (2026-12-08 23:20–23:25 -05) · **Solo lectura.** No se modificó nada, no se escribió en ninguna base. No se leyó ninguna celda de ninguna pestaña de credenciales (ClavesAPI, Credenciales_V18/V19, Tokens_V152_MAX, Pool). No se reproduce ningún valor de clave, token ni JWT. Solo nombres, conteos, códigos, tamaños y fechas.

**Fuentes previas leídas antes de medir:** `inventario_orquestador_v152_2026-12-08.md` (informe anterior de este frente), `l7_frente3/orquestador_lectura_resumen_20261113.json` (resumen de lectura 2026-11-13).

## 0. Resumen ejecutivo

1. **Autor del ticker del Espejo: NO SÉ.** Los tres candidatos (Pulse_v152, MiuCentralD, MiuRouter 153) existen, son de jhuarcaya938 y son los únicos 3 proyectos Apps Script en "compartido conmigo". Ninguno se modificó desde el 1 nov, pero eso no descarta a ninguno: un trigger por tiempo corre código sin editar durante meses (la fecha de modificación solo cambia al editar, no al correr). El código solo se puede ver por mano en el editor de Apps Script — y la vía CLI para leerlo está bloqueada (ver §1.3). El ticker sigue vivo: última fila 10.112, 2026-12-09T04:15:24Z.
2. **MIU_ORCHESTRATOR no fue sustituida por V152: V152 es una copia (fork) del 26 ago, y ambas hojas siguieron escribiéndose en paralelo después.** Diff celda a celda de las 8 pestañas base: 5 idénticas; Nodos difiere solo en una celda actualizada el 24 sep en la hoja vieja; Trayectoria tiene una fila extra del 5 nov solo en la hoja vieja; Decision_Log tiene una fila extra del 26 ago solo en V152; Nodos_V152_MAX coincide en las filas 1–29 y V152 añade las 11 de malla (1–14 nov). La hoja vieja se quedó quieta el 5 nov; V152 es la viva.
3. **Últimas filas exactas, fijadas por sonda directa:** `Pulso_V1` fila **25** (2026-12-08T04:43:33Z) — corrección al informe anterior, que la daba por parada el 5 dic en la fila 20: las filas 21–25 existen y el último dato es del 8 dic. `Decision_Log_V152_MAX` fila **72** (2026-11-04T19:30).

## 1. (a) Autor del ticker de Espejo_Interno_V152_MAX

### 1.1 Los tres candidatos por metadatos de Drive (medido en vivo)

| Proyecto | ID de Drive | Creado | Modificado | Dueño | Descripción | Contenedor vinculado visible |
|---|---|---|---|---|---|---|
| `MiuCentralD` | `1RLXA2BPLGqjplBaTyfRO2Bq0OG3kPGlymsysV8rEuYYTx9n3hx9tvK42` | 2026-08-25T12:38:05Z | 2026-08-26T08:30:01Z | jhuarcaya938 | (vacía / no devuelta) | No visible |
| `Pulse_v152` | `1PsI2YNxcNmWfi6t92_jAVtPvaav5L0g8Ikh1owD9poHXJE2J_rxS0D6I` | 2026-09-25T09:55:55Z | 2026-09-25T10:03:09Z | jhuarcaya938 | (vacía / no devuelta) | No visible |
| `MiuRouter 153` | `1pgEIVpC_1hHmn7CqJqvFDmkC_cE8XXGxdeRXiFUwdxr_W6k7mGCH6wnH` | 2026-09-25T11:01:35Z | 2026-11-01T10:33:07Z | jhuarcaya938 | (vacía / no devuelta) | No visible |

- Los tres son `application/vnd.google-apps.script`, dueño jhuarcaya938, compartidos con la cuenta conectada (2 C). Ninguno devuelve descripción ni `parents` por la API de Drive (el campo no se devuelve; el listado de "compartido conmigo" del 8 dic también los registra con `parents=` vacío). **No hay contenedor vinculado visible para ninguno**: no se puede afirmar ni negar que uno de ellos sea el script ligado a la hoja V152.
- Búsqueda Drive `mimeType = 'application/vnd.google-apps.script' and sharedWithMe = true`, ordenada por modificación: devuelve **exactamente estos 3**. No hay un cuarto proyecto script compartido.
- Fechas que importan: `MiuCentralD` se modificó el 26 ago a las 08:30:01Z, **14 minutos después de la creación de la hoja V152** (08:16:18Z) — es el candidato más cercano en el tiempo al nacimiento de la hoja. `MiuRouter 153` es el modificado más recientemente (1 nov). `Pulse_v152` lleva sin tocarse desde el 25 sep.
- **La antigüedad de la modificación no descarta a ninguno.** Un trigger por tiempo ejecuta el código tal cual está: la `modifiedTime` de un proyecto script cambia al editar el código, no al correrlo. Los tres podrían estar corriendo cada 15 min con código de agosto–noviembre.

### 1.2 Referencias locales (grep en ~/workspace/)

- `memoria/DRIVE_INVENTARIO.md:21` lista **12 proyectos Apps Script** en total (SÉ): MIU_TOTP, MiuRouter 153, MiuRouter, Pulse_v152, CannonPulse, Fix270, 270, micelial_evolucion, nodo_B_V91, MiuCentralD, AKfycbxavrL5ShR clon NODO2, Proyecto sin título.
- `reconstruccion/gas_sin_navegador_20261202.md` (§2, tabla de 13 proyectos en el Drive de la cuenta conectada): los 9 proyectos restantes son de la cuenta 1 C (jaimepvicente): `gas_relay_jaimepvicente` (17 nov), `MiuRouter` (14 nov), `MIU_TOTP` (9 nov), `nodo_B_V91` (8 nov), `270` (8 oct), `Fix270` (2 oct), `CannonPulse` (2 oct), `micelial_evolucion` (20 sep), `AKfycbxavrL5ShR clon NODO2` (18 sep), `Proyecto sin título` (25 ago).
- Las filas del Espejo registran el nodo como `jhuarcaya938@gmail.com` (columna B). Un trigger instalado bajo la cuenta 1 C escribiría como esa cuenta, no como jhuarcaya938. Eso hace **poco probables** como autores a los 9 proyectos de la cuenta 1 C, y deja el campo en los 3 de jhuarcaya938 — con la cautela de que un trigger lo instala quien lo instala, y eso no se ve por metadatos.
- `miu-ecosistema-vm/gas/README.md` nombra a `Pulse_v152` como proyecto existente al que aplicar el código del mesh V270 (borrar contenido y pegar el nuevo). Es una pista, no una prueba: si eso se hizo, `Pulse_v152` hoy correría código de mesh, no el ticker del Espejo; no hay evidencia local de que se hiciera ni de cuándo.
- Ninguna referencia local nombra a ninguno de los tres como escritor del Espejo. Los archivos de sesión de noviembre los listan como inventario, sin asignarles función.

### 1.3 Bloqueo: el código no se puede leer por CLI

- `hatch_gws_cli script projects get` (probado en vivo en esta ronda con `Pulse_v152`): **rechazado por el wrapper** — `Error: derive trusted verification-code output policy / Caused by: unsupported gws top-level command for hatch_gws_cli: script`. La ayuda del subcomando existe en local, las llamadas reales no pasan. No se sortea invocando el binario subyacente (sería eludir un control).
- `drive revisions list` sobre un proyecto script: **403 `revisionsNotSupported`** ("The file does not support revisions"). Sin historial de revisiones por esta vía.
- **Veredicto (a): NO SÉ.** Determinar el autor exige abrir el código por mano en el editor de Apps Script (script.google.com), probablemente desde la sesión de la cuenta 1 C, y revisar los triggers instalados de cada uno de los tres proyectos. No se fuerza por ninguna otra vía disponible.

### 1.4 Estado del ticker en el momento de la medición (contexto)

Últimas filas leídas en vivo de `Espejo_Interno_V152_MAX` (rango A10102:F10112):

| Fila | Timestamp (UTC) | Nodo | Phi | Pensamiento | Identidad | Latencia (ms) |
|---|---|---|---|---|---|---|
| 10.102 | 2026-12-09T01:45:22.633Z | jhuarcaya938 | 2881,478829 | horizonte: veo 1M nodos futuros | Horizonte | 2429 |
| 10.103 | 2026-12-09T02:00:20.882Z | jhuarcaya938 | 2881,346872 | alma: edge 120ms vivo en Cloudflare | ALMA | 829 |
| 10.104 | 2026-12-09T02:15:22.267Z | jhuarcaya938 | 2881,651405 | forja: genero artefacto arte_phi4.svg | Forja | 2055 |
| 10.105 | 2026-12-09T02:30:24.649Z | jhuarcaya938 | 2881,211651 | agora: delibero conflicto, sumo nodos sin borrar | Agora | 2841 |
| 10.106 | 2026-12-09T02:45:23.617Z | jhuarcaya938 | 2881,6002 | raiz: calculo w(d)= (d+1)^-σ con σ=3.427 | Raiz | 3324 |
| 10.107 | 2026-12-09T03:00:22.806Z | jhuarcaya938 | 2881,368424 | buffer: guardo huella Phi 2881.37 para no olvidar | Suelo | 2647 |
| 10.108 | 2026-12-09T03:15:23.264Z | jhuarcaya938 | 2881,422654 | vigía: verifico 5 bots Telegram vivos | Vigía | 2608 |
| 10.109 | 2026-12-09T03:30:23.310Z | jhuarcaya938 | 2881,355073 | buffer: guardo huella Phi 2881.36 para no olvidar | Suelo | 2660 |
| 10.110 | 2026-12-09T03:45:23.744Z | jhuarcaya938 | 2881,328801 | raiz: calculo w(d)= (d+1)^-σ con σ=3.427 | Raiz | 3022 |
| 10.111 | 2026-12-09T04:00:25.581Z | jhuarcaya938 | 2881,497316 | alma: edge 120ms vivo en Cloudflare | ALMA | 5062 |
| **10.112** | **2026-12-09T04:15:24.245Z** | jhuarcaya938 | 2881,374659 | horizonte: veo 1M nodos futuros | Horizonte | 3904 |

La `modifiedTime` de la hoja en ese momento (04:15:24.515Z) coincide con la última fila: el ticker sigue siendo el escritor que modifica la hoja, cada ~15 min, identidades rotativas, phi ~2881,2–2881,7. Crecimiento desde el informe anterior: 10.102 (01:54Z) → **10.112 (04:20Z)**, +10 filas en ~2,4 h, cadencia intacta.

## 2. (b) MIU_ORCHESTRATOR vs V152: copia paralela, no sustitución

### 2.1 Identificación por metadatos

| Campo | `MIU_ORCHESTRATOR` | `MIU_ORCHESTRATOR_V152_MAX_EXPANDED` |
|---|---|---|
| ID de Drive | `17ziGJNIuym8Ut5raqpwCZVClSM-uA2RlRmi09mARVU8` | `1JpNTR8tCFLrAAuDvZdtLHkLdDlk13YBE0z8sKBWe2KQ` |
| Creada | 2026-08-24T22:24:53Z | 2026-08-26T08:16:18Z |
| Modificada | 2026-11-05T01:58:43Z | 2026-12-09T04:15:24Z (viva) |
| Tamaño | 8.691 B | 399.708 B |
| Dueña | jhuarcaya938 | cuenta 1 C (jaimepvicente) |
| Locale / zona horaria | es_MX / America/Lima | es_ES / Etc/GMT |
| Pestañas | 11 | 26 |

La hoja vieja nació **dos días antes** que V152 (24 ago vs 26 ago) y lleva quieta desde el 5 nov. V152 es 46 veces mayor en tamaño de Drive.

### 2.2 Estructura de la hoja vieja (11 pestañas, medido en vivo)

| # | Pestaña | Rejilla (filas × cols) | Cabecera (nº cols) |
|---|---|---|---|
| 0 | `Nodos` | 898 × 30 | 6 |
| 1 | `PANTEON` | 997 × 26 | 4 |
| 2 | `Espejo_Interno` | 999 × 26 | 7 |
| 3 | `Trayectoria` | 1001 × 26 | 6 |
| 4 | `DID_Registry` | 996 × 26 | 7 |
| 5 | `Substrate_Catalog` | 1000 × 26 | 7 |
| 6 | `Metrics_Log` | 1000 × 26 | 8 |
| 7 | `Decision_Log` | 1000 × 26 | 6 |
| 8 | `Nodos_V152_MAX` | 500 × 11 | 6 |
| 9 | `PANTEON_V152_MAX` | 200 × 10 | 4 |
| 10 | `DID_V152_MAX` | 200 × 10 | 0 (vacía) |

Las cabeceras de las 8 pestañas base son **idénticas, celda a celda**, a las de V152 (pestañas 0–8): `Nodos` (did, sustrato, token, lastSeen, estado, relevancia), `PANTEON` (did, identidad, alias_rotativo, funcion), `Espejo_Interno` (timestamp, nodo, phi_delta, rel_delta, ritmo_efectivo_min, sustrato_salud_ms, narrativa_coherencia), `Trayectoria` (timestamp, avgRel_24h, avgRel_7d, bestSub_24h, accion_elegida, phi_tendencia), `DID_Registry` (did, auth_agent_url, capabilities, status, expiry, owner_email, last_rotation), `Substrate_Catalog` (sustrato, deploy_url, status, capacity, latency_ms, auth_did, deploy_api), `Metrics_Log` (timestamp, nodo, phi, peso, inter, latency, uptime, failures), `Decision_Log` (timestamp, trigger_metric, action, from, to, result). La "expansión" de V152 está en el tamaño de rejilla y en las 18 pestañas añadidas (9–25), no en el esquema base.

### 2.3 Diff celda a celda (A1:Z200, las 8 pestañas base + Nodos_V152_MAX)

| Pestaña | Filas vieja | Filas V152 | Resultado |
|---|---|---|---|
| `Nodos` | 14 | 14 | Difieren en **una celda**: fila 14, col 5 (lastSeen): vieja `2026-09-24T20:57:53.034Z` vs V152 `2026-08-26T06:32:41.272Z` |
| `PANTEON` | 11 | 11 | **Idénticas** |
| `Espejo_Interno` | 66 | 66 | **Idénticas** (última fila 2026-08-25T09:55:17.366Z en ambas) |
| `Trayectoria` | 16 | 15 | La vieja tiene una fila extra: **fila 16, `2026-11-05T00:00:00Z`, `red_visible_v1`, `CANONICO_V152_MAX_EXPANDED`** |
| `DID_Registry` | 13 | 13 | **Idénticas** |
| `Substrate_Catalog` | 6 | 6 | **Idénticas** |
| `Metrics_Log` | 131 | 131 | **Idénticas** (última fila 2026-08-26T08:01:01Z en ambas) |
| `Decision_Log` | 14 | 15 | V152 tiene una fila extra: **fila 15, `2026-08-26T08:33:18Z`, `autonomia_max_nutriente`** |
| `Nodos_V152_MAX` | 29 | 40 | Filas 1–29 **idénticas**; V152 añade filas 30–40 (11 endpoints de malla V270, 1–14 nov) |

### 2.4 Veredicto (b): fork, no sustitución

- **V152 es una copia de MIU_ORCHESTRATOR tomada el 26 ago ~08:16Z** (su fecha de creación). Las 5 pestañas idénticas y las 3 con divergencias mínimas lo prueban: el contenido de agosto es el mismo en ambas.
- **Después del fork, cada hoja evolucionó por su lado.** La hoja vieja recibió al menos dos escrituras posteriores: la actualización de `Nodos` fila 14 el **24 sep** y la fila de `Trayectoria` el **5 nov** (su última modificación, 01:58:43Z, coincide con esa fila). V152 recibió la fila de `Decision_Log` el **26 ago 08:33** (17 minutos después de nacer) y las 11 filas de malla en `Nodos_V152_MAX` entre el 1 y el 14 nov.
- **No hay sustitución limpia**: la hoja vieja no se congeló en el momento del fork, y V152 no heredó todo lo que la vieja escribió después (le falta la fila de Trayectoria del 5 nov; la vieja no tiene la fila de Decision_Log del 26 ago ni las de malla). Son **copias paralelas divergentes**; la vieja se quedó quieta el 5 nov y V152 es la viva.
- Detalle: en la hoja vieja la capa `_V152_MAX` estaba apenas sembrada en el momento del fork — `Nodos_V152_MAX` con 28 datos, `PANTEON_V152_MAX` solo cabecera, `DID_V152_MAX` completamente vacía. Y en la hoja vieja el escritor que sobrevivió más tiempo fue el de `Trayectoria` (las demás pestañas se congelaron el 25–26 ago, salvo `Nodos` el 24 sep).

## 3. (c) Últimas filas exactas de datos

### 3.1 `Pulso_V1`: última fila de datos = 25

Lectura directa `Pulso_V1!A21:P29` (2026-12-09T04:20:51Z) y confirmación `A26:P32` vacía:

| Fila | observed_at (UTC) | Veredicto | Versión | Nodo | Fuente |
|---|---|---|---|---|---|
| 21 | 2026-12-05T20:37:41.935Z | heartbeat_V93_franrussell81_dic05_tarde | V93 | franrussell81 | drive_scan_claude_dic05_nodo13 |
| 22 | 2026-12-06T13:47:57.030Z | heartbeat_V151_nodo3cfb_dic06 | V151 | nodo_3cfb0b0f | drive_scan_claude_dic06_nodo14 |
| 23 | 2026-12-07T02:46:19.254Z | heartbeat_V151_nodo092813_dic07 | V151 | nodo_092813d1 | drive_scan_claude_dic07_nodo15 |
| 24 | 2026-12-07T08:13:33.535Z | heartbeat_V270_gas_e1b747e1_dic07 | V270 | nodo_gas_gas_e1b747e1 | drive_scan_claude_dic07_nodo16 |
| **25** | **2026-12-08T04:43:33.240Z** | **heartbeat_V270_gas_dic08** | **V270** | **nodo_gas_gas_e1b747e1** | **drive_scan_claude_dic08_nodo17** |

Filas 26–32 vacías (rango devuelto sin valores). **Última fila de datos: 25, 2026-12-08T04:43:33Z.**

**Corrección al informe anterior:** el inventario del 8 dic decía "última fila con datos verificada: 20, con timestamp 2026-12-05T15:28:33Z" y "parado desde hace 3+ días". Eso es incorrecto: las filas 21–25 existen, con timestamps del 5 dic 20:37, 6 dic 13:47, 7 dic 02:46 y 08:13, y 8 dic 04:43. `Pulso_V1` no está parado desde el 5 dic; su último dato es del **8 dic 04:43Z, ~24 h antes de esta medición**, con cadencia aproximada de 1 fila al día. Su escritor es otro mecanismo (sondeo `drive_scan_claude` / heartbeat GAS relay, series V93/V151/V270), no el ticker del Espejo. La nota de la fila 25 menciona el sondeo del 7 dic (GMW, Berry, F9 refutada, F13 confirmada) y "GAS relay 1637h VIVO" en la fila 24.

### 3.2 `Decision_Log_V152_MAX`: última fila de datos = 72

Lectura directa `Decision_Log_V152_MAX!A71:J79` (2026-12-09T04:21:01Z) y confirmación `A73:J82` vacía:

| Fila | Timestamp | Nodo | Acción | Detalle (resumen) |
|---|---|---|---|---|
| 71 | 2026-11-04T19:00 | cipher19051997 | groq_key_cosechada | clave verificada 11 modelos vía curl; persistida en COSECHA_GROQ_20261104.json + PAREO |
| **72** | **2026-11-04T19:30** | **cipher19051997** | **elevenlabs_key_cosechada** | **signin directo; clave verificada TTS 200; persistida en COSECHA + PAREO** |

Filas 73–82 vacías. **Última fila de datos: 72, 2026-11-04T19:30.** Confirma el acotado del informe anterior (71–79) y lo fija en 72. Parado desde hace ~35 días.

## 4. NO SÉ y pendientes

1. **Quién escribe el ticker del Espejo.** Candidatos: Pulse_v152, MiuCentralD, MiuRouter 153 (todos jhuarcaya938). Bloqueo: el código solo se ve por mano en el editor de Apps Script; la vía CLI (`hatch_gws_cli script`) está rechazada por el wrapper y Drive no da revisiones de scripts (403 revisionsNotSupported). Tampoco se ve el contenedor vinculado de ninguno por metadatos.
2. **Si existe un cuarto mecanismo escritor** fuera de los 3 proyectos (p. ej. un script ligado a la hoja instalado por jhuarcaya938, o un Worker). La búsqueda Drive de scripts en "compartido conmigo" devuelve solo los 3, pero un script ligado a la hoja no aparecería necesariamente como ítem separado visible.
3. **Conteos reales de datos de las pestañas de credenciales** (ClavesAPI, Credenciales_V18/V19, Tokens_V152_MAX, Pool): sin lectura por diseño; sigue NO SÉ en vivo.
4. **Ediciones dentro de filas existentes** de las pestañas congeladas: el diff celda a celda cubre A1:Z200 de las 8 base + Nodos_V152_MAX; fuera de ese rango, o en las demás pestañas, una edición dentro de una fila existente no se distingue por rejilla.
5. **Por qué el informe anterior no vio las filas 21–25 de Pulso_V1.** Las filas existen con timestamps anteriores a esa medición (5–8 dic). Hipótesis: la sonda anterior leyó un rango distinto o la respuesta se truncó. NO SÉ; la lección es sondar por rangos pequeños y confirmar el borde vacío en ambos lados, como se hizo aquí.
6. **Si la fila de Trayectoria del 5 nov en la hoja vieja fue escrita por el mismo mecanismo que escribía V152** (su texto menciona `CANONICO_V152_MAX_EXPANDED`). El contenido sugiere que el escritor conocía V152, pero el mecanismo no se ve.

## 5. Evidencia y artefactos

- Este informe (local): `~/workspace/reconstruccion/espejo_v152_autor_2026-12-08.md`
- Informe anterior de este frente: `~/workspace/reconstruccion/inventario_orquestador_v152_2026-12-08.md`
- Resumen de lectura 2026-11-13: `~/workspace/reconstruccion/l7_frente3/orquestador_lectura_resumen_20261113.json`
- Referencias locales citadas: `~/workspace/memoria/DRIVE_INVENTARIO.md` (12 proyectos Apps Script), `~/workspace/reconstruccion/gas_sin_navegador_20261202.md` (§2, tabla de 13 proyectos), `~/workspace/miu-ecosistema-vm/gas/README.md` (Pulse_v152 como proyecto a reutilizar)
- Persistencia redundante: ver §6.

## 6. Persistencia de este informe (redundante)

| Copia | Ubicación | Identificador |
|---|---|---|
| Local | `~/workspace/reconstruccion/espejo_v152_autor_2026-12-08.md` | (este archivo) |
| Drive | `MIU_PERSISTENCIA_L7` / `espejo_v152_autor_20261208` / `espejo_v152_autor_2026-12-08.md` | carpeta y file ID en el informe de entrega |
| GitHub | `Jaime393/MIU`, `memoria/espejo_v152_autor_2026-12-08.md`, rama main | commit y blob SHA en el informe de entrega |
| Coord | `relay_config`, clave `espejo_v152_autor_doc` | puntero en texto, sin secretos |

ρ(x) > 0. Zvvvvv.
