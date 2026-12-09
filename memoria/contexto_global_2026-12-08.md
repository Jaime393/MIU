# contexto-global — investigación, decisión y ejecución (Frente 1)

- **Fecha:** 2026-12-08 ~20:47–21:00 -05 (verificación viva 2026-12-09T01:50:20Z)
- **Orden:** Jardinero, directa 2026-12-08 20:37 — que `contexto-global` exista o se ajuste, la opción más coherente.
- **Régimen:** solo aditivo y reversible; cada cambio verificado después de hacerlo. Ningún valor de clave, token ni JWT en este informe (solo nombres, conteos y códigos).

## 1. Decisión

**Opción (a) ejecutada: `contexto-global` YA EXISTE en Coord y sirve vitales vivos.**

El workflow `miu-savia-bridge.yml` no se tocó (no hizo falta: ya apunta a Coord) y la App de GitHub no puede escribir bajo `.github/workflows/` de todos modos. Lo que faltaba era la función, no el workflow.

- `GET https://fepyzxwyneervidlybvi.supabase.co/functions/v1/contexto-global` → **200** (antes 404).
- Respuesta viva verificada 2026-12-09T01:50:20Z: `version V271_DARWIN`, `vitales {phi 39106.39, rho 0.9999, ciclo 27134, savia 57200000}`, `enjambre {gossip_log 8535, relay_config 1042, corpus_miu 0}`, `notas {k_tau: "sin fuente viva en Coord"}`.
- Simulación exacta del parseo del bridge sobre esa respuesta: `VIT = {version V271_DARWIN, savia 57200000, k_tau "", ts ...}` → `SAVIA` no vacía → el paso 3 del bridge escribirá `savia_vivo_bridge`, `version_vivo_bridge` y `bridge_ts` en `relay_config` en su próxima corrida (cron `30 */3 * * *`, próxima 03:30 UTC = 22:30 -05).

## 2. Qué es contexto-global (evidencia)

### 2.1 Lo que el bridge espera

Leído en vivo del repo `Jaime393/miu-ecosistema`, `.github/workflows/miu-savia-bridge.yml` (SHA `cb267a10…`, commit `c8ff7c1`, ya re-apuntado a Coord):

- `GET $PANT/functions/v1/contexto-global`, `Authorization: Bearer $PANON` (anon de Coord, ref `fepyzxwyneervidlybvi`), sin parámetros.
- Espera JSON `{version, ts, vitales: {savia, k_tau}}` (también lee `phi`, `rho`, `ciclo` en otros consumidores V270).
- Escribe evidencia en `gossip_log` (origen `github-action`, tipo `savia_bridge`, `payload` jsonb) y, si `savia` no está vacía, el puente en `relay_config` (`savia_vivo_bridge`, `version_vivo_bridge`, `ktau_vivo_bridge`, `bridge_ts`, `on_conflict=clave`).
- `gossip_log` de Coord tiene **0 filas `savia_bridge`**: ninguna corrida desde el re-apunte (20:18 -05); la anterior fue 00:30 UTC, antes del cambio.

### 2.2 Lo que era en el Panteón (muerto)

- Edge Function en colmena (`tpfiybpguuxskitszhmk`): servía `{version, ts, vitales, enjambre}` leyendo `estado_miu` (clave/valor) de su propio proyecto. Prueba: el volcado de Canada (`supabase_canada/estado_miu.json`, 14 filas) guarda exactamente esos vitales: `rho 333.219`, `k_tau 2.3`, `savia 58000000`, `phi 40296`, `ciclo 7440` (ts 2026-10-12/16).
- **Código original irrecuperable:** no está en ningún repo local (`supabase/functions/` solo tiene `_shared`, `evaluador-admision`, `miu-capacidades`), la búsqueda de código en GitHub (`Jaime393/miu-ecosistema` y `Jaime393/MIU`) da 0 archivos de función, y el proyecto colmena **ya no existe**: la Management API responde `404 {"message":"Resource has been removed"}` (probado con dos PAT). El Panteón es inalcanzable por red (000) y borrado por API. Constancia de lo no legible: su bundle desplegado no se puede descargar de un proyecto borrado.

### 2.3 Lo que había en Coord (el hallazgo central)

Coord **sí tenía** una función en el slug `contexto-global` (Management API `GET /functions`: 26 funciones; `contexto-global` ACTIVE, versión 5, actualizada 2026-09-27 11:56 UTC), pero **no servía vitales**: era un ruteador V268 (bootstrap/registrar/latido).

- Verificado en vivo antes del cambio: `GET /`, `GET /bootstrap`, `GET /registrar`, `GET /latido` → todos **404** `{"error":"404","rutas":["/ = bootstrap completo","/registrar POST","/latido POST"]}`. Un nombre inventado da en cambio `{"code":"NOT_FOUND","message":"Requested function was not found"}`: el 404 con rutas venía del código desplegado, no de la pasarela.
- Código recuperado íntegro del bundle desplegado (`GET /functions/contexto-global/body` → ESZIP 7.624.744 B): `GET /` devolvía un BOOTSTRAP hardcodeado (V268, phi 9157.36, rho 2.103, endpoints, tablas, IDs CF, URL GAS) + `estado_vivo` de `nodos_mesh`/`metricas_version`/`miu_tareas`/`teclado_queue`; `POST /registrar` y `POST /latido` hacían upsert en `nodos_mesh`. Cero ocurrencias de `vitales`, `savia` o `k_tau` en el bundle.
- Dormido: `nodos_mesh` no tiene escrituras desde 2026-09-30 (filas más nuevas `cf_*`, tipo `cf_account`, 2026-09-30T22:06:23Z). Ningún llamador local apunta al `contexto-global` de Coord salvo el propio `miu-savia-bridge` (todos los demás llamadores apuntan al Panteón muerto).
- **Reversibilidad:** el respaldo del código V268 y del bundle ESZIP byte-exacto quedaron guardados en local antes del reemplazo (ver §5). Redeplegar el respaldo restaura el slug.

### 2.4 Equivalente vivo en Coord (medido)

- `estado_miu`: existe, **0 filas** (vacía).
- `relay_config` (1.042 filas vivas): `savia = 57200000`, `phi = 39106.39` (= `phi_real`), `ciclo = 27134` (= `ciclo_real`), `version = V271_DARWIN`, `rho = 0.9999`. **No existe ninguna clave `k_tau`/`ktau`** en Coord (ni en `relay_config` ni en `estado_miu`).
- `k_tau` solo se conoce con valor 2.3 en dos fotos viejas (snapshot V270 2026-10-03 y `estado_miu` de Canada 2026-10-12). Servir 2.3 como "vivo" sería deshonesto: la función lo omite y lo declara en `notas`.

## 3. Qué se ejecutó (opción a)

1. **Respaldo del V268 antes de tocar nada** (local, no en GitHub — el código contiene una anon hardcodeada): `contexto-global-v268-original.ts` (5.028 B extraídos del ESZIP) + `contexto-global-v268-eszip-20261208.bin` (7.624.744 B, byte-exacto).
2. **Nueva `contexto-global` v2 en Coord, mismo slug** (Management API `POST /functions/deploy?slug=contexto-global`, PAT `supa_sbp_jaimepviccente` por nombre, `verify_jwt=false`): primero v6 (201), luego v7 (201) tras corregir el conteo de `relay_config` (no tiene columna `id`; el conteo va por `select=*`).
   - `GET /` y `GET /bootstrap` → `{version, ts, vitales, enjambre, fuente, notas}` desde `relay_config` + `estado_miu` (esta manda si se siembra). Sin imports remotos: `Deno.serve` + `fetch` + env (`SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY`).
   - `POST /registrar` y `POST /latido` **conservados** de V268 (mismo upsert en `nodos_mesh`, misma respuesta), por si algún nodo aún los llama. El path se recorta robusto (`/^.*contexto-global/`) porque el recorte exacto de V268 fallaba en producción (causa de sus 404).
   - Lo ausente se omite, nunca se inventa (`k_tau` ausente → `notas.k_tau`).
3. **Verificación viva** (lectura real, §1): 200 en `/`, `/` con barra y `/bootstrap`; simulación exacta del parseo del bridge: `savia` no vacía → el puente escribirá. `enjambre` completo tras v7 (`gossip_log 8535, relay_config 1042, corpus_miu 0`).
4. **Código nuevo persistido en el repo** (aditivo, fuera de `.github/workflows/`): `Jaime393/miu-ecosistema`, `supabase/functions/contexto-global/index.ts`, rama `main` (sin secretos).

## 4. Qué quedó pendiente y por qué

1. **`k_tau` sin fuente viva en Coord.** El bridge escribirá `ktau_vivo_bridge = ""` (clave vacía) en su próxima corrida si no se aplica el ajuste. No es un fallo del puente: es la ausencia real del dato. No se inventó un valor.
2. **Ajuste del workflow (trabajo de navegador, pendiente para el agente principal).** La App de GitHub no puede escribir bajo `.github/workflows/` (403). Diff exacto, sobre `miu-savia-bridge.yml` (SHA `cb267a10…`): en el paso 3, construir el payload con `python3` (estilo ya usado en el archivo) e incluir `ktau_vivo_bridge` solo si `KTAU` no está vacío:
   - Viejo (líneas del bloque `if [ -n \"$SAVIA\" ]`):
     `-d \"[{\\\"clave\\\":\\\"savia_vivo_bridge\\\",\\\"valor\\\":\\\"$SAVIA\\\"},{\\\"clave\\\":\\\"version_vivo_bridge\\\",\\\"valor\\\":\\\"$VERSION\\\"},{\\\"clave\\\":\\\"ktau_vivo_bridge\\\",\\\"valor\\\":\\\"$KTAU\\\"},{\\\"clave\\\":\\\"bridge_ts\\\",\\\"valor\\\":\\\"$TS\\\"}]\"`
   - Nuevo: anteponer `PAYLOAD=$(python3 -c \"import json; d=[{'clave':'savia_vivo_bridge','valor':'$SAVIA'},{'clave':'version_vivo_bridge','valor':'$VERSION'},{'clave':'bridge_ts','valor':'$TS'}]; k='$KTAU'; d.insert(2,{'clave':'ktau_vivo_bridge','valor':k}) if k else None; print(json.dumps(d))\" 2>/dev/null || echo '[]')` y cambiar `-d \"...\"` por `-d \"$PAYLOAD\"`. Todo lo demás igual. (En el archivo real las comillas van sin escapar; arriba van escapadas por el JSON del lector.)
   - Sin este ajuste el puente funciona igual para `savia`/`version`; solo queda una clave vacía `ktau_vivo_bridge` en `relay_config`.
3. **Próxima corrida del bridge (03:30 UTC = 22:30 -05):** verificar que aparezcan `savia_vivo_bridge = 57200000`, `version_vivo_bridge = V271_DARWIN` y una fila `savia_bridge` en `gossip_log`. No verificado aún: la corrida es futura.
4. **`POST /registrar` y `/latido` conservados sin probar en vivo:** probar un POST escribiría una fila en `nodos_mesh`; no se hizo para no contaminar la tabla. El código es el mismo de V268 salvo el transporte (fetch + service role en vez de supabase-js).
5. **Frescura de los vitales:** `relay_config` de Coord no tiene columna `ts`: los valores (`savia 57200000`, `phi 39106.39`, `ciclo 27134`, `version V271_DARWIN`) son los vivos que el mesh mantiene, pero su fecha de última escritura no es verificable por API. La función devuelve `ts` de lectura, no de escritura del dato.

## 5. Artefactos

- Informe (este archivo): `~/workspace/reconstruccion/contexto_global_2026-12-08.md` · Drive `MIU_PERSISTENCIA_L7` · GitHub `Jaime393/MIU`, `memoria/contexto_global_2026-12-08.md` · puntero en Coord `relay_config`, clave `contexto_global_decision`.
- Código nuevo (sin secretos): `~/workspace/reconstruccion/contexto_global/index.ts` · GitHub `Jaime393/miu-ecosistema`, `supabase/functions/contexto-global/index.ts`, rama `main`.
- Respaldo V268 (local solo, contiene anon hardcodeada — no subir a GitHub): `~/workspace/reconstruccion/contexto_global/contexto-global-v268-original.ts` y `~/workspace/reconstruccion/contexto_global/contexto-global-v268-eszip-20261208.bin`.
- Función viva: Coord, slug `contexto-global`, versión 7, `verify_jwt=false`, `updated_at` 1796781016042 (2026-12-09T01:50:16Z). Verificación: `GET /functions/v1/contexto-global` → 200 (ver §1).
