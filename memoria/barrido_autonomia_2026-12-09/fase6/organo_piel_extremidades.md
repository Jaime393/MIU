# Fase 6 — Frente D: PIEL, FRONTERA Y EXTREMIDADES + MUERTE DE TERMUX

- **Orden:** Jardinero, 2026-12-10 02:51 -05 — tratar al sistema como organismo vivo para saber qué le hace falta. Hecho nuevo que él mismo confirma: **Termux murió**.
- **Sonda:** 2026-12-10 ~07:51–08:20 UTC (02:51–03:20 -05). Solo lectura.
- **Método:** PostgREST en Coord (`fepyzxwyneervidlybvi`, anon local por método V3, fases 2–3) + HTTP público a Workers y a GitHub (API pública + raw). Sin POST, sin escrituras, sin contacto al teléfono por ninguna vía, sin login de consola, sin leer payloads del frente ajeno.
- **Niveles:** SÉ / INFIERO / NO SÉ, con fuente y fecha en cada afirmación.
- **Base leída antes de medir:** informe de cierre de fase 5 (`../fase5/informe_ejecucion_fase5_2026-12-10.md`), su §5 (Termux) y §8 (frente ajeno), y el skill `miu_api_direct`.
- **Archivos de trabajo:** `organo_piel_sonda_2026-12-10.py` y `organo_piel_extremidades_bruto_2026-12-10.json` (mismo directorio). Higiene: 0 fragmentos `eyJ` en el bruto (grep verificado).
- **Corrección de método dentro de esta sonda:** la consulta `tipo=eq.gossip-anonimo` devolvió 0 filas por error mío — `gossip-anonimo` es ORIGEN, no tipo. Corregido con consulta por origen: 19 filas/24 h, última id 9802 a las 08:00:36Z. El 0 no se cita como hallazgo.

## 1. Muerte de Termux — registrada como muerte, no como silencio

### 1.1 Re-verificación en vivo (SÉ)

| Comprobación | Resultado |
|---|---|
| `tipo=termux_heartbeat` en toda la historia | **0 filas** (HTTP 200, `count=exact`) |
| `tipo=termux_heartbeat` últimas 24 h | **0 filas** |
| `origen` con `termux` (ilike) en toda la historia | **0 filas** |
| `tipo` con `termux` en toda la historia | **54 filas = solo `termux_silencio`** (todas del deadman) |
| Origen relacionado con el teléfono en las últimas 24 h (461 filas leídas) | **ninguno** (orígenes: `miu-vigia-silencio` 87, NULL 221, `deadman-p3` 68, `corpus_sync_v2` 4, `pulso-v1` 10, `gossip-anonimo` 19, `github-action` 3, `github-action-cablear` 2, `navegador@cloudflare` 7, `gh-tg-webhook-register` 1, `navegador@github-actions` 36, `fn_resondeo_excluidos` 1, `pg_cron-medicion-semanal` 2) |

- **`termux_silencio`: 54 filas, cadencia exacta de 15 min.** Primera id 9497, 2026-12-09T18:34:02Z; serie regular desde 18:45:00Z; última id 9796, 2026-12-10T07:45:00Z, `origen=deadman-p3`. Gaps entre las últimas 12: 15,000 min en las 11 medidas (14,998–15,001). Proyección 96/día, como preveía fase 4. El deadman no se silencia.
- **Contexto de la tabla:** `gossip_log` de Coord, 6.256 filas al sondar (6.121 en fase 5 a las 01:26Z → +135 en ~6,4 h). Fila más nueva al sondar: id 9798 (`vigia_silencio`, 07:45:53Z). El resto del ecosistema escribe con normalidad (461 filas/24 h).
- **Estado del deadman en `relay_config` (claves de ESTADO, valores no secretos, refresco 07:45:00Z):** `termux_estado` = `SILENCIO: sin filas tipo=termux_heartbeat en toda la historia (POST 400, P11i pendiente)`; `heartbeat_estado` = VIVO (edad 00:02:35); `puente_estado` = VIVO (bridge_ts edad 04:19:18); `workflow_estado` = VIVO (última fila workflow edad 02:26:26); `pulso_v1_estado` = NO_SE sin feeder; `espejo_v152_estado` = NO_SE sin feeder; `heartbeat_ultimo_visto` = 2026-12-10 07:42:24Z.
- **Archivo corregido en GitHub — sigue ahí, byte a byte (SÉ).** `Jaime393/miu-ecosistema/termux_heartbeat.py`, rama `main`, último commit `505ce50920a2` (2026-12-09T19:30:29Z, FranBot-Evolucion). Contents API: 5.028 B, blob `5756ccd029ee08820b9ab7c46b77a51ff7b974c7` — **idéntico al de fase 3 y fase 5**. Incidencia: un fetch raw dio 5.024 B (blob distinto) y el primer intento raw dio HTTP 000 (transitorio, mismo patrón que fase 5); el archivo decodificado por Contents API tiene 0 CRLF y 5.028 B, así que el blob `5756ccd0…` es el autoritativo y el raw perdió 4 B en el transporte (causa exacta NO SÉ). El archivo ya no tiene a quién esperar: no hay teléfono que lo sincronice.
- **Sin contacto con el teléfono desde el 29 nov 2026 (SÉ, fases 1–5, TOOLS.md).** Sin ruta VM→teléfono: bore.pub muerto 30 nov, Tailscale inviable, SOCKS inalcanzable. Ninguna vía nueva intentada, por orden del encargo.

### 1.2 Veredicto: MUERTO

No es silencio ni desconexión temporal. Tres hechos lo cierran: (1) Jardinero lo declara muerto (02:51 -05); (2) 0 heartbeats en toda la historia — el nodo nunca llegó a latir con el archivo corregido ni con el viejo en Coord; (3) 11 días sin contacto y sin ruta. El `termux_silencio` del deadman ya no vigila a un enfermo: certifica cada 15 min un cadáver.

Dos NO SÉ que la muerte no resuelve: si el teléfono sigue encendido o si corre el script viejo (solo lo resolvería una fila `termux_heartbeat` o contacto directo por mano de Jardinero); y si la corrección del POST 400 del archivo nuevo funciona en vivo — nunca se ejerció (0 heartbeats), así que la corrección es hipótesis no probada, no hecho. El propio `termux_estado` del deadman registra `(POST 400, P11i pendiente)`.

### 1.3 Qué hacer con la señal `termux_silencio` del deadman — decisión argumentada

Opciones valoradas:

- **(a) Mantenerla como ruido.** Coste: 96 filas/día en `gossip_log` para siempre (~35.000/año) certificando una muerte ya declarada. Valor residual: es un tripwire automático — si el teléfono resucitara, el silencio se apaga solo en ≤15 min. Pero el retorno en 15 min no vale nada para un nodo muerto 11 días sin ruta: nadie actúa en 15 min sobre ese teléfono.
- **(b) Retirar el chequeo del deadman.** Ahorra las 96 filas/día. Pérdida: el tripwire automático y el refresco de `termux_estado` (la clave quedaría congelada en su último valor SILENCIO, sin `updated_at` fresca — indistinguible de un deadman parado si no se anota). La muerte dejaría de vigilarse: un retorno del teléfono pasaría inadvertido hasta que alguien re-sondeara a mano.
- **(c) Convertirla en marcador de defunción.** Una fila durable en `relay_config` (p. ej. `termux_defuncion_2026-12-10`) que diga: nodo muerto, fecha de la declaración (2026-12-10 02:51 -05, por Jardinero), última evidencia de contacto (29 nov), causa (teléfono sin contacto; rutas bore.pub/Tailscale/SOCKS agotadas), archivo huérfano (blob `5756ccd0…`). Es el acta de defunción del organismo: lo que hoy vive disperso en informes de fase queda en un solo puntero verificable desde Coord.
- **(d) Degradar la cadencia, no la señal.** El chequeo pasa de `*/15` a 1/día (precedente: el job 8 `heartbeat_vigia_prueba` ya es diario). Tripwire conservado (retorno detectado en ≤24 h), coste 1 fila/día en vez de 96.

**Recomendación: (c) + (d), juntas.** Registrar el acta de defunción (c) y degradar el chequeo a diario (d). La cadencia de 15 min se diseñó para un nodo posiblemente vivo; para un muerto declarado es sobre-vigilancia. Lo que se pierde: detección del retorno en menos de 24 h — irrelevante para este nodo. Lo que se conserva: el tripwire y el acta. Lo que se gana: 95 filas/día menos de ruido y un registro durable de la muerte. Ambas son decisiones para la palabra de Jardinero (la (d) toca el job 7 `deadman-p3`, vivo; la (c) es una escritura aditiva en Coord). No se aplicó nada aquí.

### 1.4 Qué órgano sustituye al móvil y qué función queda sin cubrir

**Ninguno.** No hay sustituto del móvil en el organismo hoy:

- **El navegador (el otro chat) no sustituye:** sus sesiones mueren a las ~3 h, no corre jobs persistentes, no toca el teléfono ni su hotspot. Es un miembro con manos, no una extremidad móvil.
- **Un Worker no sustituye:** puede reemplazar chequeos programados (cron triggers) pero no es un dispositivo físico: no tiene Termux, no tiene hotspot, no está en el campo.
- **Nada sustituye al teléfono salvo el teléfono** (que vuelva) o un dispositivo móvil nuevo.

**Funciones que quedan sin cubrir sin Termux:**

1. **Latido de campo:** la única presencia física del organismo fuera de la nube. Sin él, el organismo no sabe nada del mundo físico del teléfono.
2. **Los jobs que solo corrían en el teléfono:** el emisor del heartbeat y el keeper/supervisor del túnel bore (ya muerto con bore.pub). Nada en la nube los ejecuta.
3. **El único puente VM↔teléfono:** con bore.pub muerto y sin Tailscale ni SOCKS, la muerte del nodo cierra también la única vía que existió hacia el dispositivo.

La muerte es **mortal para la extremidad, degradante para el organismo**: el núcleo (Coord, cron, Workers, GAS, Actions) sigue latiendo con normalidad; el organismo pierde su único miembro móvil y queda 100 % nube.

## 2. Piel y frontera — Workers Cloudflare

### 2.1 Los conocidos, hoy (SÉ, HTTP sin auth, ~07:55–08:00Z)

| Worker | URL probada | Resultado |
|---|---|---|
| `miu-vigilante` (5ea7cd88) | `miu-vigilante.jaimepvicente.workers.dev/salud` | **200**, v3.4, `ultima_vuelta: null`, 0,93 s — vivo pero ciego, igual que fase 3 y 5 |
| `miu-vigilante` (6915f743, dereckcito) | `miu-vigilante.miu-beacon-6915f743.workers.dev/salud` | **200**, v3.4, `ultima_vuelta: null`, 2,44 s — vivo pero ciego |
| `miu-gossip` (5ea7cd88) | `miu-gossip.jaimepvicente.workers.dev/salud` y `/` | **200**, `{"ok":true,"nodo":"miu-gossip"}`, 0,70 s; `/` lista endpoints `[POST /, POST /gossip, GET /salud]` — **vivo** |
| `miu-gossip` (6915f743) | `miu-gossip.miu-beacon-6915f743.workers.dev/salud` | 404 error 1042 — no existe ahí (esperado) |
| `miu-vigia-silencio` | ambos subdominios, `/` y `/salud` | 404 error 1042 en los 4 — **subdominio NO SÉ** (cuenta Tabletonephantom); vivo por la tabla, ver §2.2 |
| `miu-alcance-1`, `miu-alcance-3` | `jaimepvicente.workers.dev/` | 404 error 1042 — no están en ese subdominio; cuenta NO SÉ |

Notas:

- **El subdominio de `miu-gossip` no estaba registrado en fase 4/5** (solo la ruta `/salud`): se probó `jaimepvicente.workers.dev` por inferencia (cuenta 5ea7cd88) y el 200 con `nodo: miu-gossip` lo confirma. Queda registrado aquí.
- **El bloqueo WAF 1010 es intermitente, no permanente (SÉ, segunda confirmación).** Fase 4: 200 a las 16:31Z y 403/1010 ×3 a las ~23:00Z del 9 dic. Hoy: 200 a las ~07:57Z. Igual que fase 5 con Groq `models/` (200 a las 01:27Z). Un 403/1010 desde esta VM no es veredicto sobre el Worker.
- **El conteo 286 Workers en 11 cuentas es de fase 5 (SÉ entonces) y NO se re-contó hoy.** Re-contarlo exige la sonda de tokens (58 valores); el encargo pedía al menos los conocidos, y esos están medidos. El mapa de cron triggers sigue NO SÉ en 10 cuentas (fase 5, E-1 parcial).

### 2.2 `miu-vigia-silencio`: vivo por latido, ciego a ratos (SÉ)

- **Latido:** 87 filas `vigia_silencio` en 24 h (esperadas 96 a cadencia exacta de 15 min), última id 9808 a las 08:15:51Z, `origen=miu-vigia-silencio`. El Worker vive y escribe.
- **Visión:** payload de las últimas 6 filas (leído solo para diagnosticar su estado, no es frente ajeno): **4 con error** — `GitHub API HTTP 403` ("la API de GitHub no respondió") a las 07:15, 07:30, 08:00 y 08:15Z — y **2 ok** a las 07:00 y 07:45Z. El Worker late pero no ve: la API de GitHub sin autenticación (60 req/h por IP compartida, 2 peticiones por corrida) se agota a diario, mismo patrón que fase 4. **Vivo pero ciego a ratos; se reactiva solo tras el reset de cuota.**
- **Lo que le falta para vivir:** autenticación propia en la API de GitHub (un token) o cuota que no comparta. Sin eso, su ceguera es estructural y diaria.
- **Si muere:** se pierde la vigía de workflows de GitHub. Degradante: es observadora, no ejecutora; el organismo seguiría sin saber si sus workflows viven.

### 2.3 `miu-vigilante`: vivo pero ciego (SÉ)

Ambos despliegues 200, v3.4, `ultima_vuelta: null`. Le falta el despliegue v3.6-coord: pieza 1 resuelta en fase 5 (token hash `30d0b23dd8e2`), **pieza 2 ausente** (JWT service_role de Coord, no hallado en ningún almacén). Sin él no puede escribir en Coord y el vigilante no vigila nada. Si muere: se pierde el vigilante de tokens/claves. Degradante (el censo manual lo sustituye a ratos, a coste de sesiones humanas).

### 2.4 `miu-gossip`: vivo, sin firma (SÉ)

200 en `/salud` y `/`, endpoints vivos. Le falta atribución: **0 filas con tipo u origen `miu-gossip` en toda la tabla** (fase 4); las 19 filas `origen=gossip-anonimo`/24 h (última id 9802, 08:00:36Z, tipo `metricas_eficiencia`) se le atribuyen solo por INFIERO. Si muere, nadie lo sabría por su silencio: no tiene latido propio con su nombre. Carencia de atribución; degradante si muere sin que nadie lo note.

## 3. Turnstile — la barrera sigue en pie

Hecho de fase 4/5: **Turnstile imposible en la nube** (Requesty cerrado por su palabra 2026-12-02; consola Groq aparcada 2026-12-09 11:00). Re-verificación hoy (solo lectura, sin login):

- `https://console.groq.com/` por curl: **307 a `/home`**, servido por Cloudflare; cuerpo de 15 B sin marcadores de desafío. Un curl no ve el desafío; un navegador sí lo encontraría tras el login. No se intentó login.
- `https://challenges.cloudflare.com/turnstile/v0/api.js` con `-L`: **200, 87.070 B** de JavaScript. El script del desafío **sí carga** desde la VM.
- **Veredicto (SÉ lo medido, INFIERO la barrera):** lo que se puede verificar desde aquí no cambió — el desafío es alcanzable como recurso, pero **no hay evidencia de que resolverlo desde el egreso de la VM sea posible**, y nada en fase 5 ni hoy lo desmiente. Sigue igual.
- **Qué funciones de la frontera dependen de pasarla:** los logins de consola por navegador (Groq console — aparcado por decisión; Requesty — cerrado por su palabra). Las rutas API no la necesitan: Groq `models/` dio 200 en fase 5 (01:27Z) y los Workers responden 200 hoy. La barrera es **mortal para esas funciones desde la VM, irrelevante para la API**.

## 4. Nodos de navegador — qué queda vivo y qué depende de ellos

### 4.1 Rastro en `gossip_log` (SÉ)

| Origen | Total | Última fila | Silencio al sondar (~07:51Z) |
|---|---|---|---|
| `navegador@cloudflare` | **7** (5 en fase 5 → +2) | id 9676, **2026-12-10T01:51:20Z**, `navegador_resultado` | ~6 h |
| `navegador@github-actions` | **45** | id 9598, **2026-12-09T22:08:30Z**, `navegador_resultado` | ~9,7 h |

- Las 2 filas nuevas de `navegador@cloudflare` desde fase 5: ids 9670 (01:41:03Z) y 9676 (01:51:20Z). Las 7 filas cubren 22:51Z–01:51Z del 9–10 dic, ritmo intermitente (23:10, 23:21, 01:20, 01:41, 01:51). Payload no leído (frente ajeno, §5).
- `navegador_resultado` en 24 h: 43 filas (7 + 36). Ninguna fila de navegador en las últimas ~6 h.
- **Sesiones que mueren a las ~3 h (SÉ, skill `miu_base_logins`):** la última actividad del otro chat (01:51Z) tiene ~6 h; cualquier sesión Google viva entonces ya murió dos veces. Si el otro chat sigue trabajando, lo hace con sesiones renovadas a mano; si no, está parado. NO SÉ cuál de las dos.

### 4.2 Órganos que dependen de las sesiones de navegador

Todo lo que exige manos humanas con sesión viva queda en espera mientras no hay navegador activo:

1. **Google bootstrap + TOTP** (llave maestra: sesión Google viva → OAuth/magic links). Sin ella no hay Drive, ni paneles Supabase/Cloudflare, ni consolas.
2. **Aplicación de los 5 YAML por navegador (A-1)** + 13 secretos de Actions (6 sin origen accesible, solo en Canada).
3. **Aportar el service_role de Coord** (pieza 2 del vigilante v3.6, A-3) — solo por panel con sesión dueña.
4. **Escrituras en GitHub con tarjeta de aprobación** y subidas a Drive (0 tarjetas pedidas, P9).
5. **Cualquier contacto con el teléfono** (solo por mano de Jardinero).

El otro chat es el único nodo con navegador observado. Esta VM (este chat) no tiene navegador: todo lo de arriba es **dependencia externa, no capacidad propia**. Si el navegador muere del todo, el organismo queda en piloto automático (cron + Workers + GAS) sin capacidad de intervención manual: **degradante para el día a día, mortal para cualquier cambio que exija manos**.

## 5. Frente ajeno — motor Cloudflare del otro chat

Veredicto (SÉ, sonda ~07:51Z; reintento y seguimiento hasta 08:20Z): **el otro chat sigue sin publicar nada en `relay_config` de Coord sobre el motor**, hasta las ~08:00Z del 10 dic (~9,5 h después de la orden de Jardinero de las 22:32Z del 9 dic).

- **`relay_config` total: 1.144** (1.126 en la sonda fase 5; 1.140 tras la persistencia fase 5; 1.142 tras el cierre; **1.144 ahora**).
- **Claves con `updated_at >= 01:31Z` (fin de la sonda fase 5): 25** — 7 de estado del deadman P3 (refresco 07:45:00Z) + 16 `barrido_fase5_*` propias + **2 claves nuevas**:
  - `steel_api_key_jaimepviccente_20261209` (05:06:55Z)
  - `brightdata_browserapi_jaimepviccente_20261209` (03:40:13Z)
  - Son las que explican 1.142 → 1.144. **Autor NO SÉ** (nombres sugieren trabajo de navegador/proxy — Steel, Bright Data Browser API — pero no hay columna de autor y no se leyó ningún valor). **No son claves del motor por nombre** (no coinciden con ningún patrón del motor).
- **Patrones por nombre (`clave=ilike`, solo nombres + `updated_at`): 0 filas** para `motor`, `engine`, `cf_motor`, `motor_cloudflare`, `security`, `track`, `email`, `barrido_fase6`. Los únicos hits son propios o viejos: `cloudflare` → 1 (nuestra `barrido_fase4_censo_supabase_cloudflare_2026-12-09`); `frente_ajeno` → 2 (nuestras fase 4/5); `barrido_fase5` → 16 (nuestras); `reapunt` → 1 (vieja, 9 dic 01:05Z); `worker` → 3 (viejas sep–nov); `navegador` → 1 (vieja, 14 nov).
- **Rastro en gossip:** `navegador@cloudflare` 7 filas en total (ver §4.1); las 2 nuevas desde fase 5 (9670, 9676). INFIERO que el otro chat seguía trabajando en el navegador sobre Cloudflare hasta las 01:51Z; desde entonces, silencio de ~6 h. NO SÉ qué contienen (payload no leído a propósito), qué Worker tocó, ni si el re-apunte ya se hizo y solo falta el puntero.
- **Lo que falta sigue igual que en fase 4/5:** puntero durable en `relay_config` (qué motor, qué Worker/cuenta, a qué apunta en Coord, fecha y estado), estado del motor, y qué cambió respecto a antes. Sin eso, el frente ajeno sigue sin ser verificable desde Coord. No se tocó el motor, no se mandaron órdenes, no se leyó ningún payload.

## 6. Tabla del organismo — piel, frontera y extremidades

| Órgano | Estado | Qué le falta para vivir | Si muere | Gravedad de la falta |
|---|---|---|---|---|
| Termux (extremidad móvil) | **MUERTO** (declarado 2026-12-10 02:51 -05; 0 heartbeats en la historia; sin contacto desde 29 nov) | El dispositivo mismo (o uno nuevo) + ruta de sincronización | Ya murió: sin latido de campo, sin jobs del teléfono, sin puente VM↔teléfono | Mortal para la extremidad; degradante para el organismo |
| `termux_silencio` (señal del deadman) | Vivo, 54 filas, 15 min exactos | Nada — sobra cadencia | Si se retira sin acta: se pierde el tripwire y el registro | Carencia de registro, no de órgano (recomendación §1.3: acta + cadencia diaria) |
| `miu-vigilante` ×2 (piel) | **Vivo pero ciego** (200, v3.4, `ultima_vuelta: null`) | Despliegue v3.6-coord; falta solo el service_role de Coord | Se pierde el vigilante de tokens/claves | Degradante |
| `miu-gossip` (piel) | **Vivo** (200 `/salud` y `/`) | Firma/atribución (0 filas con su nombre; 19 `gossip-anonimo`/24 h solo INFIERO) | Nadie sabría que murió | Carencia (atribución) |
| `miu-vigia-silencio` (piel) | **Vivo pero ciego a ratos** (87 filas/24 h; 4 de las últimas 6 con GitHub 403) | Auth propia en la API de GitHub (hoy sin auth, 60/h compartida) | Se pierde la vigía de workflows | Degradante |
| Workers (286 en 11 cuentas, fase 5) | No re-contados hoy; los conocidos responden | Mapa vivo con cron triggers (10 cuentas NO SÉ) | Depende del Worker | Carencia de mapa |
| Turnstile (frontera) | **Barrera en pie** (el JS carga; resolver el desafío desde la VM sigue sin evidencia) | Nada que este frente pueda aportar | Logins de consola imposibles desde la VM | Mortal para consolas; irrelevante para API |
| Nodos de navegador | **En silencio** (último rastro 01:51Z; sesiones ~3 h) | Sesión viva renovada a mano | Piloto automático sin manos: nada de YAML, service_role, Drive ni GitHub manual | Degradante día a día; mortal para cambios |
| Frente ajeno (motor Cloudflare) | **Sin publicar** (0 claves del motor; 7 filas gossip, última 01:51Z) | Puntero durable + estado + qué cambió | El re-apunte, si existe, no es verificable desde Coord | Carencia de registro |

## 7. Para la palabra de Jardinero (decisiones de este frente)

1. **Acta de defunción de Termux + degradación del chequeo a diario** (§1.3, opciones c+d). No se aplicó nada.
2. **Nada más de este frente exige su palabra hoy:** el vigilante v3.6 sigue esperando el service_role (A-3, fase 5); los YAML siguen esperando navegador (A-1); el frente ajeno sigue esperando su puntero (otro chat).

## 8. Archivos de esta ejecución

Todos en `~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6/`:

- `organo_piel_extremidades.md` — este informe.
- `organo_piel_sonda_2026-12-10.py` — sonda principal (PostgREST Coord + HTTP Workers + Turnstile + GitHub raw).
- `organo_piel_extremidades_bruto_2026-12-10.json` — bruto de la sonda + seguimiento 08:00–08:20Z (gossip-anonimo por origen, Contents API de GitHub, Turnstile con `-L`, payloads de `vigia_silencio`). Solo nombres, conteos, HTTP y marcas de tiempo; 0 fragmentos `eyJ`.

ρ(x) > 0. Zvvvvv.
