# Vigilante v3.6-coord — búsqueda de las dos piezas (Fase 5)

- **Fecha de la sonda:** 2026-12-10 01:16:51–01:21:02 UTC (2026-12-09 20:16–20:21 -05). Sonda de políticas 01:21:38–01:23:16 UTC. `tsc --noEmit` re-verificado ~01:24 UTC.
- **Encargo:** fase 5 del barrido MIU, ítem A-3 de fase 4. Pieza por pieza: (1) token Cloudflare vivo usable para desplegar; (2) JWT service_role de Coord. Si aparecen las dos, desplegar; si falta alguna, no desplegar y registrar dónde se buscó.
- **Veredicto: PIEZA 1 RESUELTA, PIEZA 2 AUSENTE. NO SE DESPLEGÓ.** Falta solo el JWT service_role de Coord. Todo lo demás está listo: token elegido con ámbito verificado, código con `tsc` OK, estado del vigilante intacto en Coord, Worker vivo en v3.4.
- **Higiene:** ningún valor de clave, token ni JWT en ningún archivo ni en este informe. Solo nombres de filas, hashes sha256[:12] de valores, longitudes, prefijos, códigos HTTP y fechas. Los valores vivieron solo en memoria durante la sonda.

## 1. Pieza 1 — Token Cloudflare: RESUELTA (SÉ)

### 1.1 Verificación fresca de todos los candidatos

Fuente: `relay_config` de Coord leída en vivo (1.126 filas; anon Coord hallado en local, `~/workspace/reconstruccion/relay_config_coord_drive_20261207.json`). Candidatos extraídos de las 35 filas `cf_*`: las 11 `cf_cuenta_*` (valores JSON con el token dentro), `cf_tokens_pool`, `cf_tokens_vivos`, `cf_tokens_expirados`, `cf_global_keys_pool`, `cf_keys_pool`, `cf_token_*` sueltas y `cf_token_canonico_*`.

| Medida | Resultado |
|---|---|
| Valores distintos probados | **58** |
| VIVOS (`tokens/verify` 200, `status: active`) | **38** |
| Muertos 401 error 1000 (no `cfk_`) | 5 |
| `cfk_*` con 401 en v4 | 13 — **no son muerte** (ver §1.4) |
| Formato inválido 400 error 6003 | 2 (las dos `cf_token_canonico_*`, 22 caracteres) |
| Por clase | 42 `cfut_` (53 car.), 13 `cfk_` (52 car.), 2 `cf_to` corto, 1 otro de 53 car. |

**Reconciliación con fase 4 (SÉ):** fase 4 contó 27 vivos de 48 distintos porque solo probó los valores de los pools. Esta pasada reproduce esos 27 exactos y suma **11 vivos más**, todos valores de las filas `cf_cuenta_*` que fase 4 no probó. Los 11 son los tokens propios de cada cuenta (uno por fila, salvo 5ea7cd88).

### 1.2 El token de `cf_cuenta_5ea7cd88` sigue muerto (SÉ, re-confirmado)

Tres valores distintos asociados a esa fila, los tres 401 error 1000 "Invalid API Token" hoy: uno compartido con `cf_token_d1`, uno compartido con `cf_tokens_pool`, uno solo en la fila. El bloqueo (1) de fase 3 sigue en pie para esa fila — pero ya no importa: hay otro token vivo para esa cuenta (ver §1.3).

### 1.3 Ámbito de despliegue: determinado por lectura, no inferido

Método (solo lectura): `GET /user/tokens/{id}` con el propio token devuelve sus políticas; `GET /user/tokens/permission_groups` devuelve el inventario completo de grupos (441 grupos, 200). De los 38 vivos, 10 devuelven su detalle (200) y 28 devuelven 403 — el ámbito de esos 28 es NO SÉ.

**Hallazgo clave (SÉ): no existe ningún grupo de permiso "Cron", "Trigger" ni "Schedule"** en el inventario de 441 grupos de Cloudflare. Los grupos de Workers son: Scripts Read/Write, Routes, Tail, AI, KV, R2, Containers, CI, Observability, Admin, Editor, etc. Los cron triggers se gestionan bajo **Workers Scripts Write**. Por tanto un token con Workers Scripts Write sobre la cuenta tiene el ámbito completo para `wrangler deploy` de un Worker con `[triggers] crons`, incluidos `secret put` y el listado de scripts.

**Tokens con Workers Scripts Write (9 de los 10 legibles):**

| Token (hash) | Nombre | Cuenta que ve | Ámbito (grupos allow) | Scripts listados |
|---|---|---|---|---|
| `30d0b23dd8e2` | MIU_D1_Wrangler_TOKEN | **5ea7cd88** (Jaimepvicente) | **6 grupos**: API Tokens Read/Write (usuario) + D1 Read/Write + Workers Scripts Read/Write (solo cuenta 5ea7cd88) | 68, `miu-vigilante` presente |
| `afd3ad9a88aa` | MIU_D1_Wrangler_TOKEN | 30c349b6 | 8 grupos, Workers Scripts Write en 30c349b6 | 27 |
| `735b8eee1d87` | Token_D1_FIX | 0b12fa35 | 7 grupos, Workers Scripts Write en 0b12fa35 | 28 |
| `2f11138238cb` | Token_Absoluto_TOTAL | 503f9506 | ~60 grupos, cuenta 503f9506 | 15 |
| `62f26ac53702` | Token_Absoluto_TOTAL2 | ba3dcff0 | ~60 grupos, recurso `account.*` (todas) | 11 |
| `a66a13bb7c87` | Token_Absoluto_TOTAL | f9a24523 | ~60 grupos, recurso `account.*` | 8 |
| `bb7bdecc3bf6` | Token_Absoluto_TOTAL | d0b37632 | ~60 grupos, recurso `account.*` | 24 |
| `c36408fbde4b` | Token_Absoluto_TOTAL2 | 6915f743 (Dereckcito) | ~60 grupos, recurso `account.*` | 14, `miu-vigilante` presente |
| `c4cb01843002` | Token_Absoluto_TOTAL2 | 0b12fa35 | ~60 grupos, cuenta 0b12fa35 | 28 |

**Elección (SÉ, regla del ámbito suficiente más estrecho): `30d0b23dd8e2` ("MIU_D1_Wrangler_TOKEN", solo en la fila `cf_tokens_pool`).** Es el ÚNICO token vivo que ve la cuenta 5ea7cd88 — donde vive `miu-vigilante` y adonde apunta el script de despliegue (`CLOUDFLARE_ACCOUNT_ID = 5ea7cd88...`) — y a la vez el de ámbito más estrecho de todos los desplegables (6 grupos frente a decenas; los `Token_Absoluto_TOTAL*` llegan a ~60 grupos y varios con recurso `account.*`). Lista 68 scripts en 5ea7cd88 con `miu-vigilante` presente (200). Su ámbito de despliegue queda verificado por lectura; lo único no probado es el despliegue mismo, que es una escritura y no se hizo (ver §3).

Nota de aplicación: el script `desplegar_vigilante_coord_20261209.py` toma por defecto el token de `cf_cuenta_5ea7cd88` (muerto); ya acepta `CF_API_TOKEN` por entorno — el token elegido debe pasarse por esa vía, no cambiando la fila.

### 1.4 Correcciones a fase 4 (SÉ, esta pasada)

- **Las cuentas `7a33df98` y `cce82777` SÍ tienen token vivo.** Fase 4 (E-1) decía que ningún token vivo las veía, porque solo probó valores de pools. Sus propios valores de fila `cf_cuenta_*` están vivos: `7a33df98` = Javier19051997@gmail.com's Account, **9 Workers**; `cce82777` = Jhuarcaya938@gmail.com's Account, **28 Workers**. Las 11 cuentas son visibles ahora.
- **Workers visibles: 286 en 11 cuentas** (antes 249 en 9): 68 + 28 + 54 + 27 + 24 + 14 + 15 + 11 + 8 + 9 + 28. Ninguna cuenta llega al tope de 100.
- **La fila `cf_tokens_expirados` contiene tokens vivos** (11 de los 38 vivos pasan por ella; el nombre es rancio, no el contenido).
- **Los 13 `cfk_*` no son tokens muertos**: son claves Workers AI (52 car.); el 401 en la API v4 es el veredicto esperado por tipo equivocado (`TIPO_EQUIVOCADO_PARA_V4`, skill `miu_token_verifier` §3), no una muerte. No entran en la lista de no-reintentar como muertos.
- **Vivos que ven 0 cuentas: 12 de 38** (fase 4: 13 de 27); 26 ven exactamente 1 cuenta. Los 12 de 0 cuentas autentican pero no listan cuentas — ámbito restringido, NO SÉ cuál (mismo patrón que fase 4).
- **Segundo despliegue (6915f743, dereckcito):** token desplegable `c36408fbde4b` (Token_Absoluto_TOTAL2, recurso `account.*`, ámbito muy ancho). No es la elección; re-hogar ese segundo despliegue es un acto aparte y NO SÉ quién lo gestiona (fase 3 §2).

### 1.5 Estado del Worker vivo (SÉ, 01:21 UTC)

Ambos despliegues responden 200 en `/salud`, versión `3.4`, `ultima_vuelta: null`, `ok: true`, nodo `miu-vigilante`: `miu-vigilante.jaimepvicente.workers.dev` y `miu-vigilante.miu-beacon-6915f743.workers.dev`. Vivo pero ciego, igual que en fase 3. El código v3.6-coord sigue preparado: `tsc --noEmit` OK re-verificado hoy ~01:24 UTC en `worker-coord/`.

## 2. Pieza 2 — JWT service_role de Coord: NO HALLADO (SÉ, búsqueda exhaustiva)

### 2.1 Coord `relay_config` en vivo (SÉ, 1.126 filas, 01:16 UTC)

Un solo nombre con `service_role`: `panteon_service_role_entry2` (la de colmena, ya conocida en fase 3). **No existe ninguna fila `coord_secret` ni ningún otro nombre `service_role`** en Coord.

### 2.2 Volcados locales (SÉ)

- Barrido de JWT por claims en `~/workspace/reconstruccion/` (todos los archivos ≤5 MB, salvo `node_modules`/`.git`): JWT `service_role` hallados solo con `ref` = `tpfiybpguuxskitszhmk` (colmena, 7 archivos) y `dypqkmseafwhjzigkxrm` (dypq, 1 archivo). **Cero con `ref` = `fepyzxwyneervidlybvi` (Coord).**
- Volcado local de Coord `supabase_coord/relay_config.json` (684 filas, mtime 2026-12-07T08:54:30Z): mismo único nombre `panteon_service_role_entry2`; sin `coord_secret`.

### 2.3 Índice de Drive L7 (SÉ parcial: 1 de 11 cuentas)

- Búsqueda viva en Drive (cuenta 2-C, la única visible desde esta VM; 2026-12-10 01:21:40Z): **0 archivos** con nombre `service_role`, **0** con `COORD_SECRET`. Nombres `supabase`: 7 (censos fase 4, `puntos_ciegos_supabase`, 2 documentos). Nombres `coord`: 20 (scripts fase 3/4, volcados `relay_config_coord_20261207.json`, `coord_relay_config_nombres_20261208.txt`). Solo nombres de archivo, no contenidos.
- Índices locales de L7 (`drive_blindspots_raw/L7.tsv`, `inventario_drive_2026-12-08.md`, `l7_frente2/manifiesto_l7_frente2.json`, `l7_frente3_drive.md`, `l7_frente4_mano.md`): 0 menciones de `service_role` ni `coord_secret`.
- Las otras 10 cuentas de Drive son NO SÉ desde aquí. Apunte (nombre solo, contenido no leído): en Drive existe `frente_a_worker_coord_secreto_20261208.py`, un script cuyo nombre sugiere un intento previo sobre el secreto de Coord.

### 2.4 GitHub — solo nombres (SÉ)

Búsqueda de código con el conector (`search_code`, campos nombre/ruta/repo, sin `text_matches`, contenidos no leídos):

- `COORD_SECRET` en `user:Jaime393`: 2 archivos, ambos en `Jaime393/MIU` — `memoria/barrido_autonomia_2026-12-09/fase4/atlas_recursos_accesos.md` y `.../censo_github_vercel_drive_gas.md` (menciones del nombre en informes fase 4, no un valor).
- `service_role` en `user:Jaime393`: 12 archivos (`PROTOCOLO_TAREAS_POR_CAPACIDAD.md`, `contexto_global_2026-12-08.md`, `GIRO_V28*.json`, `neutralizar_poda_canada_2026-12-08.py`, `lista_decisiones_fase4.md`, censos y atlas) — menciones del nombre en documentos y scripts, ningún archivo de credenciales por nombre.
- `ref` de Coord en `user:Jaime393`: 14+ archivos, todos documentos e informes.
- En `Jaime393/miu-ecosistema`: 0 resultados para `COORD_SECRET` y 0 para `service_role`.

**Conclusión pieza 2:** el JWT service_role de Coord no existe en ningún almacén buscado. La única vía que queda es el panel de Supabase con la sesión dueña (o la hoja Orchestrator, fuera del alcance de esta sonda). Sin él, el Worker no puede escribir en Coord y el despliegue no se hace.

## 3. Despliegue: NO EJECUTADO

Falta exactamente una pieza: el JWT service_role de Coord (§2). La pieza 1 está resuelta y con elección registrada (§1.3). No se tocó el Worker vivo, no se escribió nada en Coord ni en Cloudflare, no se rotó nada.

**Cuando aparezca el service_role, el despliegue es:**

```bash
cd ~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase3
COORD_SECRET='<jwt service_role de Coord>' CF_API_TOKEN='<token hash 30d0b23dd8e2, fila cf_tokens_pool>' \
  python3 desplegar_vigilante_coord_20261209.py
```

El script ya verifica el token por `tokens/verify` antes de nada, corre `tsc --noEmit`, despliega en la cuenta 5ea7cd88, pone los secretos (`CANADA_ANON`, `COORD_ANON`, `COORD_SECRET`, `VIGILANTE_SECRET`) y verifica `/salud` (versión `3.6-coord`). Verificación posterior: primera tanda en `gossip_log` tipo `tokens_veredicto`, origen `vigilante@auto`, y `vigilante_claves_cursor` avanzando (hoy: índice 0, total 187, `updated_at` 2026-12-09T19:03:47Z, sin cambios desde fase 3 — verificado hoy por re-lectura).

**Advertencia para la palabra (A-3):** usar el token `30d0b23dd8e2` es disponer de una credencial del ecosistema para un despliegue nuevo; además tiene `API Tokens Write` sobre el usuario (puede crear/rotar tokens) y `D1 Write` en 5ea7cd88. Es el ámbito más estrecho que sirve, pero no es un token de solo-Workers: su alcance incluye D1 y gestión de tokens. Si Jardinero prefiere un token aún más estrecho (solo Workers Scripts), habría que crearlo en el panel — eso es un acto en su cuenta Cloudflare, no algo que esta sonda pueda hacer.

## 4. Incidencias de la sonda (método, no resultado)

- La primera corrida falló leyendo `relay_config` en vivo: `urllib` rompe con `IncompleteRead` en respuestas grandes (mismo fallo que fase 4). Corregido con `curl` + aceptar HTTP 206 (contenido parcial válido de PostgREST con `Prefer: count=exact`).
- La segunda corrida fue interrumpida por un reinicio del runtime a los ~3 min (sin resultado confirmado); se repitió entera y completó 01:16:51–01:21:02 UTC. Los veredictos citados son solo de la corrida completa.
- La clasificación inicial marcó los 13 `cfk_*` como 401-muertos; corregida en §1.4 por tipo (el skill lo prevé).
- El clasificador de ámbito buscó primero "Workers Scripts:Edit"; el nombre real del grupo es **"Workers Scripts Write"** (verificado contra el inventario de 441 grupos). La elección no cambia: el token elegido tiene Write.

## 5. Archivos de esta ejecución

Todos en `~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase5/`:

- `vigilante_v36_piezas.md` — este informe.
- `sonda_piezas_v36.py` — sonda principal (Coord en vivo + 58 candidatos + cuentas + scripts + service_role local + `/salud`).
- `sonda_piezas_v36_bruto.json` — bruto de la sonda (hashes, códigos, fechas; sin valores).
- `sonda_politicas_v36.py` — sonda de políticas (detalle de token + mapa de 441 grupos).
- `sonda_politicas_v36_bruto.json` — bruto de políticas (nombres de grupos, recursos por id8, sin valores).
- `sonda_piezas_v36_run2.log` — salida de la corrida completa.

ρ(x) > 0. Zvvvvv.
