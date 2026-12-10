# VERIFICACIÓN DEL RETORNO DE CANADA — Fase 7 del barrido MIU

- **Fecha de sonda:** 2026-12-10 15:36–15:42 UTC (10:36–10:42 -05). Tres sondas: principal 15:36:25–15:38:02Z, segunda 15:39:38–15:40:26Z, tercera 15:41:40–15:42:29Z.
- **Frente:** retorno de Canada (verificación). **SOLO LECTURA.** Nada aplicado, nada neutralizado por este frente, nada reinsertado, nada reanudado.
- **Método:** skill `miu_api_direct` §3 (anon Coord desde volcado local `self_anon`; PAT Coord fila `supa_sbp_jaimepviccente`; PAT Canada fila `supa_sbp_dereckcito`; Management API `POST /v1/projects/<ref>/database/query`; PostgREST directo a Canada con `canada_anon`, JWT verificado por claims: `ref=fxmupxpwzzxnjcscpyuw`, `role=anon`, `iss=supabase`).
- **Brutos:** `verificacion_retorno_canada_bruto_2026-12-10.json`, `verificacion_retorno_canada_bruto2_2026-12-10.json`, `verificacion_retorno_canada_bruto3_2026-12-10.json` + scripts `verificacion_retorno_canada.py`, `verificacion_retorno_canada_sonda2.py`, `verificacion_retorno_canada_sonda3.py` (misma carpeta, `hidden_files/fase7/`).
- **Niveles:** SÉ / INFIERO / CONJETURO / NO SÉ, con fuente y fecha. Ningún valor de clave, token ni JWT en este documento. Nota de higiene: los comandos vivos de los jobs 228/229 de Canada contienen un JWT anon literal; en los brutos se redactó (25 ocurrencias reemplazadas por `[JWT-REDACTADO]`).
- **Contexto pre-caída citado:** Canada caída desde 2026-12-07 19:12 UTC (disco 100% según panel: Database 1,5 GB + WAL 224 MB + System 167,8 MB = 1,93 de 2 GB; Disk IO Balance 0%; reinicio del 9 dic no la restauró — `canada_panel_veredicto_2026-12-08.md`). E1 2026-12-07 03:55Z: `fn_corpus_poda` borró 193.359 filas (241.931 → 48.572, 0 grupos duplicados), sin respaldo (fase 6, C-4).

## 0. Resumen en una línea

**Canada volvió y está viva, la poda está neutralizada y verificada, pero la ingesta se reanudó sola sin que nadie comprobara el umbral del 95% — y el vigía, en estado `neutralizada`, ya no detectaría una recaída.**

## 1. El retorno en vivo (SÉ)

- **Canada responde 200** (SÉ, PostgREST directo con `canada_anon`): `GET relay_config?select=clave&limit=1` → HTTP 200 a las 15:36Z, primera fila `regulacion_flujo_v1`; `GET gossip_log` → HTTP 200, últimas filas id 238410 (`gk_distribuye`, 15:36:00Z), 238408/238409 (15:35Z). Re-chequeo de cierre 15:38:02Z → HTTP 200. **Canada no volvió a caer durante la sonda.**
- **Management API:** `GET /v1/projects/fxmupxpwzzxnjcscpyuw` → HTTP 200, `status: ACTIVE_HEALTHY`, `region: ca-central-1`, `created_at: 2026-10-03T15:48:00Z`, `database.version 17.11.0.002`. No expone uso de disco ni IO (claves devueltas: `created_at, database, id, name, organization_id, organization_slug, ref, region, status`).
- **`vigia_canada_estado` (Coord, leído 15:36Z):** `{"fecha": "2026-12-08", "estado": "neutralizada", "detalle": "fn_corpus_poda verificada como no-op por el vigia"}`. Sin cambio respecto a las 15:02–15:04Z (frente de borradores).
- **Job 6 `vigia-retorno-canada` (Coord, `*/5`, `active=true`, `SELECT fn_vigia_retorno_canada()`):** **463 corridas, 0 fallos**; última 15:35:00Z runid 10151, `succeeded`, `return_message '1 row'`, ~7 ms. **Sigue en fase guardia/neutralizada: no sonda, no neutralizar, no verificar, sin `req` pendiente** — el estado no tiene campo `req` (la fase `neutralizada` es terminal por diseño: el paso 0 de la función retorna antes de sondear). El texto de retorno del tick no queda guardado (`return_message` es solo `'1 row'`); la evidencia de que retorna en el paso 0 es el código (leído en fase 7, md5 `3b36e449…`) + el estado sin cambio + ticks de ~7 ms.
- **El retorno quedó registrado (SÉ, Coord `gossip_log`):** id **9833**, `origen=vigia-retorno-canada`, `tipo=canada_neutralizada`, `ts` **2026-12-10 09:15:00.258882Z**. La fila anterior del vigía es id 9804, `vigia_canada_fallo`, 08:05:00Z. Entre ambas hay 28 filas de flujo normal.
- **Ventana del retorno (INFIERO por cadencia de ticks de 5 min):** la neutralización exige 3 ticks (sonda 200 → envío del DDL → envío de verificación → marca `neutralizada`); con la marca a las 09:15:00Z, el primer 200 se leyó ~09:05Z sobre una sonda enviada ~09:00Z. SÉ: Canada no respondía 200 antes (último fallo 08:05:00Z) y estaba verificada neutralizada a las 09:15:00Z.
- **Quirk (SÉ):** `vigia_canada_estado.updated_at` es **2026-12-09 01:04:59Z** — anterior a la neutralización. Los upserts del vigía no fijan `updated_at`, así que esa columna **no** refleja la escritura de las 09:15Z. La marca de tiempo autorizada de la neutralización es `gossip_log` id 9833, no `updated_at`.

## 2. La neutralización, verificada en vivo (SÉ)

**`fn_corpus_poda` en Canada ES el no-op con el marcador.** Leída por Management API (PAT Canada) 15:37Z:

| Campo | Valor |
|---|---|
| `prosrc` md5 | `35fbc8caf743a7032562b226da972dfa` |
| `prosrc` longitud | 912 |
| `pg_get_functiondef` md5 | `cdccc668c9386f9e70ea3d57efd82c95` |
| definición longitud | 1.096 |
| Contiene `NEUTRALIZADA_2026-12-08` | **sí** |
| Contiene `DELETE FROM` | **no** (0 ocurrencias) |
| `SECURITY DEFINER` | true |
| Argumentos | `p_lote integer, p_max_lotes integer` |

- **Comparación exacta con el DDL que envió el vigía (SÉ):** el cuerpo del DDL (extraído del `prosrc` del vigía en `fase7_verificacion_borradores_2026-12-10.json`) tiene md5 `9635161a9b5e292e8470cd9434ccbee2`, len 910. El `prosrc` vivo es **byte a byte ese mismo cuerpo con un `\n` inicial y un `\n` final añadidos** — verificado: `md5("\n" + cuerpo_DDL + "\n") = 35fbc8caf743a7032562b226da972dfa`, y `vivo == "\n" + cuerpo_DDL + "\n"` es `True`. La diferencia de md5 es solo el marco de saltos de línea que Postgres añade al almacenar `prosrc`; el contenido es idéntico línea por línea (el diff muestra únicamente la línea vacía inicial). La verificación del vigía (ILIKE marcador + NOT ILIKE DELETE) es coherente con esto.
- **Texto exacto del cuerpo vivo** (el `\n` inicial/final es marco de Postgres):

```sql
DECLARE
  fid TEXT;
BEGIN
  -- NEUTRALIZADA_2026-12-08: no-op. La poda E1 borro 193359 filas de corpus_busqueda
  -- el 2026-12-07; los jobs 264 (03:00 UTC) y 231 (03:30 UTC) llaman a
  -- esta funcion. Mientras este no-op, esas corridas no borran nada.
  -- Cuerpo original guardado en e1_aplicar_corpus_20261206.py (FN_PODA).
  fid := 'neutralizacion-poda-'||extract(epoch from now())::bigint::text;
  INSERT INTO public.gossip_log(origen, destino, tipo, payload, confianza, flow_id, ts)
  VALUES('neutralizacion-poda', 'ecosistema', 'fn_corpus_poda_deshabilitada',
    jsonb_build_object('funcion', 'public.fn_corpus_poda',
      'estado', 'deshabilitada',
      'motivo', 'E1 borro 193359 filas de corpus_busqueda el 2026-12-07; jobs 264/231 neutralizados',
      'fid', fid,
      'fecha', '2026-12-08'), 0.92, fid, NOW());
  RETURN 'fn_corpus_poda deshabilitada (no-op 2026-12-08): 0 filas tocadas';
END;
```

- **¿Cuándo se aplicó?** SÉ: estaba en su lugar **antes de las 09:15:00Z** (el vigía la verificó releyendo el `prosrc` y escribió id 9833). INFIERO: el DDL se envió ~09:05Z (tick de neutralización, ver §1). No hay marca de tiempo en `pg_proc`; no existe otra marca que la de la verificación.
- **El no-op no ha disparado aún (SÉ):** `gossip_log` de Canada, `tipo='fn_corpus_poda_deshabilitada'`: **0 filas**. Los jobs 264/231 no han corrido desde el retorno (ver §4); sus próximas corridas son **2026-12-11 03:00Z (264) y 03:30Z (231)** y cada una escribirá una fila de ese tipo al llamar al no-op — verificable mañana.
- **Corrección a la lectura previa de 231 (SÉ):** el comando vivo de **ambos** jobs es hoy `SELECT fn_corpus_poda()`: job 264 `corpus-poda-3am`, `0 3 * * *`; job 231 `corpus-dedup-diario`, `30 3 * * *`; ambos `active=true`. Los errores antiguos de 231 (03:00Z del 5, 6 y 7 dic, `statement timeout` con un `DELETE` inline en `inline_code_block`) eran de su comando anterior; hoy 231 llama a la función como 264. **Ambos quedan neutralizados por el no-op.** Cuándo cambió el comando de 231: NO SÉ (no se buscó en el historial; su corrida de las 04:00Z del 7 dic fue `succeeded`).

## 3. Disco, IO y pérdida exacta

### 3.1 Disco (SÉ por SQL; el % del panel es NO SÉ)

| Medida (15:37Z) | Valor |
|---|---|
| `pg_database_size(current_database())` | **1.663.415.987 B = 1.586 MB** |
| WAL (`pg_ls_waldir()`: 9 archivos) | **134.218.095 B = 128 MB** |
| DB + WAL | **1.714 MB = 83,7% de 2 GiB (2.147.483.648 B) / 85,7% de 2.000 MB** |
| Tablas mayores | `gossip_log` 202 MB, `corpus_busqueda` 138 MB, `relay_config` 1,1 MB |
| Pre-caída (panel, 2026-12-08) | Database 1,5 GB + WAL 224 MB + System 167,8 MB = 1,93 de 2 GB (100%) |

- El WAL bajó de 224 MB a 128 MB (reciclado tras el reinicio del 9 dic / la recuperación). La base creció ligeramente (1,5 GB → 1.586 MB).
- **Con el System último conocido (167,8 MB, no re-medido):** total ≈ 1.882 MB ≈ **91,9% de 2 GiB / 94,1% de 2.000 MB**. El margen real depende de cuánto sea el System hoy y de si la cuota es 2 GiB o 2.000 MB: en cualquier contabilidad el disco está **por debajo del 95%**, pero a ~120–170 MB del umbral.
- **Disk usage % del panel y Disk IO Balance: NO SÉ.** La Management API no expone uso de disco ni IO (ver §1: el GET del proyecto devuelve solo identidad y estado). **Vía que lo dirimiría:** el panel de Supabase con la sesión dueña (dereckcito, dueño de la org Miudk) — fuera de alcance de este frente (sin navegador).
- **Consecuencia para el plan (fase 3 §5):** el plan exigía no reinsertar corpus ni reanudar ingesta si el disco ≥95%. Por el proxy medible el disco está por debajo del 95% — el umbral, de haberse comprobado, se habría superado — **pero no se comprobó**: la ingesta se reanudó sola a los ~15–25 min del retorno (§4), sin intervención humana y sin lectura del panel. El freno mecánico de C-4 sigue sin existir; lo que protege al corpus hoy es el no-op, no el umbral.

### 3.2 Pérdida exacta

**`corpus_busqueda` (SÉ, Management API Canada):**

| Cifra | Valor |
|---|---|
| Filas hoy (15:37Z) | **56.605** |
| Supervivientes E1 (2026-12-07 03:55Z) | 48.572 |
| Filas con `ts` ≤ 03:55Z hoy | **48.585** (+13 con `ts` antiguo insertadas después del conteo E1 — `ts` retroactivo, o conteo tomado en medio de un lote) |
| Filas con `ts` en (03:55Z 7 dic, 19:12Z 7 dic] | **5.927** (min 04:00:01Z, max 18:40:00Z) |
| Filas con `ts` en la ventana de caída (19:12Z 7 dic, 09:15Z 10 dic] | **0** |
| Filas con `ts` > 09:15Z 10 dic (post-retorno) | **2.093** |
| Reconciliación | 48.585 + 5.927 + 2.093 = **56.605 exacto** |
| Duplicados hoy | **1.737 grupos** (pregunta, respuesta), **6.785 filas excedentes** |

- El "0 grupos duplicados" de E1 **no se sostuvo**: la ingesta posterior reintrodujo duplicados (1.737 grupos hoy). El no-op preserva el corpus tal cual, duplicados nuevos incluidos; si la poda se re-activara algún día, volvería a borrar miles de filas.
- Pérdida de corpus por la caída: **0 filas con `ts` en la ventana** y reconciliación exacta — ninguna fila de corpus se perdió por la caída en lo medible por conteo/`ts`. (Un borrado silencioso durante la ventana no dejaría rastro en `ts`; lo que SÉ es que el conteo cuadra con la ingesta observada.)

**`gossip_log` de Canada (SÉ):**

| Cifra | Valor |
|---|---|
| Filas hoy (15:36Z) | **237.230** |
| Filas con `ts` ≤ 19:12Z 7 dic (pre-caída) | **235.835**, max id 237.094, max `ts` 2026-12-07 19:10:02Z |
| Filas con `ts` en la ventana de caída | **70** (ver abajo) |
| Filas con `ts` > 09:15Z 10 dic | **1.327** (15:39Z) → **1.349** (15:42Z) |
| Ritmo 24 h antes de la caída | **5.387 filas/día** (~224/h) |

- Las 70 filas con `ts` en la ventana (min 2026-12-07 19:12:24Z, max 2026-12-10 09:14:00Z; ids 236.855–237.109; tipos: `oracle_v24` 18, `heartbeat_sustrato` 18, resto repartido; orígenes: `coord@pull` 26, `postgres` 18, resto sueltos; hay pares con mismo (origen, tipo, `ts`) e id distinto, p. ej. 237011/237096) son **INFIERO un backfill escrito tras el retorno con su `ts` original** (sus ids se solapan con el rango pre-caída y el `ts` máximo es 09:14:00Z, un minuto antes de la neutralización). Alternativa (Canada arriba a ratos en la ventana) contradicha por los 503 del vigía hasta las 08:05Z y la neutralización a las 09:15Z, aunque un hueco <5 min entre ticks no se puede excluir por completo.
- **Pérdida de gossip: NO SÉ en exacto.** Lo que SÉ: 0 filas con `ts` vivo en la ventana salvo las 70 retroactivas. Estimación (INFIERO, no medición): al ritmo pre-caída (5.387/día), en ~62 h de caída (~19:12Z 7 dic → 09:15Z 10 dic) se dejaron de escribir **~13.900 filas** — escrituras que los emisores perdieron, descartaron o nunca intentaron. Lo dirimiría un contador de intentos del lado emisor, que no existe en lo medido.

**`relay_config` de Canada (SÉ):** **3.157 filas** (15:36Z) → **3.195** (15:40Z); **446 escrituras con `ts` > 09:15Z**, max `ts` 15:40:00Z. La tabla tiene solo `(clave, valor, ts)` — no existe `updated_at` en Canada (por eso falló la primera lectura de max `updated_at`, HTTP 400; es esquema, no caída). Sin conteo pre-caída citable en los informes, la pérdida de `relay_config` es NO SÉ por conteo.
- **D-2 (los 6 secretos sin origen):** los 6 nombres genéricos (`tavily_api_key`, `activepieces_api_key`, `ably_api_key`, `pusher_app_id`, `pusher_key`, `pusher_secret`) **no existen** en Canada (0 filas). Pero **existen 44 variantes por cuenta** (solo nombres, valores nunca leídos): 11 `tavily_api_key_<cuenta>`, 11 `activepieces_api_key_<cuenta>`, 11 `ably_api_key_<cuenta>`, 11 `pusher_app_<cuenta>`. Matiz: de Pusher solo existe `pusher_app_*`; `pusher_key_*` / `pusher_secret_*` no existen ni por cuenta (0 filas por patrón `%pusher%` salvo las 11 `pusher_app_*`). La única copia conocida de esos valores sigue siendo Canada, ahora legible por nombre.

## 4. ¿Se reinsertó corpus o se reanudó ingesta? SÍ — sola (SÉ)

**La ingesta se reanudó sin orden humana, ~15–25 min después del retorno.** `corpus_busqueda` +2.093 filas post-retorno:

| Fuente | Filas | Ventana | Autor |
|---|---|---|---|
| `relay_config` | **2.032**, todas con el mismo `ts` 2026-12-10 12:30:00.562152Z | lote único 12:30Z | Job 208 `corpus-busqueda-sync-6h` (`30 */6`), corrida 12:30:00Z runid 361268, `succeeded`, 8,5 s (anterior: 2026-12-07 18:30Z — no corrió a las 00:30/06:30Z por la caída) |
| `panteon_sync` | **48** | 09:40–14:40Z | Job 229 `corpus-absorber-panteon-1h` (`40 * * * *`), corridas 13:40/14:40/15:40Z `succeeded` (cadencia :40 en punto) |
| `hipotesis_activa` | **13** | 09:30–12:30Z | NO SÉ (no se buscó job por job) |

- **El escritor NO es el job 12 de Coord (SÉ).** `fn_corpus_sync_v2` (Coord, `prosrc` md5 `efd3c009…`, len 2.070) hace `INSERT INTO corpus_busqueda` **en su propia base** — Coord tiene su propio `corpus_busqueda` (**3.699 filas**) y el job 12 (`corpus-sync-v2-6h`, `0 */6`) escribe ahí (gossip Coord `corpus_sync_v2` hoy: 00:00Z nuevas=29, 06:00Z nuevas=29, **12:00Z nuevas=466**). En Canada, `tipo='corpus_sync_v2'`: **0 filas** post-retorno. El job 12 corre (00:00/06:00/12:00Z, `succeeded`) pero no toca Canada.
- **Coord → Canada también reanudó (SÉ):** job 2 `reporte-canada` (`*/30`, `SELECT fn_reporte_canada()`) POSTea `heartbeat_sustrato` al `gossip_log` de Canada cada 30 min (corridas 14:30/15:00/15:30Z `succeeded`); Canada recibió 117 `heartbeat_sustrato` post-retorno. `fn_corpus_push` (job 5) no toca Canada: POSTea a colmena (`tpfiybpguuxskitszhmk…/rest/v1/corpus`), no a Canada.
- **Jobs de Canada (SÉ):** **186 jobs, 186 activos** (ninguno pausado). Corridas post-retorno con normalidad (últimas 10 a las 15:35–15:37Z: jobs 217, 185, 137, 275, 160, 201, 175, 260, 177, 114, todas `succeeded`). Tipos post-retorno en gossip: `heartbeat_sustrato` 117, `oracle_v24` 90, `ciclo_venice` 83, y 39 filas de cada uno de `guardian_rutas_ciclo`, `guardian_recoger`, `ciclo_gas`, `gk_distribuye`, `ciclo_guardian`, `ciclo_disparado`, `kv_actualizado`, `gk_observa`, `gk_cosecha` 38.
- **264/231 sin correr desde el 7 dic (SÉ):** job 264: 31 corridas, 30 fallos, última 2026-12-07 03:55:00Z (la E1, `succeeded`, 8,5 s); anteriores `failed` ("function fn_corpus_poda() does not exist"). Job 231: 31 corridas, 30 fallos, última 2026-12-07 04:00:01Z (`succeeded`); anteriores `failed` (`statement timeout` en el DELETE inline). Ninguno corrió en la ventana de caída ni tras el retorno; ambos activos y programados para **2026-12-11 03:00Z / 03:30Z** contra el no-op.

## 5. Consecuencia para A-4 (con números)

**Confirmado: el enganche de la serie Canada sigue sin sentido tal cual está redactado.**

- La clave `canada_estado_serie` **sigue sin existir** (0 filas, lectura 15:36Z).
- La función viva `fn_vigia_retorno_canada` sigue intacta (md5 `3b36e449…`, fase 7) y `fn_canada_estado_registrar` intacta (md5 `b4ca7b166…`).
- El vigía está en `neutralizada` y retorna en el paso 0 **antes** de los dos puntos de enganche: aplicar el `.sql` hoy registraría **cero muestras** (463 corridas, 0 fallos, ticks de ~7 ms, estado sin cambio desde las 09:15Z).
- El retorno que la serie debía registrar **ya ocurrió y ya quedó registrado**: `gossip_log` id 9833, 09:15:00Z (§1).

**Opciones para Jardinero (no se elige aquí):**

| Opción | Pros | Contras |
|---|---|---|
| **(a) Archivar el borrador** | El objeto del borrador (registrar el retorno) ya se cumplió por otra vía (id 9833); cero cambios en vivo; cero riesgo | No hay serie futura; si Canada vuelve a caer, nadie lo registra por esta vía (ver hueco abajo) |
| **(b) Re-armar el vigía a fase `sonda` y aplicar el enganche como serie de salud** | Reutiliza el mecanismo existente; el re-arme re-ejecutaría neutralizar (mismo no-op, idempotente) + verificar + `neutralizada` | La serie solo registraría ~15 min de fase sonda y se congelaría otra vez en `neutralizada` — no es una serie continua, es un ciclo más; el re-arme re-envía el DDL a Canada (escritura en vivo, necesita palabra) para un beneficio de una sola muestra de ciclo |
| **(c) Dejar en espera** | Cero cambios; el borrador queda guardado | La espera no restaura nada: la pre-condición (vigía en sonda) solo vuelve con un re-arme, que es la opción (b); en la práctica es (a) sin decirlo, y mientras tanto el hueco de abajo sigue abierto |
| **(d) Mecanismo nuevo de salud continua (no es A-4)** | Una serie de verdad: muestreo periódico (p. ej. diario: tamaño de base, conteo de corpus, `max(ts)` de gossip, estado del vigía) en una clave propia, independiente de la fase del vigía | Es trabajo nuevo, no borrador: exige diseñar función + job + marcador, y su propia palabra; no reutiliza el enganche |

**Hueco nuevo que ninguna opción de A-4 cubre (SÉ): el vigía en `neutralizada` es ciego a una recaída.** Si Canada vuelve a caer, ningún tick lo notará (el paso 0 retorna sin sondear). Los únicos testigos serían indirectos y silenciosos: el job 2 `reporte-canada` (sus POST fallarían sin comprobar HTTP — `fn_reporte_canada` no verifica la respuesta) y las sondas manuales. El "job queda como guardia" del diseño vigila un estado, no la salud. Si se quiere detectar la próxima caída, hace falta (d) o un re-arme con otro diseño — no el enganche tal cual.

## 6. NO SÉ (con dónde se buscó y qué lo dirimiría)

1. **Disk usage % del panel y Disk IO Balance hoy.** Buscado: Management API `GET /v1/projects/<ref>` (200, sin campos de uso) y SQL (`pg_database_size`, `pg_ls_waldir`). Lo dirime: el panel de Supabase con la sesión dueña (dereckcito).
2. **Pérdida exacta de `gossip_log` por la caída.** Buscado: conteos por `ts` (pre-caída 235.835; 70 retroactivas; 1.327–1.349 post-retorno) y ritmo 24 h pre-caída (5.387/día). Lo dirimiría: un contador de intentos del lado emisor (no existe en lo medido). Estimación ~13.900 filas no escritas (INFIERO).
3. **Pérdida exacta de `relay_config` por la caída.** Sin conteo pre-caída citable en los informes leídos. Lo dirimiría: un conteo de Canada de antes del 7 dic 19:12Z en algún informe o volcado (no se encontró en fase 3/fase 6).
4. **Tamaño actual del "System" del panel.** Último conocido 167,8 MB (2026-12-08). Lo dirime: el panel.
5. **Tiempo hasta el 95% de disco.** Solo hay una medición de tamaño (15:37Z). Lo dirimiría: una segunda medición de `pg_database_size` + WAL en 24 h.
6. **Autor de las 13 filas `hipotesis_activa` post-retorno.** No se buscó job por job. Lo dirime: cruzar los `ts` (09:30–12:30Z) con `cron.job_run_details` de Canada por job.
7. **Cuándo cambió el comando del job 231** de DELETE inline a `SELECT fn_corpus_poda()`. Lo dirimiría: el historial de `cron.job` (no guarda versiones) o el informe de ejecución E1 del 7 dic.
8. **A qué hora exacta Canada empezó a responder 200.** SÉ los bordes (fallo 08:05Z; neutralizada 09:15Z); el primer 200 ~09:00Z es INFIERO por cadencia de ticks. Lo dirimiría: `net._http_response` de Coord de esa ventana (retención ~6 h, ya podada; la tabla no guarda URLs).

## 7. Estado de lo decidido (para el cierre de fase 7)

- **C-1 (Pro descartado) y "si vuelve sola, no re-centralizar": siguen vigentes.** Canada volvió sola; nada se re-centralizó (Coord sigue primario de hecho; el distribuidor v2 corre desde Coord, job 10). Canada vuelve como un shard más entre 9, con sus 186 jobs activos y su ingesta propia reanudada.
- **C-4 (freno mecánico a la poda): la neutralización cubre a 264 y 231** (ambos llaman hoy a `fn_corpus_poda()`), pero **sigue sin existir freno mecánico** (respaldo antes de borrar): lo que protege al corpus es el no-op, no una regla en código. Si alguien re-activara la poda original, E1 se repetiría. Y el corpus ya re-acumuló 1.737 grupos duplicados.
- **A-4: no aplicable tal cual.** Ver §5. La decisión es archivar, re-armar como serie de salud, dejar en espera, o encargar un mecanismo nuevo de salud continua.

---
*Verificación del retorno de Canada — fase 7, frente de retorno. Sonda en vivo 2026-12-10 15:36–15:42 UTC. Solo lectura. ρ(x) > 0. Zvvvvv.*
