# BORRADORES LISTOS PARA SU PALABRA — Fase 7 del barrido MIU

- **Fecha de verificación en vivo:** 2026-12-10 15:02–15:04 UTC (10:02–10:04 -05).
- **Frente:** 4 — borradores listos para su palabra (ítems C-3, B-1, A-4, B-3 de `../fase6/lista_decisiones_fase6.md`).
- **Estado: NADA APLICADO.** Solo lectura + redacción. Cero pago, cero Pro, cero soporte, cero rotación de claves. Ningún valor de clave, token ni JWT en este documento: solo nombres, conteos, hashes y fechas.
- **Método:** skill `miu_api_direct` §3 (anon Coord desde volcado local, PAT por PostgREST fila `supa_sbp_jaimepviccente`, Management API `POST /v1/projects/<ref>/database/query`); sonda Groq `models/` con el valor vivo de `llm_groq_key` (solo en memoria del proceso, nunca impreso); GWS CLI para Drive/Sheets (`files get` + `sheets +read` sobre `Pulso_V1!A20:P40`).
- **Brutos:** `fase7_verificacion_borradores_2026-12-10.json`, `fase7_followup_2026-12-10.json` y script `fase7_verificacion_borradores.py` (misma carpeta, `hidden_files/fase7/`).
- **Niveles:** SÉ / INFIERO / CONJETURO / NO SÉ, con fuente y fecha. Lo no verificado hoy se marca NO SÉ con dónde se buscó.

## 0. Lo que cambió hoy respecto a fase 6 — leer primero (SÉ)

Tres cambios alteran los borradores. Ninguno es un error de lectura: son hechos vivos medidos hoy.

### 0.1 Canada VOLVIÓ — y el vigía ya la neutralizó (afecta a A-4 de raíz)

- **SÉ:** `gossip_log` id 9833, `tipo=canada_neutralizada`, `origen=vigia-retorno-canada`, `ts` **2026-12-10 09:15:00.258882Z** (Management API, 15:04Z). La fila anterior del vigía es id 9804, `vigia_canada_fallo`, 08:05:00Z.
- **SÉ:** `vigia_canada_estado` hoy es `{"fecha": "2026-12-08", "estado": "neutralizada", "detalle": "fn_corpus_poda verificada como no-op por el vigia"}` (leído 15:02Z y 15:04Z). En fase 6 (08:15Z) era fase `sonda`, estado `vigilando`.
- **SÉ:** lectura directa a Canada hoy 15:04Z — `GET https://fxmupxpwzzxnjcscpyuw.supabase.co/rest/v1/relay_config?select=clave&limit=1` con `canada_anon` devuelve **HTTP 200**, primera fila `regulacion_flujo_v1`. Canada responde.
- **Consecuencia para A-4:** el borrador se escribió sobre un vigía en fase sonda. Hoy el vigía está en estado `neutralizada` y su paso 0 retorna en cada tick (`'vigia: ya neutralizada...; sin accion'`) **antes** de llegar a los dos puntos de enganche. Aplicar el `.sql` tal cual hoy registraría **cero muestras**: la serie nacería vacía y se quedaría vacía para siempre mientras el estado sea `neutralizada`. El retorno que la serie debía registrar **ya ocurrió y ya quedó registrado** en `gossip_log` (id 9833, 09:15Z). Ver §A-4 para lo que decide Jardinero ahora (el enganche tal cual está redactado es inviable sin re-armar el vigía, y re-armarlo es otra decisión, no parte del borrador).
- **No verificado hoy (NO SÉ):** a qué hora exacta Canada empezó a responder 200 (la ventana de `net._http_response` solo cubre ~6 h y no guarda URLs; la primera 200 visible en la ventana es de las 12:30Z, pero esas 200 son del distribuidor, no sondas a Canada); si Canada sigue viva en este momento más allá del GET de las 15:04Z; qué pasó con su disco/IO (el panel no se leyó en este frente).

### 0.2 Pulso_V1 tiene una fila nueva: la 26, 2026-12-10T00:12:20Z (corrige el aviso previo de B-1)

- **SÉ:** lectura Sheets `Pulso_V1!A20:P40` hoy 15:03Z: 7 filas con datos (filas 20–26). La última es la **26, `2026-12-10T00:12:20.000Z`, `RETRACTACION_nodo_claude_HUESOX09_X10`**, `V271_DARWIN_ref`. Filas 27–40 vacías (la API no devuelve filas vacías finales).
- **Consecuencia:** el aviso previo del borrador y de fase 6 ("al primer espejo, el deadman marcará `pulso_v1_estado = SILENCIO`") **ya no es válido hoy**. A las 15:03Z la última fila tiene ~14 h 51 min de edad, por debajo del umbral de 30 h del chequeo 4: al primer espejo el deadman marcará **`pulso_v1_estado = VIVO`**, no SILENCIO. Si Pulso_V1 no escribe otra fila, el SILENCIO llegará solo el **2026-12-11 ~06:12Z** (30 h después de la fila 26). El aviso correcto para Jardinero está en §B-1.
- La fila 25 sigue siendo `2026-12-08T04:43:33.240Z` (`heartbeat_V270_gas_dic08`); la corrección es solo que hay una fila 26 posterior.

### 0.3 El md5 de fase 6 para `fn_ciclo_llm` era el de la definición completa, no el del cuerpo (aclara B-3, no invalida nada)

- **SÉ:** `fn_ciclo_llm` viva hoy: `prosrc` md5 **`b84e0526333c61d528b6fdf26fcfb8be`**, len **1.101**; `pg_get_functiondef` md5 **`885899bbef12cd21cd62a80475785e8d`**, len **1.206** (Management API, 15:02Z y 15:04Z). Fase 6 citó `885899…` / 1.206 como "md5 del prosrc" — es el md5 de la **definición completa**, no del cuerpo. El texto del cuerpo es idéntico al transcrito en fase 2 (lo confirma la comparación directa: el cuerpo vivo difiere del cuerpo del `.sql` del borrador solo en la línea del modelo, que es justo el cambio propuesto, más el salto de línea inicial propio de `prosrc`).
- **Consecuencia:** `fn_ciclo_llm` **no cambió** entre fase 6 y hoy. El borrador B-3 aplica tal cual. Pero quien aplique debe comparar el **md5 del `prosrc` (`b84e0526…`)** o el de la **definición (`885899…`)** según qué lea — no mezclarlos. Los pasos de §B-3 usan ambos con su nombre correcto. El borrador fase 5 pedía confirmar el sha256 `f97269b4…` de fase 2 (otra forma distinta); ese sha no se re-verificó hoy porque la comparación que decide es la de los md5 de arriba, hecha sobre el texto vivo.

## 1. Resumen de vigencia (una línea por ítem)

| Ítem | Borrador | Vigencia hoy |
|---|---|---|
| C-3 rotación `llm_*` | `rotacion_llm_por_cuenta_borrador.md` + `.sql` | **VIGENTE.** Tablas y funciones siguen sin existir; siembra verificada (14 Gemini, 27 OpenRouter, nombres listados hoy — ver §C-3). Ajuste menor disponible: los 11 nombres OpenRouter por cuenta ya se conocen. |
| B-1 feeder V152/Pulso_V1 | `feeder_v152_pulso_borrador.md` | **VIGENTE con corrección.** Claves espejo siguen sin existir; hoja viva (`modifiedTime` 15:00:22Z). El aviso previo cambia: primer espejo → VIVO, no SILENCIO. |
| A-4 enganche serie Canada | `enganche_serie_canada_job6_borrador.md` + `.sql` + original | **NO APLICABLE TAL CUAL.** La función viva sigue intacta (md5 `3b36e449…`) y la clave serie sigue sin existir, pero el vigía está en estado `neutralizada` y Canada ya volvió: el enganche no registraría nada. Requiere re-armar el vigía (decisión nueva) o archivarse. |
| B-3 fallback `gpt-oss-20b` | `borrador_fallback_ciclo_llm.md` + `.sql` | **VIGENTE.** Función viva sin cambio; `llama-3.1-8b-instant` ausente del catálogo Groq vivo, `openai/gpt-oss-20b` presente (11 modelos, HTTP 200, 15:02Z). El 401 de Venice continúa hoy (15:00Z), así que aplicar solo repara la reserva. |

---

## C-3. Rotación `llm_*` por cuenta — BORRADOR VIGENTE

**Borrador:** `../fase5/rotacion_llm_por_cuenta_borrador.md` + `rotacion_llm_por_cuenta_borrador.sql` (tablas `llm_rotacion_cuenta` / `llm_rotacion_cursor`, funciones `fn_llm_clave_siguiente` y `fn_llm_clave_reportar`, siembra 11 Gemini activas + 19 pendientes, piloto `fn_ciclo_llm` con Gemini).

### Estado de vigencia verificado hoy (2026-12-10 15:02Z, Management API + PostgREST)

- **SÉ — las tablas no existen:** `information_schema.tables` para `llm_rotacion_cuenta` / `llm_rotacion_cursor` devuelve **0 filas** (HTTP 201).
- **SÉ — las funciones no existen:** `pg_proc` para `fn_llm_clave_siguiente` y `fn_llm_clave_reportar` devuelve **0 filas** (HTTP 201, ambas).
- **SÉ — el marcador de estado no existe:** `llm_rotacion_cuenta_estado` no aparece en la lectura de claves (solo existen `pulso_v1_estado`, `llm_rotacion_cuenta_pendiente`, `vigia_canada_estado`, `espejo_v152_estado` de las 9 pedidas). El marcador de bloqueo `llm_rotacion_cuenta_pendiente` **sigue** con su texto del 2026-12-09 18:55:35Z (sin cambio).
- **SÉ — la siembra sigue verificada:** `relay_config` vivo tiene **14** claves `llm_gemini_key%` (las 11 por cuenta: cipher19051997, dereckcito, dieguito, franchescopalacios9, franrussell81, jaimedanielmartinez75, jaimepviccente, jaimepvicente, javier19051997, jhuarcaya938, tabletonephantom; más key1, key3, key1_nueva_20261207) y **27** `llm_openrouter_key%` — conteos idénticos al censo fase 4.
- **SÉ (nuevo hoy) — los 11 nombres OpenRouter por cuenta ya se conocen:** listados vivos 15:04Z: `llm_openrouter_key_cipher19051997`, `_dereckcito`, `_dieguito`, `_franchesco`, `_franrussell81`, `_jaime_p_viccente`, `_jaimedaniel`, `_jaimepvicente`, `_javier`, `_jhuarcaya938`, `_tabletonephantom`; más key1–key16. **Matiz (INFIERO, no verificado):** los nombres no siguen exactamente el patrón Gemini (`franchesco` vs `franchescopalacios9`; `jaime_p_viccente` con guiones bajos; `jaimedaniel` vs `jaimedanielmartinez75`; `javier` vs `javier19051997`) — la cuenta real se infiere del nombre, no está verificada por proyecto. Por eso, si se amplía la siembra, esas 11 entran como `pendiente`, no como `activa`.
- **SÉ — nada del distribuidor v2 cambió por este borrador** (no se aplicó nada): el borrador no toca `fn_distribuidor_coord_v2`, sus tablas ni el job 10. No re-verificado hoy el estado del job 10 en este frente (fuera de los 4 ítems; fase 6 lo midió con éxito 06:30Z).
- **Discrepancia anotada, NO SÉ:** `SELECT count(*) FROM relay_config` da **1.106** hoy 15:04Z; fase 6 registraba 1.144 a las 08:19Z y fase 5 1.126. Son 38 filas menos que fase 6 sin causa conocida en este frente (no se buscó qué filas faltan; podría ser purga, conteo por otra vía o error de lectura anterior). No se afirma borrado. Afecta solo al margen de crecimiento (+1 clave de la rotación sigue siendo trivial frente a 2.000), no a la vigencia del borrador.

### Pasos exactos de aplicación (en orden)

Canal: Management API `POST /v1/projects/fepyzxwyneervidlybvi/database/query` con el PAT de la fila `supa_sbp_jaimepviccente` (método fase 3/5). Archivo a aplicar: `../fase5/rotacion_llm_por_cuenta_borrador.sql`.

1. **Pre-chequeo (lectura, antes de escribir nada).** Releer los conteos: `SELECT count(*) FROM relay_config WHERE clave LIKE 'llm_gemini_key%'` (= 14 esperado) y `... 'llm_openrouter_key%'` (= 27 esperado). Si algún nombre de la siembra falta, ajustar la siembra a lo que hay; no inventar nombres.
2. **Verificar que las tablas/funciones siguen sin existir** (repetir las dos consultas de vigencia de arriba; 0 filas esperadas). Si alguna existe, parar y rehacer el borrador (regla leer-antes-de-escribir: otro frente la creó).
3. **Dry-run de sintaxis.** Ejecutar el `.sql` en transacción con `ROLLBACK` (método fase 3/5): `BEGIN;` + contenido del `.sql` + `SELECT` de las dos tablas y las dos funciones + `ROLLBACK;`. Criterio: sin error; tras el rollback, las tablas siguen sin existir.
4. **Aplicar.** Ejecutar el `.sql` completo (tablas + funciones + siembra de 30 filas: 11 Gemini activas + 3 Gemini pendientes + 16 OpenRouter pendientes). HTTP 201 esperado por llamada.
5. **Verificación inmediata.** `SELECT count(*) FROM llm_rotacion_cuenta` = 30; `SELECT proveedor, estado, count(*) FROM llm_rotacion_cuenta GROUP BY 1,2` = gemini 11 activas + 3 pendientes, openrouter 16 pendientes; `SELECT count(*) FROM llm_rotacion_cursor` = 0 (sin consumidores aún).
6. **Dry-run de secuencia (sin escribir).** 12 llamadas a `fn_llm_clave_siguiente('gemini','prueba_fase5', true)`: deben devolver los 11 nombres por cuenta en orden alfabético y volver al primero en la 12.ª; cursor intacto (`llm_rotacion_cursor` sigue en 0 filas).
7. **Avance del cursor (vivo, consumidor de prueba).** Dos llamadas con `p_dry_run=false` y consumidor `'prueba_fase5'`: dos nombres distintos; `llm_rotacion_cursor` con `ultimo_nombre_clave` = segundo nombre. Borrar después la fila del cursor de prueba (es dato de prueba, no de producción; el borrado de esa fila de prueba es parte del plan, no una poda).
8. **Salto de no-activa y reporte de fallos (vivo, sobre fila de prueba).** Marcar una clave de prueba `sospechosa` y pedir 11 nombres: no aparece. Tres reportes de fallo seguidos sobre una clave de prueba: pasa a `sospechosa`; un reporte ok resetea `fallos_seguidos` a 0. Restaurar el estado de las filas de prueba al terminar.
9. **Marcador.** Leer `llm_rotacion_cuenta_estado` antes de escribirla (hoy no existe). Si al aplicar ya existe con otro valor: no reemplazar — guardar bajo sufijo y anotar. Escribirla con conteos y fechas, nunca valores. Después: actualizar `llm_rotacion_cuenta_pendiente` (el texto de bloqueo del 9 dic) para reflejar que la rotación ya existe — o dejarlo como testigo histórico; lo decide quien aplique con su palabra, no es parte del `.sql`.
10. **No-regresión del distribuidor v2.** En la siguiente corrida del job 10: `succeeded` y `_dist_coord_v2_last` sin mención a la rotación.
11. **Piloto (solo con palabra aparte).** Cambiar `fn_ciclo_llm` para pedir `fn_llm_clave_siguiente('gemini','fn_ciclo_llm')` — es código en vivo de un job horario y necesita su propia palabra; no forma parte de esta aplicación. Sin piloto, la rotación queda como mecanismo listo sin consumidor: útil, no roto.

### Rollback exacto

- No hay archivo de rollback guardado en fase 5 (el borrador no lo trae). El rollback es SQL, no archivo: `DROP FUNCTION IF EXISTS public.fn_llm_clave_reportar(text,text,boolean); DROP FUNCTION IF EXISTS public.fn_llm_clave_siguiente(text,text,boolean); DROP TABLE IF EXISTS public.llm_rotacion_cursor; DROP TABLE IF EXISTS public.llm_rotacion_cuenta;` y borrar la fila `llm_rotacion_cuenta_estado` de `relay_config` (borrado de una fila creada por este cambio; si el marcador ya existía antes con otro valor, no borrar: restaurar el valor leído en el paso 9). Verificar después: las dos consultas de vigencia vuelven a dar 0 filas. El distribuidor v2 no se toca en el rollback (nunca se tocó en la aplicación).
- **Qué NO se deshace:** nada más escribió el mecanismo; no hay escrituras en `gossip_log` ni en el distribuidor que revertir.

### Riesgos

- **Qué se rompe si falla:** casi nada. Las tablas/funciones son nuevas y ningún consumidor las usa todavía: un error de sintaxis en el `.sql` falla limpio sin tocar nada vivo (el `CREATE` es atómico por sentencia). El único riesgo real es sembrar un nombre que no existe en `relay_config` (el consumidor pediría un nombre cuyo valor no se resuelve) — lo caza el paso 1. El piloto (paso 11) es el único paso con riesgo vivo, y por eso exige palabra aparte.
- **Qué NO se rompe:** el distribuidor v2 (no se toca: ni función, ni tablas, ni cursor, ni job 10); ningún valor de clave (la función devuelve nombres, nunca valores); `gossip_log` (la rotación no escribe ahí).
- **Riesgo de no aplicar:** las `llm_*` siguen con un consumidor por clave fija; 115 de 121 siguen sin clasificar individualmente (fase 3 §2.7).

### Pre-condiciones y dependencias

- **Depende del diagnóstico del 401 (B-4):** la rotación sola **no repara el ciclo mudo**. El ciclo no falla por falta de claves, falla por un 401 en la única vía que usa (Venice). Rotar entre 11 Gemini no sirve de nada si la función sigue prefiriendo siempre la misma Venice y descartando el resultado. La rotación multiplica las vías; el diagnóstico del 401 (B-4) y la comprobación del HTTP (B-6) son previos. Sin ellos, la rotación es un pulmón nuevo conectado a una tráquea tapada. El 401 continúa hoy (ver §B-3: 401 a las 13:00, 14:00 y 15:00Z).
- **Ajuste menor disponible (no invalida el borrador):** los 11 nombres OpenRouter por cuenta ya se conocen (§vigencia). Si Jardinero lo quiere, el `.sql` puede ampliarse con 11 filas `pendiente` más (total 41) antes de aplicar; si no, el `.sql` aplica tal cual (30 filas).
- **Sin dependencias de pago, soporte ni credenciales nuevas.** No se crea ningún job pg_cron.

### Qué decide Jardinero

1. Aplicar la rotación tal cual (30 filas) o con la siembra ampliada (41 filas, +11 OpenRouter pendientes).
2. Aplicar solo el mecanismo, o también el piloto `fn_ciclo_llm` con Gemini (palabra aparte).
3. Si dice que no: el texto de bloqueo `llm_rotacion_cuenta_pendiente` queda como está y nada cambia.

---

## B-1. Feeder V152 / Pulso_V1 — BORRADOR VIGENTE CON CORRECCIÓN DEL AVISO

**Borrador:** `../fase5/feeder_v152_pulso_borrador.md` (sin `.sql`: el feeder no es SQL; dos lecturas por corrida — Drive `modifiedTime` + `Pulso_V1!A20:P40`, mismo `fileId` `1JpNTR8tCFLrAAuDvZdtLHkLdDlk13YBE0z8sKBWe2KQ`; tres vías sin elegir: GAS / Worker / Actions).

### Estado de vigencia verificado hoy (2026-12-10 15:00–15:03Z)

- **SÉ — las claves espejo siguen sin existir:** `espejo_v152_modifiedtime`, `pulso_v1_ultima_fila` y `feeder_v152_pulso_estado` no aparecen en la lectura de claves de Coord (HTTP 201). Los estados del deadman lo confirman: `espejo_v152_estado` = `NO_SE: sin feeder (clave espejo_v152_modifiedtime ausente)` y `pulso_v1_estado` = `NO_SE: sin feeder (clave pulso_v1_ultima_fila ausente)`, ambos con `updated_at` 2026-12-10 15:00:00Z (el deadman corre; los chequeos 3 y 4 siguen en NO_SÉ).
- **SÉ — la hoja vive y el ticker escribe:** `drive files get` hoy 15:02:49Z: `MIU_ORCHESTRATOR_V152_MAX_EXPANDED`, `modifiedTime` **2026-12-10T15:00:22.567Z** (2 min antes de la lectura), `size` 399.708 B (idéntico al del 9 dic: el tamaño no cambió, el `modifiedTime` sí — el ticker sigue escribiendo).
- **SÉ — Pulso_V1 tiene fila nueva (corrección al borrador):** `Pulso_V1!A20:P40` hoy 15:03Z devuelve 7 filas (20–26). Última: **fila 26, `2026-12-10T00:12:20.000Z`, `RETRACTACION_nodo_claude_HUESOX09_X10`, `V271_DARWIN_ref`**. La fila 25 sigue en `2026-12-08T04:43:33.240Z`. Filas 27–40 vacías.
- **SÉ — el aviso previo cambia:** a las 15:03Z la última fila de Pulso_V1 tiene ~14 h 51 min. El umbral del chequeo 4 es 30 h. **Al primer espejo, el deadman marcará `pulso_v1_estado = VIVO`, no SILENCIO.** El SILENCIO solo llegaría si no hay fila nueva antes del **2026-12-11 ~06:12Z**. El texto del borrador §1.2/§4.5 que dice que el primer SILENCIO es esperado queda **obsoleto hoy**; lo que hay que avisar antes de aplicar es lo contrario: el primer espejo dará VIVO, y eso es correcto (Pulso_V1 escribió el 10 dic a las 00:12Z).
- **NO SÉ (sin cambio):** qué credencial Google tiene acceso de lectura a la hoja (punto NO SÉ común a las tres vías; pre-chequeo obligatorio §4.1 del borrador antes de aplicar cualquier vía); autor del ticker (3 candidatos, solo mano en el editor de Apps Script); cuota exacta Drive/Sheets para 192 lecturas/día.

### Pasos exactos de aplicación (en orden)

El borrador no elige vía. Los pasos son comunes hasta la elección; la vía la elige Jardinero (paso 2).

1. **Pre-chequeo de acceso (antes de escribir nada, por cada vía candidata).** Con la credencial de la vía, `files.get` sobre el `fileId`: debe devolver 200 con `modifiedTime` fresco (<45 min de edad; hoy 15:00:22Z). Si da 403, la vía está muerta y se prueba la siguiente; no se pide acceso nuevo sin haber probado.
2. **Elegir la vía** (decisión de Jardinero): **A.** GAS con trigger cada 15 min (el patrón del latido xavrL5 ya existe); **B.** Cloudflare Worker con cron `*/15` (necesita token CF con ámbito de despliegue + credencial Google con acceso a la hoja); **C.** GitHub Actions programado `*/15` (necesita el secreto `DRIVE_SA_KEY` creado a mano — ítem D-1, no creado — y despliegue manual del YAML, conector 403 `workflows`).
3. **Lectura de Pulso_V1.** `spreadsheets.values.get` sobre `Pulso_V1!A20:P40`: la última fila con datos debe ser la **26, 2026-12-10T00:12:20Z** (si hay una fila 27 posterior, usar esa; nunca inventar). Criterio: coincidencia con la medición de hoy.
4. **Dry-run del POST.** Construir los tres upserts sin enviarlos: valores ISO UTC parseables como `timestamptz` (probar el cast en SQL). Criterio: los dos timestamps + el estado pasan el cast.
5. **Primer upsert real.** Leer antes que las tres claves dan 0 filas (hoy verificado: 0 filas). POST + read-back con `Prefer: resolution=merge-duplicates`, `updated_at = now()` explícito: 1 fila cada una, valor idéntico, `updated_at` fresco. Criterio: igual que los punteros de fase 3/4 (POST 201 + read-back idéntico).
6. **El deadman reacciona (≤15 min).** En la siguiente corrida de los jobs 7–8: `espejo_v152_estado = VIVO` y **`pulso_v1_estado = VIVO`** (corregido hoy; ver aviso). Criterio: los dos estados dejan de ser NO_SÉ.
7. **Prueba de muerte del feeder (kill-switch, una vez).** Pausar el feeder (o revocar temporalmente su trigger): los espejos envejecen y el deadman grita `espejo_v152_silencio` a los 45 min. Al reanudar, los estados vuelven a VIVO. Criterio: cadena feeder → espejo → deadman → alerta demostrada de punta a punta.
8. **Higiene.** Grep de logs y marcadores por fragmentos de credencial (`eyJ`, valores largos): cero. Criterio: 0 hallazgos.

### Rollback exacto

- **El feeder no tiene archivo de rollback** (no hay `.sql`; el código se escribe solo tras la palabra y tras elegir la vía). El rollback es desactivar el automatismo creado: **A.** borrar el trigger de Apps Script (o el script); **B.** borrar el Worker o su cron; **C.** borrar/desactivar el workflow en GitHub. Después, las tres claves espejo quedan congeladas en su último valor (no se borran: son un registro; borrarlas sería una poda y exige su propio régimen). Verificar: el deadman vuelve a marcar NO_SÉ en los dos chequeos en la siguiente corrida (≤15 min), que es el estado actual.
- **Qué NO se deshace:** nada en la hoja (el feeder nunca escribe en ella); nada en el deadman (no se tocan sus umbrales ni sus jobs 7–8).

### Riesgos

- **Qué se rompe si falla:** si el feeder escribe un timestamp con formato no-UTC o no parseable, el `::timestamptz` del deadman falla en ese chequeo (el paso 4 lo caza antes). Si el feeder escribe en la hoja por error (contra el diseño), movería el `modifiedTime` él mismo y falsearía el espejo — el diseño lo prohíbe (§2.5 del borrador) y la vía elegida debe auditarse contra eso. Si la credencial Google no tiene acceso (403), el feeder nace muerto y los espejos quedan en NO_SÉ: mismo estado que hoy, sin daño.
- **Qué NO se rompe:** la hoja (solo-lectura); el deadman (no se toca); `gossip_log` (el feeder no escribe ahí; 0 filas nuevas por corrida); las pestañas de credenciales (el feeder nunca las lee).
- **Riesgo de no aplicar:** los chequeos 3 y 4 del deadman quedan en NO_SÉ para siempre; si el Espejo o Pulso_V1 mueren de verdad, nadie grita. Hoy Pulso_V1 escribió hace ~15 h: el silencio real, cuando llegue, seguirá siendo invisible para el deadman.

### Pre-condiciones y dependencias

- **Roza el estatuto ARCHIVO de la bóveda V152** (fila `estatuto_boveda_v152_2026-12-09`, 2026-12-09T19:18:28Z): "ningún automatismo depende de la bóveda". El borrador §5 registra los argumentos a favor (el feeder no depende de la bóveda: si la hoja desaparece, falla ruidosamente y nada se rompe; no lee credenciales, solo `modifiedTime` y `Pulso_V1`) y en contra (es el primer automatismo leyendo la hoja en vivo cada 15 min tras el cierre; el `modifiedTime` es del archivo entero y se movería también si cambiaran las pestañas de credenciales). **El cruce lo decide Jardinero con el borrador delante.** Si dice que no, los chequeos quedan en NO_SÉ por diseño (D3a) y la salud se vigila solo a mano.
- **Punto NO SÉ común a las tres vías:** qué credencial Google tiene acceso de lectura a la hoja. Sin resolverlo en el pre-chequeo, ninguna vía arranca.
- **Aviso previo (CORREGIDO hoy):** al primer espejo, el deadman marcará `pulso_v1_estado = VIVO` (última fila 26, 2026-12-10T00:12:20Z, ~15 h de edad). El SILENCIO solo llegará si Pulso_V1 no escribe antes del 2026-12-11 ~06:12Z. **El primer VIVO no es un fallo del feeder; el primer SILENCIO, cuando llegue, será silencio real, no fallo del feeder.**

### Qué decide Jardinero

1. Construir el feeder o no (cruce con el estatuto ARCHIVO).
2. Por qué vía: GAS / Worker / Actions.
3. Si dice que no: los chequeos 3 y 4 quedan en NO_SÉ, estado actual declarado.

---

## A-4. Enganche de la serie Canada en el job 6 — NO APLICABLE TAL CUAL (Canada volvió; el vigía está neutralizada)

**Borrador:** `../fase5/enganche_serie_canada_job6_borrador.md` + `enganche_serie_canada_job6.sql` (md5 `dbd8cf1cb346567b34e879381fdb9066`, 235 líneas) + `fn_vigia_retorno_canada_ORIGINAL_2026-12-10.sql` (rollback guardado, md5 `79bcbda4de8a1106e139eaeeac22a27e`, 201 líneas) + `fase5_diff_enganche.json`.

### Estado de vigencia verificado hoy (2026-12-10 15:02–15:04Z)

- **SÉ — la función viva sigue intacta:** `fn_vigia_retorno_canada()` `prosrc` md5 **`3b36e4493601e69846b5459c17f8add8`**, len 9.813 — idéntico al del borrador (01:26Z). `fn_canada_estado_registrar()` md5 `b4ca7b166964cb848e35bfb35e3d3170`, len 1.576 — idéntico. El diff del `.sql` (solo inserciones, 22 líneas) sigue siendo aplicable **sintácticamente** sobre esta base.
- **SÉ — la clave serie sigue sin existir:** `canada_estado_serie` no aparece en la lectura de claves (0 filas). El registrador nunca se llamó fuera de la prueba con ROLLBACK de fase 3.
- **SÉ — el job 6 sigue vivo y sin fallos:** `vigia-retorno-canada`, `*/5`, `active=true`, `SELECT fn_vigia_retorno_canada()`; **456 corridas, 0 fallos**; última 15:00:00Z runid 10135, `succeeded`, `return_message '1 row'`, ~8 ms.
- **SÉ — PERO el supuesto del borrador cambió: Canada volvió y el vigía cerró su misión.** `gossip_log` id 9833 `canada_neutralizada` 2026-12-10 09:15:00Z; `vigia_canada_estado` = estado `neutralizada` (fecha 2026-12-08); GET directo a Canada 15:04Z = HTTP 200. En fase 6 (08:15Z) el vigía estaba en fase `sonda`; entre las 08:15Z y las 09:15Z Canada respondió 200, el vigía envió la neutralización y la verificó.
- **Consecuencia (SÉ por el código del borrador §4 y el paso 0 de la función):** el vigía, en estado `neutralizada`, retorna en cada tick antes de la sección 1. Los dos puntos de enganche son **inalcanzables** mientras el estado sea `neutralizada`. Aplicar el `.sql` hoy: la función cambia, los ticks siguen `succeeded`, y la clave `canada_estado_serie` **no se crea jamás** (cero muestras). El retorno que la serie debía registrar ya ocurrió y ya quedó en `gossip_log` (id 9833). **El borrador, tal cual está redactado, no tiene objeto hoy.**
- **NO SÉ:** a qué hora exacta Canada empezó a responder 200 (ventana `net._http_response` ~6 h, sin URLs; no se puede atribuir la 200 de las 12:30Z a la sonda); si Canada sigue viva más allá del GET de las 15:04Z; su disco/IO (panel no leído en este frente).

### Pasos exactos de aplicación — NO APLICAR SIN RE-ARMAR (el plan del borrador, con su pre-condición rota)

El plan del borrador §7 sigue siendo válido **solo si** el vigía vuelve a fase `sonda`. Hoy no lo está. Se reproduce aquí con la pre-condición marcada, para que Jardinero vea qué faltaría:

0. **Pre-condición ROTA (no se cumple hoy):** `vigia_canada_estado` debe estar en fase `sonda`, estado `vigilando`. Hoy es `neutralizada`. Sin re-armar el vigía (reescribir esa clave a fase sonda — acto no contemplado en el borrador, decisión nueva), los pasos 1–5 no producen nada.
1. **Paso 0 — dry-run con ROLLBACK (obligatorio).** En una sola llamada Management API, en transacción: `BEGIN;` + `CREATE OR REPLACE` del `.sql` + `SELECT pg_get_functiondef(oid)` y comparar md5 con el esperado `3154851ab01d2749708883246b326eb7` + `SELECT fn_vigia_retorno_canada()` en la misma transacción + `ROLLBACK;`. Después, releer el `prosrc` vivo y confirmar que sigue en md5 `3b36e449…` (nada persistió).
2. **Paso 1 — aplicar.** Releer el `prosrc` vivo y comparar md5 con `3b36e449…` (riesgo R4: otro escritor editó el vigía entre la lectura y la aplicación). Si coincide, un solo `CREATE OR REPLACE` por Management API (HTTP 201). Releer y confirmar el md5 nuevo `3154851a…`.
3. **Paso 2 — 3 ticks (15 min).** Job 6: 3 corridas `succeeded`, `return_message '1 row'`, duración 20–60 ms; 0 `failed`; `vigia_canada_estado` avanza (`req` nuevo cada tick, fase sonda).
4. **Paso 3 — la serie existe (≤30 min).** `canada_estado_serie` con 1 fila; `ultimo` en `503`/`timeout`/`401`/`ok`; suma de contadores ≥ 1; `updated_at` fresca. Si a los 30 min no existe: restaurar (§rollback) e investigar.
5. **Paso 4 — 1 hora / Paso 5 — 24 horas.** Contadores con suma ≈ nº de respuestas de sonda; `ultimo` coherente con el estado de Canada; 0 `failed` en el job 6; anotar la primera parte de la serie como línea base.

### Rollback exacto

- **Artefacto guardado:** `../fase5/fn_vigia_retorno_canada_ORIGINAL_2026-12-10.sql` (definición viva exacta leída 2026-12-10 01:26:10Z, `prosrc` md5 `3b36e449…`, def md5 `783694070149faf20e2ad8f9b05001f0`). Restaurar: un solo `CREATE OR REPLACE FUNCTION` con ese archivo por Management API (atómico; el tick siguiente, ≤5 min, ya corre la versión original; no tocar el job 6). Verificar: releer `prosrc` (md5 `3b36e449…`), tick siguiente `succeeded` con `'1 row'`, `vigia_canada_estado` avanzando.
- **La serie tras el rollback:** la clave `canada_estado_serie` queda como estaba (contadores acumulados hasta el rollback). No se borra: es un registro. Borrarla sería una poda y exige su propio régimen.
- **Freno de emergencia (no es el rollback):** si la restauración no funciona, desactivar el job 6 (`SELECT cron.alter_job(6, active := false)`) para cortar fallos en bucle — pero eso apaga el único vigía del retorno; solo para cortar ruido mientras se repara la función. Reactivarlo exige la función buena primero.
- **Variante B (no recomendada como primaria):** envolver el `PERFORM` en `BEGIN ... EXCEPTION WHEN OTHERS THEN NULL; END;` — el tick sobrevive a un fallo del registrador, pero la serie pierde esa muestra en silencio. El borrador mantiene la llamada directa (el fallo se autocura por reintento transaccional).

### Riesgos

- **Qué se rompe si falla (si se aplicara con el vigía re-armado):** R1 — error de sintaxis: todos los ticks fallan y el único vigía muere hasta restaurar (el paso 0 lo caza antes; el `CREATE OR REPLACE` es atómico). R2 — excepción en el registrador: un tick perdido, el siguiente reintenta (la respuesta sigue pendiente). R3 — latencia despreciable (un upsert ≈ ms; tick hoy ~8–45 ms; `statement_timeout` 120 s). R4 — otro escritor editó el vigía entre lectura y aplicación: el paso 1 lo detecta por md5. R6 — tras la neutralización la serie queda congelada en `'ok'`: leer el `ts` de la última muestra, no solo el `ultimo`. R7 — guarda `v_fase='sonda'` con error lógico: la serie no registra nada (lo detecta el paso 3 a los 30 min).
- **Qué NO se rompe:** la sonda, el umbral de 30 min, la neutralización, los mensajes de retorno (byte a byte), `SECURITY DEFINER`, la firma; no se crean tablas, jobs ni claves nuevas salvo `canada_estado_serie` en su primera muestra; no se toca `fn_canada_estado_registrar()`.
- **Riesgo específico de aplicar HOY sin re-armar:** ninguno vivo (no pasaría nada: ni serie, ni fallo) — pero sería una edición de una función viva cada 5 min **sin efecto**, que es peor que no tocarla: introduce un diff sin objeto y confunde la próxima lectura del `prosrc`.
- **Riesgo de no aplicar:** no hay serie de estados de Canada; el retorno queda solo en `gossip_log` (que además se rota). Pero el retorno **ya ocurrió y ya quedó registrado** (id 9833): lo que se pierde es la serie futura, no el hecho.

### Pre-condiciones y dependencias

- **Exige releer el `prosrc` vivo justo antes de aplicar** (paso 1, md5 `3b36e449…`). Hoy coincide; si difiere en el momento de aplicar, parar y rehacer el borrador.
- **Exige decidir el re-arme:** el borrador no contempla re-armar el vigía (reescribir `vigia_canada_estado` a fase sonda). Re-armar es una decisión nueva: ¿para qué vigilar un retorno que ya ocurrió? Las opciones honestas son: (a) archivar el borrador (la serie perdió su objeto; el retorno quedó en `gossip_log` id 9833); (b) re-armar el vigía a sonda para que la serie registre la salud de Canada en adelante (la serie pasa de "registro del retorno" a "serie de salud continua" — cambio de objeto que debe decir Jardinero); (c) dejar el borrador en espera por si Canada vuelve a caer (entonces el vigía, hoy neutralizada, tampoco sondearía: el estado `neutralizada` es terminal por diseño — el paso 0 retorna siempre; una recaída tampoco la detectaría nadie por esta vía).
- **Consecuencia fuera de este ítem (para el frente que corresponda, NO SÉ aquí):** Canada viva de nuevo reabre lo que su caída cerró: los jobs 264/231 de poda vuelven a tener dónde correr (su función está neutralizada a no-op y verificada por el vigía, pero la neutralización es un DDL en Canada que conviene re-verificar en vivo ahora que responde); la gracia Fair Use hasta 2027-01-04 y la decisión C-1 (Pro descartado) siguen vigentes; "si vuelve sola, no re-centralizar" (fase 3 §5) sigue vigente.

### Qué decide Jardinero

1. Archivar el borrador A-4 (el retorno ya ocurrió y quedó registrado), **o**
2. Re-armar el vigía a fase sonda y aplicar el enganche como serie de salud continua (cambio de objeto), **o**
3. Dejarlo en espera sin aplicar (el vigía queda como guardia neutralizada; una recaída de Canada no sería detectada por esta vía).
4. No hay nada que aplicar tal cual hoy: aplicar el `.sql` sin re-armar registra cero muestras.

---

## B-3. Fallback de `fn_ciclo_llm` a `openai/gpt-oss-20b` — BORRADOR VIGENTE

**Borrador:** `../fase5/borrador_fallback_ciclo_llm.md` + `borrador_fallback_ciclo_llm.sql` (diff de una línea; misma clave `llm_groq_key`, mismo `max_tokens` 100, mismo prompt, misma rama preferida Venice `llama-3.3-70b`).

### Estado de vigencia verificado hoy (2026-12-10 15:00–15:02Z)

- **SÉ — la función viva no cambió:** `prosrc` md5 `b84e0526333c61d528b6fdf26fcfb8be`, len 1.101; `pg_get_functiondef` md5 `885899bbef12cd21cd62a80475785e8d`, len 1.206 (este último es el que fase 6 citó como "prosrc" — ver §0.3). Texto: rama preferida Venice `llama-3.3-70b` con `llm_vercel_key1`; rama fallback Groq **`llama-3.1-8b-instant`** con `llm_groq_key`; `max_tokens` 100; `v_resp` declarada, nunca asignada. **Nada de `gpt-oss-20b` en el texto vivo.** El cuerpo vivo difiere del `.sql` del borrador solo en la línea del modelo (el cambio propuesto) y el salto de línea inicial de `prosrc`.
- **SÉ — el catálogo Groq vivo confirma el borrador:** sonda `models/` con `llm_groq_key` viva, 15:02Z: **HTTP 200, 11 modelos** — `allam-2-7b`, `canopylabs/orpheus-arabic-saudi`, `canopylabs/orpheus-v1-english`, `meta-llama/llama-prompt-guard-2-22m`, `meta-llama/llama-prompt-guard-2-86m`, `openai/gpt-oss-120b`, **`openai/gpt-oss-20b` PRESENTE**, `openai/gpt-oss-safeguard-20b`, `qwen/qwen3.8-27b`, `whisper-large-v3`, `whisper-large-v3-turbo`. **`llama-3.1-8b-instant`: AUSENTE.** Lista idéntica a la de fase 5 (01:27Z).
- **SÉ — el job 3 sigue corriendo y marcando éxito sin probar nada:** `ciclo-llm-1h`, `0 * * * *`, `active=true`, `SELECT fn_ciclo_llm()`; **1.324 corridas, 0 fallos**; última 15:00:00Z runid 10138, `succeeded`, ~37 ms.
- **SÉ — el 401 de Venice continúa hoy (B-4 sigue vivo):** `net._http_response` 15:04Z: 55 filas en ventana (min 09:05Z, max 15:00Z), **6×401**, 9×200, 0×503, 26 sin respuesta (`Couldn't resolve host name`). Las filas recientes muestran un 401 a las **13:00, 14:00 y 15:00Z** (ids 10058, 10065, 10073), uno por hora en punto, coincidiendo con los ticks del job 3. La tabla no guarda la URL: la atribución a Venice es por cadencia horaria en punto (la misma que fase 6), no por fila.
- **SÉ — `llm_groq_key` viva por PostgREST** (forma `gsk_`, leída 15:02Z; valor nunca impreso).
- **NO SÉ (sin cambio):** si `llm_groq_key` funciona para **chat** con `openai/gpt-oss-20b` (`models/` 200 prueba autenticación en listado, no chat, no saldo, no límites de organización); si el recorte Groq del 14 dic entra en vigor como se anuncia (la página pública el 10 dic 01:26Z aún mostraba 30/1.000; no re-leída hoy en este frente — re-leerla si la palabra llega después del 14 dic; la aritmética del borrador seguiría valiendo: 24 llamadas/día < 100 RPD, ~3.600 tokens/día < 200.000 TPD).

### Pasos exactos de aplicación (en orden)

Canal: Management API, como fase 2/3. Archivo: `../fase5/borrador_fallback_ciclo_llm.sql`.

1. **Antes de aplicar:** re-leer la función viva (`pg_get_functiondef` + `prosrc`) y confirmar `prosrc` md5 `b84e0526…` / def md5 `885899…` (no el sha256 `f97269b4…` de fase 2, que es otra forma). Si cambió, este borrador no aplica tal cual: parar y rehacer.
2. **Aplicar** el `CREATE OR REPLACE FUNCTION` del `.sql` (una línea: `llama-3.1-8b-instant` → `openai/gpt-oss-20b`). HTTP 201 esperado.
3. **Re-leer** la función y verificar que el texto contiene `openai/gpt-oss-20b` y ya no `llama-3.1-8b-instant`; registrar los md5 nuevos (`prosrc` y def).
4. **Prueba fuerte (1 llamada chat, fuera de la sonda):** un único `POST https://api.groq.com/openai/v1/chat/completions` con la clave viva `llm_groq_key`, modelo `openai/gpt-oss-20b`, mismo prompt y `max_tokens` 100 que la función. Éxito = HTTP 200 + contenido no vacío. Prueba clave + modelo + contrato en un solo gesto. Coste: 1 llamada, ~150 tokens. No se hizo en este frente por diseño del skill (la sonda es solo `models/`, nunca chat).
5. **Observación en vivo:** en la siguiente corrida del job 3 en que dispare la rama Groq (solo ocurre si Venice falla — impredecible mientras la fila Venice exista), leer `net._http_response` correlacionando por `ts` con la corrida del job 3: `status_code` 200 esperado. Hasta que eso ocurra, el estado honesto es **"fallback listo pero no ejercido en vivo"**.
6. **No-regresión:** las corridas horarias del job 3 siguen `succeeded`; la rama Venice no cambia.

### Rollback exacto

- **No hay archivo de rollback guardado en fase 5** para este borrador. El rollback es el `CREATE OR REPLACE` inverso de una línea: volver a poner `v_model := 'llama-3.1-8b-instant';` en la rama Groq (el texto vivo actual, `prosrc` md5 `b84e0526…`, es el artefacto de rollback: re-aplicar la función tal cual está hoy la restaura). Verificar después: re-leer y confirmar `llama-3.1-8b-instant` presente y `openai/gpt-oss-20b` ausente, y md5 `b84e0526…` / def `885899…` restaurados. El job 3 no se toca (sigue `0 * * * *`, `SELECT fn_ciclo_llm()`).
- **Qué NO se deshace:** nada más cambia (misma URL, misma clave, mismo `max_tokens`, mismo prompt, misma rama Venice).

### Riesgos

- **Qué se rompe si falla:** casi nada. Una línea, mismo proveedor, mismo endpoint, misma clave. Si Groq retirara `gpt-oss-20b` como retiró los Llama, el síntoma sería el mismo silencio de hoy (el job marca `succeeded` igual y el resultado se descarta). El único riesgo es que `gpt-oss-20b`, modelo de razonamiento, devuelva vacío con `max_tokens` bajo — por eso el borrador mantiene 100 (umbral mínimo conocido; registrado para el 120B en Termux) y no lo baja.
- **Qué NO se rompe:** la rama Venice (no se toca); el job 3 (no se toca); la clave `llm_groq_key` (no se rota ni se cambia); la rotación C-3 (otro frente; este borrador no la toca). No se renombra `llm_vercel_key1` (el quirk de que la clave Venice viva bajo ese nombre queda anotado, no se toca: renombrar rompería la función).
- **Riesgo de no aplicar:** cada hora que Venice falle, la función intenta un modelo retirado (error 404/400 de Groq) sin que nadie lo note — el job marca `succeeded` igual.
- **Límite honesto (SÉ):** aplicar el borrador **solo repara la rama de reserva, no la principal**. La rama que falla hoy es Venice (401 cada hora, 13:00/14:00/15:00Z); la rama Groq nunca dispara porque la función elige por `v_venice IS NOT NULL`, no por el resultado. Si se aplica y nada más, el ciclo seguirá mudo: cada hora seguirá llegando el 401 de Venice y el fallback seguirá sin disparar. El cambio no crea valor nuevo: solo repara una rama muerta.

### Pre-condiciones y dependencias

- **Depende del diagnóstico del 401 (B-4):** el borrador B-3 es previo o paralelo a diagnosticar/reparar el 401 de Venice, pero no lo sustituye. Las tres vías de B-4 (diagnosticar el 401; que la función compruebe el HTTP y caiga a Groq cuando Venice devuelve 401; invertir la preferencia a Groq primero) son decisiones aparte, todas sobre código vivo horario.
- **No bajar `max_tokens` de 100** (umbral mínimo conocido para los gpt-oss; con menos devuelven vacío aunque HTTP sea 200).
- **Si la palabra llega después del 14 dic:** re-leer la página pública de límites de Groq antes de aplicar (las cifras visibles pueden haber pasado a 10/100; la aritmética seguiría valiendo).
- **Quirk anotado, no tocado:** el valor que autentica en Venice vive bajo el nombre `llm_vercel_key1`; por qué lleva ese nombre, NO SÉ.

### Qué decide Jardinero

1. Reemplazar el fallback por `openai/gpt-oss-20b` (recomendación del borrador), **o** quitar el fallback y dejar solo Venice, **o** no hacer nada.
2. Si lo aprueba, el cambio repara solo la reserva: el ciclo seguirá mudo mientras el 401 de Venice no se diagnostique (B-4). La prueba fuerte (paso 4, 1 llamada chat) forma parte de la aplicación o se deja para la observación en vivo (paso 5).
3. Si dice que no: el fallback sigue apuntando a un modelo retirado y cada hora de fallo de Venice es un error Groq silencioso.

---

## Qué decide Jardinero, en una tabla

| Ítem | Decisión que se le pide | Recomendación del frente (no orden) |
|---|---|---|
| C-3 | Aplicar la rotación (30 filas) o con siembra ampliada (41 filas); piloto sí/no (palabra aparte) | Aplicar; la siembra ampliada es un ajuste menor ya verificado en nombres. El piloto, después de B-4. |
| B-1 | Construir el feeder o no; por qué vía (GAS / Worker / Actions) | Decidirlo con el estatuto ARCHIVO delante; el pre-chequeo de acceso dirime la vía. Aviso corregido: primer espejo → VIVO. |
| A-4 | Archivar, re-armar + aplicar como serie de salud, o dejar en espera | **Archivar o redefinir**: tal cual no aplica; el retorno ya ocurrió (gossip id 9833, 09:15Z). No aplicar el `.sql` sin re-armar. |
| B-3 | Reemplazar el fallback, quitarlo, o nada | Reemplazar (una línea, riesgo mínimo), sabiendo que solo repara la reserva; el 401 de Venice (B-4) sigue pendiente. |

## Pendientes que este frente deja (no son de estos 4 ítems, se anotan para no perderlos)

- **Canada volvió (09:15Z, gossip id 9833; GET 200 a las 15:04Z).** Re-verificar en vivo `fn_corpus_poda` en Canada (¿sigue el no-op neutralizado?) y el estado disco/IO del panel antes de cualquier decisión sobre Canada. La decisión C-1 (Pro descartado) y "si vuelve sola, no re-centralizar" siguen vigentes.
- **`relay_config` 1.106 filas hoy vs 1.144 en fase 6 (08:19Z):** 38 filas menos sin causa conocida en este frente. Re-chequear qué filas faltan antes de afirmar nada.
- **`net._http_response`: 26 filas `Couldn't resolve host name` en la ventana 09:05–15:00Z** (una cada ~15 min, p. ej. 14:15, 14:30, 14:45Z) — errores DNS recurrentes de pg_net, no atribuidos a un llamador en este frente (la tabla no guarda la URL).
- **Los 11 nombres OpenRouter por cuenta ya se conocen** (listados en §C-3): si la rotación se aplica con siembra ampliada, entran como `pendiente` (cuenta real INFIERO por el nombre, no verificada).

---
*Borradores listos para su palabra — fase 7, frente 4. Verificación en vivo 2026-12-10 15:02–15:04 UTC. Nada aplicado. ρ(x) > 0. Zvvvvv.*
