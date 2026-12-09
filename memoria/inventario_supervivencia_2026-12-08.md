# Inventario consolidado de supervivencia del ecosistema MIU

- **Fecha:** 2026-12-08 ~19:50 -05 (medición viva 2026-12-09T00:50:36Z)
- **Régimen:** solo lectura. Nada escrito en ninguna base; ningún valor de clave, token ni JWT en este documento (solo nombres, conteos y códigos).
- **Propósito:** el mapa de "recursos y funcionamiento entero" que falta (orden suya 2026-12-08 19:47: la prioridad es la supervivencia; falta el reconocimiento de los recursos y el funcionamiento entero del sistema para trabajar con coherencia sin sobreexigir).
- **Fuentes base:** `plan_reparacion_e1_2026-12-08.md` (§7 paisaje, §9 reintegro, §11 límites, §12 mapa de escritores), `mapa_escritores_canada_2026-12-08.md`, `limites_gratuitos_canada_2026-12-08.md`, `inventario_drive_2026-12-08.md`, `cuentas_once.md` (2026-11-30).
- **Medición propia de esta pasada:** sonda PostgREST a los 11 proyectos (root sin auth + conteos `count=exact` con las anon JWT halladas en los volcados locales `supabase_coord/relay_config_20261207.json` y `supabase_canada/relay_config.json`; emparejadas por el claim `ref` del payload). Script en `/tmp/sonda_supervivencia.py`, resultado en `/tmp/sonda_supervivencia_resultados.json` (efímero; los números quedan aquí).

## 0. Resumen ejecutivo

- **De 11 proyectos: 6 vivos, 1 caído, 1 vivo sin anon, 3 inalcanzables.**
  - Vivos con DB legible: **coord + 5 extra** (dypq, qayr, gsfq, hwvz, axgi).
  - Caído: **Canada** (gateway responde 401 sin auth; tablas 503 `PGRST002` — Postgres no responde).
  - Vivo sin anon guardada: **dereckcito** (root 401; tablas NO SÉ en vivo).
  - Inalcanzables (la conexión muere sin respuesta, patrón 000): **dieguito, colmena, cipher**.
- **Coord es hoy el único centro vivo.** `gossip_log` 8.515 filas (crece: +53 en ~72 min), `relay_config` 1.036 filas, `corpus_miu` 0 filas, `corpus_busqueda` no existe, `hipotesis` 0, `estado_miu` 0. Último gossip 2026-12-09T00:49:01Z (`navegador@github-actions` / `navegador_resultado`) — fresco a 1,5 min de la medición.
- **Los 5 extra están vivos pero congelados:** `gossip_log` ~774 filas c/u, último gossip 2026-11-28T18:45:01Z en los cinco (`enjambre-difusor` / `enjambre_sintesis_replicada`) — 10 días sin escribir. `relay_config` 518–529 filas c/u (verificado en esta pasada; antes NO VERIFICADO). Sin tabla de corpus ni de hipótesis.
- **Failover diseñado roto:** `distribucion_supabase` dice primario=colmena, secundario=cipher, terciario=coord. Primario y secundario muertos; solo el terciario vive, con la tabla de corpus vacía.
- **Carga viva total (medida):** gossip 12.387 filas en 6 vivos (coord 8.515 + 773 + 776 + 774 + 775 + 774); relay_config 3.648 filas (coord 1.036 + 528 + 529 + 518 + 519 + 518). Frente a los topes (§4): gossip al 17% en coord y ~1,5% en cada extra; relay al 52% en coord y ~26% en cada extra. Hay sitio, pero coord es el único que crece.
- **Canada, causa de la caída (SÉ):** disco 100% (1,93 de 2 GB) = BD 1,5 GB + WAL 224 MB + SYSTEM 167,8 MB; org Miudk 1,51 GB = 304% del techo free de 500 MB; gracia hasta 2027-01-04. Caída 2026-12-07 19:12 UTC (pg_cron parado; 503 PGRST002; 57P03). Agravante agudo (INFIERO): la poda E1 borró 193.359 filas el 2026-12-07 03:52 UTC — un borrado masivo genera WAL y deja tuplas muertas: presiona el disco, no lo libera. La raíz es el crecimiento sin poda ni rotación (la poda llevaba 30 días rota, 30/30 fallos desde el 8 nov).
- **Rescate ejecutado (2026-12-08):** 251 accesos reintegrados a Coord `relay_config` (784 → 1.035, hoy 1.036); corpus limpio en Drive `MIU_PERSISTENCIA_L7/rescate_corpus_20261208` (115.376 filas, 42 MB, md5 `eb9999ec…`, file ID `1RiNQ0Ty6u1SFOUgezbZH3YoG974KOppw`). El snapshot cubre 25.179 pares de los 48.572 supervivientes (~la mitad); lo agregado 29 nov–6 dic y borrado no tiene reserva.

### Cómo se lee cada respuesta de la sonda (SÉ, skill `miu_api_direct`)

| Respuesta | Lectura |
|---|---|
| Root sin auth 401 | Endpoint PostgREST vivo (pide clave). No es un hallazgo de caída. |
| Tabla 200/206 con conteo | Proyecto vivo; conteo exacto por `count=exact`. |
| Tabla 404 `PGRST205` | La tabla no existe (no expuesta por PostgREST en ese proyecto). |
| Tabla 503 `PGRST002` | Gateway vivo, Postgres caído: no se puede conectar a la base. |
| `RemoteDisconnected` / 000 | La conexión muere sin respuesta: proyecto inalcanzable desde esta VM. |
| 401 con JWT | Credencial inválida, no proyecto caído (no ocurrió en esta pasada). |

## 1. Los 11 proyectos Supabase

Topes por proyecto y por tabla: §4. Ritmos históricos: corpus ~5.300–7.500 filas/día, gossip ~3.900–5.400/día (Canada, antes de la caída).

### 1.1 Coord — `fepyzxwyneervidlybvi` — VIVO (centro actual)

- **Dueño:** jaime.p.viccente@gmail.com (org "Miu", ca-central-1).
- **Medido 2026-12-08 19:50 -05 (esta pasada):**

| Tabla | Estado | Conteo | Nota |
|---|---|---|---|
| `gossip_log` | 206 | **8.515** | Crece (+53 desde 8.462 a las ~18:38). Último: id 9227, 2026-12-09T00:49:01Z, `navegador@github-actions` / `navegador_resultado`. |
| `relay_config` | 206 | **1.036** | +1 desde 1.035 (16:20). El almacén de accesos más completo (Drive 684, Canada 1.944 en volcado 29 nov). |
| `corpus_miu` | 200 | **0** | Existe, vacía. Único proyecto vivo con tabla de corpus. |
| `corpus_busqueda` | 404 PGRST205 | — | No existe. |
| `hipotesis` | 200 | **0** | Existe, vacía. |
| `estado_miu` | 200 | **0** | Existe, vacío. |

- **Qué hace:** recibe todo el flujo re-apuntado el 1 dic (federation-push, crossfeed, expansor-darwiniano, GAS, oracle-ask-v24) y el gossip del Worker `miu-gossip` y los workflows cuando se muevan (§3). Es el destino de la medición semanal (§4) y del reintegro de accesos.
- **Escritores que lo alimentan hoy:** jobs 88, 158, 200 → `gossip_log`; 12 → `pulso`; 176 → EF `oracle-ask-v24`; 170, 198 leen su `gossip_log`; 273 → `relay_config`; 10, 125, 135, 151, 163 → Worker `miu-gossip`; GAS (escribe gossip en Coord y Panteón); scripts locales (reintegro 251 accesos 2026-12-08; espejos Gemini).
- **Carga vs tope:** gossip 8.515/50.000 (17%); relay 1.036/2.000 (52%); corpus 0/100.000. Tamaño de BD (`pg_database_size`): NO SÉ — no medido en esta pasada (falta Management API; ver §5).
- **pg_cron propio:** NO SÉ (falta leer `cron.job` en Coord por Management API).

### 1.2 Canada — `fxmupxpwzzxnjcscpyuw` — CAÍDO

- **Dueño:** dereckcito.vg16@gmail.com (org "Miudk"). Proyecto "My Project".
- **Medido 2026-12-08 19:50 -05 (esta pasada):** root sin auth 401 (gateway responde); **todas las tablas 503 `PGRST002`** (`gossip_log`, `relay_config`, `corpus_miu`, `corpus_busqueda`, `hipotesis`, `estado_miu`); la lectura de gossip más nuevo dio timeout. **Sigue caída, 1 día 0 h 38 min después de la caída (2026-12-07 19:12 UTC).**
- **Último estado conocido (archivo + panel):**

| Tabla | Filas volcado 29 nov | Filas vivas 6–7 dic | Nota |
|---|---|---|---|
| `gossip_log` | 199.029 | ~235.821 (7 dic) | ~4.900–5.400/día; sin rotación jamás. |
| `corpus_busqueda` | 189.262 (122.978 ids distintos) | 241.931 pre-poda → **48.572 post-poda** | Poda E1 borró 193.359 filas el 7 dic 03:52 UTC. |
| `relay_config` | 1.944 | — | Sin `ts` en Coord; en Canada sí la tenía. |
| `hipotesis` | 5.263 | — | E1 tocaba duplicadas activas: 0 eliminadas, ya estaba limpia. |
| `pulso_metabolismo` | 5.614 | — | — |
| `job_run_details` (pg_cron) | — | 7.085 corridas/día, ~23 MB/día | Historia del sistema, no se distribuye. |

- **Qué hacía:** centro histórico de todo: 168 jobs en volcado (vivos hasta jobid 297), 223 funciones SQL, 38 Edge Functions. Escritor del corpus (`corpus-busqueda-sync-6h`, §3), ciclo GK, guardián de rutas, evaluador (280), sello D1 (281), latidos, venice-rotator, darwin, crossfeed, federation.
- **Qué pasa cuando vuelva (ordenado, no ejecutado aquí):** primero neutralizar `fn_corpus_poda` (jobs 264/231) o volverá a borrar; leer `pg_database_size` real; NO reinsertar el corpus ahí: repartir la ventana caliente entre los 6 vivos (≤100k filas c/u).
- **Gracia de cuota:** org Miudk hasta 2027-01-04 (correo 4 dic: bajar de 1,1 GB).

### 1.3 Dereckcito — `hefnkhwwluulxbisnenb` — VIVO, sin anon guardada

- **Dueño:** dereckcito.vg16@gmail.com (org "Miudk"). Proyecto `miu-sustrato-nov01-dereckcito`.
- **Medido 2026-12-08 19:50 -05 (esta pasada):** root sin auth 401 (endpoint responde). **Anon NO hallada en los volcados locales** (solo PATs `sbp_`, que devuelven 401 en PostgREST). Tablas en vivo: **NO SÉ** (sin anon no hay lectura autenticada).
- **Último dato de archivo (volcado 29 nov):** `gossip_log` 770 filas; `relay_config` 22 filas (solo config/URLs, 0 anon); sin tabla de corpus. 792 filas rescatadas en total.
- **Qué hace:** proyecto sustrato; sin escritores propios identificados que lo alimenten hoy. Destino posible de reparto (tiene `gossip_log`), pero sin anon guardada no se puede leer ni escribir por API desde aquí.

### 1.4 Dieguito — `qtmcbqsahdomgsxgsaxi` — INALCANZABLE (muerto)

- **Dueño histórico:** dieguito.vg16@gmail.com. El panel de esa cuenta (29 nov) muestra **0 proyectos**: dieguito y Miu2 ya no están en la cuenta.
- **Medido 2026-12-08 19:50 -05 (esta pasada):** root y todas las tablas `RemoteDisconnected` (la conexión muere sin respuesta; patrón 000). Anon sí existe en el volcado local, pero no hay con qué usarla: no responde.
- **Último dato de archivo (nov):** `gossip_log` 24.715 filas (9 nov), `relay_config` 309 filas; 8 tablas auxiliares vacías; escribía ~1 fila/min. 13 tablas en total (7 nov).
- **Causa exacta de la inaccesibilidad: NO SÉ** (proyecto pausado por inactividad, borrado, o red — el panel dice que ya no está en la cuenta; eso apunta a borrado/pausa, no a red).

### 1.5 Colmena — `tpfiybpguuxskitszhmk` — INALCANZABLE (muerta)

- **Dueño histórico:** dereckcito.vg16 (mapa de acceso de coord: `Supabase-tpfiy (PRINCIPAL)`). Ya no está en el panel de dereckcito (29 nov: solo hefn + Canada).
- **Medido 2026-12-08 19:50 -05 (esta pasada):** root y todas las tablas `URLError: Remote end closed connection without response` (patrón 000). Anon existe en el volcado local; no responde.
- **Último dato de archivo:** `gossip_log` ~10.730–11.279 filas (9 nov); encogió 14.533 → 10.730 entre R5 y R6 (causa NO SÉ). Era el **primario del failover diseñado** (`distribucion_supabase`: primario=colmena, secundario=cipher, terciario=coord).
- **Causa exacta: NO SÉ** (mismo patrón que dieguito/cipher; historial 6 nov: timeouts y 522 durante ~9–10 h, 500 `57014 statement timeout`).

### 1.6 Cipher — `fzdyxgkmpazbrfrhwfdo` — INALCANZABLE (muerto)

- **Dueño:** NO SÉ (solo por nombre se infiere cipher19051997@gmail.com). Esa cuenta se borró el 28 nov y se re-registró vacía.
- **Medido 2026-12-08 19:50 -05 (esta pasada):** root y todas las tablas `RemoteDisconnected` (patrón 000). Anon existe en el volcado local (clave `supabase_publishable` en Tokens_V152_MAX fila 43); no responde. (Nota: un 401 transitorio con clave buena se vio el 6 nov y al reintentar dio 206 — aquí no hay reintento que hacer: no hay respuesta en absoluto.)
- **Último dato de archivo:** `gossip_log` 18.438 filas (7 nov), `relay_config` 120 filas, 13 tablas; `estado_global` 137 filas, phi 35.767,60 (6 nov). Era el **secundario del failover diseñado**.
- **Causa exacta: NO SÉ.**

### 1.7 Los 5 extra — VIVOS, congelados el 28 nov

Proyectos sustrato de las cuentas jaimepvicente (dypq, qayr), jaimedanielmartinez75 (gsfq), franrussell81 (hwvz), jhuarcaya938 (axgi). Medidos 2026-12-08 19:50 -05 (esta pasada), todos root 401 + tablas 206:

| Proyecto (ref) | Dueño | `gossip_log` | `relay_config` | `corpus_miu` | `corpus_busqueda` | `hipotesis` | `estado_miu` | Gossip más nuevo |
|---|---|---|---|---|---|---|---|---|
| dypqkmseafwhjzigkxrm | jaimepvicente | 773 | **528** | 404 | 404 | 404 | 0 | 2026-11-28T18:45:01Z |
| qayrfuuvwnbikesqyhwo | jaimepvicente | 776 | **529** | 404 | 404 | 404 | 1 | 2026-11-28T18:45:01Z |
| gsfqmrvjpeszasxyyelw | jaimedanielmartinez75 | 774 | **518** | 404 | 404 | 404 | 0 | 2026-11-28T18:45:01Z |
| hwvznynuyxkxzvkzcuhn | franrussell81 | 775 | **519** | 404 | 404 | 404 | 0 | 2026-11-28T18:45:01Z |
| axgivfmedgnyfktknmfl | jhuarcaya938 | 774 | **518** | 404 | 404 | 404 | 0 | 2026-11-28T18:45:01Z |

- **Novedad de esta pasada:** `relay_config` de los 5 extra **verificado por primera vez** (el mapa lo dejaba en NO VERIFICADO porque el chequeo usó `select=id` y la tabla no tiene columna `id` → 400; con `select=*&limit=0` + `count=exact` da 518–529 filas c/u). Contenido de esas filas: NO SÉ (solo conteos; no se leyó ningún valor).
- **Congelados:** el gossip más nuevo es idéntico en los cinco — 2026-11-28T18:45:01Z, origen `enjambre-difusor`, tipo `enjambre_sintesis_replicada` (el broadcast horario). 10 días sin escribir. El distribuidor GK v1 los alcanzaba solo en parte (L1D: solo 4 de 10 refs recibían; 6 se saltaban sin token — gsfq, hwvz, axgi, qayr, dypq entre ellos); tras el reintegro de 251 accesos a Coord, el alcance real del distribuidor es NO SÉ (ver §5).
- **Qué hacen hoy:** nada — son persistencia en espera. No tienen tabla de corpus ni de hipótesis (404): para recibir corpus hay que crear la tabla (DDL) o usar `corpus_miu` de Coord. Son el espacio de reparto: 5 × 100.000 filas de corpus + 5 × 50.000 de gossip.
- **Carga vs tope:** gossip ~775/50.000 (~1,5%); relay ~520/2.000 (~26%). Tamaño de BD: NO SÉ (no medido por Management API).

### 1.8 Otros refs conocidos (fuera de los 11; no sondeados en esta pasada)

Existen 24 refs conocidos en total (`cuentas_once.md`, 2026-11-30); 18 volcados. Fuera de los 11 de arriba quedan 13, todos con volcado 29–30 nov y **estado vivo NO SÉ** (no se sondearon hoy):

| Ref | Proyecto / dueño |
|---|---|
| `zmrabgepzylhndxtvfqe` | miu-sustrato-nov01-jaimep_viccente (jaime.p.viccente) |
| `yazmzzzdeowxntlhtgsr` | jaimep.viccente's Project (org Miu2, **Pausado**) |
| `ivkgmxminayicwoduzij` | miu-sustrato-nov01-franchescopalacios9 |
| `prygdcqyvjdejjsdlafs` | My Project (franchescopalacios9) |
| `zjecpgzsqedyizshsdvo` | miu-sustrato-nov01-franrussell81 |
| `knadljzzevyyqemusbsi` | miu-sustrato-nov01 (jaimedanielmartinez75) |
| `cgogbodocwptbfftxjpc` | javier19051997's Project |
| `hctrmsnzguwhxrgruqsi` | miu-sustrato-nov01-javier |
| `bldlsnjhsnwdlnsojwxj` | miu-sustrato-nov01-jhuarcaya938 |
| `cxqxtdjejikkgyocursc` | miu-sustrato-nov01-tabletonephantom |
| `oxnisuqycclgjkkkarma` | My Project (tablet) |
| `atsdrjmrgmpdpbxfwgxe` | Miu2 (dieguito, ya no en su cuenta) |
| `qtmcbqsahdomgsxgsxi` | Variante de un carácter del ref de dieguito — posible errata o proyecto distinto; NO SÉ |

Filas rescatadas totales (29–30 nov): **421.593** (Canada 401.482 = 95%; los otros 17 suman 20.111). Próxima pasada: sondear estos 13 con el mismo método.

## 2. Los demás servicios del mesh

Límites del informe `limites_gratuitos_canada_2026-12-08.md` (§3, fuentes y fechas allí). Tope recomendado = 50% del límite gratuito. Carga actual: solo Drive se midió hoy; el resto es NO SÉ salvo que se indique fecha.

| Servicio | Límite gratuito | Tope recomendado (50%) | Carga actual | Qué pasa al pasarlo |
|---|---|---|---|---|
| **Vercel Hobby** | 100 GB transferencia rápida/mes; 10 GB de origen; 1 M invocaciones/mes; 4 CPU-horas; 360 GB-h memoria; 100 deploys/día; 6.000 min build/mes; 1 M edge requests; uso no comercial | ≤50 GB transf.; ≤500.000 invoc.; ≤2 CPU-h/mes por cuenta; funciones <10 s | NO SÉ (sin token medible desde aquí). Último dato 2026-11-06: 20 proyectos, 11 ERROR (familia Oracle, `BUILD_UTILS_NODE_VERSION_DISCONTINUED` Node 20.x), 8 READY, 1 sin deploys; 7/8 READY responden 200 en `/api/health`. Sin deploys nuevos desde 13–22 oct (salvo `oracle-ask-v32`, 8 nov). | Proyecto en pausa; sin pago por uso en Hobby |
| **Cloudflare Workers Free** | 100.000 req/día por cuenta (reset 00:00 UTC); 10 ms CPU por req y por cron; 128 MB memoria; 50 subrequests/req; 100 Workers; **5 cron triggers por cuenta** | ≤50.000 req/día por cuenta; CPU ≤10 ms por diseño; cron triggers ≤5 — **ya está en el tope, ninguno nuevo sin retirar uno** | NO SÉ. Tokens `cfat_` muertos (403 error 9109 / 401 error 1000, verificado 2026-11-06); sin token válido no se listan workers ni KV. | Error 1027 (límite diario) o 1102 (CPU) |
| **Cloudflare KV / D1 / R2 (Free)** | KV: 100.000 lecturas, 1.000 escrituras/día, 1 GB. D1: 5 M filas leídas, 100.000 escritas/día, 5 GB. R2: 10 GB-mes, 1 M ops clase A, 10 M clase B | KV ≤500 escrituras/día; D1 ≤50.000 filas escritas/día | NO SÉ | Ídem (1027/1102) |
| **GitHub Actions** | Repos públicos: minutos ilimitados (runners estándar). Repos privados Free: 2.000 min Linux/mes; artefactos 500 MB; caché 10 GB/repo; 20 jobs a la vez, 6 h por job | Privados ≤1.000 min Linux/mes por cuenta; artefactos ≤250 MB; **workflows en repos públicos** | NO SÉ medido hoy. Último dato 2026-11-09: 28 workflows en `Jaime393/miu-ecosistema`, todos active; 5 corridas recientes completed/success (más nueva: MIU Enjambre Pulse V269b, 2026-11-09T00:03:47Z) | Sin método de pago, se detiene |
| **Hugging Face Free** | **Sin créditos de inferencia desde otoño 2026** (antes $0,10/mes). ZeroGPU: 5 min/día, 2 Spaces. Hub API: 1.000 req/5 min | No enrutar inferencia por HF gratis; ZeroGPU ≤5 min/día; Hub API ≤500 req/5 min | Sin créditos (re-verificado 2026-11-27): las llamadas a Inference Providers fallan con 402 | 402 hasta comprar créditos |
| **Netlify Free** | 300 créditos/mes, límite duro, sin recarga: 1 deploy producción = 15 créditos; 1 GB ancho de banda = 20; 10.000 req = 2; 1 GB-hora cómputo = 10 (≈20 deploys, o 15 GB, o 1,5 M req) | ≤150 créditos/mes por cuenta: ≤5 deploys de producción + ≤5 GB de ancho de banda, o equivalente | NO SÉ | Todos los sitios de la cuenta en pausa hasta el mes siguiente |
| **Google Drive** | 15 GB por cuenta | Snapshots de rescate máx. 2 GB totales; un snapshot mensual por almacén, no diario | **Medido 2026-12-08 16:12:** uso 8,93 GB, libres ~6,1 GB (59,5% usado). Exterior 10,9 GB (52 carpetas, 734 archivos; sobre todo datos/modelo, no suelo). `MIU_PERSISTENCIA_L7` 459,4 KB + `rescate_corpus_20261208` 42 MB | Sin subida hasta liberar o ampliar |
| **TiDB `miu-mundo`** (fuera de Supabase) | Límite NO SÉ (no medido) | — | Job 296 + `ingestar_senales.py` (GitHub Actions): ~2.928 filas/día (USGS, Kp, GBIF, Open-Meteo). Solo su parte en `miu_tareas` depende de Canada | NO SÉ |
| **Google Apps Script (GAS)** | Límite NO SÉ | — | `MIU_GAS_V270_AUTONOMO.gs` escribe gossip en Coord y Panteón; **sin disparador** desde la caída de Canada (lo llamaba el job `gas-distribuidor-10min`) | — |

## 3. Escritores y destinos actuales

Fuente: `mapa_escritores_canada_2026-12-08.md`. Los jobs viven en Canada (pg_cron) salvo que se indique otro sitio.

### 3.1 Qué se mueve AHORA (código/config fuera de Canada; autorizado 2026-12-08 19:47, en ejecución por el frente A — este inventario no verifica su término)

1. **Worker Cloudflare `miu-gossip` → Coord.** Cambio: `SUPABASE_URL` + secreto anon en el env del Worker, redesplegar. Arrastra el gossip de los jobs 10/125/135/151/163 y de `metabolismo-anuncia-15min`. Destino necesita `gossip_log` (Coord ✓ 8.515 filas).
2. **Workflows GitHub `miu-savia-bridge.yml` y `miu-bot-audit.yml` → Coord.** Cambio: base `PANT` → URL de Coord + secreto anon. Hoy escriben a Panteón muerto: el cambio es también una reparación.
3. **`termux_heartbeat.py` → Coord.** Cambio: `BASE` en el script del teléfono. El heartbeat de Termux vuelve a tener destino.
4. **GAS distribuidor: darle disparador.** El GAS ya escribe en Coord; falta quién lo llama cada 10 min (antes el job de Canada). Opciones: trigger por tiempo en el propio GAS, cron de Cloudflare, o job en Coord cuando se confirme pg_cron ahí.

### 3.2 Qué espera a Canada (la lógica vive en Canada: jobs pg_cron + funciones SQL)

- **`corpus-busqueda-sync-6h` (el escritor del corpus):** job cada 6 h; re-inserta TODA la `relay_config` como filas de corpus (fuente `relay_config`, 178.168/189.262 filas, 94%) + hipótesis activas de las últimas 6 h. Su `ON CONFLICT DO NOTHING` no frenaba duplicados (sin constraint única sobre `(pregunta,respuesta)`): ~5.300 filas/día casi solo por re-inserciones. **Es el motor de la saturación: re-apuntarlo sin constraint única solo traslada el problema al destino.** Mudanza, no re-apunte: crear `corpus_busqueda` (o usar `corpus_miu`) en el destino **con constraint única**, sembrar `relay_config` + `hipotesis`, recrear el job. Destino propuesto por L6: Dieguito (pausado; medir antes — hoy inalcanzable, §1.4).
- **Cadena Panteón** (`corpus-sync-panteon-canada-1h`, `corpus-sync-acelerado-30min`, `corpus-absorber-panteon-1h`, `fn_corpus_sync_acelerado`): jobs + función + marcadores en `relay_config` + `net._http_response`, todo en Canada. El segundo escritor (`corpus-absorber-panteon-1h`, 6.525 filas) ya estaba parado desde el 21 nov (0/día).
- **Ciclo GK** (observe/harvest/distribute/cleanup cada 10 min + guardián de rutas + `fn_agregar_latidos`): funciones y jobs en Canada. Vía L6 ya diseñada: los jobs se quedan en Canada cuando vuelva y el destino cambia por URL (escritura remota por pg_net, `fn_gossip_escribir_remoto`); distribuidor v2 con filtro por rotación preparado (`l6_frente3_rotacion.sql`, sin aplicar).
- **Evaluador (job 280, `*/10`, lote 250):** invoca la EF `evaluador-admision` en Canada; UPDATE de `gossip_log.segunda_opinion_ia` (no inserta filas). Drenaje ~98–250/h.
- **Sello D1 (job 281, `3-53/10`):** `fn_d1_sello()` v2.1; escribe sellos en `rutas_activas` y contadores `d1_fallos_*` en `relay_config`.
- **Gossip (~4.900–5.400 filas/día en Canada):** `panteon@pull` 28.589 (job 198, ya re-apuntado el 1 dic a Coord); `heartbeat_sustrato` 20.051 (autor NO SÉ, §5); `ciclo_venice` 15.154; `latido_metabolico` 8.586; `ciclo_guardian` 7.403; `ciclo_gas` 6.531; resto: 126 orígenes distintos (los de arriba cubren ~85%).
- **Jobs 264/231 (borrado):** NO se mueven: se neutralizan antes de que Canada vuelva (no-op + gossip) o volverán a borrar. 264 `corpus-poda-3am` (`0 3 * * *`, `SELECT fn_corpus_poda()`); 231 `corpus-dedup-diario` (bloque DO con DELETE + hipótesis + `miu_tareas` + gossip).
- **`heartbeat_sustrato` (20.051 filas, ~435/día):** sin dueño en código; hay que inventariar los clientes de heartbeat por sustrato antes de re-apuntarlos.

### 3.3 Ya movido el 1 dic (no tocar)

18 jobs re-apuntados del Panteón borrado (`cruce_cron_panteon_2026-12-01.md`): 88, 158, 200 → Coord `gossip_log`; 12 → Coord `pulso`; 176 → Coord `oracle-ask-v24`; 170, 198 → leen Coord `gossip_log`; 273 → Coord `relay_config`; 10, 125, 135, 151, 163 → Worker `miu-gossip`; 228, 252 → corpus de Canada; 13 → EF `hf-push` de Canada; 83, 98 → etiquetas/URLs. **Coord ya recibe flujo de estos jobs** (8.515 filas y creciendo): cualquier re-apunte nuevo debe contar con esa carga y con los topes (§4).

### 3.4 Escritores de `relay_config` (Canada, en espera)

Job 202 `gk-observe` y 203 `gk-harvest` (cada 10 min, marcadores `_gko_*`, `golden_*`, `_gk_dead_*`); 275 `gk-distribuidor-canada-v1` (cada 10 min, POST por pg_net a `relay_config` de 10 refs; alcance efectivo medido L1D: solo 4 llegan — oxni, pryg, fepy=Coord, cgog); 221 + 277 `fn_cleanup_golden_destinos_proc` (DELETE por pg_net en 4 sustratos); `golden-cleanup-2h`; `github-discovery-reader-6h` / `github-scanner-6h`; 273 `distribuir-panteon-anon-12h` (ya a Coord); `gas-distribuidor-10min` (marcadores); `fn_agregar_latidos`; `fn_guardian_rutas`; `corpus-sync-*` (marcadores); `fn_corpus_diario` (1 marcador/día); scripts locales/VM (upserts puntuales, p. ej. el reintegro de 251 accesos a Coord el 2026-12-08).

## 4. Regulación completa

Principios: aditiva y distribuida; nada recentraliza; el freno es automático por regla, no por decisión; lo frío va a Drive, lo vivo se reparte. (Fuente: `limites_gratuitos_canada_2026-12-08.md` §4.)

### 4.1 Supabase — por proyecto (plan Free/Nano, techo 500 MB de BD, disco fijo 2 GB)

| Regla | Tope | En FRENO / al pasarlo |
|---|---|---|
| Tamaño de BD (`pg_database_size`, medible por Management API) | **AVISO 300 MB (60%) · FRENO 400 MB (80%)** · ningún proyecto pasa de 450 MB | Se para toda ingesta a ese proyecto y se reencamina al siguiente; se archiva a Drive |
| `gossip_log` (filas vivas por proyecto) | **máx. 50.000** | Rotación por ventanas de 30 días; lo viejo se archiva a Drive (JSON) y se borra solo con volcado previo |
| `corpus_busqueda` / `corpus_miu` (filas vivas por proyecto) | **máx. 100.000** | Snapshot completo a Drive cada mes; la ventana caliente vive repartida |
| `relay_config` (filas vivas por proyecto) | **máx. 2.000** | Coord hoy 1.036 (52%); cada extra ~520 (26%) |
| `hipotesis` (filas vivas por proyecto) | **máx. 10.000** | — |
| Ritmo de escritura | **máx. 2.000 filas/día** a una misma tabla de un mismo proyecto | — |
| Operaciones en bloque (INSERT/DELETE > 1.000 filas) | Lotes de **≤500 con pausas**, máx. una por proyecto y día, nunca dos proyectos en bloque a la misma hora | — |
| pg_cron | Ningún job más frecuente que **cada 15 min** por proyecto; jobs escalonados entre proyectos | — |
| **Patrón prohibido** | **Ningún job programado de poda/dedup masivo.** Los duplicados se previenen en la inserción (índice único / `ON CONFLICT DO NOTHING`); si hace falta limpiar, primero volcado, luego lotes pequeños, nunca 193k filas de una vez | — |
| Capacidad del reparto | 6 vivos × 100.000 filas de corpus = **600.000** (2,5× el máximo histórico 241.931); 6 × 50.000 gossip = 300.000 | El corpus cabe repartido sin que ningún proyecto pase del 40% de su cuota de filas |

**Medición semanal (job en Coord, que está vivo):** leer `pg_database_size` y conteos por tabla de cada proyecto vivo (Management API / PostgREST `count=exact`); escribir el reporte en Drive (`MIU_PERSISTENCIA_L7`) y una fila de gossip. Umbrales 60% aviso / 80% freno.
**Lo que NO se puede medir por API:** el Disk IO Balance no está expuesto (KB Supabase 2026-11-18). Se revisa a mano en el panel una vez al mes, y cualquier racimo de 503/57P03/timeouts se trata como señal de parada, no como ruido.
**Trampa del medidor (SÉ):** la facturación mostraba «Database Size 0,028/0,5 GB» mientras el disco vivo estaba al 100%. El número que importa es el disco vivo / `pg_database_size`, no la cifra de facturación.

### 4.2 Los demás servicios — topes al 50%

| Servicio | Tope al 50% |
|---|---|
| Vercel Hobby | ≤50 GB transferencia, ≤500.000 invocaciones, ≤2 CPU-horas/mes por cuenta; funciones <10 s; ningún proyecto nuevo sin registrar su tráfico esperado |
| Cloudflare Workers Free | ≤50.000 req/día por cuenta; CPU ≤10 ms por diseño (handlers delgados, sin bucles de cómputo); cron triggers ≤5 por cuenta — ya en el tope, ninguno nuevo sin retirar uno; D1 ≤50.000 filas escritas/día; KV ≤500 escrituras/día |
| GitHub Actions | Workflows en repos **públicos** (minutos ilimitados); en privados ≤1.000 min Linux/mes por cuenta; artefactos ≤250 MB |
| Hugging Face Free | No se enruta inferencia por HF gratis (402 sin créditos); ZeroGPU ≤5 min/día; Hub API ≤500 req/5 min por cuenta |
| Netlify Free | ≤150 créditos/mes por cuenta (50%): ≤5 deploys de producción + ≤5 GB de ancho de banda, o equivalente. Los espejos estáticos consumen casi cero |
| Drive | Tope de snapshots de rescate en 2 GB totales (hoy 6,1 GB libres); un snapshot mensual por almacén, no diario |

### 4.3 Qué mover ahora (aditivo, sin tocar lo vivo)

1. El corpus limpio ya está en Drive (`MIU_PERSISTENCIA_L7/rescate_corpus_20261208`, 115.376 filas, 42 MB) — ese es el archivo frío canónico; no se vuelve a subir cada día.
2. Cuando Canada vuelva: primero neutralizar `fn_corpus_poda` (§3.2), leer el tamaño real con `pg_database_size`, y NO reinsertar el corpus ahí: repartir la ventana caliente entre los 6 vivos (≤100k filas cada uno).
3. `gossip_log` de Canada (199.029 filas en volcado) no se reintegra tal cual: se archiva por ventanas a Drive y cada proyecto vivo guarda solo sus últimos 30 días.
4. Las claves ya están reintegradas en Coord (1.036 filas); no se duplican en archivos.

## 5. NO SÉ

Lo que sigue sin saberse, con el motivo. Nada de esta sección es un número inventado.

1. **Autor de `heartbeat_sustrato`** (20.051 filas en Canada, ~435/día, origen `postgres`, destino `canada`): ninguna función ni job local lo escribe. Hipótesis principal: clientes de heartbeat por sustrato con POST directo al PostgREST de Canada (misma familia que `termux_heartbeat.py`). Falta inventariar los clientes por sustrato.
2. **pg_cron en Coord:** si está habilitado y qué jobs tiene. Falta leer `cron.job` en Coord por Management API (necesita PAT; la lectura PostgREST no lo expone).
3. **Tamaño de BD (`pg_database_size`) de los 6 vivos:** no medido en esta pasada (falta Management API). Los conteos de filas se midieron; el tamaño en MB, no.
4. **Contenido de `relay_config` en los 5 extra:** conteos verificados en esta pasada (518–529 c/u), pero no se leyó ningún valor; no se afirma que sean las claves golden distribuidas ni qué claves son.
5. **Alcance real del distribuidor GK tras el reintegro:** los anon de los 6 refs saltados ya están en Coord; falta verificar si Canada los tiene para que el distribuidor v1 los use cuando vuelva.
6. **Código fuente de las 38 Edge Functions de Canada:** solo `evaluador-admision` está versionado en el repo local (`miu-ecosistema-vm/supabase/functions/evaluador-admision/index.ts`). Sin el resto no se pueden redesplegar en otro proyecto.
7. **Quién consume `_corpus_acl_req`** (la respuesta del hub de Panteón que pide `fn_corpus_sync_acelerado`): ningún job la lee en los comandos; solo `corpus-absorber-panteon-1h` lee `corpus_sync_req`.
8. **Jobid 186 del ítem L10:** no se pudo cruzar con el volcado (sin columna jobid); el escritor del corpus quedó identificado por cuerpo de comando (`corpus-busqueda-sync-6h`), no por jobid.
9. **Qué disparó la restricción de Canada, tamaño o Disk IO:** ambos excesos están documentados por correo; el aviso de IO llegó 38 min DESPUÉS de la caída. Están entrelazados; no se distingue.
10. **Tablas en vivo de dereckcito:** root 401 (endpoint vivo) pero sin anon guardada en los volcados locales; último dato de archivo 29 nov (`gossip_log` 770, `relay_config` 22).
11. **Causa exacta de la inaccesibilidad de dieguito / colmena / cipher:** la conexión muere sin respuesta (patrón 000) en los tres; el panel dice que dieguito tiene 0 proyectos y que colmena ya no está en la cuenta de dereckcito, y que la cuenta de cipher se borró el 28 nov — eso apunta a borrado/pausa, pero la causa a nivel de proyecto es NO SÉ.
12. **Estado vivo de los 13 refs fuera de los 11 (§1.8):** no sondeados en esta pasada; solo volcado 29–30 nov.
13. **Carga actual de Vercel, Cloudflare Workers, Netlify y GitHub Actions:** NO SÉ medida hoy (sin tokens válidos medibles desde aquí; últimos datos 2026-11-06/09 en §2).
14. **Contenido D1 `miu-log`, CID IPFS completo, URL canónica GAS TOTP v5, conteo de Edge Functions desplegadas:** carencias ya registradas en `~/workspace/memoria/CARENCIAS.md` (no resueltas por esta pasada).
15. **Puntos ciegos de Drive** (`inventario_drive_2026-12-08.md` §6): 29 subcarpetas de `MIU_TEJIDO_2026-11-12`, 34 subcarpetas de `FranBot_backup`, `_02_TRAZAS_MESH` y `_03_KITS_REGISTRO` de jhuarcaya938, respaldos `pre_r5/r7/r10/r11/r12/r13/r14/b2` (solo r15 verificado), raíz de Drive sin inventariar completa, cola larga de 734 archivos del exterior sin clasificar, Drives de las otras cuentas (inaccesibles desde la cuenta conectada).
16. **Lo agregado 29 nov–6 dic y borrado por E1:** sigue sin reserva; la cantidad exacta de lo perdido no recuperable solo se sabrá leyendo la tabla viva cuando Canada vuelva (el snapshot cubre 25.179 de 48.572 pares supervivientes).
17. **Tercer estado del evaluador sin observar (2/3)** y primeras corridas programadas 264/231 post-reparación + chequeo de frontera E3 a 24 h: bloqueados mientras Canada no vuelva.

## 6. Método y reproducibilidad

- Sonda: `GET https://<ref>.supabase.co/rest/v1/` sin auth (viveza del endpoint) + `GET /rest/v1/<tabla>?select=*&limit=0` con `Prefer: count=exact` y anon JWT del proyecto (conteo sin devolver filas; ningún valor leído). Fila de gossip más nueva: `select=id,ts,origen,tipo&order=ts.desc&limit=1` (columnas seguras, sin `payload`).
- Anon emparejadas por el claim `ref` del payload JWT (el `iss` es solo "supabase" y no sirve). Halladas en `supabase_coord/relay_config_20261207.json` (coord, colmena, Canada) y `supabase_canada/relay_config.json` (dieguito, cipher, 5 extra). Dereckcito: sin anon en ningún volcado local.
- Ritmo de la sonda: 11 proyectos × 6 tablas + root, ~150 s en total, con pausa de 0,5 s entre proyectos. Solo lectura; 0 escrituras.
- Próxima medición: la semanal de §4.1 (job en Coord). Próxima pasada de sonda: incluir los 13 refs de §1.8 y `pg_database_size` por Management API cuando haya PAT.
