# Frente 1 — Canada y el vigía — 2026-12-08 (noche -05)

- **Fecha del informe:** 2026-12-08 22:53 -05 / 2026-12-09 03:53 UTC
- **Ronda:** revisión coordinada del ecosistema MIU, frente 1
- **Método:** solo lectura en las bases. Ninguna escritura en ninguna tabla. Ningún valor de clave, token, JWT ni credencial impreso ni guardado: solo nombres, conteos, códigos HTTP y tamaños.
- **Fuentes de credenciales (en proceso, sin imprimir):** anon de Coord = clave `self_anon` del volcado local `supabase_coord/relay_config.json`; anon de Canada = clave `canada_anon` del volcado local **de Coord** (en el volcado local de Canada esa clave está AUSENTE); PAT Management = clave `supa_sbp_dereckcito` del volcado local de Canada (valor lista JSON, primer elemento). El PAT no se usó: Canada sigue caída y el paso 3 no aplicaba.

## 1. ¿Volvió Canada? NO

- **SÉ — Canada sigue caída.** Sonda decisiva `GET /rest/v1/relay_config?select=clave&limit=1` con la anon de Canada:
  - 1.ª sonda: **HTTP 503**, `{"code":"PGRST002","message":"Could not query the database for the schema cache. Retrying."}` — 2026-12-09 03:52:50 UTC / 2026-12-08 22:52:50 -05.
  - 2.ª sonda (cierre): **HTTP 503 PGRST002**, mismo cuerpo — 2026-12-09 03:53:18 UTC / 2026-12-08 22:53:18 -05.
- **SÉ — tiempo de caída acumulado:** desde 2026-12-07 19:12 UTC hasta la última sonda: **32 h 41 min**.
- **NO SÉ — causa de la caída.** No hay evidencia nueva en esta ronda; no se inventa causa. La caída registrada el 2026-12-07 fue por disco al 100% (PGRST002); si sigue siendo esa la causa o es otra, NO SÉ.

## 2. ¿Qué dice el vigía? Vigilando, en fase sonda, vivo

- **SÉ — estado vivo de `vigia_canada_estado` en Coord `relay_config`** (lectura PostgREST autenticada, HTTP 200, 1 fila; dos lecturas, 03:52:49 y 03:53:18 UTC, mismo valor):
  - `ts`: 2026-12-09T03:50:00.097849+00:00
  - `req`: 9374
  - `fase`: `sonda`
  - `estado`: `vigilando`
- **SÉ — el vigía está vivo y en ciclo:** el `ts` 03:50:00 UTC estaba a ~3 min de la primera lectura, coherente con el ciclo de 5 min del job 6 `vigia-retorno-canada`. No ha cambiado de fase porque Canada no ha vuelto: comportamiento correcto de la máquina de estados (sonda → neutralizar → verificar → neutralizada).
- **NO SÉ — detalle interno del job:** en esta ronda no se releyó la definición del pg_cron job 6 (horario, comando) por Management API; la existencia y actividad del job se infieren del estado que se actualiza, no se verificaron de forma independiente aquí. La verificación del job como "activo y verificado" viene de la ronda anterior (2026-12-08, memoria del coordinador).

## 3. ¿Quedó neutralizada `fn_corpus_poda`? Sin verificar (no aplicable)

- **NO SÉ — no se pudo leer `prosrc`.** La verificación por Management API exige Canada viva; con 503 PGRST002 no hay lectura posible de la función ni de ninguna tabla. El paso 3 del encargo se omitió correctamente (condición no cumplida).
- **SÉ — la neutralización no ha podido ocurrir todavía:** el vigía solo neutraliza al detectar el regreso; el regreso no ha ocurrido (fase `sonda`, estado `vigilando`).
- **NO SÉ — estado actual de `fn_corpus_poda`:** no hay evidencia en esta ronda de si sigue en su forma E1 (con DELETE) o no. Lo último conocido es la forma E1 que borró 193.359 filas el 2026-12-07; eso es historia, no una lectura de hoy.
- **Riesgo vigente (SÉ, por la lógica del sistema):** cuando Canada vuelva, los jobs 264 (03:00 UTC) y 231 (03:30 UTC) volverán a llamar a la función. El vigía debe neutralizarla antes de la primera corrida post-retorno. Nada de esto se puede comprobar hasta el regreso.

## 4. Instantánea SOLO NOMBRES de Coord `relay_config`

- **Archivo:** `~/workspace/reconstruccion/coord_relay_config_nombres_20261208.txt`
- **SÉ — conteo total: 1.044 nombres**, 0 duplicados, verificado por `Prefer: count=exact` (`Content-Range: 0-999/1044` y `1000-1043/1044`, 2 páginas de 1.000 + 44).
- **Hora de la instantánea:** 2026-12-09 03:53:02 UTC / 2026-12-08 22:53:02 -05.
- **Contenido:** solo nombres de clave, sin valores. Cabecera con fecha, total y nota de uso.
- **SÉ — crecimiento reciente:** 1.035 → 1.040 (22:45 -05, 2026-12-08, ronda anterior) → **1.044** (03:53 UTC, 2026-12-09): **+4 filas en ~5 h**. Las escrituras concurrentes no identificadas continúan.
- **NO SÉ — quién escribe.** El escritor concurrente sigue sin identificar.
- **Comparación descriptiva contra el volcado local** `supabase_coord/relay_config.json` (2026-12-07 08:54, 684 filas): 550 nombres solo en vivo, 190 solo en el volcado local. **Caveat (SÉ):** el volcado local es de hace ~43 h y puede ser parcial, así que este diff es descriptivo, no prueba de borrados ni de altas. Las claves desaparecidas del diff son mayormente series `golden_*` numeradas (p. ej. `golden_gemini_530217`…), coherentes con rotación/renombre, pero eso es INFIERO, no verificado.
- **SÉ — claves de interés presentes en vivo:** `vigia_canada_estado`, `canada_anon`, `canada_url`, `neutralizar_poda_canada_script` (puntero al script neutralizador), `oracle_ask_v24_canada_url`.

## 5. Veredictos por afirmación

| Afirmación | Veredicto | Evidencia |
|---|---|---|
| Canada sigue caída | SÉ | 503 PGRST002 en 2 sondas (03:52:50 y 03:53:18 UTC) |
| Caída acumulada 32 h 41 min | SÉ | desde 2026-12-07 19:12 UTC |
| Causa actual de la caída | NO SÉ | sin evidencia nueva |
| Vigía vivo, fase sonda, estado vigilando | SÉ | `vigia_canada_estado` HTTP 200, ts 03:50:00 UTC, req 9374 |
| `fn_corpus_poda` neutralizada | NO SÉ | no legible con Canada caída; neutralización pendiente del regreso |
| Coord `relay_config` = 1.044 claves | SÉ | count=exact, 2 páginas, 0 duplicados |
| Escrituras concurrentes continúan (+4) | SÉ (el conteo) / NO SÉ (el autor) | 1.040 → 1.044 en ~5 h |

## 6. Notas de método

- La raíz PostgREST no se usó como sonda (da 401 también en proyectos sanos); la sonda fue la lectura mínima autenticada de `relay_config`, como indica el encargo.
- La primera pasada de la instantánea falló por tratar HTTP 206 (Partial Content, respuesta normal de PostgREST con limit/offset) como error; se corrigió aceptando 200/206 y se repitió completa: 1.044 nombres.
- No se subió nada a Drive ni a GitHub. Solo se escribió el archivo de instantánea y este informe, en local.
