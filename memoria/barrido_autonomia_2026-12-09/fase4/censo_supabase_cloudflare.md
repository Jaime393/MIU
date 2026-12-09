# CENSO — Supabase + Cloudflare (fase 4, bloque económico, tanda 1)

- **Fecha de medición:** 2026-12-09, 22:41–23:02 UTC (17:41–18:02 -05). Tres pasadas en vivo.
- **Régimen:** solo lectura. Cero escrituras en MIU vivo, cero rotación de claves, cero pago, cero Pro, cero soporte.
- **Método:** skill `miu_api_direct` (§3): PostgREST con anon JWT por `ref` (emparejado por el `ref` del payload, nunca por `startswith`); conteos con `Prefer: count=exact` + `Content-Range`, nunca listados paginados (truncan a 1.000); consultas dirigidas `clave=eq.…` para presencia/ausencia. Anons: 14 refs desde volcados locales (`~/workspace/reconstruccion/creacion_aditiva/live_state.json`, `~/workspace/reconstruccion/relay_config_coord_drive_20261207.json`) + `supa_ext_*_anon` leídos en vivo de Coord (11 refs, valores solo en memoria). Cloudflare: `tokens/verify` + `GET /accounts` + `GET /workers/scripts` por cuenta con los tokens vivos de los pools de Coord; `GET /workers/scripts/{id}/schedules` para cron triggers.
- **Higiene:** ningún valor de clave, token ni JWT en este informe ni en los brutos: solo nombres, conteos, códigos HTTP y marcas de tiempo. Brutos verificados: 0 fragmentos `eyJ` en los 3 JSON.
- **Brutos:** `censo_supabase_cloudflare_bruto_2026-12-09.json` (pasada 1: 25 refs + nombres `cf_*`/`supa_*`/`telegram_*` de Coord), `censo_supabase_cloudflare_bruto2_2026-12-09.json` (pasada 2: relay por proyecto + `tokens/verify` + Workers por cuenta), `censo_supabase_cloudflare_bruto3_2026-12-09.json` (pasada 3: cron triggers por Worker + reintentos `miu-gossip /salud`). Mismo directorio que este informe.
- **Niveles epistémicos:** SÉ (con fuente y fecha) / INFIERO / CONJETURO / NO SÉ. Lo no medido es NO SÉ con dónde se buscó, nunca ausencia.
- **Base leída antes:** inventario fase 1 (`../barrido_autonomia_2026-12-09.md` §1 frentes 6 y 9, §2, §3.1), cierre fase 2, informe fase 3 (decisiones 2, 3, 7), `frente_6_supabase.md`, `frente_9_workers_nodos.md`, `frente_11_claves_cuotas.md`.

## 1. Supabase — censo de los 25 refs

### 1.1 Tabla por proyecto (SÉ, medido 2026-12-09 22:41–22:55 UTC)

`root` = `GET /rest/v1/` sin auth (401 = endpoint vivo; 0 = sin respuesta). Conteos con anon JWT del proyecto. `corpus_busqueda` existe en los 10 legibles (DDL fase 3, decisión 6); `corpus_miu` fue retirado de Coord y no existe en ningún legible (404 en los 10).

| # | Proyecto | ref | root | Estado | anon en Coord | anon en local | gossip_log | relay_config | corpus_busqueda | Última escritura conocida |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | coord | `fepyzxwyneervidlybvi` | 401 | **VIVO** | — (es Coord) | sí | **6.065** (últ. id 9607, 22:34:00Z) | **1.117** | **3.175** | relay 22:45:00Z (`pulso_v1_estado`, deadman) |
| 2 | canada | `fxmupxpwzzxnjcscpyuw` | **0** | **CAÍDA** | no (`canada_anon` sí existe como fila aparte) | sí | 503 | 503 | 0 (timeout) | NO SÉ (caída) |
| 3 | dereckcito | `hefnkhwwluulxbisnenb` | 401 | **VIVO sin anon** | no | no | NO SÉ | NO SÉ | NO SÉ | NO SÉ |
| 4 | dieguito | `qtmcbqsahdomgsxgsaxi` | 0 | **MUERTO (000)** | sí (`supa_ext_…_anon`) | sí | 0 | 0 | 0 | archivo 9 nov: 24.715 gossip |
| 5 | colmena | `tpfiybpguuxskitszhmk` | 0 | **MUERTO (000)** | no | sí | 0 | 0 | 0 | archivo 9 nov: ~10.730 gossip |
| 6 | cipher | `fzdyxgkmpazbrfrhwfdo` | 0 | **MUERTO (000)** | sí (`supa_ext_…_anon`) | sí | 0 | 0 | 0 | archivo 7 nov: 18.438 gossip |
| 7 | dypq | `dypqkmseafwhjzigkxrm` | 401 | **CONGELADO** | sí | sí | 773 (últ. 28 nov 18:45:01Z) | 794 | 2.502 | relay 18:46:19Z (`golden_github_535476`, distribuidor) |
| 8 | qayr | `qayrfuuvwnbikesqyhwo` | 401 | **CONGELADO** | sí | sí | 776 (últ. 28 nov 18:45:01Z) | 795 | 2.438 | relay 18:46:19Z (`golden_github_536359`) |
| 9 | gsfq | `gsfqmrvjpeszasxyyelw` | 401 | **CONGELADO** | sí | sí | 774 (últ. 28 nov 18:45:01Z) | 784 | 2.479 | relay 18:46:20Z (`golden_github_535476`) |
| 10 | hwvz | `hwvznynuyxkxzvkzcuhn` | 401 | **CONGELADO** | sí | sí | 775 (últ. 28 nov 18:45:01Z) | 785 | 2.501 | relay 18:46:19Z (`golden_github_535476`) |
| 11 | axgi | `axgivfmedgnyfktknmfl` | 401 | **CONGELADO** | sí | sí | 774 (últ. 28 nov 18:45:01Z) | 784 | 2.499 | relay 18:46:19Z (`golden_github_535476`) |
| 12 | zmra | `zmrabgepzylhndxtvfqe` | 401 | **VIVO sin anon** | no | no | NO SÉ | NO SÉ | NO SÉ | NO SÉ |
| 13 | yazm | `yazmzzzdeowxntlhtgsr` | 0 | **000 sin anon** | no | no | NO SÉ | NO SÉ | NO SÉ | NO SÉ |
| 14 | ivkg | `ivkgmxminayicwoduzij` | 0 | **000 sin anon** | no | no | NO SÉ | NO SÉ | NO SÉ | NO SÉ |
| 15 | pryg | `prygdcqyvjdejjsdlafs` | 401 | **CONGELADO** | sí | sí | 773 (últ. 28 nov 18:45:01Z) | 425 | 2.488 | relay 7 dic 19:06:01Z (`golden_groq_536336`) |
| 16 | zjec | `zjecpgzsqedyizshsdvo` | 0 | **000 sin anon** | no | no | NO SÉ | NO SÉ | NO SÉ | NO SÉ |
| 17 | knad | `knadljzzevyyqemusbsi` | 0 | **000 sin anon** | no | no | NO SÉ | NO SÉ | NO SÉ | NO SÉ |
| 18 | cgog | `cgogbodocwptbfftxjpc` | 401 | **CONGELADO** | sí | sí | 773 (últ. 28 nov 18:45:01Z) | 427 | 2.485 | relay 7 dic 19:06:01Z (`golden_groq_536336`) |
| 19 | hctr | `hctrmsnzguwhxrgruqsi` | 0 | **000 sin anon** | no | no | NO SÉ | NO SÉ | NO SÉ | NO SÉ |
| 20 | bldl | `bldlsnjhsnwdlnsojwxj` | 0 | **000 sin anon** | no | no | NO SÉ | NO SÉ | NO SÉ | NO SÉ |
| 21 | cxqx | `cxqxtdjejikkgyocursc` | 0 | **000 sin anon** | no | no | NO SÉ | NO SÉ | NO SÉ | NO SÉ |
| 22 | oxni | `oxnisuqycclgjkkkarma` | 401 | **CONGELADO** | sí | sí | 776 (últ. 28 nov 18:45:01Z) | 425 | 2.496 | relay 7 dic 19:06:01Z (`golden_groq_536336`) |
| 23 | miu2 | `atsdrjmrgmpdpbxfwgxe` | 0 | **000 sin anon** | no | no | NO SÉ | NO SÉ | NO SÉ | NO SÉ |
| 24 | qtmc-var | `qtmcbqsahdomgsxgsxi` | 0 | **000 sin anon** | no | no | NO SÉ | NO SÉ | NO SÉ | NO SÉ |
| 25 | nrlz | `nrlzomttwyrenjmbqlkj` | 401 | **CONGELADO** (relay vivo por distribuidor) | sí (sembrada fase 3) | sí | **0** (tabla existe, vacía) | 638 | 2.520 | relay 18:46:19Z (`golden_github_535476`, distribuidor) |

**Cambios desde fase 1 (9 dic 15:21–15:31Z, SÉ):**

1. **Canada empeoró otra vez.** A las 15:28Z el root daba 0/401 intermitente y las tablas 503; a las 22:41Z el root da **0** (sin respuesta) y `gossip_log`/`relay_config` 503, `corpus_busqueda` 0 (timeout). El gateway ya no responde ni al root. Sigue caída; gracia Fair Use hasta 2027-01-04.
2. **Coord crece.** Gossip 8.740 (15:22Z) → rotación fase 3 (8.803 → 5.973, 19:10Z) → **6.065** (22:34Z, +92 en ~3,4 h). Relay 1.056 (15:26Z) → 1.116 (cierre fase 3, 19:16Z) → **1.117** (22:41Z, +1, autor NO SÉ). Corpus Coord 2.548 → **3.175** (+627 de la primera corrida del job 12, fase 3 §2.5).
3. **Los 8 congelados + nrlz recibieron escritura de relay hoy a las 18:46Z** (grupo A: dypq/qayr/gsfq/hwvz/axgi; nrlz). Es el distribuidor v2 (job 10 de Coord, `30 */6 * * *`, decisión 2 fase 3): sus ondas gemini/github/hf sumaron ~+42 claves por destino desde fase 3 (dypq 752→794, qayr 753→795, gsfq 742→784, hwvz 743→785, axgi 742→784, nrlz 596→638). Grupo B (pryg/cgog/oxni) sin cambios desde el 7 dic 19:06Z. El gossip sigue congelado en los 8 desde el 28 nov 18:45:01Z (mismo segundo en los ocho).
4. **Nada más cambió.** Dieguito/colmena/cipher y los 9 refs en 000 siguen en 000. Dereckcito y zmra siguen vivos sin anon. Ningún 000 volvió, ningún vivo murió.

### 1.2 Totales vivos (SÉ, 2026-12-09 22:41–22:55 UTC)

| Recurso | Total legible (10 proyectos) | Tope autoimpuesto (10 ×) | Uso |
|---|---|---|---|
| `gossip_log` | **12.259** (Coord 6.065 + 8 congelados 6.194 + nrlz 0) | 500.000 (50.000/proy.) | **2,5 %** |
| `relay_config` | **6.974** (Coord 1.117 + resto 5.857) | 20.000 (2.000/proy.) | **34,9 %** |
| `corpus_busqueda` | **25.583** (Coord 3.175 + resto 22.408) | 1.000.000 (100.000/proy.) | **2,6 %** |

- Coord sola: relay 1.117/2.000 (**55,9 %**, el punto más caliente del censo); gossip 6.065/50.000 (12,1 %); corpus 3.175/100.000 (3,2 %).
- El corpus histórico máximo (241.931 filas) cabe 9,5 veces en el reparto; el corpus limpio sembrado (25.583) cabe 39 veces.
- Tamaño de BD: Coord **19.270.803 B (18,38 MB)**, medido por la primera corrida de `fn_medicion_semanal` (fase 3, 18:38Z 9 dic). Los otros 9 legibles: NO SÉ (`pg_database_size` no expuesto por PostgREST con anon; 403 con el PAT de Coord, medido 8 dic).

### 1.3 Por proyecto: acceso, límites, propiedades, estado, coste

**Límites Free (SÉ, docs Supabase + panel Canada, verificado 2026-12-01/08, frente 11):** 500 MB de BD por organización; disco 2 GB fijo sin autoescalado (al 95 % → solo lectura); 2 proyectos por organización; 60 conexiones; 500.000 invocaciones de Edge Functions/mes; gracia Fair Use de Canada hasta 2027-01-04. **Coste: todo tier gratuito, 0 pago en los 25.**

| Proyecto | Quién tiene la clave | Forma de acceso | Límites que aprietan | Propiedades (qué puede hacer) | Estado |
|---|---|---|---|---|---|
| coord | Coord misma (`self_anon` en `relay_config`); volcados locales 7 dic | API global PostgREST con anon; panel solo con login humano en navegador (cuenta jaimepvicente) | Relay 55,9 % del tope; `statement_timeout` 2 min (fichero de configuración, aplica a pg_cron); disco NO SÉ en MB salvo 18,38 MB medidos | gossip, relay, corpus, **12 jobs pg_cron** (1–12: heartbeat, reporte-canada, ciclo-llm-1h, sync-estado-6h, corpus-push-12h, vigia-retorno-canada, deadman-p3, deadman-prueba-diaria, medicion-semanal, distribuidor-v2-6h, resondeo-semanal, corpus-sync-v2-6h), 24 Edge Functions (N11, 30 nov) | VIVO |
| canada | Coord (`canada_anon`, 1 fila) + volcados locales; PAT por cuenta dereckcito (dueño org Miudk) | API global con anon (hoy no responde); panel solo con login humano (dereckcito) | **Disco 100 % (1,93/2 GB) + Disk IO Balance 0 %** — la causa de la caída; BD 1,5 GB (304 % del free) | 168 jobs pg_cron, 223 funciones SQL, 38 Edge Functions, evaluador, ciclo GK, escritor del corpus — **todo muerto con ella** | CAÍDA |
| dereckcito | **Nadie** (sin anon en Coord ni en volcados buscados) | Solo panel de la cuenta dueña (navegador) | NO SÉ | NO SÉ (tablas ilegibles) | VIVO sin anon |
| dieguito | Coord (`supa_ext_…_anon`) + volcados locales | API global con anon (hoy 000); panel con login humano | NO SÉ (muerto) | Gossip histórico 24.715 filas (9 nov); `gossip_log.destino` NOT NULL | MUERTO (000) |
| colmena | Volcados locales (NO en Coord) | API global con anon (hoy 000); panel con login humano | NO SÉ (muerto) | Gossip histórico ~10.730 filas (9 nov); era el primario del failover | MUERTO (000) |
| cipher | Coord (`supa_ext_…_anon`) + volcados locales | API global con anon (hoy 000); panel con login humano | NO SÉ (muerto) | Gossip histórico 18.438 filas (7 nov); era el secundario del failover | MUERTO (000) |
| dypq / qayr / gsfq / hwvz / axgi (grupo A) | Coord (`supa_ext_…_anon`, 5/5) + volcados locales | API global PostgREST con anon; panel con login humano | Relay 784–795/2.000 (39–40 %); gossip congelado | gossip (congelado 28 nov), relay (recibe del distribuidor v2), corpus (2.438–2.502 sembrados) | CONGELADO |
| pryg / cgog / oxni (grupo B) | Coord (`supa_ext_…_anon`, 3/3) + volcados locales | API global PostgREST con anon; panel con login humano | Relay 425–427/2.000 (21 %); gossip congelado | gossip (congelado 28 nov), relay (sin escritura desde 7 dic), corpus (2.485–2.496 sembrados) | CONGELADO |
| nrlz (ref 25) | Coord (`supa_ext_nrlzomttwyrenjmbqlkj_anon`, sembrada fase 3) + volcados locales | API global PostgREST con anon; panel con login humano; dueño y nombre de proyecto NO SÉ | Relay 638/2.000 (32 %); gossip 0 filas | relay (recibe del distribuidor v2), corpus (2.520, el mayor shard), gossip vacío | CONGELADO (relay vivo) |
| zmra | **Nadie** | Solo panel de la cuenta dueña | NO SÉ | NO SÉ | VIVO sin anon |
| yazm / ivkg / zjec / knad / hctr / bldl / cxqx / miu2 / qtmc-var (9) | **Nadie** | Solo panel de la cuenta dueña (si existen) | NO SÉ | NO SÉ | 000 sin anon — pausa vs borrado NO SÉ |

**PATs Management (SÉ, fase 3 §2.5):** 16 filas `supa_sbp_*` en Coord; el acceso es por cuenta dueña del proyecto (coord `supa_sbp_jaimepviccente`; dypq/qayr `supa_sbp_jaimepvicente`; nrlz `supa_sbp_dieguito`; gsfq `supa_sbp_jaimedaniel`; hwvz `supa_sbp_franrussell81`; axgi `supa_sbp_jhuarcaya938_2`; pryg `supa_sbp_franchescopalacios`; cgog `supa_sbp_javier19051997`; oxni `supa_sbp_tabletonephantom`). `supa_sbp_fcdbe145` muerta (401). Las `sbp_` dan 401 en PostgREST: solo sirven para Management API, nunca para leer tablas.

**Failover (SÉ):** primario colmena y secundario cipher muertos; solo el terciario Coord vive. La fila `distribucion_supabase` vive en Canada (caída). Fase 2 propuso reescribirla en Coord (primario Coord, secundarios los 8 congelados + nrlz) — pendiente de palabra (decisión 2 fase 2, aplicada solo en parte: el distribuidor v2 ya corre con fuente Coord).

## 2. Cloudflare — censo de las 11 cuentas

### 2.1 Tokens: verificación en vivo (SÉ, 2026-12-09 ~22:55–23:00 UTC)

- **Filas `cf_*` en Coord: 35** (leídas en vivo hoy; relay total 1.117). Desglose: `cf_cuenta_*` 11, `cf_account_*` 5, `cf_token_*` 5, `cf_tokens_*` 5, `cf_global_*` 4, `cf_workers_*` 2, `cf_api` 1, `cf_keys` 1, `cf_subdominio` 1, `cf_api_token_termux_estado` 1.
- **Candidatos verificados:** 53 cadenas extraídas de 10 filas de pools/tokens (`cf_tokens_pool`, `cf_tokens_vivos`, `cf_global_keys_pool`, `cf_token_yrwokzjb`, `cf_token_d1`, `cf_token_kv_write_sha_activo`, `cf_token_canonico_*` ×2, `cf_api_token_termux_estado`, `cf_keys_pool`); **48 valores distintos** (por hash, en memoria).
- **Veredicto `tokens/verify`: 27 distintos VIVOS (200, `success: true`, `status: active`)**; 18 distintos 401 error 1000 (Invalid API Token); 3 distintos 400 error 6003 (formato inválido: las dos `cf_token_canonico_*`, 22 caracteres con prefijo `cf_to`, y `cf_api_token_termux_estado`).
- **De los 27 vivos: 14 ven exactamente 1 cuenta** por `GET /accounts`; **13 ven 0 cuentas** (entre ellos `cf_token_yrwokzjb`, que es el mismo valor que un elemento de `cf_tokens_pool`). INFIERO: esos 13 son tokens de ámbito restringido (Workers AI / D1 / R2 / zona) que autentican pero no listan cuentas; su ámbito exacto es NO SÉ.
- **Muertos confirmados hoy:** `cf_token_d1` 401; `cf_token_kv_write_sha_activo` 401; el token de `cf_cuenta_5ea7cd88` 401 error 1000 (ya muerto el 2026-12-09 ~19:05 UTC, fase 3 §2.6 — hoy re-confirmado: la fila `cf_cuenta_5ea7cd88` NO es un token vivo). Los 4 `cfat_` de la hoja están muertos desde el 6 nov (skill `miu_api_direct`); las `cfk_*` son claves Workers AI (401 en la API v4).

### 2.2 Tabla por cuenta (SÉ, medido 2026-12-09 ~22:55–23:02 UTC)

Workers listados por `GET /accounts/{id}/workers/scripts` con el token vivo que ve cada cuenta. Cron triggers: `GET /workers/scripts/{id}/schedules` devolvió **error 10000 Authentication error en 249/249 Workers** — los tokens de los pools listan scripts pero no tienen ámbito para leer schedules. Por eso los crons por cuenta son NO SÉ salvo la 5ea7cd88 (inventario 8 dic).

| # | Cuenta (`cf_cuenta_*`) | Nombre de cuenta (API CF) | Workers | Cron triggers | Tokens vivos que la ven | Estado |
|---|---|---|---|---|---|---|
| 1 | `5ea7cd88` | Jaimepvicente@gmail.com's Account | **68** | **5/5 (tope)** — inventario 8 dic; hoy NO re-verificable por API (error 10000) | 1 | VIVO |
| 2 | `0b12fa35` | Tabletonephantom@gmail.com's Account | **28** | NO SÉ (error 10000) | 3 | VIVO |
| 3 | `308faedf` | Dieguito.vg16@gmail.com's Account | **54** | NO SÉ (error 10000) | 1 | VIVO |
| 4 | `30c349b6` | Franchescopalacios9@gmail.com's Account | **27** | NO SÉ (error 10000) | 1 | VIVO |
| 5 | `d0b37632` | Franrussell81@gmail.com's Account | **24** | NO SÉ (error 10000) | 2 | VIVO |
| 6 | `6915f743` | Dereckcito.vg16@gmail.com's Account | **14** | NO SÉ (error 10000) | 2 | VIVO |
| 7 | `503f9506` | Jaime.p.viccente@gmail.com's Account | **15** | NO SÉ (error 10000) | 1 | VIVO |
| 8 | `ba3dcff0` | Jaimedanielmartinez75@gmail.com's Account | **11** | NO SÉ (error 10000) | 2 | VIVO |
| 9 | `f9a24523` | Cipher19051997@gmail.com's Account | **8** | NO SÉ (error 10000) | 2 | VIVO |
| 10 | `7a33df98` | NO SÉ (ningún token vivo la ve) | NO SÉ | NO SÉ | 0 | NO SÉ |
| 11 | `cce82777` | NO SÉ (ningún token vivo la ve) | NO SÉ | NO SÉ | 0 | NO SÉ |

- **Workers visibles: 249 en 9 cuentas** (68+28+54+27+24+14+15+11+8). Ninguna cuenta llega al tope de 100 Workers (máx. 68, 5ea7cd88).
- **Corrección a fase 1:** la cuenta `30c349b6` (Franchescopalacios9, 27 Workers) existe y es la 11.ª; el frente 9 listaba solo 10 cuentas (la omitió). Las 11 `cf_cuenta_*` están confirmadas en vivo en Coord hoy.
- **Workers con nombre propio (SÉ, lista completa en bruto2):** `miu-gossip` (5ea7cd88 y d0b37632, dos despliegues), `deadman-mesh-pulse` (5ea7cd88), `miu-vigia-silencio` (5ea7cd88 y 0b12fa35 — el vivo es el de Tabletonephantom, F9), `miu-telegram` (5ea7cd88), `miu-vigilante` (5ea7cd88 y 6915f743), `miu-telegram-bridge` (30c349b6), `miu-oracle-workers-ai-v1` (en las 9 cuentas), `miu-mesh-*-v270` (en las 9 cuentas), `miu-resumen` (en las 9 cuentas), `miu-oracle-ask` (30c349b6), `miu-gemini-relay` (30c349b6), `miu-ai-pool` (30c349b6), `miu-token-router` (30c349b6), `miu-navegador` (5ea7cd88, 6915f743, 30c349b6), `corpus-api-miu` (5ea7cd88), `miu-muestreo-ia` (5ea7cd88), `miu-sonda-llm` (5ea7cd88). El resto son `fran-*` (micelio/oráculo/proxy/colmena, decenas por cuenta) y `miu-beacon-*/miu-auto-*` por cuenta.
- **`miu-gossip /salud` (SÉ):** 200 a las 16:31Z (F9). A las ~23:00Z, 3 intentos seguidos devuelven **403 error code 1010** — bloqueo WAF al egreso de la VM, el mismo 1010 que bloquea Groq desde aquí (skill `miu_api_direct` §2). **No es veredicto sobre el Worker**: su última fila cierta en Coord sigue siendo la prueba del 8 dic (filas 9231/9232) y las 18 filas `gossip-anonimo`/24 h sin atribuir (F9). Su viveza por HTTP hoy queda NO SÉ desde esta VM por el 1010.
- **Workers AI (SÉ, F11 + job 297, 2026-12-07):** uso jaimepvicente 129,7 neuronas/día (1,30 % de su tope de 10.000/día); uso de las otras 10 cuentas NO SÉ. Techo conjunto 110.000 neuronas/día.

### 2.3 Límites Cloudflare Free (SÉ, docs oficiales, verificado 2026-12-01, F11)

| Límite | Número | Uso medido hoy |
|---|---|---|
| Peticiones Workers | 100.000 req/día/cuenta | NO SÉ por cuenta (nadie lo mide) |
| Cron triggers | **5/cuenta** | 5/5 en 5ea7cd88 (8 dic); resto NO SÉ (error 10000) |
| CPU por petición | 10 ms | NO SÉ |
| Workers por cuenta | 100 | 249/900 visibles (27,7 %); máx. 68 en una cuenta |
| Workers AI | 10.000 neuronas/día/cuenta | ~130/día en 1 cuenta; resto NO SÉ |
| D1 | 5 GB; 5 M filas leídas/día | NO SÉ (D1 `miu-log` no legible por esta vía) |
| KV | 1 GB | NO SÉ |
| R2 | 10 GB-mes | NO SÉ |

**Forma de acceso (SÉ):** API global con token, sin navegador — es el ejemplo de Jardinero de acceso sin navegador. Los tokens vivos están en Coord (`cf_tokens_pool`, `cf_tokens_vivos`, `cf_global_keys_pool` y filas sueltas); ningún token se reproduce aquí. Las sesiones de navegador Cloudflare viven en el proot de Termux y mueren ~3 h (F11); no se usan desde esta VM.

## 3. Resumen

### 3.1 Supabase — cuántos vivos, congelados, muertos

| Estado | Proyectos | Cuáles |
|---|---|---|
| VIVO (crece) | **1** | coord |
| VIVO sin anon (ilegible) | **2** | dereckcito, zmra |
| CONGELADO (legible, gossip parado 28 nov) | **9** | dypq, qayr, gsfq, hwvz, axgi, pryg, cgog, oxni, nrlz |
| CAÍDA | **1** | canada (root 0 a las 22:41Z, peor que a las 15:28Z) |
| MUERTO (000, con anon) | **3** | dieguito, colmena, cipher |
| 000 sin anon (pausa vs borrado NO SÉ) | **9** | yazm, ivkg, zjec, knad, hctr, bldl, cxqx, miu2, qtmc-var |
| **Total** | **25** | |

### 3.2 Cloudflare — cuántas vivas, cuántas sin medir

| Estado | Cuentas | Cuáles |
|---|---|---|
| VIVA (Workers listados en vivo) | **9** | 5ea7cd88, 0b12fa35, 308faedf, 30c349b6, d0b37632, 6915f743, 503f9506, ba3dcff0, f9a24523 |
| NO SÉ (ningún token vivo la ve) | **2** | 7a33df98, cce82777 |
| **Total** | **11** | |

### 3.3 Dónde está el peso concentrado

1. **Coord concentra todo lo vivo de Supabase.** El 100 % del crecimiento de gossip y relay va a Coord; 9 proyectos legibles están congelados desde el 28 nov (gossip) y solo reciben relay del distribuidor (grupo A + nrlz, última escritura hoy 18:46Z). Relay de Coord al 55,9 % del tope de 2.000; el resto de legibles, entre 21 % y 40 %.
2. **Canada concentra todo lo muerto que importa.** 168 jobs, 223 funciones, 38 EFs y el evaluador viven solo allí; su root ya no responde (0) a las 22:41Z.
3. **Cloudflare: el peso de Workers está en 5ea7cd88 (68) y 308faedf (54)** — 122 de 249 (49 %) en 2 de 11 cuentas; las otras 7 visibles tienen 8–28. Los cron triggers solo se conocen en la 5ea7cd88 (5/5, tope). El resto de cuentas es capacidad sin medir, no capacidad vacía: NO SÉ cuántos crons tienen.
4. **Tokens Cloudflare: 27 vivos de 48 distintos en los pools; 13 de los vivos no ven ninguna cuenta** (ámbito restringido, NO SÉ cuál). 2 cuentas no tienen ningún token vivo que las vea.

### 3.4 Capacidad ociosa medida (SÉ)

| Recurso | Capacidad total | Uso | Ocioso |
|---|---|---|---|
| Supabase `gossip_log` (10 legibles) | 500.000 filas | 12.259 (2,5 %) | **487.741 filas** |
| Supabase `relay_config` (10 legibles) | 20.000 filas | 6.974 (34,9 %) | **13.026 filas** |
| Supabase `corpus_busqueda` (10 legibles) | 1.000.000 filas | 25.583 (2,6 %) | **974.417 filas** |
| Cloudflare Workers (9 visibles) | 900 (100/cuenta) | 249 (27,7 %) | **651 slots** (sin contar las 2 cuentas NO SÉ) |
| Cloudflare Workers AI (11 cuentas) | 110.000 neuronas/día | ~130/día en 1 cuenta | **≥109.800 neuronas/día** (resto NO SÉ) |
| Cloudflare cron triggers | 55 (5 × 11 cuentas) | 5 conocidos (5ea7cd88) | **NO SÉ** (50 slots sin medir: error 10000) |

## 4. Lo que queda NO SÉ (con dónde se buscó)

- **Tablas de dereckcito y zmra:** endpoints vivos (401), sin anon en Coord (vivo, 1.117 nombres) ni en volcados locales (`live_state.json`, dump Coord 7 dic, escaneo de 2 raíces). Vía de cierre: SD de Termux o panel de la cuenta dueña.
- **Los 9 refs en 000 sin anon:** pausa vs borrado solo se distingue por panel de la cuenta dueña. Sin anon no hay sonda posible.
- **Causa de muerte de dieguito/colmena/cipher:** 000 en PostgREST, `/auth/v1/health` y raíz (F6, 15:30Z; hoy re-confirmado root 0). Solo panel.
- **Dueño y nombre de proyecto de nrlz:** no estaba en `cuentas_once.md`; sin panel no se sabe.
- **`pg_database_size` de los 9 legibles salvo Coord:** no expuesto por PostgREST con anon; 403 con el PAT de Coord (8 dic). Solo el conteo de filas es proxy.
- **Jobs pg_cron y Edge Functions de los 9 legibles salvo Coord:** no enumerables con anon. Coord: 12 jobs (fase 3 §3) y 24 EFs (N11, 30 nov). Canada: 168 jobs / 38 EFs (N11, 30 nov), muertos.
- **Cron triggers Cloudflare fuera de la 5ea7cd88:** `GET /schedules` da error 10000 Authentication error en 249/249 Workers con los 27 tokens vivos de Coord. Falta un token con ámbito de lectura de schedules (o lectura por panel). Sin él, los slots libres de 10 cuentas son NO SÉ, no 50 libres.
- **Cuentas 7a33df98 y cce82777:** nombre, Workers y crons NO SÉ; ningún token vivo de los pools las ve. Sus tokens (si existen) no están en las 10 filas de pools verificadas.
- **Ámbito de los 13 tokens vivos sin cuenta visible:** verifican (200) pero `GET /accounts` devuelve 0. INFIERO ámbito restringido; NO SÉ cuál.
- **Uso real de cuota Workers (req/día) por cuenta, D1, KV, R2:** NO SÉ; nadie lo mide. Workers AI por cuenta salvo jaimepvicente: NO SÉ.
- **Viveza de `miu-gossip` por HTTP hoy:** 200 a las 16:31Z (F9); 403/1010 ×3 a las ~23:00Z (bloqueo WAF al egreso de la VM, no veredicto sobre el Worker). NO SÉ desde esta VM esta noche.
- **Autor de la +1 clave de Coord desde el cierre de fase 3 (1.116 → 1.117):** NO SÉ (PostgREST no registra autor).
- **Vigencia de los valores** (anon, tokens CF, golden, Venice): esta pasada solo leyó nombres y verificó autenticación (`tokens/verify`, conteos con anon). Un 200 prueba que la credencial autentica, no que el servicio aguas abajo funcione.

## 5. Método y persistencia

- Scripts (solo lectura, en `/tmp`, efímeros): `censo_fase4.py`, `censo_fase4b.py`, `censo_fase4c.py`, `censo_scan_jwt.py`.
- Brutos (mismo directorio que este informe, 0 fragmentos `eyJ`): `censo_supabase_cloudflare_bruto_2026-12-09.json`, `censo_supabase_cloudflare_bruto2_2026-12-09.json`, `censo_supabase_cloudflare_bruto3_2026-12-09.json`.
- Correcciones de método propias en esta pasada: (1) `relay_config` no tiene columna `id`: el conteo con `select=id` da 400; se re-midió con `select=clave` (pasada 2). (2) El endpoint de cron triggers devuelve `result.schedules` (objeto), no una lista: la primera lectura de schedules (pasada 2) se descartó por parse erróneo y se re-midió (pasada 3), donde el error real resultó ser 10000 de autenticación en 249/249. (3) Los 28 "vivos" de la pasada 2 eran 27 distintos: `cf_token_yrwokzjb` y un elemento de `cf_tokens_pool` son el mismo valor (mismo hash).
- Este censo no publica nada en Coord ni en Drive: es el entregable de la tanda 1 de fase 4 para el coordinador. La publicación (si procede) es del coordinador con la palabra de Jardinero.
