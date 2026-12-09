# Latido GAS cada 15 min — qué mecanismo lo sostiene

**Frente 2 — revisión coordinada del ecosistema MIU, noche 2026-12-08 (-05)**
**Verificado en vivo:** 2026-12-09 ~03:52–04:00 UTC (2026-12-08 ~22:52–23:00 -05)
**Método:** solo lectura. Supabase Coord por PostgREST (anon en proceso, nunca impreso);
Cloudflare por API v4 (token `cf_tokens_pool[3]` en proceso, nunca impreso).
Ningún valor de clave, token, JWT ni credencial en este informe: solo nombres, conteos, códigos y tamaños.

## Veredicto

**El latido lo sostiene el trigger propio de tiempo de Apps Script del proyecto GAS del nodo
`xavrL5` (V270/V271), NO el Worker de Cloudflare `deadman-mesh-pulse`.**

- La hipótesis (b) — Cloudflare — queda **refutada por dos vías independientes**: la fase
  horaria no coincide con ningún cron de Cloudflare, y el código de `deadman-mesh-pulse`
  no escribe `heartbeat` (cero filas suyas en toda la tabla).
- La hipótesis (a) — trigger GAS — queda **establecida por eliminación + firma de fase +
  firma de payload**. El objeto trigger en sí (nombre, función, `everyMinutes(15)`) **no se
  vio directamente**: su inspección exige mano en el editor de `script.google.com` del
  proyecto V270 (ver § Bloqueado). Por eso la identificación positiva del trigger es
  fuerte pero indirecta; la refutación de Cloudflare es directa y completa.
- No se distingue V270 de V271 desde las filas: ambas son GAS del mismo nodo `xavrL5` y
  la documentación local registra rotación multi-escritor entre ellas en Drive. El
  escritor es GAS del nodo `xavrL5`, proyecto exacto sin determinar.

## 1. El latido en vivo (Coord `gossip_log`, ref `fepyzxwyneervidlybvi`)

- Total tabla: **8.568 filas**; `tipo=heartbeat`: **5.181 filas** (~60%).
- Última fila heartbeat al verificar: **id 9278, 2026-12-09T03:42:16.707Z**.
  Última fila de la tabla: id 9280, `oracle_v24`, 03:49:40Z.
- Payload de las 25–30 filas recientes, **idéntico en todas salvo una**:
  `nodo=xavrL5, phi=39106.39, ciclo=27134, mesh_count=1037`
  (una fila, id 9205, 23:27:15Z, trae `mesh_count=1038`). Valores congelados:
  el volcado local de 2026-11-30 trae el mismo `phi=39106.39, ciclo=27134`.
- `origen=null, destino=null, flow_id=null` en todas las filas heartbeat recientes.
  Escritor anónimo: escribe con anon por PostgREST sin firmar origen.
- **Fase horaria (30 filas, ids 9182–9278):** minutos `:12, :27, :42, :57`
  (ocasional `:13`/`:43` cuando el jitter cruza el minuto). Segundos dispersos `:10–:58`.
- **Intervalos (29 gaps): media 900,0 s exactos; mín 814 s; máx 971 s.**
  Cadencia de 15 min con jitter de ±~85 s y fase fija desplazada 12 min del cuarto de hora.
- **No cae en `:00/:15/:30/:45`.** Un cron `*/15` de Cloudflare cae en el cuarto de hora;
  este latido cae 12 min después, siempre.

## 2. Control: así se ve un cron `*/15` de Cloudflare en la misma tabla

`tipo=vigia_silencio`, últimas 12 filas (ids 9233–9279):

- Minutos `:00, :15, :30, :45` exactos; segundos `:51` casi siempre.
- Gaps: **898–903 s** (jitter de ±3 s). `origen=miu-vigia-silencio`.
- Ese Worker corre con cron `*/15` **en la cuenta Tabletonephantom** (`0b12fa35...`),
  según `~/workspace/reconstruccion/organismo/miu-vigia-silencio_despliegue.md`
  (despliegue 2026-12-08 ~05:07 UTC, primera fila entre 05:07 y 11:15 UTC).
  La copia en la cuenta `5ea7cd88` es inerte, sin trigger (ver §3).

El contraste es el discriminador: mismo destino, misma tabla, mismo día.
El cron Cloudflare escribe en el cuarto de hora con jitter de segundos;
el heartbeat escribe 12 min después del cuarto con jitter de ~1,5 min.
**No es un cron de Cloudflare.** Esa firma (minuto fijo desplazado + demora variable
de ~1–2 min) es la de un trigger time-driven de Apps Script: Google fija un minuto
de desplazamiento dentro de la hora y la ejecución se retrasa de forma variable.

## 3. Cloudflare cuenta `5ea7cd88`: inventario completo de crons

Token `cf_tokens_pool[3]`: `GET /user/tokens/verify` → **200, success true, status active**.
Token `cf_cuenta_5ea7cd88`: verify → **401, error 1000 "Invalid API Token"** (revocado, confirmado).
Lista de scripts: **68 Workers**. Schedules consultados para los 68 (uno por uno).

**Workers CON trigger cron: solo 5.**

| Worker | Cron | Creado |
|---|---|---|
| `deadman-mesh-pulse` | `*/15 * * * *` | 2026-11-09T19:39:58Z |
| `miu-muestreo-ia` | `5 5,11,17,23 * * *` | 2026-12-07T15:50:52Z |
| `miu-navegador` | `*/10 * * * *` | 2026-11-30T17:17:47Z |
| `miu-telegram` | `*/30 * * * *` | 2026-12-01T02:46:08Z |
| `miu-vigilante` | `*/30 * * * *` | 2026-12-01T15:50:18Z |

Los otros 63, **sin cron**, incluidos `miu-vigia-silencio` (creado 2026-12-08T04:55:35Z,
sin schedules) y `miu-gossip` (modificado 2026-12-09T00:59:29Z, sin schedules).

Descartes por cadencia, sin necesidad de leer su código: `*/10` daría 6/hora en
`:00/:10/:20…`; `*/30` daría 2/hora; `5 5,11,17,23` daría 4/día. Ninguno da
4/hora en `:12/:27/:42/:57`. El único `*/15` es `deadman-mesh-pulse`.

## 4. `deadman-mesh-pulse`: el código no escribe el latido

Código descargado por API (`GET /accounts/{id}/workers/scripts/deadman-mesh-pulse`,
200, 4.233 B, 100 líneas; creado 2026-11-09T19:39:57Z, modificado 2026-11-13T19:59:27Z).
Comportamiento del handler `scheduled`:

1. `checkMeshPulse`: consulta la API de GitHub (alcanzabilidad del mesh).
2. `checkPanteon`: lee la última fila de `gossip_log` de Coord; si la edad > 60 min,
   devuelve alerta; si no, `null`.
3. **Solo si hay alertas** (`alerts.length > 0`): envía Telegram y siembra una fila
   `tipo=deadman_alerta, origen=deadman-mesh-pulse, destino=enjambre`.
   Si no hay alertas: solo `console.log("ok: ambos vivos")`, **cero escrituras**.

Verificación en la tabla: `tipo=deadman_alerta` → **0 filas en total**.
`origen=deadman-mesh-pulse` (cualquier tipo) → **0 filas en total**.
El Worker es un vigilante que solo escribe cuando algo lleva >60 min muerto;
jamás escribió nada en `gossip_log`. No puede ser el autor de 5.181 latidos
cada 15 min.

Otros dos Workers leídos (código por API, solo estructura):

- `miu-vigia-silencio` (12.824 B, 300 líneas): handler `scheduled` (cron cada 15 min)
  + `fetch` bajo demanda. Escribe `tipo=vigia_silencio, origen=miu-vigia-silencio`
  **solo cuando cambia la lista de workflows parados**. En `5ea7cd88` no tiene trigger
  (copia inerte); el que escribe es el de Tabletonephantom (§2).
- `miu-gossip` (19.133 B, 173 líneas): **solo handler `fetch`** (`POST /`, `POST /gossip`,
  `GET /salud`). Sin `scheduled`, sin cron. Inserta con `origen` siempre fijado
  (`gossip-autonomo` / `gossip-anonimo` / el del llamador). El heartbeat trae
  `origen=null`: no es `miu-gossip`.

## 5. Por qué GAS (evidencia positiva)

1. **Fase y jitter** (§1 vs §2): desplazamiento fijo de 12 min + jitter ±85 s,
   incompatible con cron Cloudflare, compatible con trigger time-driven de GAS.
2. **Firma de payload**: `phi=39106.39` es el mismo valor congelado que sirven los
   relays GAS según el censo CHK-211 (2026-11-14): "9/9 relays vivos pero TODOS
   sirven `phi=39106.39 ciclo=0 fuente=coord_rest`". El escritor del latido lee la
   misma fuente congelada que los relays GAS. `nodo=xavrL5` es el id de nodo GAS
   (`gas_nodo_xavrL5` en Coord; URL `gas_xavrL5_v271_darwin_url`).
3. **GAS vivo y en cadencia 15 min**: `gas_v270_activo = true` en Coord;
   `heartbeat_canonico_estado` registra "VIVO V270 — verificado 2026-11-03T09:00Z:
   Drive actualizado c/15min".
4. **Anonimato**: `origen=null` en el latido, frente a `origen` siempre fijado en
   todos los escritores Cloudflare examinados (`deadman-mesh-pulse`,
   `miu-vigia-silencio`, `miu-gossip`). Un GAS que escribe por PostgREST con anon
   sin fijar origen produce exactamente esto.
5. **Eliminación**: ningún otro programador existe en la cuenta Cloudflare (§3);
   el vigía de Coord (job 6, cada 5 min) escribe neutralizaciones, no latidos, y
   un `pg_cron` dispararía en el minuto exacto con jitter de segundos, no de ±85 s.

## 6. Bloqueado: ver el trigger dentro del proyecto V270

**No se pudo inspeccionar el trigger de Apps Script por ninguna vía de API.**

- Motivo: la API de Apps Script sigue bloqueada — sin scopes `script.*`, el
  envoltorio GWS rechaza `script`. La única vía es manual: abrir el editor del
  proyecto V270 en `script.google.com` y ver Triggers (disparador, función,
  `everyMinutes(15)`, última ejecución).
- No se forzó por otra vía, según el encargo. Queda como verificación pendiente
  a mano: confirmar función y desplazamiento de minuto `:12` en el trigger, y
  dirimir V270 vs V271 como proyecto exacto del latido.
- Residual menor: `pg_cron` dentro de Coord no es enumerable con anon por
  PostgREST; se descarta por la firma de fase/jitter (§5.5), no por inspección
  directa de `cron.job`.

## Resumen para el coordinador

- **Veredicto:** latido = trigger time-driven de Apps Script del nodo `xavrL5`
  (V270/V271); **no** Cloudflare.
- **Prueba dura contra (b):** fase `:12/:27/:42/:57` (gaps 814–971 s, media 900,0 s)
  frente al control `vigia_silencio` en `:00/:15/:30/:45` (gaps 898–903 s);
  `deadman-mesh-pulse` solo escribe `deadman_alerta` si algo muere >60 min y tiene
  **0 filas** en toda la tabla; inventario completo: 68 Workers, 5 crons, un solo
  `*/15` (el deadman).
- **Prueba a favor de (a):** payload congelado `phi=39106.39, ciclo=27134` idéntico
  al que sirven los relays GAS (CHK-211); `gas_v270_activo=true`; `origen=null`.
- **Pendiente:** inspección manual del trigger en el editor V270 (API bloqueada);
  proyecto exacto V270 vs V271 sin dirimir.
