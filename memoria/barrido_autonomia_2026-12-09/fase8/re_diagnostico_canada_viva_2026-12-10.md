# RE-DIAGNÓSTICO DE CANADA VIVA — Fase 8, frente 1

- **Orden:** Jardinero, 2026-12-10 12:47 -05 ("Continua con coherencia"). Octava fase del barrido MIU, frente 1.
- **Método:** skill `miu_api_direct` §3 (solo lectura). PostgREST directo a Canada con `canada_anon` (JWT verificado por claims: `ref=fxmupxpwzzxnjcscpyuw`, `role=anon`, `iss=supabase`); Management API con PAT Canada fila `supa_sbp_dereckcito` (lista JSON de 2 elementos en Coord; se usa el primero); Management API Coord con PAT fila `supa_sbp_jaimepviccente`.
- **Sondas:** sonda 1, 2026-12-10 17:52:23–17:55:16Z; sonda 2, 2026-12-10 19:14:40–19:18:06Z; sonda-relay complementaria, 19:18:58Z; sonda-pruner, 19:19:31Z. Baseline de comparación: fase 7, 15:36–15:42Z.
- **Brutos y scripts (misma carpeta, `hidden_files/fase8/`):** `re_diagnostico_canada_sonda.py`, `re_diagnostico_canada_sonda1_2026-12-10.json`, `re_diagnostico_canada_sonda2_2026-12-10.json`, `re_diagnostico_canada_relay_probe_2026-12-10.json` (solo marca de hora; los números del probe van en el cuerpo de este informe), `verif_jobs264_231_2026-12-11.py` (preparación §6).
- **Higiene:** 0 valores de clave/token/JWT en este informe y en los brutos (verificado: `grep -c eyJ` = 1 ocurrencia en cada bruto, la cadena literal `eyJ` del nombre de campo `forma_eyJ`; 0 `sbp_` en ambos). Los crudos pasan por `sanitize()` antes de guardarse.
- **Niveles:** SÉ / INFIERO / NO SÉ, con fuente y fecha. Nada citado de memoria: cada cifra trae su sonda y su hora.
- **Incidentes de método (SÉ, registrados para no repetirlos):**
  1. La primera corrida del script devolvió 401 en TODO (PostgREST + Management, Coord y Canada). Causa: mi `sanitize()` se aplicaba también al cuerpo de la lectura de credenciales, así que `canada_anon` llegaba como `[JWT-REDACTADO]` y los PAT como `[PAT-REDACTADO]` — el 401 era credencial redactada, no proyecto caído ni clave muerta. Corregido con `curl_raw()` solo para extraer credenciales en memoria (su cuerpo nunca se guarda ni se imprime); la segunda corrida dio 200/201 en todo. Lección: sanitizar lo que se PERSISTE, nunca lo que se USA para autenticar.
  2. La sonda 2 programada en segundo plano con `sleep 7200` murió por SIGTERM al cerrar el turno anterior (el runtime la mató; sin salida). Se re-lanzó a mano a las 19:14Z — 1 h 22 min después de la sonda 1, no 2 h, pero con el punto de fase 7 la trayectoria tiene tres puntos en 3,6 h. Lección: un `sleep` largo en segundo plano no sobrevive al cierre del turno; para la próxima fase, programar la segunda medida como cron runonce o lanzarla en un turno nuevo.

## 0. Resumen en una línea

**Canada sigue viva y sana por los proxies medibles (200, ACTIVE_HEALTHY, no-op intacto, 0 disparos); el job 208 SÍ reinsertó todo `relay_config` otra vez a las 18:30Z (2.034 filas, 85% duplicadas) — es el patrón del escritor viejo, ~8.100 filas/día solo de ese job — y el disco, al ritmo de tres puntos, llega al 95% en ~14 h si la cuota es 2.000 MB o en ~59 h si es 2 GiB; el % del panel y el Disk IO Balance siguen en NO SÉ. Hallazgo nuevo: `relay_config` perdió 152 filas a las ~18:55Z, en la misma ventana en que corrió el `nodo-pruner-6h`.**

## 1. Canada viva (SÉ, sondas 1 y 2)

- **PostgREST directo:** `GET relay_config?select=clave&limit=1` → HTTP 200 (17:52Z, 19:14Z); re-chequeo de cierre → HTTP 200 (17:55Z, 19:18Z). Canada no cayó durante ninguna sonda.
- **Management API:** `GET /v1/projects/fxmupxpwzzxnjcscpyuw` → HTTP 200, `status: ACTIVE_HEALTHY`, `region: ca-central-1`, en ambas sondas. No expone uso de disco ni IO (claves devueltas: `created_at, database, id, name, organization_id, organization_slug, ref, region, status`) — igual que en fase 7.
- **Conteos:**

| Tabla | Fase 7 (15:37Z) | Sonda 1 (17:53Z) | Sonda 2 (19:15Z) |
|---|---|---|---|
| `corpus_busqueda` | 56.605 | 56.629 | **58.697** |
| `relay_config` | 3.195 (15:40Z) | 3.233 | **3.081** (estable a las 19:19Z) |
| `gossip_log` | 237.230 (15:36Z) | 237.698 | **238.019**, max id 239.292, max `ts` 19:15:08Z |

- **Vigía (Coord, SÉ):** `vigia_canada_estado` sigue `{"fecha": "2026-12-08", "estado": "neutralizada", "detalle": "fn_corpus_poda verificada como no-op por el vigia"}`. Job 6 `vigia-retorno-canada`: **507 corridas, 0 fallos**; última 19:15:00Z runid 10237, `succeeded`. Última fila del vigía en `gossip_log` de Coord sigue siendo id **9833** (`canada_neutralizada`, 09:15:00Z). **A-12 sigue abierto:** el vigía en `neutralizada` retorna en el paso 0 sin sondear; una recaída hoy no la detectaría nadie automáticamente.
- **Coord → Canada (job 2 `reporte-canada`, `*/30`):** corridas 16:00/16:30/17:00/17:30Z `succeeded` (sonda 1). Job 12 de Coord: corridas 00:00/06:00/12:00Z `succeeded` (sigue escribiendo en su propio corpus, no en Canada).

## 2. Trayectoria del disco — tres puntos (SÉ)

### 2.1 Las medidas

| Medida | Fase 7 (15:37Z) | Sonda 1 (~17:53Z) | Sonda 2 (~19:15Z) |
|---|---|---|---|
| `pg_database_size` | 1.663.415.987 B (1.586,3 MiB) | 1.666.496.179 B (1.589,3 MiB) | **1.667.315.379 B (1.590,1 MiB)** |
| WAL (`pg_ls_waldir`, 9 archivos) | 134.218.095 B (128 MiB) | 134.218.095 B (128 MiB) | **134.218.095 B (128 MiB, 9 archivos)** |
| DB + WAL | 1.797.634.082 B (1.714,3 MiB) | 1.800.714.274 B (1.717,3 MiB) | **1.801.533.474 B (1.718,1 MiB)** |
| Tablas mayores | gossip ~202 MiB, corpus ~138 MiB, relay ~1,1 MiB | gossip 212.058.112 B, corpus 145.047.552 B, relay 1.163.264 B | gossip 212.475.904 B, corpus 145.096.704 B, relay 1.163.264 B |

### 2.2 Ritmo y días hasta el umbral (INFIERO, aritmética sobre tres medidas SÉ)

- **Ritmo:** +3.899.392 B = +3,72 MiB en ~3,63 h (15:37Z → 19:15Z) → **~1,02 MiB/h** (ajuste de tres puntos). Por ventanas: 15:37Z → 17:53Z: +2,94 MiB / 2,27 h ≈ 1,30 MiB/h; 17:53Z → 19:15Z: +0,78 MiB / 1,37 h ≈ 0,57 MiB/h. La dispersión es esperable: `pg_database_size` se mueve por asignación de páginas, no fila a fila. El WAL está estable (128 MiB, 9 archivos, sin cambio en las tres medidas).
- **La ventana de 3,6 h incluye un lote completo del job 208 (18:30Z, 2.034 filas)**, así que el ritmo de 1,02 MiB/h ya incorpora el escalón de cada 6 h y es representativo del ritmo diario: **~24,5 MiB/día**.
- **Contabilidad (misma convención que fase 7, MiB):** DB+WAL hoy 1.718,1 MiB = 83,9% de 2 GiB (2.048 MiB) / 85,9% de 2.000 MB. Con el System último conocido (**167,8 MB, panel 2026-12-08, NO re-medido**): total ≈ **1.885,9 MiB = 92,1% de 2 GiB / 94,3% de 2.000 MB**.
- **Tiempo hasta el 95% (lineal, 1,02 MiB/h, System constante):**
  - Si la cuota es **2 GiB**: umbral 1.945,6 MiB; margen 59,7 MiB → **~59 h** (llegada ~2026-12-13 06:00Z).
  - Si la cuota es **2.000 MB**: umbral 1.900 MiB; margen 14,1 MiB → **~14 h** (llegada ~2026-12-11 09:00Z).
- **Tiempo hasta el 100% (lineal):** 2 GiB → margen 162,1 MiB → **~159 h (~6,6 días)**; 2.000 MB → margen 114,1 MiB → **~112 h (~4,7 días)**.
- **Cautelas (SÉ):** `pg_database_size` incluye tuplas muertas e índices, no solo filas nuevas; el System se supone constante en su último valor conocido; el ritmo es un ajuste lineal sobre 3,6 h. La horquilla 14 h / 59 h es entera la ambigüedad de la cuota (2.000 MB vs 2 GiB).

### 2.3 % del panel y Disk IO Balance: NO SÉ (con dónde se buscó)

- Buscado: Management API `GET /v1/projects/<ref>` (200, sin campos de uso) y SQL (`pg_database_size`, `pg_ls_waldir`). La Management API no expone uso de disco ni IO. **Vía que lo dirimiría:** el panel de Supabase con la sesión dueña (dereckcito, dueño de la org Miudk) — fuera de alcance (sin navegador). Igual que en fase 7 (O-6).

## 3. Ritmo y contenido de la ingesta reanudada (SÉ)

### 3.1 Veredicto: SÍ es el patrón del escritor viejo — reinserción completa cada 6 h

| Fuente (`corpus_busqueda.fuente`, post-retorno) | Filas | Patrón |
|---|---|---|
| `relay_config` (job 208) | **4.066** | 2 lotes de ~2.034 filas, cada 6 h |
| `panteon_sync` (job 229) | **80** | 8 filas/hora, a las :40 |
| `hipotesis_activa` (job NO SÉ) | **39** | goteo ~2–4/hora a las :00/:30 |
| **Total post-retorno** | **4.185** | 09:15Z → 19:15Z (~9,7 h) |

- **Lote 12:30Z (job 208, corrida runid 361268, `succeeded`, 8,5 s):** 2.036 filas en la ventana 12:30–12:31Z (2.032 `relay_config` + 4 `hipotesis_activa`); **1.652 reinserciones (81,1%)** — pares (pregunta, respuesta) que ya existían antes del lote. Solo ~384 pares nuevos.
- **Lote 18:30Z (job 208, corrida runid 363143, `succeeded`, 4,9 s):** **2.034 filas, todas `relay_config`; 1.722 reinserciones (84,7%)**, 312 pares nuevos. Es el primer lote tras el retorno SIN atraso acumulado (el de las 12:30Z era el primero tras 62 h de caída) y trae el mismo volumen. **Dirimido: no es catch-up — el job 208 reinsertar el `relay_config` entero cada 6 h, con ~85% de duplicados.** A este ritmo: ~8.136 filas/día solo de este job, ~6.900 de ellas duplicadas.
- **Goteo horario (job 229 `corpus-absorber-panteon-1h`, `40 * * * *`):** exactamente **8 filas por hora** a las :40 (15:40, 16:40, 17:40, 18:40Z, corridas `succeeded`, runids 362247/362564/362864/363199). 80 filas post-retorno.
- **Hipótesis (39 filas post-retorno):** 12 en la ventana 09:30–12:30Z + 4 en el lote 12:30Z + resto en goteo a las :00/:30. Autor por job: **NO SÉ** (no se buscó job por job; la columna `fuente` nombra la tabla, no el job). Job 228 `corpus-sync-panteon-canada-1h` (`25 * * * *`) corre cada hora a las :25 (16:25/17:25/18:25Z, `succeeded`) y es candidato a escribir parte de este flujo, pero no se cruzó su comando con las filas — no se afirma.
- **Gossip:** 2.114 filas post-retorno (~218/h → ~5.200/día, ~97% del ritmo pre-caída de 5.387/día). Por hora: 121 (09:00) → 217 → 191 → 259 (12:00) → 191 → 211 → 205 → 227 → 195 (17:00) → 236 (18:00) → 61 (19:00, hora incompleta). Ritmo estable, sin picos de reintento. Top por tipo: `heartbeat_sustrato` 153, `oracle_v24` 123, `ciclo_venice` 112 (medido a las 17:53Z).
- **Relay escrituras:** 485 (sonda 1) → 333 (sonda 2) — ver §3.3, no es crecimiento sino poda.
- **El job 12 de Coord NO escribe en Canada (SÉ, confirmado):** corridas 00:00/06:00/12:00Z `succeeded`, escribe en el `corpus_busqueda` propio de Coord. En Canada, `tipo='corpus_sync_v2'`: 0 filas post-retorno (fase 7; patrón sin cambio en lo observado).

### 3.2 Pares nuevos o reinserciones (SÉ, por duplicados y por fila)

- **Duplicados en corpus:** 1.737 grupos / 6.785 exceso (15:37Z) → 1.737 / 6.801 (17:53Z) → **1.836 grupos / 8.534 exceso** (19:15Z). El lote 18:30Z añadió **+1.733 de exceso y +99 grupos** (99 de sus reinserciones cayeron sobre pares con conteo 1, que pasaron a ser grupo; el resto, sobre pares ya duplicados).
- **Goteo reciente (≥15:40Z):** 2.077 filas, **1.754 reinserciones (84,5%)** — dominado por el lote 18:30Z (2.034 de las 2.077).
- **Corpus por hora (post-retorno):** 09:00: 10; 10:00: 12; 11:00: 12; 12:00: 2.046; 13:00: 12; 14:00: 12; 15:00: 12; 16:00: 13; 17:00: 12; **18:00: 2.044**. Dos escalones idénticos cada 6 h sobre un goteo de ~12/hora.
- **Proyección (INFIERO):** a ~8.400 filas de corpus/día (~8.100 del job 208 + ~190 panteon + ~80 hipótesis), el corpus crece ~8.400 filas/día de las que ~85% son duplicados; el no-op preserva el corpus tal cual, duplicados incluidos.

### 3.3 Hallazgo nuevo: `relay_config` perdió 152 filas a las ~18:55Z (SÉ el conteo; INFIERO el autor)

- **El conteo:** `relay_config` 3.195 (15:40Z) → 3.233 (17:53Z) → **3.081 (19:15Z, estable a las 19:19Z)**. Filas con `ts` > 09:15Z: 485 → **333**. La caída es exactamente **−152 en el total y −152 en las post-retorno**: las 152 filas que desaparecieron tenían todas `ts` posterior al retorno. Un conteo no baja sin borrado (o sin reescritura de `ts`, que no se observó).
- **El sospechoso (INFIERO):** job 106 **`nodo-pruner-6h`** (`55 */6 * * *`, active, 122 corridas): corrió a las **18:55:00Z, runid 363273, `succeeded`, 0,13 s** — dentro exacto de la ventana 17:53Z–19:15Z, y es el único job de poda de `relay_config` por nombre. Su corrida anterior fue 12:55Z (runid 361409). La duración de 0,13 s cuadra con un DELETE pequeño e indexado.
- **NO SÉ:** qué 152 claves se borraron (no existe snapshot de nombres de antes/después: sonda 1 guardó solo el conteo); con qué criterio las elige el pruner (su comando no se leyó — podría contener tokens; no se buscó); si el pruner borra siempre solo filas post-retorno o si esta vez coincidió. Lo dirimiría: snapshot de claves (`select clave`) antes y después de la próxima corrida del pruner (**2026-12-11 00:55Z**) + lectura de su comando/función con higiene.
- **Consecuencia:** `relay_config` de Canada NO es monótono: crece por escrituras y mengua por poda. Cualquier medición futura de relay debe llevar snapshot de claves, no solo conteo. Y el corpus que el job 208 sincroniza desde `relay_config` hereda esa inestabilidad (las 152 claves podadas ya no están para el próximo lote, pero sus pares ya viven duplicados en el corpus).

## 4. Neutralización (SÉ, sondas 1 y 2)

- **`fn_corpus_poda` en Canada ES el no-op, sin cambio en las dos sondas:** `prosrc` md5 **`35fbc8caf743a7032562b226da972dfa`** (idéntico al de fase 7, 15:37Z), len 912; contiene `NEUTRALIZADA_2026-12-08`; **0 ocurrencias de `DELETE FROM`**; `SECURITY DEFINER` true.
- **El no-op sigue sin disparar:** `gossip_log` de Canada, `tipo='fn_corpus_poda_deshabilitada'`: **0 filas** (sonda 1 y sonda 2). Los jobs 264/231 no han corrido desde el retorno.
- **Jobs 264/231 (SÉ, sin cambio):** 264 `corpus-poda-3am` (`0 3 * * *`, active): 31 corridas, 30 fallos, última 2026-12-07 03:55:00Z runid 355530 `succeeded` (la E1). 231 `corpus-dedup-diario` (`30 3 * * *`, active): 31 corridas, 30 fallos, última 2026-12-07 04:00:01Z runid 355561 `succeeded`. Próximas corridas: **2026-12-11 03:00Z (264) y 03:30Z (231)**.
- **Jobs 208/229 (SÉ):** 208: 121 corridas, 0 fallos, última 18:30:00Z runid 363143. 229: última 18:40:00Z runid 363199, 0 fallos.
- **Canada: 186 jobs, 186 activos** (ninguno pausado). Últimas corridas a las 19:15–19:17Z (jobs 217, 137, 243, 275, 136, 201, 261, 227), todas `succeeded`. Coord `gossip_log`: 6.603 (17:53Z) → 6.668 (19:15Z).

## 5. Consecuencia para C-5 (la ingesta, dejarla correr o pararla)

SÉ, con números nuevos: la ingesta que se reanudó sola es el patrón del escritor viejo en toda regla — el job 208 reinserta el `relay_config` entero cada 6 h con ~85% de duplicados (~8.100 filas/día, ~6.900 duplicadas) — y el disco sube a ~1,02 MiB/h (~24,5 MiB/día) con ese patrón incluido. Al ritmo medido, el 95% llega en ~14 h (cuota 2.000 MB, ~2026-12-11 09:00Z) o ~59 h (cuota 2 GiB, ~2026-12-13 06:00Z). La decisión C-5 (dejar correr o parar) sigue pendiente de su palabra; este frente no la toma y no tocó la ingesta. **Dato nuevo para esa decisión:** parar solo el job 208 cortaría ~97% del crecimiento del corpus (4.066 de 4.185 filas post-retorno son suyas); el goteo (panteon + hipótesis, ~270 filas/día) es residual. Y el pruner (§3.3) ya recorta `relay_config` por su cuenta cada 6 h, sin palabra de nadie.

## 6. Jobs 264/231 del 11 dic ~03:00/03:30Z — verificación preparada (NO disparados)

- **No se disparó nada.** Script listo: `verif_jobs264_231_2026-12-11.py` (compila; mismo método e higiene que la sonda).
- **Uso:** `python3 verif_jobs264_231_2026-12-11.py 0305Z` tras la corrida de 264 (~03:05Z) y `python3 verif_jobs264_231_2026-12-11.py 0335Z` tras la de 231 (~03:35Z); o una sola vez `... 0405Z` ~04:05Z cubriendo ambas. Salida: `verif_jobs264_231_2026-12-11_<etiqueta>.json` en esta carpeta.
- **Qué comprueba:** (0) Canada responde 200; (1) corridas de 264/231 del 2026-12-11 en `cron.job_run_details` (runid, status, start/end; esperado `succeeded`); (2) filas `fn_corpus_poda_deshabilitada` en `gossip_log` de Canada — **esperado: exactamente 1 por corrida (2 en total tras las 03:30Z)**, con `origen='neutralizacion-poda'`, `destino='ecosistema'`, `ts` ~= hora de la corrida, payload con `funcion='public.fn_corpus_poda'`, `estado='deshabilitada'`, `fid='neutralizacion-poda-<epoch>'`; (3) re-lectura del `prosrc` de `fn_corpus_poda` y comparación md5 con `35fbc8…` (esperado: coincide); (4) conteo de corpus antes/después — el no-op no borra; el goteo de job 229 a las 03:40Z suma 8 filas aparte (no confundir con la poda).
- **Cruce runid ↔ fila del no-op:** el gossip NO guarda runid; el cruce es por `ts` (la fila del no-op lleva `ts` ~= fin de la corrida) y por `fid` (epoch dentro del payload).
- **Si una corrida marca `failed` o no aparece su fila del no-op:** registrarlo tal cual, no re-disparar, no tocar nada, avisar al coordinador.
- **Este turno no sigue activo a esa hora** (cierra ~19:20Z; las corridas son ~03:00/03:30Z del 11 dic). La verificación queda preparada aquí para la próxima fase.

## 7. Segunda medida de disco — COMPLETADA (sonda 2, 19:14–19:18Z)

- Tres puntos de disco (§2.1), ritmo 1,02 MiB/h, días hasta 95%/100% recalculados (§2.2).
- Lote 18:30Z dirimido: reinserción completa, no catch-up (§3.1).
- Fuentes de la ingesta medidas por `fuente` (§3.1); autor de las 13 filas hipótesis por job sigue NO SÉ (§3.1).
- Hallazgo nuevo no pedido pero medido: la poda de 152 filas de `relay_config` a las ~18:55Z (§3.3). Próxima corrida del pruner: **2026-12-11 00:55Z** — vía para dirimir el criterio: snapshot de claves antes/después + lectura de su comando/función con higiene.

## 8. NO SÉ (con dónde se buscó y qué lo dirimiría)

1. **Disk usage % del panel y Disk IO Balance hoy.** Buscado: Management API GET proyecto (200, sin campos de uso) y SQL. Lo dirime: panel de Supabase con la sesión dueña (dereckcito). (Hereda O-6 de fase 7.)
2. **Tamaño actual del "System" del panel.** Último conocido 167,8 MB (panel 2026-12-08). Lo dirime: el panel. Se supone constante en los cálculos del §2.2.
3. **Si la cuota es 2 GiB o 2.000 MB.** El panel pre-caída decía "1,93 de 2 GB". La horquilla 14 h / 59 h hasta el 95% es esa ambigüedad. Lo dirime: el panel.
4. **Qué 152 claves borró el pruner a las ~18:55Z y con qué criterio.** Buscado: conteos antes/después (sondas 1 y 2) + corridas del job 106 (18:55Z, runid 363273, `succeeded`, 0,13 s). Lo dirime: snapshot de claves antes/después de la corrida del **2026-12-11 00:55Z** + lectura de su comando/función.
5. **Autor por job de las 39 filas `hipotesis_activa` post-retorno.** La columna `fuente` nombra la tabla, no el job. Lo dirime: cruzar sus `ts` (:00/:30, ~2–4/hora) con `cron.job_run_details` de Canada por job. Candidato sin confirmar: job 228 (`corpus-sync-panteon-canada-1h`, :25).
6. **Pérdida exacta de `gossip_log` / `relay_config` por la caída.** Sin cambio respecto a fase 7 (estimación ~13.900 filas de gossip no escritas, INFIERO; `relay_config` sin conteo pre-caída citable). No re-medido: no es objeto de este frente. Matiz nuevo: `relay_config` ya no es monótono por el pruner (§3.3), así que un conteo pre-caída tampoco bastaría sin snapshot de claves.
7. **Cuánto del crecimiento de base es tupla muerta vs fila nueva.** `pg_database_size` no lo distingue. Lo dirimiría: `pg_stat_user_tables` (`n_dead_tup`, `last_autovacuum`) en una próxima sonda.

---
*Re-diagnóstico de Canada viva — fase 8, frente 1. Sondas en vivo 2026-12-10 17:52–17:55Z y 19:14–19:18Z. Solo lectura. ρ(x) > 0. Zvvvvv.*
