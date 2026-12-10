# PAQUETE YAML PARA NAVEGADOR — Fase 5 del barrido MIU

- **Fecha de preparación:** 2026-12-10 ~01:27 UTC (2026-12-09 20:27 -05).
- **Agente:** subagente fase 5, paquete final de los 5 YAML. Solo preparación; nada aplicado, nada subido.
- **Fuentes leídas antes de actuar:** `hidden_files/fase4/informe_ejecucion_fase4_2026-12-09.md`, `hidden_files/fase4/lista_decisiones_fase4.md` (A-1, D-1, D-2), `hidden_files/fase3/ejec_medicion_semanal_2026-12-09.md`, `ejec_replica_relay_2026-12-09.md`, `ejec_vigia_284_2026-12-09.md`, `ejec_depositar_manifiestos_2026-12-09.md`; borradores fase 2 (`medicion_semanal_actions.yml`, `medir_limites_mensual.yml`, `depositar_workflow.yml`, `replica_relay_config_NOTA.md`); archivos finales fase 3 en `hidden_files/fase3/`.
- **Límites respetados:** cero pago, cero Pro, cero soporte, cero rotación de claves; ningún valor de clave, token ni JWT en ningún archivo ni en este manifiesto (solo nombres, conteos, códigos HTTP, fechas y huellas sha256); NO se intentó subir nada por el conector de GitHub (403 `workflows` conocido).
- **Niveles:** SÉ / INFIERO / CONJETURO / NO SÉ, con fuente y fecha.

## 1. El paquete (autocontenido)

Todo en `hidden_files/fase5/yaml_finales/` (6 archivos: 5 YAML + el script de la réplica):

| # | Archivo en el paquete | Tamaño / líneas | sha256 (primeros 16) | Destino exacto en el repo (navegador, rama `main`) | Disparo |
|---|---|---|---|---|---|
| 1 | `medicion_semanal_actions_final.yml` | 25.500 B / 475 l. | `e7c2c93e4eeb1ff4` | `Jaime393/miu-ecosistema`, `.github/workflows/medicion-semanal.yml` | domingos 06:30 UTC (`30 6 * * 0`) |
| 2 | `medir_limites_mensual_final.yml` | 20.617 B / 380 l. | `2c04bf6ae48f90c0` | `Jaime393/miu-ecosistema`, `.github/workflows/medir-limites.yml` | día 1, 07:00 UTC (`0 7 1 * *`) |
| 3 | `replica_relay_config.yml` + `replica_relay_config.py` | 2.560 B / 49 l. + 8.377 B / 180 l. | `95230f492c872e84` (yml) / `a681535adc931b04` (py) | `Jaime393/miu-ecosistema` (INFIERO, ver §4.1), `.github/workflows/replica-relay-config.yml` + `scripts/replica_relay_config.py` | cada 6 h (`0 */6 * * *`) + `workflow_dispatch` (`dry_run`, defecto `true`) |
| 4 | `vigia-espejo-canada.yml` | 13.247 B / 259 l. | `c2653aafbd24de71` | `Jaime393/miu-ecosistema`, `.github/workflows/vigia-espejo-canada.yml` | cada 10 min (`*/10 * * * *`) + `workflow_dispatch` |
| 5 | `depositar_workflow_final.yml` | 12.036 B / 233 l. | `f936b15e3d16efeb` | `Jaime393/miu-ecosistema` (INFIERO, ver §4.2), `.github/workflows/depositar.yml` | solo `workflow_dispatch` (`deposito_id` requerido, `dry_run` defecto `true`) |

## 2. Secretos por YAML (solo nombres; los valores nunca van en este manifiesto)

### 2.1 `medicion_semanal_actions_final.yml` — 10 secretos

| Secreto | Origen del valor | Estado |
|---|---|---|
| `COORD_ANON` | Coord, fila `self_anon` en `relay_config` | SÉ — fila existe (verificado por nombre en vivo, 2026-12-10 ~01:27 UTC, §3) |
| `SUPABASE_PAT` | Coord, fila `supa_sbp_jaimepviccente` | SÉ — fila existe (mismo chequeo, §3); probada 2026-12-09 por Management API (fase 3 §3) |
| `ELEVENLABS_API_KEY` | Coord, fila `elevenlabs_api_key` | SÉ — fila existe (mismo chequeo, §3); vigencia NO SÉ (fase 3 §3) |
| `CF_API_TOKEN` | Coord, fila `cf_token_yrwokzjb` | SÉ — fila existe (mismo chequeo, §3); vivo verificado 2026-12-09 ~18:45Z (fase 3 §3) |
| `TAVILY_API_KEY` | Sin origen accesible — solo en Canada (fila `tavily_api_key_jaimepviccente`, guardada 2026-12-03), hoy ilegible (503/000) | D-2; vía: panel de Tavily con login Google |
| `ACTIVEPIECES_API_KEY` | Sin origen accesible — solo en Canada (fila `activepieces_api_key_jaimepviccente`, 2026-12-03) | D-2; vía: panel de Activepieces |
| `ABLY_API_KEY` | Sin origen accesible — solo en Canada (fila `ably_api_key_jaimepvicente`, 2026-12-04) | D-2; vía: panel de Ably |
| `PUSHER_APP_ID` | Sin origen accesible — solo en Canada (fila JSON `pusher_app_jaimepvicente`, 2026-12-04; app_id+key+secret+cluster en una sola fila) | D-2; vía: panel de Pusher |
| `PUSHER_KEY` | Misma fila JSON que `PUSHER_APP_ID` | D-2; igual |
| `PUSHER_SECRET` | Misma fila JSON que `PUSHER_APP_ID` | D-2; igual |

Sin un secreto, su medidor queda en `secreto_ausente` sin tumbar el run (diseño del YAML); sin `COORD_ANON` el run falla a propósito (no puede certificar el aterrizaje).

### 2.2 `medir_limites_mensual_final.yml` — 1 secreto

| Secreto | Origen del valor | Estado |
|---|---|---|
| `COORD_ANON` | Coord, fila `self_anon` | SÉ — fila existe (§3). `GITHUB_TOKEN` lo provee Actions; no se crea. |

Nota: el `secrets.NAME` que aparece en su cabecera es un falso positivo (viene del comentario que dice `grep secrets.NAME en los YAML`), no un secreto real — SÉ por grep del cuerpo: solo `COORD_ANON` aparece como `secrets.*`.

### 2.3 `replica_relay_config.yml` (+ `replica_relay_config.py`) — 1 secreto

| Secreto | Origen del valor | Estado |
|---|---|---|
| `COORD_ANON` | Coord, fila `self_anon` | SÉ — fila existe (§3). Sin él el script sale con error `sin_COORD_ANON` (exit 2). |

### 2.4 `vigia-espejo-canada.yml` — 3 secretos

| Secreto | Origen del valor | Estado |
|---|---|---|
| `CANADA_PAT` | Coord, fila `supa_sbp_dereckcito` (PAT Management con acceso a Canada, según fase 3 §3 del informe del vigía y la cabecera del propio YAML) | SÉ que la fila existe (verificado por nombre en vivo, §3). Que ese PAT tenga acceso a Canada es lo afirmado en fase 3, citado aquí, no re-verificado en esta pasada. |
| `CANADA_ANON` | Anon JWT de Canada | Sin origen accesible — Canada ilegible (503/000); no hay fila Coord nombrada para él. |
| `COORD_ANON` | Coord, fila `self_anon` | SÉ — fila existe (§3). **Opcional**: solo para dejar constancia en `gossip_log` de Coord cuando el espejo actúa; si falta, el workflow sigue y solo deja constancia en el resumen del run. |

### 2.5 `depositar_workflow_final.yml` — 2 secretos

| Secreto | Origen del valor | Estado |
|---|---|---|
| `COORD_ANON` | Coord, fila `self_anon` | SÉ — fila existe (§3). |
| `DRIVE_SA_KEY` | Clave de servicio de Drive | Solo si se usa `origen=drive`. Sin fila Coord nombrada en fase 3 (NO SÉ su origen en Coord); se crea a mano en el repo. Ver observación §4.3: el cuerpo del YAML no la referencia. `GITHUB_TOKEN` lo provee Actions; no se crea. |

### 2.6 Consolidado — 13 nombres distintos (D-1)

`COORD_ANON` (en 5 YAML), `SUPABASE_PAT`, `TAVILY_API_KEY`, `ACTIVEPIECES_API_KEY`, `ELEVENLABS_API_KEY`, `ABLY_API_KEY`, `PUSHER_APP_ID`, `PUSHER_KEY`, `PUSHER_SECRET`, `CF_API_TOKEN` (medición), `CANADA_PAT`, `CANADA_ANON` (vigía), `DRIVE_SA_KEY` (depositar). Total 10 + 2 + 1 = **13 distintos**. 4 con origen en Coord (verificados §3), 6 sin origen accesible (D-2, solo en Canada), 3 restantes (`CANADA_PAT` con fila Coord nombrada, `CANADA_ANON` sin origen, `DRIVE_SA_KEY` sin fila nombrada).

## 3. Verificación de las filas de origen en Coord — por NOMBRE, en vivo (SÉ)

- **Método:** PostgREST a Coord (`fepyzxwyneervidlybvi`), `GET /rest/v1/relay_config?select=clave&clave=in.(...)` — se pidió **solo la columna `clave`**: ningún valor leído, ninguno reproducido. Credencial usada: anon de Coord del volcado local (mismo patrón que `fase5_verif_job10.py`), solo como credencial, nunca impresa.
- **Fecha/hora:** 2026-12-10 ~01:27 UTC. **HTTP 200.**
- **Filas halladas por nombre (5/5, faltantes 0):** `self_anon`, `supa_sbp_jaimepviccente`, `elevenlabs_api_key`, `cf_token_yrwokzjb`, `supa_sbp_dereckcito`.
- **Evidencia (solo nombres):** `hidden_files/fase5/coord_nombres_origen_2026-12-10.json`.
- Las 4 filas de origen D-1 existen en vivo hoy. La 5.ª (`supa_sbp_dereckcito`) se verificó además por ser el origen nombrado de `CANADA_PAT`.

## 4. Estado de validación por archivo (SÉ, re-hecho hoy sobre el paquete)

Método: PyYAML parsea cada YAML; el Python embebido se extrae del YAML ya parseado, se le quita la indentación del bloque (`textwrap.dedent`) y se compila; `replica_relay_config.py` se compila con `py_compile`; diff contra borradores fase 2 y contra finales fase 3; `grep eyJ` = 0 en los 6 archivos.

| Archivo | YAML parsea | Python embebido compila | vs borrador fase 2 / final fase 3 | eyJ |
|---|---|---|---|---|
| `medicion_semanal_actions_final.yml` | OK, `name: medicion-semanal`, `30 6 * * 0` | 2 bloques OK (340 + 35 l.) | Byte-idéntico al final fase 3 (sha256 `e7c2c93e…`); diff vs borrador fase 2 = solo cabecera (2 hunks, líneas 2 y 7–8) | 0 |
| `medir_limites_mensual_final.yml` | OK, `name: medir-limites`, `0 7 1 * *` | 2 bloques OK (261 + 33 l.) | Byte-idéntico al final fase 3 (sha256 `2c04bf6a…`); diff vs borrador fase 2 = solo cabecera (mismo patrón) | 0 |
| `replica_relay_config.yml` | OK, `name: replica-relay-config`, `0 */6 * * *` | Sin Python embebido (el código vive en el `.py`) | **Promovido en esta pasada: ver §4.1.** sha256 paquete `95230f49…` (fase 3: `36e1152e…`) | 0 |
| `replica_relay_config.py` | — (script) | `py_compile` OK (180 l.); dry-run probado en vivo en fase 3 (18:49 UTC, conteos 683/337/15 reproducidos) | Byte-idéntico al de fase 3 (sha256 `a681535a…`) | 0 |
| `vigia-espejo-canada.yml` | OK, `name: vigia-espejo-canada`, `*/10 * * * *` | 1 bloque OK (181 l.) | Byte-idéntico al final fase 3 (sha256 `c2653aaf…`) | 0 |
| `depositar_workflow_final.yml` | OK, `name: depositar`, solo `workflow_dispatch` | 1 bloque OK (35 l., heredoc `<<'PY'`) | Byte-idéntico al final fase 3 (sha256 `f936b15e…`, coincide con el informe fase 3); diff vs borrador D4 fase 2 = solo cabecera (6 → 18 líneas) | 0 |

### 4.1 Réplica — el único archivo final que NO existía en fase 3 (registrado, no inventado)

- En fase 3 la réplica quedó como **borrador**: su YAML lleva cabecera `BORRADOR, SIN DESPLEGAR / NO DESPLEGAR SIN LA PALABRA DE JARDINERO` y su propio informe (§7) lo llama "borrador preparado, probado en dry-run, sin desplegar". No existía ninguna versión FINAL de este YAML.
- Lo que se hizo en esta pasada, siguiendo exactamente la promoción que fase 3 aplicó a los otros archivos (borrador → final = solo cabecera): cambiar **únicamente las líneas 1–2** de la cabecera a `FINAL, PARA APLICAR POR NAVEGADOR` / `promovido a FINAL en fase 5 (2026-12-10, solo cabecera)… CON LA PALABRA DE JARDINERO`. Diff verificado: solo esas 2 líneas cambian; el mecanismo (cron, pasos, `secrets.COORD_ANON`, `scripts/replica_relay_config.py`) es byte a byte el de fase 3. El comentario del cuerpo que dice "borrador en hidden_files/fase3/…" se dejó tal cual (describe dónde vivía el archivo, no el estado del paquete).
- **Repo destino — INFIERO (no SÉ):** fase 3 no lo fijó explícitamente. Verificado por búsqueda: `replica_relay_config_NOTA.md` (fase 2) dice solo "en el repo", sin nombre; `ejec_replica_relay_2026-12-09.md` §7 dice "copiar el YAML a `.github/workflows/replica-relay-config.yml` y el script a `scripts/`", sin nombrar repo; el informe de ejecución fase 3 tampoco lo nombra. Se propone `Jaime393/miu-ecosistema` por: (a) los otros 4 workflows viven ahí; (b) el secreto `COORD_ANON` se crea una vez en ese repo y lo comparten los 5; (c) la cabecera del vigía llama a `miu-ecosistema` "el repo donde viven los demas workflows MIU". Es inferencia, no dato: el agente principal lo confirma con Jardinero antes de subirlo (si prefiere otro repo, el archivo es el mismo; solo cambian el destino y dónde se crea `COORD_ANON`).

### 4.2 Depositar — repo huésped INFIERO (registrado así por su propio informe)

El borrador D4 no fija en qué repo vive el workflow — solo la lista de repos que pueden RECIBIR depósitos (`Jaime393/miu-ecosistema`, `Jaime393/FranBot`). Su informe fase 3 (§3.1) propone `miu-ecosistema` "por ser el repo de auditoría y el que recibe los lotes". Se registra como INFIERO, igual que en fase 3; si Jardinero prefiere `FranBot` como huésped, el archivo es el mismo.

### 4.3 Depositar — `DRIVE_SA_KEY` nombrada pero no referenciada por el cuerpo (SÉ por grep)

- `grep secrets.` sobre el archivo devuelve solo `COORD_ANON`. `DRIVE_SA_KEY` aparece únicamente en los comentarios de cabecera (líneas 17 y 72) como prerrequisito "si se usa origen=drive".
- La rama `origen=drive` del código descarga por `https://drive.google.com/uc?id=<id>` con curl **sin** cabecera de autenticación (líneas 159–167). Es decir: tal como está escrito, esa rama solo funciona si el archivo de Drive es descargable por enlace público; la clave de servicio nombrada no se consume en el cuerpo. No es un bloqueo inventado ni una corrección hecha: se registra para que el agente principal lo tenga en cuenta al crear el secreto (crearlo no estorba; si el lote usa `origen=drive` con un archivo no público, esa rama fallará en el run).
- El resto del mecanismo no se tocó: solo informes de auditoría (`vehiculo: informe-auditoria`), repos/rutas permitidas, verificación sha256+bytes antes de comprometer, un solo commit por lote, recibo `deposito_entregado_<id>` en Coord.

### 4.4 Vigía — cabecera "BORRADOR FINAL" conservada tal cual

La línea 1 del archivo dice `Vigía espejo del retorno de Canada — BORRADOR FINAL, PARA APLICAR POR NAVEGADOR`. Es la redacción final que le dio fase 3 (su informe lo llama "archivo final"); se copió byte-idéntica, sin reescribirla. Su destino está explícito en su propia cabecera: `Jaime393/miu-ecosistema`, `.github/workflows/vigia-espejo-canada.yml`.

## 5. Orden de aplicación por navegador (para el agente principal)

1. **Secretos primero** (repo `Jaime393/miu-ecosistema`, Settings → Secrets and variables → Actions; valores a mano, nunca en el chat): los 13 nombres del §2.6. Sin `COORD_ANON` no corre ninguno de los 5; los 6 de D-2 pueden quedar pendientes (los medidores quedan en `secreto_ausente`, salvo que el workflow semanal los necesite para medir Tavily/Activepieces/Ably/Pusher).
2. **Archivos después** (github.com, una mano, una vez cada uno, rama `main`): los 5 YAML a `.github/workflows/` con los nombres de destino del §1, más `scripts/replica_relay_config.py` para la réplica. No por conector (403 `workflows`).
3. **Primeras ejecuciones:** réplica con `dry_run=true` (defecto) y luego `dry_run=false` solo con palabra; depositar con `dry_run=true` (defecto) y un lote de prueba; vigía corre solo cada 10 min al crearse (el job 6 de Coord sigue como primario); medición semanal: primer run domingo 2026-12-13 06:30 UTC; medir-límites: 2027-01-01 07:00 UTC.
4. **Bloqueos que siguen fuera de este paquete (no se resolvieron aquí):** los 15 conflictos de la réplica × 3 destinos son revisión humana (nada resuelto, ningún sufijo creado); la vía SQL de la réplica sigue bloqueada por el `statement_timeout` de 2 min (A-2); `CANADA_ANON` y los 6 de D-2 no tienen origen accesible hasta que Canada vuelva o se re-lean de los paneles de proveedor.

## 6. Archivos de esta pasada

- `hidden_files/fase5/paquete_yaml_navegador.md` — este manifiesto.
- `hidden_files/fase5/yaml_finales/` — los 6 archivos del §1.
- `hidden_files/fase5/coord_nombres_origen_2026-12-10.json` — evidencia del chequeo por nombre (§3; solo nombres, sin valores).

---
*Fase 5, paquete YAML para navegador: 5 YAML validados (YAML + Python embebido compilan, 0 `eyJ`), 13 secretos con origen, 4 filas Coord verificadas por nombre en vivo 2026-12-10. Réplica promovida solo de cabecera y repo destino INFIERO, registrados. Nada aplicado, nada subido. ρ(x) > 0. Zvvvvv.*
