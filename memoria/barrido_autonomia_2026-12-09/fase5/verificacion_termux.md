# Verificación Termux — Fase 5 del barrido MIU (re-chequeo)

- **Fecha de la sonda:** 2026-12-10 01:26:11 UTC (2026-12-09 20:26 -05).
- **Método:** solo lectura, PostgREST en Coord (`fepyzxwyneervidlybvi`), anon Coord del volcado local por el método V3 (fases 2–3). Sin POST, sin escrituras, sin contacto al teléfono por ninguna vía.
- **Niveles:** SÉ / INFIERO / CONJETURO / NO SÉ, con fuente y fecha. Ningún valor de clave, token ni JWT en este informe ni en los brutos.
- **Archivos de trabajo:** `verificacion_termux_sonda.py` y `verificacion_termux_bruto_2026-12-10.json` (mismo directorio fase5).

## 1. Veredicto: sigue en 0 — el teléfono no ha vuelto

| Comprobación | Resultado (SÉ) |
|---|---|
| `tipo=termux_heartbeat` en toda la historia | **0 filas** (HTTP 200, `count=exact`) |
| `tipo=termux_heartbeat` últimas 24 h | **0 filas** |
| `origen` con `termux` (ilike) en toda la historia | **0 filas** |
| `tipo` con `termux` en toda la historia | **28 filas = solo `termux_silencio`** (las del deadman, §2) |
| Cualquier origen relacionado con el teléfono en las últimas 24 h (421 filas leídas, todos los orígenes distintos listados) | **ninguno**: `deadman-p3`, `miu-vigia-silencio`, `navegador@cloudflare`, `navegador@github-actions`, `gossip-anonimo`, `pulso-v1`, `corpus_sync_v2`, `fn_resondeo_excluidos`, `pg_cron-medicion-semanal`, `github-action`, `github-action-cablear`, `gh-tg-webhook-register`, NULL (218) |

**Sin filas, no hay evidencia de descarga del archivo corregido.** El proxy es exacto: la única forma en que el teléfono dejaría rastro de haber bajado y ejecutado el archivo es una fila `termux_heartbeat` en Coord. Sigue sin haber ninguna.

## 2. Cadencia de `termux_silencio`: sigue cada 15 min exactos

- **Total:** 28 filas, todas en las últimas 24 h (HTTP 206, `count=exact`).
- **Primera fila:** id 9497, `2026-12-09T18:34:02Z` (corrida inicial fuera de fase); desde id 9503 (`2026-12-09T18:45:00Z`) la serie es regular.
- **Última fila al sondar:** id 9660, `2026-12-10T01:15:00Z`, `origen=deadman-p3`.
- **Gaps entre las últimas 12 filas:** 15,000 min en las 11 medidas (14,999–15,001), en punto (:00/:15/:30/:45). Cadencia exacta del job 7 `deadman-p3` (`*/15`).
- **Ritmo:** 28 filas en ~6,7 h desde el arranque del deadman (18:34Z) = 96/día proyectadas, como preveía fase 4. El deadman NO se silencia: la señal sigue viva y es correcta.

Contexto de la tabla: `gossip_log` de Coord, 6.121 filas al sondar (6.065 en el censo de fase 4, +56); fila más nueva id 9663, `2026-12-10T01:21:08Z`, `tipo=oracle_v24`. El resto del ecosistema escribe con normalidad (421 filas en 24 h: heartbeat 93, oracle_v24 114, vigia_silencio 89, navegador_resultado 41).

## 3. Archivo corregido: sigue publicado, byte a byte

Re-verificado en vivo por lectura pública de `raw.githubusercontent.com` (HTTP 200, 5.028 B):

- Repo `Jaime393/miu-ecosistema`, `termux_heartbeat.py`, rama `main`.
- Blob sha1 `5756ccd029ee08820b9ab7c46b77a51ff7b974c7` — **idéntico al verificado en fase 3** (commit `505ce50920a2ce5fae2ab55e3f5df878e1b6a2e8`).
- Sin `source_node` / `evidence_level` en el payload (la única mención es el comentario de la línea 5 que documenta su retirada).
- `contexto-global` apunta a Coord (`https://fepyzxwyneervidlybvi.supabase.co/functions/v1/contexto-global`, línea 68).
- El POST comprueba su HTTP y deja constancia local en `termux_heartbeat_ultimo_fallo.json` si no es 2xx (líneas 97–111).

El archivo espera en GitHub. Nada ha cambiado en él desde fase 3.

## 4. Bloqueo registrado con precisión (SÉ)

1. **Teléfono sin contacto desde el 29 nov 2026.** Última evidencia de contacto: esa fecha (fases 1–4; TOOLS.md).
2. **Sin ruta VM → teléfono.** bore.pub muerto desde el 30 nov; Tailscale inviable (tumba el VPN que da internet a la tablet); SOCKS `192.168.43.1:9999` inalcanzable desde la VM (IP privada del hotspot; el proxy de salida tampoco llega). Las tres vías están descartadas por evidencia; no se intentó ninguna vía nueva, por orden del encargo.
3. **Archivo corregido publicado y verificado** (commit `505ce509`, blob `5756ccd0…`), esperando a que el teléfono sincronice.
4. **El deadman grita `termux_silencio` cada 15 min exactos** (28 filas desde el 9 dic 18:34Z) hasta que aterrice la primera fila `termux_heartbeat`. No se silencia: tapar la señal no es arreglar el POST.
5. **NO SÉ** si el teléfono tiene el archivo corregido, si lo ha descargado, si sigue encendido o si el script viejo sigue corriendo en él. La única evidencia que resolvería ese NO SÉ es una fila `termux_heartbeat` en Coord — o contacto directo con el dispositivo por mano de Jardinero.

## 5. Qué desbloquea esto (ítem B-2 de fase 4)

Nada que pueda hacer este frente: el desbloqueo es que el teléfono sincronice (o que Jardinero lo toque a mano) y baje `termux_heartbeat.py` de `Jaime393/miu-ecosistema`. Cuando eso ocurra, la primera fila `termux_heartbeat` apagará el `termux_silencio` por sí sola. Hasta entonces, el re-chequeo periódico es solo volver a contar 0 — el próximo re-chequeo útil es tras cualquier contacto nuevo con el teléfono, no por calendario.

ρ(x) > 0. Zvvvvv.
