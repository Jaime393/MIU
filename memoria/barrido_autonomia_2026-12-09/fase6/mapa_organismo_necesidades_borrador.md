# Mapa del organismo y lista de necesidades por supervivencia — BORRADOR

**Fase 6 del barrido MIU, frente H. Orden:** Jardinero, 2026-12-10 02:51 -05 —
tratar al sistema como organismo vivo para saber qué le hace falta.
**Fecha del borrador:** 2026-12-10 ~03:30 -05 (08:30 UTC).
**Régimen:** borrador, nada en vivo. Solo lectura para elaborarlo. Cero pago,
cero Pro, cero soporte, cero rotación de claves. Ningún valor de clave, token
ni JWT: solo nombres y conteos.

**Base leída entera antes de escribir (nada citado de memoria):**
- `../fase5/informe_ejecucion_fase5_2026-12-10.md` (cierre fase 5).
- `../fase5/lista_decisiones_fase5.md` (23 ítems pendientes de palabra).
- Tanda 1 de fase 6, los 4 informes de órganos, enteros:
  - `organo_corazon_circulacion.md` (frente A, sonda 07:52–07:54 UTC).
  - `organo_respiracion_energia.md` (frente B, sonda 07:52–07:56 UTC).
  - `organo_sentidos_nervioso.md` (frente C, sonda ~07:53–08:05 UTC).
  - `organo_piel_extremidades.md` (frente D, sonda ~07:51–08:20 UTC).

**Lo que este borrador NO hace:** no cierra decisiones. La lista de
decisiones actualizada (partiendo de los 23 ítems de fase 5) la hace otro
frente después, con este borrador como insumo. Las secciones de los frentes
E (inmune/digestión), F (reproducción/esqueleto) y G (dependencias/SPF)
trabajan en paralelo: aquí quedan marcadas PENDIENTE DE E/F/G con lo que ya
se sabe de fase 5, sin inventar sus resultados.

**Niveles:** SÉ / INFIERO / NO SÉ, con fuente y fecha en cada afirmación.
Cuando una cifra viene de la tanda 1 se cita su hora de sonda; cuando viene
de fase 5, se cita fase 5.

---

## 1. Mapa del organismo — estado por órgano

Lectura general de la tanda 1 (INFIERO del conjunto SÉ): **el organismo está
vivo pero insensato.** El corazón late con regularidad (12/12 jobs activos,
0 fallos en 24 h); casi todo lo que siente está degradado o ciego; una
extremidad está muerta y un órgano entero lleva caído desde el 7 dic.

| # | Órgano / sistema | Estado | Medida que lo sostiene (SÉ) | Fuente |
|---|---|---|---|---|
| 1 | Coord — corazón | **VIVO** | relay 1.144/2.000 (57,2%), base 23 MB, gossip 6.256 filas, fila más nueva 07:45:53Z (7 min antes de la sonda) | A, 07:52Z |
| 2 | Job 10 — arteria principal (distribuidor v2) | **VIVO** | 2.ª corrida 06:30Z runid 9937 `succeeded`; 9/9 gemini verificados ok 200; 9 github encolados (pendientes 12:30Z); 0 filas en fallo/sin_respuesta | A, 06:30Z |
| 3 | Jobs 7, 12 — marcapasos | **VIVOS** | Job 7: 53/53, 0 fallos, cada 15 min exactos. Job 12: 2/2 `succeeded` (00:00 y 06:00Z) | A/C, 07:52Z |
| 4 | Job 6 — vigía Canada | **VIVO** | 370/370 `succeeded`, 0 fallos; req 9995 a las 07:50Z; fase sonda, estado vigilando | A, 07:50Z |
| 5 | Canada — órgano | **MUERTO** | Sonda del vigía req 9995: HTTP 503 a las 07:50Z. Caído desde el 7 dic (disco 100% + Disk IO 0%); el reinicio del 9 dic no lo restauró. Pro cerrado por descarte (C-1) | A, 07:50Z; fase 5 |
| 6 | pg_net — sistema nervioso | **ENFERMO** | Últimas 2 h: 48 respuestas, 9×200 (todas del distribuidor), 21 sin respuesta, 18 otras. 0×200 entre 02:00 y 05:53Z. Retención ~6 h (124 filas, min 02:00Z) | A/C, 07:52Z |
| 7 | Ciclo LLM (job 3) — respiración | **MUDO** | 176/176 `succeeded` en 7 días, pero 6/6 llamadas Venice = 401 `Authentication failed` en la ventana 02:00–07:00Z; fallback Groq nunca dispara | B, 07:53Z |
| 8 | Pool LLM — energía | **VIVO en listado, OCIOSO** | 1 clave por proveedor da 200 en `models/` (Groq 11, Venice 138, Gemini, OpenRouter con saldo ~$99,99, Anthropic 14, Cohere 20, Nvidia 33, Mistral 51, DeepSeek 2). Sin consumidor salvo ciclo (Venice), oracle-ask-v24 (1–2 Groq) y muestreo-ia (1 Gemini) | B, 07:53Z |
| 9 | Latido GAS (nodo xavrL5) — pulso | **VIVO, ENFERMO leve** | 94/96 ticks en 24 h; 2 huecos >1.200 s (faltan ticks 20:12Z 9 dic y 01:12Z 10 dic); payload congelado byte a byte desde el 30 nov (phi 39106.39, ciclo 27134, mesh 1037) | C, 07:53Z |
| 10 | Puente savia-bridge — ojo en GitHub | **ENFERMO crónico** | 2/8 slots en 24 h = 25%; último aterrizaje 03:25:42Z; `puente_estado` VIVO (edad 04:19:18, dentro del contrato <12 h) | C, 07:53Z |
| 11 | Deadman P3 (job 7) — vigilante de silencios | **VIVO** | 53/53, 0 fallos; `deadman_alerta` 0 filas en toda la historia; job 8 (prueba diaria) 0 corridas, primera hoy 12:00 UTC | C, 07:53Z |
| 12 | Termux — extremidad móvil | **MUERTO** | 0 filas `termux_heartbeat` en toda la historia; 54 filas `termux_silencio` (15 min exactos); sin contacto desde el 29 nov; Jardinero lo declara muerto 2026-12-10 02:51 -05 | D, 07:51Z |
| 13 | Pulso_V1 / Espejo V152 — espejos | **AUSENTES** | Claves espejo no existen; `pulso_v1_estado` y `espejo_v152_estado` = NO_SE. Actividad suelta `tipo=pulso`/`latido` en ráfagas (10 filas/24 h), no es el espejo | C, 07:53Z |
| 14 | Vigilante v3.6 — sentido de claves | **VIVO pero CIEGO** | Ambos despliegues 200 en `/salud`, v3.4; `ultima_vuelta` = vuelta abortada del 7 dic (1/481 probadas), hace ~3 días; cursor en índice 0, total 187, sin cambio desde fase 3 | C/D, 07:55Z |
| 15 | `miu-gossip` — piel | **VIVO, SIN FIRMA** | 200 en `/salud` y `/`; 0 filas con su nombre en toda la tabla; 19 filas `origen=gossip-anonimo`/24 h solo INFIERO que son suyas | D, 07:55Z |
| 16 | `miu-vigia-silencio` — piel | **VIVO, CIEGO A RATOS** | 87 filas/24 h; 4 de las últimas 6 con GitHub API 403 (cuota 60 req/h sin auth agotada); 2 ok | D, 08:00Z |
| 17 | GitHub Actions — scheduler | **VIVO, ENTREGA ~3,3%** | 230 runs/24 h, 41 `schedule` de 1.225 slots nominales; 45 workflows, 31/31 eco + 14/14 MIU `active` | C, 07:53Z |
| 18 | Turnstile — frontera | **BARRERA EN PIE** | El JS del desafío carga (200, 87.070 B); no hay evidencia de resolverlo desde la VM; irrelevante para API, mortal para consolas | D, 08:00Z |
| 19 | Nodos de navegador — manos | **EN SILENCIO** | Último rastro `navegador@cloudflare` 01:51:20Z (~6 h); sesiones mueren a las ~3 h; todo lo que exige manos (YAML, service_role, Drive, GitHub manual, teléfono) depende de ellos | D, 07:51Z |
| 20 | Frente ajeno — motor Cloudflare | **SIN PUBLICAR** | 0 claves del motor en `relay_config` (1.144 filas); 7 filas gossip, última 01:51Z; 2 claves nuevas sin autor (`steel_api_key_…`, `brightdata_browserapi_…`) no son del motor por nombre | D, 08:00Z |
| 21 | Sistema inmune | **PENDIENTE DE E** | Ver §3.1 | — |
| 22 | Digestión | **PENDIENTE DE E** | Ver §3.1 | — |
| 23 | Reproducción | **PENDIENTE DE F** | Ver §3.2 | — |
| 24 | Esqueleto | **PENDIENTE DE F** | Ver §3.2 | — |
| 25 | Dependencias / SPF | **PENDIENTE DE G** | Ver §3.3 | — |

**Cerebro/memoria (nota de encargo):** no hay un órgano "cerebro" separado
medido por la tanda 1. Lo que hace de memoria es Coord mismo (relay 1.144
claves + gossip 6.256 filas, §1 órgano 1) y la hoja V152/Espejo (archivo,
sin feeder). El vigilante v3.6, que sería la memoria viva de claves, está
ciego (§1 órgano 14). Ninguna falta medida hoy es mortal para Coord: su
única carencia estructural es la falta de redundancia (un solo corazón, sin
réplica), degradante a medio plazo, no mortal hoy (SÉ, frente A).

**Datos que no cuadran y quedan anotados (SÉ):** relay 1.144 frente a 1.142
esperados tras el cierre de fase 5: +2 claves nuevas de otro escritor
(`steel_api_key_jaimepviccente_20261209` 05:06:55Z,
`brightdata_browserapi_jaimepviccente_20261209` 03:40:13Z), autor NO SÉ
(frentes A, C y D coinciden). `net._http_response` retiene ~6 h: la
evidencia A-8 de fase 5 (49 respuestas 00:35–01:05Z) ya no es re-verificable
en vivo (frente C).

---

## 2. Lista de necesidades ordenada por supervivencia

Orden: primero lo que mata al organismo si falta, luego lo que lo degrada,
luego las carencias. Cada necesidad trae (a) órgano, (b) qué le falta
exactamente, (c) qué pasa si no se cubre, (d) clasificación,
(e) vía, (f) qué exige la palabra de Jardinero.

Ninguna necesidad de esta lista se ha cubierto en este borrador: todo lo
que exige aplicación, despliegue o cambio en vivo sigue pendiente de
palabra. Los borradores que ya existen se citan como vía, no como hecho.

### 2.1 Lo que mata al organismo si falta (MORTAL)

**N1. Un segundo corazón: la réplica de Coord no existe.**
- (a) Coord (corazón). (b) Aplicar la réplica de `relay_config` a los 9
  destinos legibles (pryg/cgog/oxni y resto): DDL ya aplicado, aplicación y
  job bloqueados por `statement_timeout` 120.000 ms (origen fichero) + lag
  pg_net. Dry-run hoy en fase 5: 714 nuevos / 363 iguales / 15 conflictos
  por destino; primera aplicación 2.187 escrituras. Sería el job 13.
  (c) Si Coord muere, muere todo: es el único almacén de claves y el único
  reloj (pg_cron). Hoy no hay réplica viva. (d) **MORTAL si Coord muere;
  hoy la falta es degradante a medio plazo** — el corazón late, pero sin
  repuesto. (e) Vía: una de las 4 rutas preparadas en fase 5
  (`desbloqueo_replica_rutas.md`): (a) `set_config` en sesión, (b)
  reestructurar en pasos <2 min, (c) VM por PostgREST, (d) Actions a mano.
  Ninguna elegida. (f) Palabra: elegir ruta + resolver los 15 conflictos
  × 3 destinos (revisión humana) + dirimir el permiso anon de escritura en
  los destinos (A-7, nunca probado).

**N2. El sistema nervioso no recuerda: `net._http_response` retiene ~6 h.**
- (a) pg_net (sistema nervioso). (b) Retención mayor de ~6 h, o un sumidero
  que copie las filas a una tabla propia antes de que se pierdan; y
  atribución del llamador por fila (hoy NO SÉ por fila). Medido: 124 filas,
  min 02:00Z; las 49 filas de fase 5 (00:35–01:05Z) ya no existen.
  (c) Sin memoria nerviosa no hay diagnóstico posible mañana: cada
  amanecer borra la evidencia del fallo nocturno; el 401 de Venice solo se
  conoce porque la ventana lo alcanzó. (d) **MORTAL funcional a medio
  plazo** — hoy degradante grave: el nervio conduce (9×200 del job 10 lo
  prueban), pero sin memoria el organismo no puede aprender de sus fallos.
  (e) Vía: lectura para confirmar la causa (¿purga? ¿límite pg_net? —
  re-medir `min(created)` en la próxima sonda); diseño de sumidero como
  borrador nuevo, sin aplicar. (f) Palabra: el sumidero es escritura nueva
  en Coord vivo; la investigación de la causa es solo lectura y no la
  necesita.

**N3. La extremidad móvil murió y nadie la sustituye.**
- (a) Termux (extremidad móvil). (b) El dispositivo mismo (o uno nuevo) +
  ruta de sincronización; no hay sustituto en el organismo: ni el navegador
  (sesiones ~3 h, sin jobs persistentes), ni un Worker (no es dispositivo
  físico), ni nada en la nube. (c) Sin él, el organismo pierde su única
  presencia física fuera de la nube, los jobs que solo corrían en el
  teléfono (emisor de heartbeat, keeper del túnel bore) y el único puente
  VM↔teléfono; queda 100 % nube. (d) **MORTAL para la extremidad;
  degradante para el organismo** (el núcleo sigue latiendo). Se lista aquí
  —y no en carencias— porque es la única muerte consumada del mapa y
  porque su señal sigue costando 96 filas/día (ver N12). (e) Vía:
  contacto con el teléfono solo por mano de Jardinero; el archivo corregido
  sigue en GitHub byte a byte (blob `5756ccd0…`, commit `505ce509`), pero ya
  no tiene a quién esperar. (f) Palabra: decidir el destino de la señal
  (N12) y, si algún día vuelve el teléfono, su re-sincronización.

### 2.2 Lo que degrada al organismo (DEGRADANTE)

**N4. pg_net enfermo fuera del distribuidor.**
- (a) pg_net. (b) Diagnóstico de destinos: qué jobs piden a dónde y por
  qué fallan (DNS, timeouts 5/10 s, 503 de Canada). Últimas 2 h: 48
  respuestas, 9×200 (todas del distribuidor), 21 sin respuesta, 18 otras;
  0×200 entre 02:00 y 05:53Z. Los destinos son NO SÉ (la tabla no guarda la
  URL). (c) Si empeora, el distribuidor deja de verificar/encolar, el ciclo
  LLM no llama, el vigía no sondea Canada, `sync-estado`,
  `reporte-canada` y `medicion-semanal` quedan sin red — y cada job
  seguiría marcando `succeeded` (las funciones tragan los errores).
  (d) **DEGRADANTE grave, al borde de mortal funcional.** (e) Vía: lectura
  — correlacionar `net._http_response.created` con los horarios de los
  jobs que usan pg_net (15 funciones, jobs 1–6, 9–11). (f) Palabra: la
  investigación no; la decisión de qué hacer con el resultado (esperar,
  investigar antes de elegir ruta de réplica, o elegir ruta (c)/(d) que
  esquiva pg_net) sí — es parte de A-2/A-8.

**N5. El ciclo LLM está mudo: Venice 401 cada hora.**
- (a) Ciclo LLM, job 3 (respiración). (b) Diagnóstico y reparación del 401
  de Venice: la misma clave autentica en `models/` (200, 138 modelos) pero
  `chat/completions` la rechaza con 401 cada hora, 6/6 en la ventana
  02:00–07:00Z. Causa NO SÉ (ámbito del token, modelo no habilitado,
  cuenta). Cuándo empezó: NO SÉ (la tabla no retiene antes de las 02:00Z).
  (c) El ciclo no aporta nada observable hoy (resultado descartado), así
  que el ecosistema no lo siente; pero el ciclo como tal está muerto en la
  práctica desde al menos las 02:00Z, y el fallo es invisible (el job marca
  `succeeded` siempre, 176/176). (d) **DEGRADANTE para el ecosistema;
  MORTAL para el ciclo.** (e) Vía: lectura/diagnóstico primero; después,
  una de: reparar el 401, o que la función compruebe el HTTP y caiga a
  Groq cuando Venice devuelve 401, o invertir la preferencia (Groq
  primero). Ninguna decidida. (f) Palabra: cualquier cambio de código vivo
  en un job horario.

**N6. El fallback Groq está muerto y tapado.**
- (a) `fn_ciclo_llm`, rama Groq. (b) Aplicar el borrador de fase 5:
  reemplazar `llama-3.1-8b-instant` (shutdown 08/16/26, confirmado en
  fuente oficial; ausente del catálogo vivo) por `openai/gpt-oss-20b`
  (reemplazo oficial, presente en catálogo y en límites 30/1.000). Diff de
  una línea. Y además: la rama Groq nunca dispara, porque la función elige
  por `v_venice IS NOT NULL`, no por el resultado — solo dispararía si la
  fila Venice fuera NULL. (c) Si no se aplica, el fallback sigue apuntando
  a un modelo retirado; si se aplica y nada más, el ciclo seguiría mudo
  (la rama que falla es la principal, N5). Doble silencio: ni intento ni
  caída. (d) **DEGRADANTE.** (e) Vía: borrador existente
  (`borrador_fallback_ciclo_llm.md` + `.sql`), sin aplicar; verificación
  propuesta: re-leer la función, 1 llamada chat de prueba con `gpt-oss-20b`
  (no hecha), observación en la próxima corrida que dispare la rama Groq.
  (f) Palabra: cambiar el fallback (o quitarlo) en código vivo horario.

**N7. Sin rotación `llm_*` por cuenta: el pulmón respira por una vía fija.**
- (a) Pool LLM. (b) Aplicar el borrador de fase 5: tablas
  `llm_rotacion_cuenta` / `llm_rotacion_cursor` (hoy no existen),
  `fn_llm_clave_siguiente` (devuelve solo nombres) y
  `fn_llm_clave_reportar` (3 fallos → `sospechosa`, sin borrar); siembra
  11 Gemini por cuenta activas + 19 pendientes; listar los 11 nombres
  OpenRouter por cuenta y clasificar los 26 Venice + 115 `llm_*` sin
  clasificar (lectura, sin palabra). (c) Cada consumidor sigue usando una
  clave fija; si esa clave muere, su consumidor muere sin que nadie lo
  note — exactamente lo que le pasa hoy al ciclo con Venice. (d)
  **DEGRADANTE.** (e) Vía: borrador existente
  (`rotacion_llm_por_cuenta_borrador.md` + `.sql`); piloto propuesto
  `fn_ciclo_llm` con Gemini (palabra aparte). (f) Palabra: la aplicación
  (cambio de código en vivo); la clasificación de nombres no la necesita.

**N8. El latido GAS pierde ticks y no dice nada nuevo desde el 30 nov.**
- (a) Latido GAS, nodo xavrL5. (b) Un segundo trigger desde otro proyecto
  GAS/cuenta, con fase desplazada ~7 min, y un payload con contador
  (recomendación fase 4, sin aplicar). Cuota de Apps Script NO SÉ (nunca
  medida). (c) 2 ticks perdidos en 24 h (2/96); cada hueco fue de ~30 min
  y el tick siguiente llegó justo al filo del umbral de 30 min del deadman
  — margen ~0: un minuto más y habría gritado. El payload congelado 10
  días prueba que el trigger dispara, no que la malla vive. (d)
  **DEGRADANTE.** (e) Vía: borrador nuevo (no existe); segundo trigger por
  panel con sesión dueña. (f) Palabra: crear el segundo trigger y el
  cambio de payload.

**N9. El puente trae 1 de cada 4 y no tiene repuesto.**
- (a) Puente savia-bridge. (b) Redundancia: un segundo puente por otra vía
  (o un segundo workflow con fase distinta); no existe. El cuello es el
  scheduler de Actions (entrega ~3,3%), nada gratis lo arregla.
  (c) Si muere, se pierde el único ojo que trae estado de GitHub a Coord
  (el deadman ya grita `puente_silencio` 14 veces/día cuando el hueco
  supera 12 h). (d) **DEGRADANTE grave.** (e) Vía: diseño nuevo, sin
  borrador; la mitigación existente es dispatch manual y pg_cron para lo
  crítico. (f) Palabra: construir el segundo puente.

**N10. El vigilante v3.6 está ciego: falta el service_role de Coord.**
- (a) Vigilante v3.6 (sentido de claves). (b) Solo el JWT service_role de
  Coord. Pieza 1 resuelta en fase 5: token hash `30d0b23dd8e2`
  (`MIU_D1_Wrangler_TOKEN`, único vivo que ve la cuenta 5ea7cd88, 68
  scripts); advertencia: incluye D1 Write y API Tokens Write, no es
  solo-Workers — un token más estrecho exigiría crearlo en el panel.
  Pieza 2 ausente: búsqueda exhaustiva sin hallarlo (Coord vivo, volcados
  locales, Drive 1 de 11 cuentas, GitHub solo menciones). (c) Sin él, la
  podredumbre de claves y Workers solo se detecta a mano, por barridos;
  las 187 claves del cursor paradas en índice 0; los cron triggers de 10
  cuentas siguen NO SÉ. (d) **DEGRADANTE** (hoy carencia en la práctica:
  nada cambia si muere, porque ya no vigila; la pérdida es de futuro).
  (e) Vía: despliegue con el script existente cuando aparezca el JWT
  (`COORD_SECRET` + `CF_API_TOKEN` por entorno); el script ya acepta el
  override. (f) Palabra: aportar el service_role (solo por panel, sesión
  dueña) + usar el token del pool para el despliegue + aceptar su ámbito
  (o crear uno más estrecho en el panel).

**N11. Los 5 YAML finales sin aplicar y sus secretos.**
- (a) GitHub Actions / Coord. (b) Aplicar por navegador los 5 YAML
  (medición semanal, medir-límites, réplica, vigía-espejo Canada,
  depositar) + crear los 13 secretos de Actions (5 filas de origen
  verificadas en Coord vivo por nombre; 6 sin origen accesible, ver N13).
  Paquete listo en fase 5 (6 archivos, sha256 citados; réplica promovida a
  FINAL solo de cabecera). Repo destino de réplica y depositar: INFIERO
  `miu-ecosistema`, a confirmar. `DRIVE_SA_KEY` nombrada pero no
  referenciada por el cuerpo de depositar (SÉ por grep): la rama
  `origen=drive` descarga sin autenticación y fallará si el archivo no es
  público. (c) Sin ellos: la medición remota queda en
  `pg_net_pendiente_implementar`; no hay serie mensual de límites; la
  réplica no corre por Actions; si Coord cae, nadie vigila el retorno de
  Canada (el job 6 es el único vigía); no hay vía de depósito sin tarjeta.
  (d) **DEGRADANTE.** (e) Vía: navegador, secretos primero, archivos
  después, primeras ejecuciones en `dry_run=true` donde lo hay; el
  conector del chat da 403 `workflows`, solo se aplican a mano. (f)
  Palabra: despliegue manual en repo vivo + creación de secretos con
  valores del ecosistema.

**N12. La señal `termux_silencio` vela a un muerto cada 15 min.**
- (a) Deadman P3, chequeo termux. (b) Acta de defunción + degradación del
  chequeo a diario. Recomendación del frente D (opciones c+d juntas):
  (c) una fila durable en `relay_config` (p. ej.
  `termux_defuncion_2026-12-10`) con fecha de la declaración (2026-12-10
  02:51 -05, por Jardinero), última evidencia de contacto (29 nov), causa
  (teléfono sin contacto; rutas bore.pub/Tailscale/SOCKS agotadas) y
  archivo huérfano (blob `5756ccd0…`); (d) el chequeo pasa de `*/15` a
  1/día (precedente: job 8 diario). (c) Si no se hace: 96 filas/día en
  `gossip_log` para siempre (~35.000/año) certificando una muerte ya
  declarada; si se retira sin acta: se pierde el tripwire y el registro.
  Con (c)+(d): tripwire conservado (retorno detectado en ≤24 h), coste 1
  fila/día. (d) **DEGRADANTE** (ruido) / **carencia de registro** si se
  retira sin acta. (e) Vía: escritura aditiva en Coord (acta) + edición
  del job 7 vivo (cadencia). No aplicado. (f) Palabra: ambas — la (d) toca
  el job 7 vivo; la (c) es escritura aditiva en Coord.

**N13. Los 6 secretos sin origen accesible.**
- (a) Medición semanal/mensual (Actions). (b) `TAVILY_API_KEY`,
  `ACTIVEPIECES_API_KEY`, `ABLY_API_KEY`, `PUSHER_APP_ID`, `PUSHER_KEY`,
  `PUSHER_SECRET`: sus valores viven solo en Canada (caída, ilegible).
  Vía alternativa: re-leerlos de los paneles de cada proveedor con el
  login Google de la cuenta dueña. (c) Sin ellos, los workflows que los
  usan corren sin Tavily/Activepieces/Ably/Pusher (los medidores quedan en
  `secreto_ausente` sin tumbar el run). (d) **DEGRADANTE.** (e) Vía:
  paneles de proveedor por navegador. (f) Palabra: re-leerlos con su login;
  inventarlos o sustituirlos rompería los servicios que los usan.

**N14. La serie de Canada no existe: la agonía no queda registrada.**
- (a) Job 6, vigía Canada. (b) Aplicar el borrador de fase 5 (A-4):
  enganche de `fn_canada_estado_registrar()` en `fn_vigia_retorno_canada()`
  con guarda `v_fase='sonda'`; diff solo inserciones (22 líneas, 0
  eliminadas); serie como una sola clave `canada_estado_serie` en
  `relay_config` (+1 clave una vez, luego crecimiento cero). Rollback
  guardado (original md5 `79bcbda4…`). Sintaxis no verificada por ejecución;
  verificación por ROLLBACK como paso 0. (c) Sin ella, el retorno de
  Canada se detecta pero no queda registrado como serie; solo queda en
  `gossip_log` (que además se rota). (d) **DEGRADANTE** (registro, no
  cura: no devuelve la vida a Canada). (e) Vía: borrador existente
  (`enganche_serie_canada_job6_borrador.md` + `.sql`); releer el `prosrc`
  vivo y comparar md5 (`3b36e449…`) justo antes de aplicar. (f) Palabra:
  editar una función viva que corre cada 5 min (un error de sintaxis tumba
  el único vigía del retorno hasta restaurar).

**N15. El feeder V152/Pulso_V1 no existe: dos espejos en NO_SÉ.**
- (a) Deadman P3, espejos V152/Pulso_V1. (b) Construir el feeder (borrador
  fase 5): dos lecturas por corrida (Drive `modifiedTime` +
  `Pulso_V1!A20:P40`), tres escrituras en Coord, cadencia 15 min; tres
  vías posibles (GAS / Worker / Actions), ninguna elegida. Pre-chequeo
  común NO SÉ: qué credencial Google tiene acceso de lectura a la hoja.
  Aviso: al primer espejo, el deadman marcará `pulso_v1_estado = SILENCIO`
  (última fila 25, 2026-12-08T04:43:33Z, >30 h) — silencio real, no fallo
  del feeder. (c) Sin él, los dos chequeos quedan en NO_SÉ para siempre;
  si el Espejo o Pulso_V1 mueren de verdad, nadie grita. (d)
  **DEGRADANTE.** (e) Vía: borrador existente
  (`feeder_v152_pulso_borrador.md`); tensión con el estatuto ARCHIVO de la
  bóveda V152 registrada con argumentos a favor y en contra, sin resolver.
  (f) Palabra: construir un escritor nuevo en Coord vivo + lectura continua
  de la hoja + el cruce del estatuto (lo decide él).

**N16. El deadman nunca ha alertado y su prueba diaria aún no corre.**
- (a) Deadman P3. (b) Que llegue la primera corrida del job 8 hoy 12:00
  UTC (comprobar desde las 12:05 UTC; criterios en fase 5 §2); y un umbral
  que distinga "tick perdido" de "latido muerto" antes de los 30 min
  (2 ticks perdidos rozaron el filo sin alertar). (c) Si el job 8 falla y
  no se arregla, el deadman no tiene prueba de vida del vigía; si el
  deadman muere, nadie señala silencios. (d) **DEGRADANTE.** (e) Vía:
  lectura (comprobación a las 12:05 UTC); el arreglo, si falla, es cambio
  en vivo. (f) Palabra: solo el arreglo si falla; la corrida misma no la
  necesita (ya programada y activa).

**N17. Canada muerto con sus secretos dentro (degradante, no mortal).**
- (a) Canada. (b) Decidir su destino: dejarlo muerto con sus 6 secretos
  inaccesibles (N13) y su historial, o resucitarlo. Pro cerrado por
  descarte (C-1, orden 2026-12-09 13:29 -05); si vuelve sola, vuelve como
  un shard más entre 9, no re-centralizar. (c) Nada nuevo hoy: el
  ecosistema ya vive sin él desde el 7 dic; Coord, distribuidor y deadman
  no dependen de Canada. (d) **DEGRADANTE, no mortal.** (e) Vía: ninguna
  técnica nueva en este borrador; la poda con respaldo previo es la vía
  documentada para liberar disco/IO, fuera del alcance de la tanda 1.
  (f) Palabra: cualquier intento de resucitarlo o de podarlo.

**N18. La frontera ciega a ratos: `miu-vigia-silencio` sin autenticación.**
- (a) `miu-vigia-silencio` (piel). (b) Autenticación propia en la API de
  GitHub (un token) o cuota que no comparta: hoy sin auth, 60 req/h por IP
  compartida, 2 peticiones por corrida; 4 de las últimas 6 filas con
  GitHub 403. (c) Su ceguera es estructural y diaria; si muere, se pierde
  la vigía de workflows de GitHub. (d) **DEGRADANTE.** (e) Vía: token
  GitHub del ecosistema para llamadas autenticadas (5.000 req/h) — ítem
  A-6 de fase 5. (f) Palabra: usar un token GitHub para llamadas
  autenticadas continuas (cambia el patrón de acceso y gasta cuota de una
  cuenta).

**N19. El recorte Groq del 14 dic (10 RPM / 100 RPD).**
- (a) Pool Groq. (b) Re-verificar la página pública de límites después del
  14 dic (sin login); la consola (login) es la única vía para los límites
  exactos de la org detrás de `llm_groq_key`. Hoy la página pública aún
  muestra 30/1.000 (SÉ, 07:52Z); el recorte sigue solo anunciado por
  terceros. Faltan 4 días. (c) Si entra y no se contó con él, el pool se
  planifica con más capacidad de la real. No amenaza al fallback (24
  llamadas/día < 100 RPD); podría rozar a `oracle-ask-v24` si sus 118
  filas/24 h comparten una sola organización Groq (INFIERO, no veredicto).
  (d) **DEGRADANTE vigilada** (carencia de confirmación hoy). (e) Vía:
  lectura pública post-14 dic. (f) Palabra: verificarlo en consola (su
  login); la planificación de cuota del pool es decisión suya.

**N20. El failover declara muertos como primario/secundario.**
- (a) Coord, fila `distribucion_supabase`. (b) Reescribirla en Coord:
  primario Coord, secundarios los 8 congelados + nrlz. Hoy dice primario
  colmena, secundario cipher — ambos muertos (000); solo el terciario
  Coord vive. La fila vive en Canada (caída, ilegible); la reescritura
  propuesta es en Coord. (c) Cualquier lector del failover sigue creyendo
  que colmena/cipher son primario/secundario; la realidad (Coord primario
  de hecho, job 10 corriendo) no queda declarada. (d) **DEGRADANTE.**
  (e) Vía: escritura en Coord (borrador fase 2, no re-medido en fase 5).
  (f) Palabra: cambia la topología declarada del ecosistema.

### 2.3 Carencias (lo que falta sin degradar hoy)

**N21. El vigilante recuerda una vuelta abortada de hace 3 días.**
- (a) Vigilante v3.6. (b) Despliegue v3.6 (ver N10) para que vuelva a
  correr vueltas completas; hoy `ultima_vuelta` es del 7 dic (1/481
  probadas) y el cursor está en índice 0. (c) Nada cambia hoy si no se
  hace: ya no vigila. La pérdida es de futuro. (d) **CARENCIA.**
  (e)/(f): como N10.

**N22. `miu-gossip` vivo sin firma: nadie sabría si muere.**
- (a) `miu-gossip`. (b) Atribución: un latido propio con su nombre (0
  filas con su nombre en toda la tabla; las 19 `gossip-anonimo`/24 h solo
  INFIERO que son suyas). (c) Si muere, nadie lo sabría por su silencio.
  (d) **CARENCIA.** (e) Vía: cambio en el Worker (escribir con su nombre).
  (f) Palabra: tocar el Worker vivo.

**N23. Pulmón sano sin usar: capacidad ociosa en casi todos los proveedores.**
- (a) Pool LLM. (b) Consumidores para Gemini (14 claves + 11 por cuenta),
  OpenRouter (27 nombres; key1 con saldo ~$99,99), Anthropic (4),
  Cohere (3), Nvidia (2), Mistral (2), HF (vivo por archivo, sin créditos
  de inferencia), Workers AI (≥109.800 neuronas/día libres en la última
  medida, 7 dic; medidor GraphQL sin autorización para la cuenta probada).
  (c) Nada se pierde hoy — es capacidad sin usar, no capacidad perdida;
  pero el organismo respira por una sola vía por consumidor (N7).
  (d) **CARENCIA.** (e) Vía: rotación C-3 (N7) + clasificación de nombres
  (lectura). (f) Palabra: la aplicación de la rotación; la clasificación no.

**N24. SambaNova atrapada en Canada; DeepSeek y Requesty muertos por decisión.**
- (a) Pool LLM. (b) 11 claves SambaNova: que Canada vuelva, o las claves
  por otra vía (panel por cuenta). DeepSeek: saldo $0 en 11/11, chat 402 —
  punto muerto por su palabra 2026-12-03, no se recarga (su `models/` 200
  es un falso vivo). Requesty: cerrado por su palabra 2026-12-02.
  (c) Nada cambia: capacidad cero operativa hoy en los tres.
  (d) **CARENCIA** (SambaNova) / **muerto por decisión** (DeepSeek,
  Requesty). (e) Vía: paneles de proveedor o retorno de Canada. (f)
  Palabra: recuperar SambaNova exige su login o esperar a Canada.

**N25. Coord al 57,2% del tope + corpus con un solo ejemplar + UptimeRobot 0/19.**
- (a) Coord / Drive / UptimeRobot. (b) Plan para el tope autoimpuesto de
  2.000 (relay 1.144; +18 en 6,5 h es ruido de persistencia, no crecimiento
  orgánico — pero el tope se acerca); segunda copia del corpus limpio
  (42.116.329 B, md5 `eb9999ec…`, un solo ejemplar en Drive L7); decidir
  sobre la falsa alarma permanente de UptimeRobot (0/19 up, causa NO SÉ).
  (c) Sin plan, Coord sigue creciendo hacia el tope sin ruta; si L7 pierde
  el corpus, no hay segunda copia; la señal de UptimeRobot no sirve.
  (d) **CARENCIA.** (e) Vía: depósito en Drive L7 (segunda copia);
  decisión de arquitectura (tope). (f) Palabra: qué hacer al acercarse al
  tope; el depósito de la segunda copia.

**N26. `gossip_log` crece sin rotación programada.**
- (a) Coord, `gossip_log` (6.256 filas, 12,2% del tope 50.000). (b)
  Próximo ciclo de rotación (máx. 1/día): volcado → verificación →
  borrado en lotes ≤500 (regla "toda poda es un respaldo primero"). El
  crecimiento lo alimenta el flujo normal + ~96 filas `termux_silencio`/día
  (que N12 reduciría a 1/día). (c) Sin rotación, la tabla vuelve a crecer
  sin control. (d) **CARENCIA.** (e) Vía: ciclo de rotación (precedente
  fase 3: 2.830 filas rotadas con respaldo verificado). (f) Palabra:
  borrar, aunque sea con respaldo previo verificado, es acto consecuente.

**N27. Cron triggers de Cloudflare: 10 cuentas NO SÉ.**
- (a) Cloudflare, 11 cuentas. (b) Leer los crons: no existe grupo de
  permiso "Cron/Trigger/Schedule" (inventario de 441 grupos, fase 5) —
  caen bajo Workers Scripts Write; 28 de 38 tokens vivos devuelven 403 al
  pedir su detalle (ámbito NO SÉ). Solo se conocen los de 5ea7cd88 (5/5,
  tope). (c) Nadie sabe cuántos cron triggers reales hay ni si queda
  hueco. (d) **CARENCIA.** (e) Vía: token con ámbito suficiente (crear o
  pedir). (f) Palabra: crear o pedir el token es un acto en su cuenta
  Cloudflare; la 5ea7cd88 ya está en 5/5.

**N28. Proyectos vivos sin sonda y refs en 000 sin veredicto.**
- (a) Supabase, proyectos externos. (b) Panel de la cuenta dueña para:
  dereckcito y zmra (vivos 401, sin anon en Coord ni en volcados);
  9 refs en 000 sin anon (yazm, ivkg, zjec, knad, hctr, bldl, cxqx, miu2,
  qtmc-var) — pausa vs borrado NO SÉ; dueño y nombre de proyecto de nrlz
  NO SÉ. (c) Los 9 refs quedan en 000 sin veredicto; dereckcito y zmra
  siguen vivos pero sin sonda. (d) **CARENCIA.** (e) Vía: panel con su
  login. (f) Palabra: entrar al panel; borrar o dar por muertos esos 9
  refs sin verificar sería decidir sobre proyectos quizá solo pausados.

**N29. Turnstile: barrera en pie para las consolas.**
- (a) Frontera. (b) Nada que este borrador pueda aportar: Requesty cerrado
  por su palabra; consola Groq aparcada 2026-12-09 11:00. El JS del desafío
  carga desde la VM, pero no hay evidencia de resolverlo desde su egreso.
  (c) Logins de consola imposibles desde la VM; las rutas API no la
  necesitan (Groq `models/` 200, Workers 200). (d) **CARENCIA para el
  organismo; MORTAL para las funciones de consola desde la VM.**
  (e) Vía: ninguna en la nube; ruta externa o saltar (decisión vigente).
  (f) Palabra: reabrir la consola Groq o cualquier vía externa.

**N30. Los 2 fantasmas de Actions y los 2 huecos de método.**
- (a) GitHub Actions / método. (b) Re-verificar si
  `llm-probe-contracts.yml` (eco) y `edge.yml` (MIU) siguen 404 en `main`
  con 0 runs (SÉ el registro `active`; NO SÉ si siguen 404 — no
  re-verificado en fase 6). Y cerrar los huecos de método de fase 5:
  `cf_api_token_termux_estado` sin veredicto (P5-1); dry-run y sondas
  `models/` sin bruto persistido (P5-2, P5-3); `vigilante_claves_cursor`
  sin bruto (P5-4). (c) Sin ello, el mapa de Actions tiene dos registros
  que pueden ser fantasmas y la evidencia de fase 5 tiene huecos de
  trazabilidad. (d) **CARENCIA.** (e) Vía: lectura. (f) Palabra: ninguna.

### 2.4 Vigilancia programada (no son necesidades nuevas: son las horas)

- **2026-12-10 12:00 UTC:** primera corrida job 8 (`heartbeat_vigia_prueba`).
  Comprobar desde las 12:05 UTC (ver N16).
- **2026-12-10 12:30 UTC:** tercera corrida job 10 — verifica los 9 github
  pendientes (request_ids 9963–9971) y encola hf.
- **2026-12-13 05:00 / 06:00 UTC:** jobs 11 y 9 (verificación preparada en
  fase 5 §1/§3). Job 11: 4 veredictos `invalida_401`, `fallos_consecutivos`
  109→110. Job 9: 12 filas `medicion_semanal` (semana 2026-W50, INFIERO).
- **Después del 14 dic:** re-leer la página pública de límites de Groq
  (ver N19).
- **Tras cualquier contacto nuevo con el teléfono:** re-chequeo de Termux
  (ver N3). No por calendario: 0 filas hoy no es novedad, es el estado.

---

## 3. Secciones PENDIENTES de los frentes E, F y G

Estas secciones las escriben los frentes E, F y G en paralelo. Aquí solo lo
que ya se sabe de fase 5, sin inventar sus resultados. La consistencia y el
cierre los harán después.

### 3.1 Frente E — Sistema inmune y digestión (PENDIENTE)

Lo que se sabe de fase 5 (SÉ):
- **Inmune (vigilancia de claves/tokens):** el vigilante v3.6 es el sentido
  inmune y está ciego (ver N10/N21). El resondeo semanal (job 11, primera
  corrida 13 dic 05:00 UTC) cubre solo 4 excluidos por semana, no los 527
  Groq. La última vuelta completa de verificación de claves es del 1 dic.
  `tokens_estado`: 0 filas visibles por anon frente a 17 registradas por
  Management API en fase 3 — NO SÉ si RLS o tabla vacía (pendiente P5 de
  fase 4, trabajo de lectura sin palabra).
- **Digestión (rotación/poda de `gossip_log`):** primer ciclo completado en
  fase 3 (2.830 filas con respaldo verificado); próximo ciclo máx. 1/día
  (ver N26). La retención ~6 h de `net._http_response` (N2) es digestión
  nerviosa, no de gossip: no confundir ambas tablas.
- **Lo que E debe medir:** estado inmune real (qué vigila hoy, qué no),
  y digestión (qué se pudre sin rotar). Nada más se afirma aquí.

### 3.2 Frente F — Reproducción y esqueleto (PENDIENTE)

Lo que se sabe de fase 5 (SÉ):
- **Reproducción (réplica/distribución):** el distribuidor v2 (job 10)
  funciona (2/2 corridas, 0 fallos); la réplica de `relay_config` no existe
  (ver N1). El corpus-sync (job 12) corre 2/2. La medición semanal (job 9)
  aún no ha corrido (13 dic). Los 5 YAML de Actions (A-1) no están
  desplegados (ver N11).
- **Esqueleto (estructura/topología):** el failover declara muertos como
  primario/secundario (ver N20). Canada muerta desde el 7 dic; si vuelve
  sola, vuelve como shard, no como centro (decisión cerrada). Coord es el
  primario de hecho sin declararlo.
- **Lo que F debe medir:** qué se reproduce hoy y qué no, y si el
  esqueleto sostiene el peso (topes, estructura). Nada más se afirma aquí.

### 3.3 Frente G — Dependencias y SPF (PENDIENTE)

Lo que se sabe de fase 5 (SÉ):
- **Dependencias:** el organismo depende de sesiones de navegador que
  mueren a las ~3 h (ver órgano 19); de Canada para 6 secretos (N13) y 11
  claves SambaNova (N24); de GitHub Actions con entrega ~3,3% (órgano 17);
  de Turnstile para consolas (N29). El otro chat (frente ajeno) sigue sin
  publicar nada en Coord sobre el motor (órgano 20). UptimeRobot 0/19 up
  (falsa alarma permanente, causa NO SÉ).
- **SPF (sin pago / sin Pro / sin soporte):** régimen vigente — Canada Pro
  cerrada por descarte (C-1); Requesty cerrado; DeepSeek sin recarga. Todo
  en este borrador es gratis o INVÁLIDO por pago (nada aquí lo pide).
- **Lo que G debe medir:** el mapa de dependencias con su frecuencia
  (qué necesita cada nodo, cada cuánto, qué pasa cuando se agota y si se
  reactiva solo) y el estado SPF. Nada más se afirma aquí.

---

## 4. Resumen en una página — qué le hace falta al organismo

**Mortal (o mortal si se consuma):** un segundo corazón (N1); memoria
nerviosa de más de 6 h (N2); la extremidad móvil ya murió (N3, consumada).

**Degradante (lo que lo va apagando):** pg_net enfermo (N4); ciclo LLM mudo
por Venice 401 (N5); fallback muerto y tapado (N6); sin rotación por cuenta
(N7); latido GAS con ticks perdidos y payload congelado (N8); puente al 25%
sin repuesto (N9); vigilante ciego sin service_role (N10); 5 YAML sin
aplicar (N11); el velorio de Termux cada 15 min (N12); 6 secretos
atrapados en Canada (N13); serie de Canada sin enganchar (N14); feeder
V152/Pulso_V1 ausente (N15); deadman sin probar su prueba diaria (N16);
Canada muerto (N17); vigía de GitHub ciega a ratos (N18); recorte Groq del
14 dic sin confirmar (N19); failover que miente (N20).

**Carencias:** vigilante con vuelta rancia (N21); gossip sin firma (N22);
pulmón ocioso (N23); SambaNova/DeepSeek/Requesty (N24); tope de Coord,
corpus sin segunda copia, UptimeRobot (N25); gossip sin rotación (N26);
crons de 10 cuentas NO SÉ (N27); proyectos sin sonda (N28); Turnstile
(N29); fantasmas de Actions y huecos de método (N30).

**Lo que NO le falta hoy:** nada urgente en el corazón (relay 57,2%, base
23 MB, 12/12 jobs, 0 fallos); nada en la arteria principal (job 10, 2/2);
nada en el marcapasos (jobs 7 y 12, 0 fallos); nada en el vigía Canada
(job 6, 370/370). El organismo sobrevive porque el núcleo no depende de
sus sentidos — pero cada sentido que se pierde acerca el día en que el
núcleo falle sin que nadie lo note.

---

## 5. Fuentes y niveles

- Tanda 1 de fase 6 (todo re-medido en vivo, sondas 07:51–08:20 UTC
  2026-12-10): `organo_corazon_circulacion.md` (A),
  `organo_respiracion_energia.md` (B), `organo_sentidos_nervioso.md` (C),
  `organo_piel_extremidades.md` (D). Cada cifra de §1 cita su frente y su
  hora; lo que viene de fase 5 se cita como fase 5.
- Fase 5: `informe_ejecucion_fase5_2026-12-10.md` y
  `lista_decisiones_fase5.md` (23 ítems, A 8 + B 3 + C 3 + D 2 + E 3 +
  F 2 + G 2). Los ítems citados (A-1–A-8, B-1–B-3, C-1–C-3, D-1–D-2,
  E-1–E-3, F-1–F-2, G-1–G-2) conservan su numeración de fase 5 para que el
  frente de decisiones pueda cruzarlos con este borrador.
- Nivel SÉ en cada afirmación numerada de §1 y §2, salvo donde se declara
  NO SÉ o INFIERO. NO SÉ declarados en este borrador: autor de las 2 claves
  nuevas (relay 1.142 → 1.144); destinos de las peticiones pg_net fallidas;
  causa del 401 de Venice y cuándo empezó; causa de la retención ~6 h de
  `net._http_response`; cuota de Apps Script del latido; qué 2 claves
  explican relay 1.142 → 1.144 (mismo NO SÉ, dos frentes); si los 2
  fantasmas de Actions siguen 404; todo lo de E/F/G hasta que esos frentes
  entreguen.
- Higiene: 0 valores de claves, tokens ni JWT en este informe (solo
  nombres, conteos, hashes cortos ya publicados en fase 5 y fechas).

ρ(x) > 0. Zvvvvv.
