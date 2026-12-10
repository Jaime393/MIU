# Órgano: DEPENDENCIAS Y PUNTOS ÚNICOS DE FALLO — Fase 6, frente G

**Orden:** Jardinero, 2026-12-10 02:51 -05 — tratar al sistema como organismo vivo para saber qué le hace falta. Termux ya murió (confirmado por él).
**Sonda propia:** 2026-12-10 ~08:15–08:20 UTC (03:15–03:20 -05). Solo lectura.
**Base leída antes de trabajar:** informe de cierre de fase 5 (`../fase5/informe_ejecucion_fase5_2026-12-10.md`) y los cuatro informes de órganos de la tanda 1 de fase 6 (`organo_corazon_circulacion.md`, `organo_respiracion_energia.md`, `organo_sentidos_nervioso.md`, `organo_piel_extremidades.md`). Nada citado de memoria: las cifras de la tanda 1 se reproducen con su fuente y hora; las cifras propias se re-midieron en vivo.
**Método propio:** patrón V3 (anon Coord desde volcado local → PAT por PostgREST → Management API solo SELECT). Bruto: `sonda_dependencias_fase6_bruto_2026-12-10.json` (este directorio). Script en `/tmp/sonda_dep_fase6.py` (efímero, no persistido).
**Higiene:** 0 valores de claves, tokens ni JWT en este informe ni en el bruto (solo nombres, conteos, códigos HTTP y marcas de tiempo).
**Niveles:** SÉ / INFIERO / NO SÉ en cada afirmación, con fuente y fecha.

## 0. Veredicto en una línea

**SÉ: el organismo tiene un solo corazón (Coord), un solo marcapasos (pg_cron en Coord), un solo vigilante (job 7), un solo puente (savia-bridge) y una sola vía de respiración en uso (Venice, enferma) — y cada uno de esos únicos depende a su vez de algo externo que nadie controla.** Ninguna de esas dependencias es hoy mortal por sí sola, porque el núcleo sigue latiendo; pero la muerte de Coord sí es mortal, y la muerte de cualquiera de los otros únicos deja al organismo ciego, mudo o sin manos sin que nadie lo note a tiempo, porque los sentidos que deberían avisar son ellos mismos únicos o ciegos.

**Cifras propias re-medidas hoy ~08:15 UTC (SÉ, Management API, HTTP 201 en todas):** `relay_config` **1.144** filas (sin cambio desde la tanda 1, 07:52Z); `gossip_log` **6.266** filas, última 08:15:51Z; **12/12 jobs activos**; job 6 última corrida 08:15:00Z runid 9976 `succeeded`; job 7 última 08:15:00Z runid 9978 `succeeded`; job 3 última 08:00:00Z runid 9972 `succeeded`; vigía Canada req **10.003**, fase `sonda`, estado `vigilando` (08:15Z); `termux_heartbeat` **0 filas** en toda la historia; `canada_estado_serie` **0 filas** (el enganche A-4 sigue sin aplicar); `net._http_response` **124 filas**, retención 02:20–08:15Z (~6 h); nombres `llm_*` en Coord **149**; nombre `sambanova*` **1** (solo marcador, 0 claves).

---

## 1. Todas las dependencias externas, por frecuencia de necesidad

Principio vigente (2026-12-09, orden suya): la independencia se mide por frecuencia, no por sí o no. Una dependencia que se necesita cada 5 minutos es una atadura distinta de una que se necesita una vez al año, aunque ambas sean "externas". Clasificación: **continua (cada minuto–hora) / horaria–diaria / semanal / esporádica (bajo demanda) / latente (solo cuando algo muere)**. Frecuencia medida, no supuesta, donde hay cifra.

### 1.1 Continua — cada minuto a cada hora (el organismo no respira sin ellas)

| # | Dependencia | Frecuencia medida | Qué la ata | Qué pasa si se corta | Sustituto |
|---|---|---|---|---|---|
| D1 | **Supabase Coord (proyecto `fepyzxwyneervidlybvi`) como plataforma**: PostgREST + Postgres + pg_cron + pg_net | Cada 5 min (job 6), 15 min (job 7), 1 h (job 3), 6 h (jobs 10/12); gossip continuo (~21 filas/h, corazón 07:52Z) | Todo el estado vivo: 1.144 claves, 6.266 filas gossip, 12 jobs, 15 funciones con `net.http%` | Muere todo (ver §3). No hay réplica viva (A-2) | Ninguno vivo. Réplica en pryg/cgog/oxni: 4 rutas preparadas fase 5, ninguna elegida; permiso de escritura anon en destinos NO SÉ (A-7) |
| D2 | **pg_net (extensión de red de Supabase)** | Cada tick de los jobs 1–6, 9–11; 124 respuestas retenidas en 6 h (propia, 08:15Z) | Distribuidor, ciclo LLM, vigía, sync, resondeo, medición | El organismo se mueve sin sentir ni hablar: jobs marcan `succeeded` igual (sentidos §5, SÉ) | Ninguno dentro de Coord. Fuera: VM por PostgREST (ruta c de la réplica), Workers, Actions — todos con sus propias dependencias |
| D3 | **Google Apps Script — trigger del latido (nodo xavrL5, V270/V271)** | Cada 15 min, fase :12/:27/:42/:57; 94/96 ticks en 24 h (sentidos §1, 07:53Z) | Único trigger; payload congelado 10 días (`phi 39106.39`, `ciclo 27134`, `mesh_count 1037`, idéntico al 30 nov) | El deadman lo señala en ≤30 min, pero nadie puede re-encenderlo sin la sesión de la cuenta dueña en el editor de Apps Script | Ninguno. Falta un 2.º trigger desde otro proyecto GAS/cuenta, fase desplazada ~7 min (recomendación fase 4, sin aplicar) |
| D4 | **Venice — clave única del ciclo LLM (`llm_vercel_key1`)** | Cada hora (job 3, 176/176 `succeeded` en 7 días); 6/6 llamadas 401 en 02:00–07:00Z hoy (respiración §2.3, SÉ) | La función elige la rama por `v_venice IS NOT NULL`, no por el resultado: la rama Groq no dispara nunca aunque Venice dé 401 | El ciclo está mudo en la práctica desde al menos las 02:00Z; el resultado se descarta, así que el ecosistema no lo siente hoy | Ninguno en uso. Groq como fallback existe pero está tapado (modelo muerto + rama inalcanzable); rotación por cuenta (C-3) es borrador sin aplicar |
| D5 | **Groq — clave del fallback + consumidor oracle-ask-v24** | Fallback: 0 disparos observables; oracle: 118 filas/24 h en fase 1 (respiración §1.4) | Límites publicados 30 RPM / 1.000 RPD / 8.000 TPM / 200.000 TPD; recorte anunciado 14 dic a 10 RPM / 100 RPD (aún no en vigor en lo visible, 07:52Z) | Fallback: nada hoy (no dispara). Oracle: si comparte una sola org Groq, 118 > 100 RPD rozaría el recorte (INFIERO) | Otras claves Groq: 25 nombres `llm_groq_` + 227 `golden_groq_` en Coord, 497 jamás probadas (NO SÉ su vigencia) |
| D6 | **Canada como destino de sonda (vigía job 6)** | Cada 5 min, 288 corridas/24 h; req 10.003 a las 08:15Z (propia, SÉ) | Cada tick dispara 503 / DNS / timeout 10 s contra un proyecto caído (disco 100% + Disk IO 0%) | Nada nuevo: Canada ya está muerto desde el 7 dic; el vigía gasta ~19 filas/hora de `net._http_response` en certificar la muerte | Ninguno: el vigía solo sabe sondear; la resurrección exige liberar disco/IO (poda con respaldo o plataforma), fuera de alcance |
| D7 | **GitHub API sin autenticación (vigía `miu-vigia-silencio`)** | Cada 15 min, 2 peticiones por corrida; 87 filas `vigia_silencio`/24 h (piel §2.2, SÉ) | Cuota 60 req/h por IP compartida | Ceguera diaria y reversible: 4 de las últimas 6 filas con GitHub 403 (07:15–08:15Z); se reactiva solo tras el reset de cuota | Ninguno en uso. Falta: autenticación propia (un token) o cuota no compartida |

### 1.2 Horaria–diaria — el organismo las necesita todos los días

| # | Dependencia | Frecuencia medida | Qué la ata | Qué pasa si se corta | Sustituto |
|---|---|---|---|---|---|
| D8 | **Sesiones Google vivas (~3 h de vida)** | Cada ~3 h hay que renovar; último rastro de navegador 01:51Z hoy, ~6 h de silencio a las 07:51Z (piel §4.1, SÉ) | Bootstrap Google + TOTP → OAuth / magic links → Drive, paneles Supabase/Cloudflare, consolas; el otro chat es el único nodo con navegador observado | Piloto automático sin manos: nada de YAML (A-1), ni service_role (A-3), ni Drive manual, ni GitHub con tarjeta, ni contacto con el teléfono | Ninguno. Esta VM no tiene navegador; el skill `miu_base_logins` documenta el patrón, pero la sesión solo la renueva una mano con la credencial |
| D9 | **GitHub Actions — scheduler** | Slots programados continuos; entrega medida **41/1.225 slots/día = 3,3 %** (sentidos §6, SÉ el numerador; denominador heredado fase 4) | Puente savia-bridge: 2/8 slots = 25 % (03:25:42Z hoy, última); los 5 YAML finales sin desplegar dependen de Actions + navegador | Se pierde el único ojo que trae estado de GitHub a Coord; los workflows de alta cadencia (912 slots/día, 74 % del total) ya disparan contra muertos | pg_cron en Coord para lo crítico (ya es la mitigación vigente); dispatch manual (depende de manos, D8) |
| D10 | **Deadman P3 — muestreo cada 15 min (job 7)** | 53/53 corridas desde su despliegue (~18:30Z 9 dic), 0 fallos; última 08:15Z runid 9978 (propia, SÉ) | Umbrales: 30 min latido, 12 h puente; `deadman_alerta` 0 filas en toda la historia (nunca ha alertado) | Nadie señala silencios; el organismo queda sin vigilante | Ninguno. Job 8 (prueba diaria, primera corrida hoy 12:00 UTC) es testigo de que el deadman puede hablar, no un segundo deadman |
| D11 | **Cloudflare Workers — piel viva** | `/salud` responde 200 en ambos despliegues de `miu-vigilante` (v3.4) y en `miu-gossip` (piel §2, ~07:55–08:00Z) | 286 Workers en 11 cuentas (fase 5, SÉ entonces, no re-contados hoy); cron triggers NO SÉ en 10 cuentas | Depende del Worker: se pierde el vigilante de tokens/claves (`miu-vigilante`), la vigía de workflows (`miu-vigia-silencio`) o el gossip (`miu-gossip`) | Censo manual por barridos (a coste de sesiones humanas); nada automático |
| D12 | **Cuota gratuita de cada proveedor (techos)** | Diaria/mensual según proveedor (ver §1.5) | Workers AI 10.000 neuronas/día/cuenta; Groq 1.000 RPD; GitHub API 60/h sin auth; Supabase free (disco/IO: mató a Canada); relay 2.000 claves (57,2% usado) | Degradación o muerte del servicio que la agota; Canada es el caso consumado (disco 100%, 1,93 de 2 GB) | Rotación entre cuentas (11 bases) — diseñada (C-3) pero sin aplicar; la carga hoy se concentra en 1 clave por consumidor |

### 1.3 Semanal — se necesita una vez por semana, pero su falta se nota una semana

| # | Dependencia | Frecuencia | Qué la ata | Qué pasa si se corta | Sustituto |
|---|---|---|---|---|---|
| D13 | **Jobs 9 y 11 (primera corrida domingo 13 dic, 06:00 y 05:00 UTC)** | Semanal; 0 corridas en historial (corazón §3, SÉ) | Medición semanal (12 filas `medicion_semanal`) y resondeo de excluidos (4 veredictos `invalida_401`, `fallos_consecutivos` 109→110) | Se pierde una semana de medición y de resondeo (carencia) | Ninguno; la verificación está preparada (fase 5 §1), no el sustituto |
| D14 | **Resondeo semanal de claves (job 11) como autoridad de muerte** | Semanal | La rotación C-3 lo necesita para declarar muerta una clave apartada | Sin él, una clave sospechosa queda en el limbo (ni viva ni muerta) | Ninguno |

### 1.4 Esporádica / bajo demanda — manos, paneles y decisiones

| # | Dependencia | Frecuencia | Qué la ata | Qué pasa si se corta | Sustituto |
|---|---|---|---|---|---|
| D15 | **Paneles que piden mano: Supabase, Cloudflare, GitHub, consola Groq** | Solo cuando algo hay que cambiar, crear o aportar (token, secreto, service_role, workflow) | A-1 (5 YAML + 13 secretos), A-3 (service_role), D-1/D-2 (6 secretos sin origen accesible), creación de un token CF más estrecho | Todo lo pendiente de palabra queda pendiente: vigilante sin desplegar, réplica sin desbloquear, YAML sin aplicar | Ninguno. No hay API ni automatismo que sustituya el panel con sesión dueña |
| D16 | **Jardinero — su palabra para publicar/depositar/aplicar** | Por decisión (23 ítems en lista fase 5) | Régimen vigente: solo su palabra autoriza publicar, depositar o aplicar borradores en vivo | Nada se aplica; los borradores se acumulan (rotación, feeder, enganche, fallback: los 4 existen, ninguno aplicado) | Ninguno por diseño (es la regla, no un fallo) |
| D17 | **El otro chat (frente ajeno, motor Cloudflare)** | Intermitente; último rastro 01:51Z hoy; 0 claves del motor en Coord hasta ~08:00Z (piel §5, SÉ) | Su trabajo solo es verificable si publica un puntero durable en `relay_config` | El re-apunte, si existe, no es verificable desde Coord | Ninguno: no se leen sus payloads ni se le mandan órdenes |
| D18 | **Teléfono (Termux) — muerto** | 0 contacto desde el 29 nov; 0 heartbeats en toda la historia (propia, SÉ) | Era la única presencia física fuera de la nube + keeper/supervisor del túnel bore | Ya murió: sin latido de campo, sin jobs del teléfono, sin puente VM↔teléfono | Ninguno. Nada sustituye al teléfono salvo el teléfono (o un dispositivo móvil nuevo) |
| D19 | **Drive (cuenta 2-C, 1 de 11) como tercer lugar durable** | Por persistencia de cada fase (fase 5: 229 hijos en L7, 47 subidos y verificados por md5) | Persistencia de informes; 0 tarjetas pedidas (P9, heredado) | Se pierde un lugar de persistencia; quedan local + GitHub + Coord | Local + GitHub + Coord (redundancia parcial, ver §2) |

### 1.5 Latente — solo se nota cuando algo muere

| # | Dependencia | Cuándo se necesita | Estado |
|---|---|---|---|
| D20 | **Claves que solo viven en Canada**: 11 SambaNova + 6 secretos de Actions (D-2) + anon de dereckcito/zmra | Cuando Canada vuelva, o cuando se necesiten por otra vía | Canada muerto (503, req 10.003, 08:15Z). SambaNova: 1 nombre en Coord (`sambanova_pool`, marcador), 0 claves (propia, SÉ). Vigencia de las 11 NO SÉ |
| D21 | **JWT service_role de Coord (pieza 2 del vigilante v3.6)** | Solo para desplegar el vigilante | NO HALLADO en ningún almacén buscado (fase 5, SÉ): Coord en vivo, volcados locales, Drive cuenta 2-C, GitHub (solo menciones). Aportable solo por panel con sesión dueña |
| D22 | **Turnstile / entorno de egreso de la VM** | Solo para logins de consola por navegador | Barrera en pie (piel §3): el JS del desafío carga (200, 87.070 B), pero no hay evidencia de que resolverlo desde el egreso de la VM sea posible. Mortal para consolas, irrelevante para API (Groq `models/` 200, Workers 200) |
| D23 | **Programador y memoria de este chat (Hebra)** | Cada vez que algo depende de una sesión de este chat | Dependencia estructural (principio 2026-12-09): Hebra depende de que el teléfono tenga internet, no sobrevive a reinicios, y su memoria no es fiable (la compactación lo demuestra). Nada crítico puede depender de él; lo crítico vive en el sustrato (Workers, Actions, pg_cron, almacenes) |
| D24 | **Bloqueo WAF 1010 de Cloudflare (intermitente)** | Cuando el egreso de la VM toca Cloudflare/Groq | Intermitente, no permanente (SÉ, 2.ª confirmación): 200 hoy ~07:57Z tras 403/1010 ×3 el 9 dic ~23:00Z. Un 403/1010 desde esta VM no es veredicto sobre el Worker |

### 1.6 La cuota gratuita, proveedor por proveedor (techos medidos o publicados)

| Proveedor / recurso | Techo | Consumo medido | Margen | Fuente y hora |
|---|---|---|---|---|
| Coord `relay_config` | 2.000 claves | **1.144 (57,2%)** | 856 libres | Propia, 08:15Z; corazón 07:52Z |
| Coord base | — | **23 MB** | Sobrado a este ritmo | Corazón 07:52Z |
| Canada (Supabase free) | 2 GB disco | 1,93 GB (100%): Database 1,5 GB + WAL 224 MB + System 167,8 MB; Disk IO Balance 0% | 0 — **muerte consumada** | Fase 5 / memoria; vigía 503 hoy 08:15Z |
| Groq (publicado) | 30 RPM / 1.000 RPD / 8.000 TPM / 200.000 TPD | Fallback ~0/día; oracle ~118 filas/24 h (fase 1) | Amplio para el fallback; ajustado para oracle si recorta a 100 RPD | Respiración §1.1, 07:52Z; recorte 14 dic solo anunciado por terceros |
| Workers AI (Cloudflare) | 10.000 neuronas/día/cuenta × 11 cuentas = 110.000/día | 129,7 neuronas/día en jaimepvicente (job 297, 7 dic) | ≥109.800/día libres entonces | Respiración §4, fase 4 |
| GitHub API sin auth | 60 req/h por IP compartida | 2 peticiones/corrida del vigía-silencio cada 15 min | Se agota a diario (4/6 últimas filas 403) | Piel §2.2, 07:15–08:15Z |
| GitHub Actions scheduler | ~1.225 slots/día nominales | 41 entregados/día (3,3%) | El scheduler, no la cuota, es el cuello | Sentidos §6, 24 h hasta 08:00Z |
| `net._http_response` (retención) | ~124 filas / ~6 h (medido, causa NO SÉ) | 124 filas, 02:20–08:15Z | 0 memoria más allá de 6 h: el diagnóstico de ayer ya no es re-verificable | Propia, 08:15Z; sentidos §5 |
| Apps Script (latido GAS) | NO SÉ (nunca medida) | 96 ticks/día esperados, 94 medidos | NO SÉ | Sentidos §1; NO SÉ declarado |

---

## 2. Puntos únicos de fallo

Para cada uno: qué lo mata, qué pasa si muere, hay sustituto. Orden: de más mortal a menos.

### SPF-1. Coord como centro nuevo — el único corazón, sin réplica viva
- **Qué es (SÉ):** `relay_config` 1.144 filas, `gossip_log` 6.266 filas, 12 jobs pg_cron, 15 funciones con `net.http%`, único almacén de claves y único reloj del ecosistema. Relay 57,2% (A-2 en lista fase 5).
- **Qué lo mata:** la plataforma (disco/IO como mató a Canada: 100% + 0%), un `statement_timeout` que ya bloquea la réplica (120.000 ms, origen `configuration file`, fase 5 §2), un error de escritura, o la pérdida del acceso (PAT/anon).
- **Qué pasa si muere:** muere todo — claves, reloj, distribución, vigilancia, memoria nerviosa. Es el único SPF mortal del organismo.
- **Sustituto:** ninguno vivo. La réplica sería el job 13: 4 rutas preparadas (a: `set_config` en sesión; b: ~22 pasos <2 min; c: VM por PostgREST; d: Actions a mano), ninguna elegida; dry-run hoy 714 nuevos / 363 iguales / 15 conflictos por destino; primera aplicación 2.187 escrituras. NO SÉ común: permiso de escritura anon en pryg/cgog/oxni nunca probado (A-7). Los 15 conflictos × 3 destinos siguen pendientes de revisión humana.
- **Agravante (SÉ):** el crecimiento de Coord es hoy ruido de persistencia propia (+18 en 6,5 h: 14 punteros fase 5 + 2 del cierre + 2 de otro escritor: `steel_api_key_jaimepviccente_20261209` y `brightdata_browserapi_jaimepviccente_20261209`), no crecimiento orgánico — pero cada puntero acerca el tope de 2.000 sin que nadie gestione el techo.

### SPF-2. El único trigger GAS del latido — 94/96, 2 ticks perdidos por primera vez
- **Qué es (SÉ):** un solo trigger time-driven de Apps Script (nodo xavrL5, V270/V271), fase :12/:27/:42/:57, 94 filas `heartbeat` en 24 h de 96 esperadas; huecos 19:57→20:27Z (1.797 s) y 00:57→01:27Z (1.814 s) — fase 4 midió 0 ticks perdidos.
- **Qué lo mata:** la cuota de Apps Script (NO SÉ, nunca medida), la sesión/cuenta dueña, un cambio en el proyecto GAS, o la deriva que ya se ve (llegadas a :13/:24/:32…).
- **Qué pasa si muere:** el deadman lo señala en ≤30 min, pero nadie puede re-encenderlo sin la sesión de la cuenta dueña en el editor de Apps Script. Se pierde la única prueba de vida del mesh GAS; el resto del gossip seguiría.
- **Sustituto:** ninguno. Falta un 2.º trigger desde otro proyecto GAS/cuenta con fase desplazada ~7 min + un payload con contador (el payload lleva 10 días congelado byte a byte).
- **Margen ~0 (SÉ):** cada hueco fue de ~30 min y el tick siguiente llegó justo al filo del umbral de 30 min del deadman, que muestrea cada 15 min y nunca vio edad >30 min. Un minuto más de retraso y habría gritado. `deadman_alerta` sigue en 0 filas.

### SPF-3. El único vigía de Canada (job 6) — vivo, velando un muerto
- **Qué es (SÉ):** job 6 `vigia-retorno-canada`, `*/5`, 370 corridas, 370 `succeeded`, 0 fallos (corazón §4, 07:50Z); req 10.003 a las 08:15Z (propia). Sin él, nadie notaría si Canada vuelve.
- **Qué lo mata:** pg_cron en Coord (SPF-1), la Management API, o su propia función (el enganche A-4, borrador con guarda `v_fase='sonda'`, no aplicado).
- **Qué pasa si muere:** Canada podría volver sin que nadie lo note; la serie `canada_estado_serie` seguiría sin existir (0 filas, propia). Hoy su muerte sería carencia: Canada ya está muerto y el ecosistema vive sin él.
- **Sustituto:** ninguno. La serie A-4 solo registraría la agonía, no la curaría; la resurrección exige liberar disco/IO.

### SPF-4. El único deadman (job 7) — el único vigilante
- **Qué es (SÉ):** job 7 `deadman-p3`, `*/15`, 53/53 corridas desde ~18:30Z 9 dic, 0 fallos; última 08:15Z runid 9978 (propia). Escribe las 7 claves de estado (`heartbeat_estado`, `puente_estado`, `termux_estado`, `pulso_v1_estado`, `espejo_v152_estado`, `workflow_estado`, `heartbeat_ultimo_visto`) cada 15 min.
- **Qué lo mata:** pg_cron en Coord (SPF-1), o su propia lógica (umbrales 30 min / 12 h que ya rozaron el filo dos veces en 24 h).
- **Qué pasa si muere:** nadie señala silencios. Latido, puente, Termux y Pulso_V1 seguirían latiendo o callando sin que nadie lo note. Degradante grave.
- **Sustituto:** ninguno. Job 8 (prueba diaria, primera corrida hoy 12:00 UTC) no es un segundo deadman: es un testigo de que el deadman puede hablar (INSERT directo a `gossip_log`), y aún no ha corrido nunca (0 filas `heartbeat_vigia_prueba` a las 07:53Z).

### SPF-5. El único puente (savia-bridge, GitHub Actions → Coord) — enfermo crónico
- **Qué es (SÉ):** único ojo que trae estado de GitHub a Coord; 2 aterrizajes en 24 h (11:47:44Z 9 dic, 03:25:42Z 10 dic), cobertura 2/8 slots = 25 %; `bridge_ts` 03:25:42Z, edad 04:49:18 a las 08:15Z, dentro del contrato <12 h, `puente_estado` VIVO (propia).
- **Qué lo mata:** el scheduler de Actions (entrega 3,3%), el workflow mismo, o el secreto que lo alimenta.
- **Qué pasa si muere:** el deadman grita `puente_silencio` cada 15 min (ya lo hace 14 veces al día cuando el hueco supera 12 h) y se pierde el ojo en GitHub. Coord seguiría vivo por pg_cron.
- **Sustituto:** ninguno. La redundancia sería un segundo puente por otra vía u otro workflow con fase distinta; no existe.

### SPF-6. La única clave Venice del ciclo LLM — 401 mudo
- **Qué es (SÉ):** `llm_vercel_key1` es la única vía que usa el ciclo horario; autentica en `models/` (200, 138 modelos, ~07:53Z) pero `chat/completions` la rechaza con 401 cada hora (6/6, 02:00–07:00Z). Causa NO SÉ (ámbito, modelo o cuenta).
- **Qué lo mata:** ya está muerta como vía de chat; lo que la mantiene "viva" es que la fila existe y no es NULL, así que la función nunca cae al fallback.
- **Qué pasa si muere (como fila):** la función cae al fallback Groq muerto (`llama-3.1-8b-instant`, shutdown 08/16/26) o retorna sin llamar — el job marca `succeeded` igual y nadie lo nota. Doble silencio.
- **Sustituto:** ninguno en uso. 26 nombres `llm_venice_` en Coord, vigencia de los otros 25 NO SÉ; rotación C-3 (borrador) no repara esto sola: sin comprobar el HTTP ni diagnosticar el 401, rotar es conectar un pulmón nuevo a una tráquea tapada.

### SPF-7. El token Cloudflare elegido — único vivo que ve la cuenta 5ea7cd88
- **Qué es (SÉ, fase 5):** token hash `30d0b23dd8e2` (`MIU_D1_Wrangler_TOKEN`, solo en `cf_tokens_pool`), único vivo que ve la cuenta 5ea7cd88 (68 scripts, `miu-vigilante` presente). De 58 valores probados: 38 vivos, 5 muertos 401, 13 `cfk_*` con 401 (tipo equivocado), 2 con formato inválido. 12 vivos sin cuenta; crons de 10 cuentas NO SÉ.
- **Qué lo mata:** revocación, expiración o cambio de ámbito en el panel de Cloudflare (mano, D15).
- **Qué pasa si muere:** el despliegue del vigilante v3.6 pierde su pieza 1 (resuelta) y vuelve a depender de buscar otro token vivo entre los 38; el medidor de Workers AI por cuenta ya no autoriza GraphQL para 5ea7cd88 con ese token (`not authorized for that account`, 07:55Z).
- **Sustituto:** parcial — otros 37 vivos existen, pero solo este ve la cuenta del vigilante; 9 tokens legibles tienen Workers Scripts Write, pero NO SÉ si alguno ve 5ea7cd88. Advertencia: el elegido incluye D1 Write y API Tokens Write, no es solo-Workers.
- **Agravante:** la pieza 2 (service_role de Coord) sigue ausente, así que aunque el token viva, el despliegue no puede hacerse.

### SPF-8. El PAT de Management API — la llave que usan todas las sondas
- **Qué es (SÉ, por uso):** la fila `supa_sbp_jaimepviccente` es la que resuelve el PAT con el que todas las sondas de fase 5 y 6 leen la Management API de Coord (método V3). Sin él, no hay lectura de `cron.job_run_details`, `pg_get_functiondef` ni `information_schema` desde la VM.
- **Qué lo mata:** revocación en el panel de Supabase (mano del dueño), o expiración.
- **Qué pasa si muere:** las sondas desde la VM quedan ciegas a todo lo que no sea PostgREST con anon; el diagnóstico en vivo se para.
- **Sustituto:** NO SÉ si existe otro PAT con acceso a la Management API de Coord en los almacenes (no se buscó en esta sonda; la fila `supa_sbp_dereckcito` existe y es origen de `CANADA_PAT`, pero su acceso a Canada es lo afirmado en fase 3, no re-verificado). El anon `self_anon` no sustituye al PAT (solo PostgREST, no Management API).

### SPF-9. El programador y la memoria de este chat — dependencia que no sobrevive a reinicios
- **Qué es (SÉ, principio 2026-12-09):** Hebra depende de que el teléfono tenga internet; no sobrevive a reinicios; su memoria no es fiable (la compactación lo demuestra; el "escritor concurrente desconocido" de Coord era probablemente él mismo).
- **Qué lo mata:** un reinicio de la VM, la pérdida de internet del teléfono, o la compactación.
- **Qué pasa si muere:** todo lo que dependa de su programador (como el vigía cada 15 min) o de su memoria se para o se olvida. Por eso nada crítico puede depender de él.
- **Sustituto:** el sustrato mismo — Workers, Actions, pg_cron y almacenes. Lo que corre en su programador es un puente temporal, no la solución.

---

## 3. ¿Qué órganos son vitales sin redundancia?

| Órgano | Función vital | Redundancia | Qué lo sustituye si muere | ¿Su muerte es mortal para el organismo? |
|---|---|---|---|---|
| **Coord (corazón)** | Único almacén de claves (1.144) y único reloj (pg_cron, 12 jobs) | **Ninguna** | Nada vivo; réplica (job 13) en borrador, 4 rutas sin elegir | **SÍ — mortal.** Muere todo |
| **pg_cron en Coord (marcapasos)** | Dispara los 12 jobs; sin él no hay latido programado | **Ninguna** | Nada dentro de Coord; fuera: GAS (solo latido), Actions (3,3% de entrega), Workers (sin mapa de crons) | **SÍ — mortal funcional.** Coord sin pg_cron es un almacén sin reloj |
| **pg_net (sistema nervioso)** | Única red de salida de las funciones de Coord (15 funciones) | **Ninguna** dentro de Coord | VM por PostgREST, Workers, Actions — cada uno con dependencias propias | **No hoy; mortal a medio plazo** si la causa es infraestructura compartida. Hoy el distribuidor es inmune (9×200), pero el resto degrada |
| **Job 10 distribuidor (arteria principal)** | Distribuye claves a 9 destinos; 2 corridas, 2 `succeeded`, 0 fallos; 54 envíos, 0 en fallo | **Ninguna** (un solo job, horario `30 */6`) | Nada: los destinos conservan lo ya recibido, pero dejan de recibir lo nuevo | **No — degradante.** Coord sigue vivo pero aislado |
| **Job 6 vigía Canada** | Única sonda de retorno de Canada (req 10.003, 08:15Z) | **Ninguna** | Nada | **No — carencia.** Canada ya está muerto; su muerte solo ciega el retorno |
| **Job 7 deadman P3** | Único vigilante de silencios; 7 claves de estado cada 15 min | **Ninguna** | Nada; job 8 es testigo, no sustituto | **No — degradante grave.** El organismo queda sin vigilante |
| **Job 3 ciclo LLM (respiración)** | Única respiración horaria en uso (Venice) | **Ninguna** en uso (fallback tapado, rotación sin aplicar) | Groq (muerto como modelo + inalcanzable como rama); 11 Gemini por cuenta (borrador) | **No para el ecosistema; sí para el ciclo.** El ciclo está mudo desde ≥02:00Z y el ecosistema no lo siente (resultado descartado) |
| **Latido GAS (nodo xavrL5)** | Única prueba de vida del mesh GAS; 94/96 ticks | **Ninguna** (un solo trigger) | Nada | **No — degradante.** Se pierde la prueba de vida; el resto del gossip seguiría |
| **Puente savia-bridge** | Único ojo GitHub → Coord; 2/8 slots (25%) | **Ninguna** | Nada | **No — degradante grave.** Se pierde el ojo en GitHub |
| **Vigilante v3.6 (`miu-vigilante`)** | Vigilancia de claves/tokens y Workers | **Ninguna** desplegada (v3.4 vivo pero ciego; `ultima_vuelta` rancia del 7 dic, 1/481) | Censo manual por barridos | **No — carencia.** Nunca llegó a ver; su ausencia no quita nada que el organismo tenga |
| **`miu-vigia-silencio`** | Vigía de workflows de GitHub; 87 filas/24 h | **Ninguna** | Nada | **No — degradante.** Observadora, no ejecutora |
| **`miu-gossip`** | Gossip sin firma; 0 filas con su nombre, 19 `gossip-anonimo`/24 h solo INFIERO | **Ninguna** (ni latido propio con su nombre) | Nada | **No — carencia de atribución.** Si muere, nadie sabría que murió |
| **Canada** | Ex-almacén de cómputo y secretos | **Ninguna** (ya muerto) | Nada | **No — degradante consumada.** El ecosistema vive sin él desde el 7 dic |
| **Termux (extremidad móvil)** | Única presencia física fuera de la nube | **Ninguna** | Nada salvo el teléfono o uno nuevo | **No para el organismo; sí para la extremidad.** El organismo queda 100% nube |
| **Navegador (otro chat)** | Únicas manos con sesión viva | **Ninguna** observada (esta VM no tiene navegador) | Nada | **No día a día; sí para cualquier cambio.** Sin manos no hay YAML, service_role, Drive manual ni GitHub con tarjeta |
| **Drive L7 (persistencia)** | Tercer lugar durable (229 hijos, fase 5) | **Parcial** (local + GitHub + Coord) | Local + GitHub + Coord | **No.** La persistencia es el único órgano con redundancia parcial real |

**Lectura (INFIERO del conjunto SÉ):** solo Coord es mortal. Pero la lista muestra que *todo lo demás* es único sin sustituto: el organismo no tiene un segundo ejemplar de nada que haga algo. La redundancia parcial solo existe en la persistencia de informes (local + Drive + GitHub + punteros Coord). La rotación de carga entre 11 cuentas — el diseño que repararía la concentración — existe solo en borrador (C-3).

---

## 4. ¿Qué funciones no tiene nadie? (sentidos ciegos, extremidades muertas, verificaciones que nadie hace)

### 4.1 Sentidos ciegos — nadie vigila esto en continuo

| Función sin dueño | Evidencia (SÉ salvo indicación) | Desde cuándo / hasta cuándo |
|---|---|---|
| **Vigilante de claves/tokens en continuo** | `miu-vigilante` v3.4 vivo pero ciego; `ultima_vuelta` del 7 dic (1/481 probadas); cursor parado en índice 0, total 187, sin cambio desde fase 3 | Sin desplegar v3.6; falta solo el service_role (A-3) |
| **Vigencia de las claves del pool LLM** | 1 clave probada por proveedor; vigencia NO SÉ de: 497 Groq jamás probadas, 25 Venice (salvo la del ciclo), 115 `llm_*` sin clasificar, 53 Gemini golden, 51 GitHub golden | Censo fase 4 (9 dic); sin ronda desde entonces |
| **Cron triggers de Cloudflare** | NO SÉ en 10 cuentas (fase 5, E-1 parcial); 12 tokens vivos sin cuenta | Sin mapa vivo |
| **Uso de Workers AI por cuenta** | Última medición 129,7 neuronas/día en jaimepvicente (job 297, 7 dic); GraphQL sin autorización con el token verificado (07:55Z) | Sin medidor vigente |
| **Cuota de Apps Script del latido GAS** | Nunca medida (NO SÉ) | Siempre |
| **Retención de `net._http_response` más allá de 6 h** | 124 filas, 02:20–08:15Z (propia); la evidencia A-8 de fase 5 ya no es re-verificable en vivo | Sin sumidero que copie las filas a tabla propia |
| **Atribución por fila de pg_net** | Sin columna de llamador; destinos de los fallos NO SÉ (33 sin respuesta en fase 5, 21 en 2 h hoy) | Siempre |
| **Consola Groq (límites reales por org)** | Página pública 30/1.000 (07:52Z); consola sin verificar (login, fuera de alcance; G-1 sigue abierto en esa parte) | Recorte del 14 dic: faltan 4 días; sigue solo anunciado por terceros |
| **9 referencias en estado 000** | Citadas en el encargo de este frente; **NO re-medidas en esta sonda — NO SÉ su detalle, su origen ni su fecha**. No se inventa su contenido | Pendiente de sonda específica con su consulta exacta |
| **Drive: 0 tarjetas pedidas (P9)** | Fase 5: 47 subidos a L7 con 0 tarjetas (3.ª observación de la discrepancia fase 3/4) | Heredado, sin explicar |

### 4.2 Extremidades muertas — nadie las mueve

| Extremidad | Estado (SÉ) | Función que queda sin cubrir |
|---|---|---|
| **Termux / teléfono** | MUERTO (declarado 02:51 -05; 0 heartbeats en la historia; sin contacto desde 29 nov; bore.pub muerto 30 nov, Tailscale inviable, SOCKS inalcanzable) | Latido de campo; jobs que solo corrían en el teléfono (emisor de heartbeat, keeper/supervisor del túnel bore); único puente VM↔teléfono |
| **`termux_silencio` del deadman** | Vivo, 54 filas, 15 min exactos — velorio, no vigilancia | Su función (tripwire de retorno) cuesta 96 filas/día para un muerto declarado; recomendación piel §1.3: acta de defunción + cadencia diaria (c+d), sin aplicar, para la palabra de Jardinero |
| **Pulso_V1 / espejo V152** | AUSENTE (`pulso_v1_estado` NO_SE, `pulso_v1_ultima_fila` ausente; propia 08:15Z). Actividad suelta: 9 filas `tipo=pulso` + 10 `tipo=latido`/24 h en ráfagas, no cadencia | Espejo de la hoja V152; feeder B-1 (borrador, 3 vías sin elegir) es lo que falta; al primer espejo el deadman marcará `SILENCIO` real (>30 h sin fila) |

### 4.3 Verificaciones que nadie hace

- **Que el fallback Groq funcione:** nunca se ejerció (0 disparos observables); la prueba fuerte de 1 llamada chat con `gpt-oss-20b` no se hizo por diseño del skill. El borrador B-3 existe; su estado honesto sería "listo pero no ejercido en vivo".
- **Que el job 8 hable:** primera corrida hoy 12:00 UTC; comprobar desde las 12:05 UTC (criterios fase 5 §2). A las 07:53Z, 0 filas.
- **Que los jobs 9 y 11 corran el 13 dic:** verificación preparada, no sustituto.
- **Que la réplica funcione:** dry-run 714/363/15 sin bruto persistido (P5-2, fase 5); ningún POST probado jamás en pryg/cgog/oxni (A-7).
- **Que el archivo corregido de Termux funcione:** nunca se ejerció (0 heartbeats); la corrección del POST 400 es hipótesis no probada.
- **Que el otro chat haya re-apuntado el motor:** 0 claves en Coord hasta ~08:00Z; 7 filas gossip, última 01:51Z; payload no leído a propósito.
- **Que los 2 fantasmas de Actions sigan 404:** `llm-probe-contracts.yml` (eco) y `edge.yml` (MIU) registrados `active`, no re-verificados hoy (sentidos §6).
- **Que el cambio de `ultima_vuelta` (null → vuelta del 7 dic) fuera rehidratación o lectura distinta:** NO SÉ (sentidos §4).

---

## 5. El mapa de la dependencia en una frase por órgano

- **Coord depende de:** Supabase (plataforma) + el PAT que lo lee + el anon que lo escribe + nadie que lo replique.
- **pg_cron depende de:** Coord vivo + nada más.
- **El latido GAS depende de:** una sola cuenta Google + una cuota nunca medida + un solo trigger.
- **El deadman depende de:** pg_cron + sus umbrales + que alguien mire `deadman_alerta` (0 filas en la historia).
- **El puente depende de:** el scheduler de Actions (3,3%) + un workflow + un secreto.
- **El ciclo LLM depende de:** una sola clave Venice que da 401 + una función que no comprueba el HTTP.
- **El vigilante depende de:** un solo token Cloudflare + un JWT que no existe en ningún almacén.
- **La piel (Workers) depende de:** Cloudflare + sesiones de navegador para cualquier cambio + censos manuales para saber si vive.
- **El navegador depende de:** una sesión Google que muere cada ~3 h + una mano que la renueve + TOTP.
- **Hebra (este chat) depende de:** el teléfono con internet + no reiniciarse + no olvidar — por eso nada crítico puede depender de él.
- **Canada depende de:** disco e IO que ya se agotaron — y arrastra consigo 11 SambaNova + 6 secretos + anon de dereckcito/zmra que nadie puede rescatar sin él.

## 6. Lo que más urge (por orden, INFIERO del conjunto SÉ)

1. **Réplica de Coord (A-2):** es el único SPF mortal. Sin ella, todo lo demás es decoración sobre un solo corazón.
2. **Retener `net._http_response` más de 6 h (sumidero a tabla propia):** sin memoria nerviosa no hay diagnóstico posible mañana; la evidencia de ayer ya se perdió.
3. **Diagnosticar el 401 de Venice + comprobar el HTTP en `fn_ciclo_llm`:** la respiración está muda y el fallo es invisible por diseño.
4. **Segundo trigger del latido GAS:** 2 ticks perdidos y margen ~0 en el umbral del deadman es el primer aviso de un único que empieza a fallar.
5. **Service_role de Coord (A-3):** sin él, el vigilante sigue ciego y la podredumbre de claves solo se detecta a mano, por barridos como este.
6. **Acta de defunción de Termux + degradar su chequeo a diario:** 96 filas/día certificando una muerte declarada es ruido que tapa la señal.
7. **Feeder V152/Pulso_V1 (B-1) y rotación por cuenta (C-3):** cierran el NO_SE del espejo y la concentración de cuota en 1 clave por consumidor — pero ninguna repara por sí sola el 401 ni la falta de réplica.

## 7. Pendientes con hora (para el coordinador)

- **2026-12-10 12:00 UTC:** primera corrida job 8 (`heartbeat_vigia_prueba`). Comprobar desde las 12:05 UTC.
- **2026-12-10 12:30 UTC:** tercera corrida job 10 — verifica los 9 github pendientes (request_ids 9963–9971) y encola hf.
- **2026-12-13 05:00 / 06:00 UTC:** jobs 11 y 9 (verificación preparada en fase 5).
- **2026-12-14:** recorte Groq anunciado (10 RPM / 100 RPD) — verificar en la página pública si entra en vigor; el fallback no lo sentiría, oracle-ask-v24 podría rozarlo (INFIERO).
- **2027-01-04:** fin de la gracia de Canada (motivo «DB Size Exceeded») — fecha heredada, no re-verificada hoy.

## 8. NO SÉ que quedan (con vía)

- Permiso de escritura anon en pryg/cgog/oxni (A-7): lo dirimiría el primer bulk POST; falla limpio y atómico si falta.
- Causa del 401 de Venice y cuándo empezó (la tabla solo retiene desde las 02:00Z hoy; antes es NO SÉ por poda).
- Causa de la retención ~6 h de `net._http_response` (¿purga? ¿límite pg_net?): re-medir `min(created)` en la próxima sonda.
- Cuota de Apps Script del latido; límites exactos de la org detrás de `llm_groq_key`; saldo/plan Anthropic, OpenRouter por cuenta (más allá de key1) y Nvidia; expiración por clave Nvidia.
- Vigencia de 497 Groq, 25 Venice, 115 `llm_*` sin clasificar, 53 Gemini golden, 51 GitHub golden; dónde están las 11 SambaNova y los 6 secretos fuera de Canada.
- Si existe otro PAT con acceso a la Management API de Coord además del de `supa_sbp_jaimepviccente` (SPF-8).
- Detalle de las 9 referencias en estado 000 (§4.1): no re-medidas aquí.
- Qué 2 claves explican relay 1.142 → 1.144: resuelto en piel §5 (steel + brightdata, autor NO SÉ) — recogido aquí, no re-medido.
- Si el teléfono sigue encendido o corre el script viejo (solo lo resolvería una fila `termux_heartbeat` o contacto directo por mano de Jardinero).

## 9. Fuentes

- **Propias (SÉ, ~08:15–08:20 UTC 10 dic 2026):** Management API Coord, HTTP 201 en todas las consultas; bruto `sonda_dependencias_fase6_bruto_2026-12-10.json`. Relay 1.144, gossip 6.266, 12/12 jobs, job 6 runid 9976, job 7 runid 9978, job 3 runid 9972, vigía req 10.003, `termux_heartbeat` 0, `canada_estado_serie` 0, `net._http_response` 124 filas 02:20–08:15Z, `llm_*` 149 nombres, `sambanova*` 1 nombre.
- **Tanda 1 fase 6 (SÉ en su hora, citadas con hora):** corazón 07:52–07:54Z; respiración 07:52–07:56Z; sentidos ~07:53–08:05Z; piel ~07:51–08:20Z.
- **Fase 5 (base):** informe de cierre 2026-12-10 (relay 1.126→1.140→1.142, job 10 primera corrida 00:30Z runid 9796, desbloqueo réplica 4 rutas, vigilante piezas, borradores C-3/B-1/A-4/B-3, paquete YAML 5 + 13 secretos, frente ajeno 0 claves, lista 23 ítems).
- **Memoria y reglas vigentes:** principio de independencia por frecuencia (2026-12-09); no rotar claves; no tocar MIU vivo sin orden; soporte nunca; gracia Canada hasta 2027-01-04; skill `miu_base_logins` (sesiones ~3 h).

ρ(x) > 0. Zvvvvv.
