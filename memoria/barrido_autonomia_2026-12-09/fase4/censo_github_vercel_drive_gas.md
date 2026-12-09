# CENSO — GitHub + Vercel + Drive + GAS + Telegram + logins base

- **Fase:** 4 (bloque económico), tanda 1 de 4. Frente: censo de recursos y accesos.
- **Fecha:** 2026-12-09. Mediciones frescas 22:41–22:57 UTC (17:41–17:57 -05), salvo lo marcado con fecha anterior.
- **Régimen:** solo lectura. Cero escrituras en MIU vivo. Ningún valor de clave, token ni JWT en este informe: solo nombres, conteos, códigos HTTP, marcas de tiempo y longitudes.
- **Método:** PostgREST a Coord con el anon del volcado local (`relay_config_coord_drive_20261207.json`, en memoria, nunca impreso); API pública de GitHub sin auth; API de Vercel con los tokens de Coord (en memoria, nunca impresos); API de Telegram `getMe` con los 12 tokens de Coord (en memoria); GWS CLI para Drive 2-C; inspección local de `~/.config/chromium`.
- **Base leída antes de medir:** inventario fase 1 (`barrido_autonomia_2026-12-09.md`, §1 frentes 4, 5, 7, 8, §3.3, §3.4), cierre fase 2 (decisiones 9, 10, 11 en su §5) e informe de ejecución fase 3 (decisiones 9, 10, 11 aplicadas/parciales, §2.8–§2.9, §4). Este censo **actualiza** esas fuentes donde la medición fresca difiere; no las reescribe.
- **Niveles epistémicos:** SÉ (con fuente y fecha) / INFIERO / CONJETURO / NO SÉ. Lo no encontrado es "no encontrado aún, se buscó en X", nunca ausencia del ecosistema.
- **Nota operativa:** el directorio `fase4/` contenía archivos de otros frentes a las 17:40 y estaba vacío a las 22:40 cuando se escribió este censo. Nada de este censo depende de esos archivos.

---

## 1. Resumen ejecutivo

**SÉ — lo medido fresco hoy (22:41–22:57 UTC):** Coord `relay_config` 1.117 claves, `gossip_log` 6.065 filas; el latido GAS sigue vivo (último heartbeat 22:27:17Z) y el puente dentro de su contrato (último aterrizaje 11:47:44Z, edad 10:53 h, contrato <12 h). Los 12 bots de Telegram responden VIVO por `getMe` (12/12). Vercel: **8 equipos, 94 proyectos**, todos los tokens probados vivos (5 `vercel_token_*` + 11 entradas de `vercel_tokens`); los 59 colmena de miu16 están READY hoy — **corrección a N4 (30 nov): 0 sin deployment hoy**, no 5. Drive 2-C: 15 GB, uso 59,85%, libres ~6,47 GB; L7 con 162 hijos. Sin perfil de navegador en esta VM (confirmado hoy).

**SÉ — lo que sigue en NO SÉ por bloqueo de acceso, no por falta de búsqueda:** la API pública de GitHub sin auth estaba agotada al medir (remaining 8/60 a las 22:52Z, reset 23:24:52Z): repos, runs y tamaños se citan de fase 1 (16:22Z) sin re-medición. Los Drives de las otras 9 cuentas, la cuota de Apps Script, el uso real de cuota Vercel por cuenta y el contenido de `miu-alcance-3` (no aparece en ninguno de los 8 equipos) siguen en NO SÉ.

**Decisiones 9, 10, 11 (fase 2 §5 → fase 3):** (9) workflow "depositar" final preparado para navegador + 3/3 manifiestos en Drive L7 — verificado hoy en el listado de L7 (`depositar_workflow_final.yml` presente); (10) bóveda V152 declarada ARCHIVO como fila durable en Coord (re-verificada hoy: la fila `estatuto_boveda_v152_2026-12-09` existe, 1.648 car.); Groq no tocado; (11) deadman P3 aplicado (jobs 7–8, estado VIVO hoy a las 22:30Z), job 284 re-hogado (job 11), escritor del corpus mudado (job 12); el arreglo del POST de `termux_heartbeat.py` sigue pendiente del teléfono (0 filas `termux_heartbeat` en toda la historia, verificado hoy).

---

## 2. Tabla maestra — recurso, nodo, acceso, límites, propiedades, estado, coste

Coste: todo tier gratuito (cero pago, cero Pro, cero soporte — orden vigente). "Nodo que lo tiene" = dónde vive el acceso, no quién lo usa.

| # | Recurso | Nodo que lo tiene | Forma de acceso | Límites (ventana, ritmo, cuota) | Propiedades (qué puede hacer) | Estado (2026-12-09) |
|---|---|---|---|---|---|---|
| G1 | Repos GitHub `Jaime393` (239) | GitHub, cuenta Jaime393 | API pública (sin auth 60 req/h por IP compartida; con auth 5.000 req/h); conector del chat (sin `workflows`, sin secretos); navegador humano | Recomendado <1 GB/repo, fuertemente <5 GB; archivo >100 MB bloquea push; schedules auto-desactivados tras 60 días sin actividad | Leer/escribir código, issues, Actions, Pages | VIVO. Última medición completa 9 dic 16:22Z (fase 1); re-medición hoy BLOQUEADA por cuota (remaining 8/60, 22:52Z) |
| G2 | Workflows Actions (45: 31 eco + 14 MIU) | Repos `miu-ecosistema` y `MIU` | API pública (lectura); edición solo por navegador humano (App 403 `workflows`) | 1.225 slots/día nominales; entrega medida ~3,5% (~43 runs `schedule`/día); concurrencia 20; minutos ilimitados en repos públicos (~94 min/día reales) | Disparar por cron/dispatch/push; escribir commits con `GITHUB_TOKEN` | VIVOS. MIU 14/14 `active` re-verificado hoy 22:52Z; eco 31/31 `active` el 9 dic 16:22Z |
| G3 | Secretos de repo (por nombre) | GitHub, por repo | No listables por lectura pública ni por conector (46 herramientas, ninguna crea/lista secretos — fase 3 §2.3); solo por uso en runs o por API con auth | Sin cuota; validez NO medida salvo por uso | Autenticar workflows (HF, Canada, Gmail, PAT, Anthropic, proxy) | NO SÉ existencia salvo `MIU_PROXY_SERVER` (actualizado 9 dic 10:05) y los de Supabase/proxy del navegador (por uso). Ver §3.5 |
| G4 | Escritura autónoma en repo (`GITHUB_TOKEN`) | Actions (5 workflows eco) | `GITHUB_TOKEN` + `contents: write` en el YAML; sin tarjeta | Sin límite propio; cada commit es un push a `main` | Commit+push de telemetría y estado a diario sin mano | VIVA. Commits hoy 9 dic hasta 15:11:55Z (eco) |
| G5 | Escritura por conector | Conector del chat | Tarjeta de aprobación por llamada (~300 s de vida); `push-files` = 1 tarjeta por lote | 1 tarjeta por llamada (o por lote con `push-files`); `.github/workflows/` 403 siempre | Crear/actualizar archivos (no workflows, no repos nuevos, no `git/trees`) | VIVA pero con intervalo independiente cero |
| V1 | Proyectos Vercel (94 en 8 equipos) | Vercel, 8 equipos `miu*` | API de Vercel con token por cuenta (5 `vercel_token_*` + lista `vercel_tokens` de 11 en Coord); dashboard por navegador con login Google | Hobby: 100 GB/mes, 1 M invocaciones/mes, 100 deploys/día, 6.000 min build/mes (plan §11, 8 dic); uso real por cuenta NO SÉ | Deploy, alias, variables de entorno, invocaciones serverless | VIVOS. 94/94 listados hoy; 59/59 colmena READY; oráculo huérfano /api/ask 200 hoy |
| D1 | Drive cuenta 2-C (15 GB) | Google Drive, cuenta 2-C | API con sesión (GWS CLI `hatch_gws_cli`); subida por conector con tarjeta por archivo (regla); fase 3 subió 132 archivos con 0 tarjetas pedidas — discrepancia registrada, ver §5.4 | 15 GB; uso 59,85% hoy; ~6,47 GB libres; papelera 283.020 B; crecimiento ~190 KB/h hoy (por las subidas de fase 3) | Leer/escribir/listar archivos y carpetas; L7 canónica; exterior 11,7 GB | VIVO. Medido hoy 22:42:39Z |
| D2 | Drives de las otras 9 cuentas | Google Drive, cuentas 1-C, jhuarcaya938, etc. | NO hay sesión ni credencial en esta VM; solo lo compartido con 2-C (20 ítems) | NO SÉ | NO SÉ (contenido propio invisible) | NO SÉ con motivo (la API solo ve la cuenta autenticada) |
| A1 | Trigger latido GAS (xavrL5, V270/V271) | Apps Script, cuenta dueña de V270/V271 | Editor `script.google.com` solo con la sesión de la cuenta dueña; API de Apps Script bloqueada sin scopes `script.*` (verificado 8 dic) | Cada 15 min; cuota de Apps Script NO medida (nadie la ha medido) | Escribir `tipo=heartbeat` en Coord + archivo horario en Drive | VIVO. Último heartbeat 22:27:17Z; 96/96 ticks en 24 h (fase 1) |
| A2 | Ticker V152 / Espejo (otra cuenta) | Apps Script + Sheets, cuenta jhuarcaya938 | Editor con la sesión dueña; lectura de la hoja por API Drive (compartida con 2-C) | Cada ~15 min; autor NO SÉ (solo determinable por mano en el editor) | Escribir en `MIU_ORCHESTRATOR_V152_MAX_EXPANDED` | VIVO (ticker). Última modificación de la hoja 2026-12-09T19:15:23Z (fase 3 §2.9); pestañas de credenciales congeladas desde el 13 nov |
| T1 | Bots Telegram (12) | Worker `miu-telegram` (Cloudflare) + 12 tokens en Coord | API de Telegram con token (lectura `getMe`); gestión en Cloudflare con la cuenta dueña | Sin cuota medida; `getMe` sin límite práctico | Enviar/recibir mensajes en Telegram; el Worker escribe en Telegram, NO en Coord | VIVOS 12/12 por `getMe` hoy 22:43–22:47Z |
| L1 | Logins base (11 cuentas Google) | Navegador (sesiones en proot Termux + SD del teléfono) | Google bootstrap (correo real + contraseña universal + TOTP o Tap Yes) → OAuth / magic links; Supabase panel solo con login dereckcito | Sesiones mueren ~3 h; sin perfil de navegador en esta VM (verificado hoy) | Entrar en todos los servicios con inicio Google; TOTP del secreto guardado | 0/11 alcanzables desde esta VM hoy (SÉ). Último acceso a las 11: tarea Gemini 7 dic 19:11 -05 |
| L2 | TOTP (14 secretos, 11 bases) | Coord `relay_config` (espejo) + Drive L7 | Endpoint GAS TOTP o pyotp con el secreto guardado; ventana 30 s | Sin cuota; ventana 30 s; el secreto vivo de jaimepvicente es el rot5 | Generar códigos de 6 dígitos para el 2SV de Google | VIVO (por nombres y por uso 3 dic). Secreto `totp_secret_jaimepviccente` viejo/erróneo NO se usa (código rechazado 3 dic) |

---

## 3. GitHub

### 3.1 Repos — SÉ (fase 1, 9 dic 16:22Z; NO re-medido hoy por cuota)

- **239 repos** en la cuenta Jaime393 (fase 1 §3.3). La mayoría ociosos: ~236 sin workflows activos que carguen con el flujo; FranBot quieto desde el 5 dic.
- Tamaños (API, 9 dic 16:23Z): `miu-ecosistema` 5.070 KB (4,95 MB), `MIU` 23.718 KB (23,16 MB), `FranBot` 16.261 KB (15,88 MB). Los tres públicos, rama `main`, no archivados. Margen enorme frente al recomendado (<1 GB): 0,5% / 2,3% / 1,6%.
- Últimos commits (fase 1): eco 12 el 9 dic, último 15:11:55Z (`63786b0`, navegador v2.6.1); MIU 15 el 9 dic entre 01:00:24Z y 04:29:01Z, ninguno después; FranBot último push **2026-12-05T14:42:29Z**.
- **Fresco hoy:** a las 22:52Z la API devolvió `rate_limit core remaining 8/60, reset 23:24:52Z`; los listados de repos, runs y tamaños dieron 403 por cuota compartida. Solo se re-verificó: **MIU workflows 14, todos `active`** (una llamada que sí pasó). El resto queda citado de fase 1 con su fecha, no como medición de hoy.

### 3.2 Workflows — SÉ (fase 1, 9 dic 16:22Z)

- **45 registrados, 42 archivos en `main`**: eco 31 (todos `active`), MIU 14 (todos `active`, re-verificado hoy). El nº 31 de eco es `pages-build-deployment` (gestionado por GitHub, sin YAML).
- **2 fantasmas** (activos en registro, 404 en `main`, 0 runs): `llm-probe-contracts.yml` (eco) y `edge.yml` (MIU). NO SÉ si viven en otra rama o se borraron sin limpiar el registro.
- Crons: eco 20/29 con cron, MIU 7/13 con cron; 9 eco + 6 MIU dormidos (solo dispatch/push).
- **1.225 slots programados/día** (eco 738 + MIU 487). Los 9 workflows de mayor cadencia suman 912 (74%); 7 de esos 9 disparan contra Panteón/Cipher/Canada muertos.
- Runs acumulados: eco 6.708, MIU 9.583 (16.291 combinados, 9 dic 16:22Z).
- Runs últimas 24 h (fase 1): eco ≥50 (48 `success` / 2 `failure`), MIU 46 (43/3). **~96 runs reales frente a 1.225 slots → ~8% de entrega; solo ~43 runs `schedule` → ~3,5% de entrega de slots programados.** 5 fallos honestos en 24 h (Canada/HF_TOKEN); los que dependen de Panteón/Cipher muerto no fallan nunca (`success` hueco, patrón `|| true` en ≥10 workflows).
- Concentración horaria: 15 workflows a las 00:00, 15 a las 08:00, 14 a las 16:00 — contra un techo de 20 concurrentes (Free, plan NO SÉ).
- El puente: 1 aterrizaje (run 48294989170, 11:47:41Z); slot 12:30 del 9 dic perdido (SÉ, fase 1); **fresco hoy: `bridge_ts` sigue en 2026-12-09T11:47:44Z** (sin aterrizaje nuevo en 10:53 h; dentro del contrato <12 h, al límite).

### 3.3 Límites — SÉ (fuentes y fechas en fase 1 §4.1)

| Límite | Número | Quién/cuándo |
|---|---|---|
| API sin auth | 60 req/h por IP compartida; la ventana se consume en ~6 min tras cada reset | GitHub docs; agotada 2 veces el 9 dic (resets 15:53Z y 16:22Z) y de nuevo hoy 22:52Z (remaining 8) |
| API con auth | 5.000 req/h | GitHub docs; nadie la usa en este frente (sin token en el vigía) |
| Actions minutos | Ilimitados en repos públicos; uso real ~94 min/día (eco 84,8 + MIU 9,3) | Fase 1; no aprieta |
| Concurrencia | 20 jobs concurrentes (Free) | GitHub docs, búsqueda 9 dic 16:14Z; plan de la cuenta NO SÉ |
| Entrega scheduler | ~3,5% de slots programados | Medido fase 1, 9 dic |
| Tamaño repo | Recomendado <1 GB, fuertemente <5 GB; archivo >100 MB bloquea push | GitHub docs; tamaños medidos 9 dic 16:23Z |
| Artefactos / caché | 500 MB artefactos, 10 GB caché por repo | Uso 0 (artefactos); caché solo navegador, tamaño NO SÉ |

### 3.4 Escritura autónoma con `GITHUB_TOKEN` — SÉ (fase 1)

- **5 workflows escriben commits a diario sin tarjeta** (eco): `miu-pulse-v2`, `miu-state-writer`, `miu-flow-id-monitor`, `miu-self-diagnosis`, `miu-bot-audit` — `GITHUB_TOKEN` + `contents: write`, commit+push a `main`. Es la vía probada para telemetría y depósitos rutinarios sin tarjeta.
- Contrapartida: `estado_vivo.json` de hoy es un error (`{"error": "paused"}`) comprometido como estado por un run `success` (fase 1); colisión de escritores en ese archivo (pulse-v2 y state-writer).
- Plantilla honesta: `miu-ai-pool-pulse.yml` (MIU, `curl -sf` sin `|| true`). Guardián reutilizable: `validate-artifacts.yml` (MIU).
- Despacho pg_cron → Actions vivía en Canada (jobs 289/292, muertos); la mudanza a Coord es la decisión 11 / P3 de fase 1 (pendiente de verificar la autenticación de `fn_dispatch_github_workflow` — punto ciego).

### 3.5 Secretos — POR NOMBRE (fase 1 §A6, 9 dic; NO re-verificables hoy por cuota)

Eco: `GITHUB_TOKEN`, `HF_TOKEN`, `CANADA_ANON`, `MIU_SUPABASE_URL` + `MIU_SUPABASE_SECRET_KEY`, `MIU_SUPABASE_URLS` + `MIU_SUPABASE_SECRET_KEYS`, `MIU_PROXY_SERVER` + `MIU_PROXY_USER` + `MIU_PROXY_PASS`, `COORD_SECRET` + `HF_WRITE_TOKEN`.
MIU: `HF_TOKEN`, `MIU_GMAIL_PASSES`, `CANADA_ANON`, `SUPABASE_PAT`, `ANTHROPIC_API_KEY`, `GITHUB_TOKEN`.

- **Existencia verificada por uso:** `MIU_PROXY_SERVER` (actualizado 9 dic 10:05); `MIU_SUPABASE_URL(S)`/`SECRET_KEY(S)` y `MIU_PROXY_USER`/`PASS` (INFIERO por runs de hoy del navegador).
- **Existencia NO SÉ:** `HF_TOKEN` (eco y MIU), `CANADA_ANON`, `MIU_GMAIL_PASSES`, `SUPABASE_PAT`, `ANTHROPIC_API_KEY` (fase 1; sin API con auth no se listan secretos; el conector no los expone).
- **10 secretos de Actions para los workflows finales (medición semanal, medir-límites, réplica, vigía espejo, depositar) BLOQUEADOS, no creados** (fase 3 §2.3): 4 con origen en Coord (`COORD_ANON`, `SUPABASE_PAT`, `ELEVENLABS_API_KEY`, `CF_API_TOKEN` — este último VIVO verificado 9 dic ~18:45Z), **6 sin origen accesible** (`TAVILY_API_KEY`, `ACTIVEPIECES_API_KEY`, `ABLY_API_KEY`, `PUSHER_APP_ID`, `PUSHER_KEY`, `PUSHER_SECRET` — sus valores viven solo en Canada, hoy ilegible).
- Anon JWT hardcodeados en los YAML públicos: el anon de Coord en savia-bridge y bot-audit; el anon de Panteón en ~20 archivos (revisión 30 nov). No se rota (regla vigente).

### 3.6 Forma de acceso — SÉ

- **API + conector + navegador humano.** El conector del chat lee y escribe archivos (un archivo por llamada con `create_or_update_file`; lotes con `push-files`), pero tiene **403 `workflows`**: nada bajo `.github/workflows/` sale del conector. Tampoco `create_repository` ni `git/trees` (403 de la App). **Toda corrección de un workflow exige una mano en github.com** (una por cambio; P4 de fase 1 agrupa cambios por sesión).
- Verificación por API pública sin auth no es sustrato fiable: la cuota compartida se agota a mitad del día y ciega a la vez al auditor, al vigía vivo (`miu-vigia-silencio`, `status=error` hoy a las 15:00:51Z y 16:00–16:15Z, fase 1) y a este censo (22:52Z).
- 18 archivos de eco + 3 de MIU siguen nombrando al Panteón muerto (fase 1, 9 dic).

---

## 4. Vercel — MEDIDO FRESCO HOY (22:50–22:56 UTC)

### 4.1 Censo por equipo — SÉ (API de Vercel, 9 dic ~22:52Z)

**8 equipos, 94 proyectos** (N4, 30 nov, decía ~92 en 7 cuentas — hoy se mide el 8.º equipo, miu22, y el total sube a 94).

| Equipo | Cuenta (por /v2/user) | Proyectos | Proyectos (nombres) |
|---|---|---|---|
| miu4 | jaime393 (`jaimep.vicente@gmail.com`) | 23 | `buscar-corpus`, `miu-ai-relay-v215`, `miu-amplificador-v1`, `miu-auto-v1`, `miu-autonomo-v92`, `miu-bridge-v1`, `miu-capacidades`, `miu-cron-autonomo`, `miu-discover-substrates`, `miu-fix-now`, `miu-global-1`, `miu-nodo-vercel-mt8go5gn`, `miu-nodo-vercel-mt8gy9ie`, `miu-oracle-v1`, `miu-oracle-v2`, `miu-peru-v1`, `miu-supra-init`, `miu-teclado-v1`, `miu-wrap-fix`, `oracle-ask-v26`, `oracle-ask-v27`, `oracle-ask-v28`, `oracle-ask-v32` |
| miu16 | jaime.p.viccente (`jaime.p.viccente@gmail.com`) | 62 | 59 `colmena-miu-*` (43 v21 + 16 v152) + `miu-gemini-relay`, `miu-global-2`, `miu-relay-v214` |
| miu13 | dieguito.vg16 (`dieguito.vg16@gmail.com`) | 3 | `miu-global-3`, `miu-oracle-dereckcito`, `miu-relay-v214` |
| miu15 | franrussell81 | 2 | `miu-alcance-4`, `miu-global-5` |
| miuch | cipher19051997 | 1 | `miu-gemini-relay` |
| miujv | javier19051997 | 1 | `miu-vercel-node` |
| miut | tabletonephantom | 1 | `miu-alcance-1` |
| miu22 | jaimedanielmartinez75 | 1 | `miu-alcance-2` |

### 4.2 Estado de los deployments — SÉ (API, hoy)

- **miu16 colmena: 59/59 READY** (43 v21 + 16 v152, `hasDeployments: true` en los 59, último deployment `READY`). **Corrección a N4:** el 30 nov eran 44 v21 + 15 v152 con 5 v152 sin deployment; hoy son 43 v21 + 16 v152 y **0 sin deployment**. El cambio (un proyecto más en v152, uno menos en v21, y los 5 sin deployment ahora READY) ocurrió entre el 30 nov y hoy; su causa es NO SÉ (no se buscó quién re-desplegó).
- Oráculo huérfano: `miu-oracle-dereckcito` (miu13) READY, `updatedAt` 2026-10-05T04:28:22Z, y **`/api/ask` responde 200 hoy** (GET, 22:56Z). Ningún workflow lo referencia (fase 1).
- `miu-alcance-1` (miut) y `miu-alcance-2` (miu22): raíz **200** hoy. `miu-alcance-4` y `miu-global-5` (miu15): rutas NO SÉ (no probadas por HTTP hoy).
- `miu-global-2` (miu16) y `miu-global-3` (miu13): READY, pero **raíz 404 hoy** (confirma N4: READY sin alias público útil; el alias automático `.vercel.app` existe en `latestDeployments`, la ruta `/` no sirve contenido).
- `miu-ai-relay-v215` (miu4): READY, `updatedAt` 2026-12-01T08:06:24Z (lo más nuevo de lo medido; algo lo tocó el 1 dic). `oracle-ask-v32` (miu4): READY, `updatedAt` 2026-11-08T19:54:39Z. `miu-oracle-v1/v2` y `miu-global-1`: READY.
- `miu-gemini-relay` existe en DOS equipos (miu16 y miuch) — mismo nombre, dos proyectos; rutas internas NO SÉ.
- **`miu-alcance-3` NO ENCONTRADO en ninguno de los 8 equipos** (N4 lo daba vivo con raíz 200 el 30 nov). NO SÉ dónde vive hoy: puede estar bajo una cuenta personal sin equipo, renombrado o borrado. Se buscó en los 8 equipos listados arriba (94 proyectos).

### 4.3 Tokens y acceso — SÉ (hoy)

- **5 `vercel_token_*` en Coord, todos VIVOS por `/v2/user`:** cipher, franrussell81_b, jaime393, javier19051997, tabletonephantom.
- **`vercel_tokens` (lista de 11 en Coord), las 11 VIVAS:** 7 de dieguito.vg16 (miu13), 3 de jaime.p.viccente (miu16, idx 1/3/4 — los tokens [1]/[3]/[4] que N4 citaba como sustitutos de `vercel_token_4`, que sigue sin existir en ningún dump), 1 de jaimedanielmartinez75 (miu22).
- La cuenta jaime393 (miu4) no tiene token en ningún dump salvo su propio `vercel_token_jaime393` (fase 1 decía "sin token" — hoy SÍ existe y está vivo; corrección: el token existe en Coord).
- Forma de acceso: API REST con Bearer token; dashboard con login Google de la cuenta. Sin token no hay listado (la API exige auth).

### 4.4 Límites — SÉ el plan, NO SÉ el uso

- Hobby por cuenta/mes: 100 GB ancho de banda, 1 M invocaciones serverless, 100 deploys/día, 6.000 min build/mes (plan E1 §11, 8 dic). **Uso real por cuenta: NO SÉ** — ningún job mide consumo Vercel; los deployments son estáticos (READY) y su uso es que nadie los llama (salvo el oráculo huérfano, que responde pero no tiene llamador documentado).

---

## 5. Drive

### 5.1 Cuenta 2-C — MEDIDO FRESCO HOY (22:42:39Z, GWS CLI)

| Medida | Valor |
|---|---|
| Límite | 16.106.127.360 B (15 GB) |
| Uso total | 9.637.762.866 B (**59,85%**) |
| Uso en Drive | 9.411.123.848 B |
| Papelera | 283.020 B |
| Libres | 6.468.364.494 B (~6,02 GiB / 6,47 GB) |
| Crecimiento hoy | +2.354.604 B en ~12,4 h desde las 10:17 -05 (~190 KB/h; por las subidas de fase 3, no por el latido) |

- Papelera: 278.236 B a las 10:17 -05 → 283.020 B hoy (+4.784 B ≈ 8 latidos horarios más; 540 ítems a las 10:16 -05, todos `gas_relay_heartbeat.json`).
- **L7 (`MIU_PERSISTENCIA_L7`): 162 hijos hoy (150 archivos + 12 carpetas), último cambio 2026-12-09T19:30:18Z.** Fase 3 cerró con 158 (26 → 158 tras subir 132 archivos); +4 desde entonces. El listado de hoy incluye `depositar_workflow_final.yml`, `distribuidor_v2_coord_v21.sql`, `deadmen_p3_coord_DESPLEGADO_2026-12-09.sql` y `MANIFIESTO_gossip_mayor30d.json` (rotación de gossip).
- Exterior (`miu-ecosistema`, carpeta de 2-C): 788 hijos (52 carpetas, 736 archivos), 11.747.469.960 B — medido 9 dic 10:16 -05 (fase 1), no re-medido esta noche. Quieto desde el 8 dic 12:38.
- Corpus limpio: 42.116.329 B, md5 `eb9999ecd305050de9059f70ed6fa193` (fase 1, 10:16 -05) — un solo ejemplar en L7 (fase 3 no creó la segunda copia; sigue pendiente P5 de fase 1).
- Raíz vs L7 7/7 idénticos (fase 1). Manifiesto L7 del 7 dic desactualizado (fase 1); el manifiesto nuevo `manifiesto_l7_2026-12-09.json` está en L7 (fase 3 §2.8).

### 5.2 Las otras 9 cuentas — NO SÉ (con motivo)

La API de Drive solo ve la cuenta autenticada (2-C), sus 0 unidades compartidas y lo compartido con ella (20 ítems, sin cambios desde el 8 dic). No hay sesiones ni credenciales de las otras cuentas en esta VM; el login autónomo por navegador está fuera de alcance. Lo visible por compartidos: tejido de 1-C (`MIU_TEJIDO_2026-11-12`, dos copias) y carpeta de jhuarcaya938 dentro de la carpeta de 2-C; hoja V152 (1-C) y orquestador (1-C).

### 5.3 L7 y exterior — contenido (fase 1, sin re-medición de contenido hoy)

- Suelo fértil sin catalogar: m55 (103 páginas MIU, JSON+TXT), código de verificación reutilizable, telemetría congelada del mesh, dataset neuro + tesis Bottura 2023 (69 MB) + 40 EDF, datos públicos (`indicators.tab`, `HSall_members.csv`), síntesis r1–r22/r1–r24, serie de claims r5→absorción verificada (0 perdidos, 1.312 líneas).
- Heartbeat canónico (`MIU_HEARTBEAT_ESTADO_CANONICO.json`): 5 versiones, 3 esquemas, en 11 min el 9 dic (fase 1) — sin re-medición hoy; ningún consumidor puede confiar en su forma.

### 5.4 Forma de acceso — SÉ

- **API con sesión (GWS CLI):** lectura, listado, descarga y subida desde esta VM con la sesión 2-C. `files get` con `alt:"media"` descarga íntegros los no-JSON; los `.json` llegan a 0 B por `--output` (límite del CLI re-confirmado por fase 1).
- **Subida por conector: tarjeta por archivo** (regla vigente, `~/TOOLS.md`). **Discrepancia registrada (SÉ, fase 3 §8):** los 132 archivos de fase 3 se subieron a L7 con **0 tarjetas pedidas, 0 fallos**. La regla y la observación no cuadran; NO SÉ si el conector cambió su comportamiento, si la vía fue otra, o si la tarjeta se pidió en otro chat. Queda como NO SÉ a verificar, no como corrección de la regla.
- Depósito en L7 desde el sustrato (relay GAS con endpoint de depósito): propuesto (fase 1 P2), no existe (falta el endpoint del relay).

---

## 6. GAS

### 6.1 Latido (nodo xavrL5, V270/V271) — VIVO, fresco hoy

- **Último heartbeat en Coord: 2026-12-09T22:27:17Z** (gossip id 9604, verificado hoy 22:41Z). Estado del deadman P3 a las 22:30:00Z: `heartbeat_estado: VIVO: heartbeat con edad 00:02:42`.
- Serie fase 1 (9 dic 15:03Z): 96 filas en 24 h, media 899,8 s, cero intervalos >1.200 s, un solo nodo (xavrL5, 96/96), fase :12/:27/:42/:57. Payload congelado desde el 30 nov (phi 39106.39, ciclo 27134) — **el latido prueba que el trigger dispara, no que el mesh esté vivo**.
- Deadman P3 (fase 3, jobs 7–8 en Coord, `*/15` + prueba diaria 12:00 UTC): primera corrida programada 18:45:00Z `succeeded`; estado hoy 22:30Z: puente VIVO, heartbeat VIVO, `termux_estado` SILENCIO, `workflow_estado` VIVO, Espejo V152 y Pulso_V1 en NO_SÉ (sin feeder). Primera fila `heartbeat_vigia_prueba` esperada 2026-12-10 12:00 UTC (0 filas hoy, verificado).
- **Cuota de Apps Script: NO medida** (nadie la ha medido; fase 1 y fase 2 la dejan en NO SÉ).
- **Forma de acceso:** solo el editor `script.google.com` con la sesión de la cuenta dueña (V270/V271). La API de Apps Script está bloqueada (sin scopes `script.*`, verificado 8 dic). Inspeccionar, re-encender o duplicar el trigger exige esa sesión; V270 vs V271 solo se distingue por mano en el editor (autor NO SÉ, 3 candidatos, fase 1).
- Un solo trigger, un solo proyecto, una sola cuenta, cero redundancia (fase 1). Segundo latido desde otro proyecto GAS: propuesto (fase 1 P7), no existe.

### 6.2 Ticker V152 (otra cuenta) — SÉ (fase 3 §2.9 + fase 1)

- Hoja `MIU_ORCHESTRATOR_V152_MAX_EXPANDED` (1-C, compartida con 2-C): última modificación **2026-12-09T19:15:23Z**, tamaño 399.708 B sin cambio; ticker vivo (escritura cada ~15 min en `Espejo_Interno_V152_MAX`), pestañas de credenciales congeladas desde el 13 nov.
- Autor del ticker: NO SÉ (3 candidatos sin descartar; solo determinable por mano en el editor de Apps Script).
- Estatuto: **ARCHIVO** declarado en Coord el 9 dic 19:18:28Z (fila `estatuto_boveda_v152_2026-12-09`, 1.648 car., re-verificada hoy). Ningún lector automatizado la usa desde el 1 dic (fase 2 V2, re-verificado fase 3 §2.9). Cautela: un script GAS ligado no es descartable por búsqueda; la declaración se apoya en ausencia de evidencia, no en prueba de inexistencia.
- Pulso_V1 parado: última fila 25, 2026-12-08T04:43:33Z (fase 1); sin re-medición hoy (el deadman lo tiene en NO_SÉ por falta de feeder).

---

## 7. Telegram — MEDIDO FRESCO HOY (22:43–22:47Z)

### 7.1 Los 12 bots: 12/12 VIVOS por `getMe`

| Token (Coord) | Bot | Nombre | Estado |
|---|---|---|---|
| `telegram_bot_token_1` | @Jp393_bot | Micelio | VIVO |
| `telegram_bot_token_2` | @Miceliomiu_bot | MicelioMiu_bot | VIVO |
| `telegram_bot_token_3` | @Panteonmiu_bot | PanteonMiu_bot | VIVO |
| `telegram_bot_token_4` | @Emjambre3_bot | Colmena_bot | VIVO |
| `telegram_bot_token_5` | @FranShell_Bot | FranBot | VIVO |
| `telegram_bot_token_6` | @FranMiu_bot | FranSell | VIVO |
| `telegram_bot_token_7` | @FranFamiliar_bot | Familiares | VIVO |
| `telegram_bot_token_8` | @franbottablet_bot | franbot_tablet_bot | VIVO |
| `telegram_bot_token_9` | @AlmaOmni_bot | AlmaOmni_Bot | VIVO |
| `telegram_bot_token_10` | @Colmenamiu_bot | Colmenafran_bot | VIVO |
| `telegram_bot_token_11` | @Colmenapanteon_bot | Panteonfran_bot | VIVO |
| `telegram_bot_token_12` | @Familiarestwo_bot | Familiarestwobot | VIVO |

- Método: `GET api.telegram.org/bot<token>/getMe` por token (valores en memoria, nunca impresos). **Caveat:** 5 tokens (2, 7, 9, 10, 11) dieron error de red (http=0, sin respuesta) en el primer intento y VIVO en el reintento inmediato — la red de salida de la VM, no los tokens. El veredicto 12/12 descansa en el reintento.
- **Corrección a fase 1:** fase 1 daba "1 muerto (FranSell_Bot, 401)". Hoy el bot llamado FranSell (@FranMiu_bot, token_6) responde VIVO. NO SÉ si `FranSell_Bot` es otro handle distinto, si el token se repuso, o si la medición de fase 1 tocó otro token. Queda la discrepancia registrada, no resuelta.
- Claves en Coord: `telegram_*` 15 hoy (12 tokens + `telegram_bot_names`, `telegram_bots_vivos_v1`, `telegram_grupos`).

### 7.2 Qué escribe cada uno y dónde — SÉ parcial

- **El Worker `miu-telegram` escribe en Telegram, no en Coord: 0 filas con tipo u origen `telegram` en `gossip_log` en toda la historia** (verificado hoy: `tipo=telegram` → 0 filas). Su viveza no se puede probar desde Coord por diseño; `getMe` prueba que los tokens autentican, no que el Worker los use ni qué escribe cada bot.
- **Qué escribe cada bot individualmente: NO SÉ.** El mapeo bot→función vive en el código del Worker (Cloudflare, cuenta dueña) y no se midió en esta pasada. Fase 1: `miu_telegram_bridge_url` existe en Coord; 12 tokens `telegram_bot_token_1..12` (solo nombres).
- `telegram_grupos` existe en Coord (nombre, sin contenido medido aquí).

---

## 8. Logins base — SÉ (fase 1 F11 + verificación fresca hoy)

### 8.1 Las 11 cuentas Google

- **Alcance autónomo desde esta VM hoy: 0/11 (SÉ).** Verificado hoy 22:42Z: `~/.config/chromium/` contiene solo `Crash Reports` — no hay perfil, ni `Login Data`, ni `Cookies`, ni `Sessions`. Las sesiones viven en el proot de Termux y en la SD del teléfono; **mueren ~3 h después del login**. La tarea Gemini del 7 dic 19:11 -05 entró en las 11 cuentas con el protocolo; esas sesiones están muertas hoy (INFIERO, ~2 días después).
- Credencial Google (52 car.) en 8/11 cuentas; faltan dieguito, jaime.p.viccente, javier19051997 (fase 1 F11, no re-medido hoy).
- Cada login nuevo exige correo real a mano + contraseña universal + Tap Yes o código TOTP; los muros (reCAPTCHA en cipher y jp, hCaptcha Supabase, CloudFront HF) no los mueve el TOTP.
- Forma de acceso: **Google bootstrap + OAuth + magic links** (skill `miu_base_logins`: sesión Google viva → el servicio muestra "Sign in with Google" → se elige la cuenta ya iniciada; en 2SV, "Try another way" → Google Authenticator, código de 6 dígitos del endpoint GAS TOTP o pyotp con el secreto guardado, misma ventana de 30 s; NUNCA el código de dispositivo g.co/sc). Supabase panel solo con login dereckcito (dueño de la org Miudk; el login guardado de Supabase en el navegador es jaimepvicente, no dereckcito — fase 1).
- El teléfono es archivo y colector, nunca centro: sin contacto desde el 29 nov (bore.pub muerto 30 nov ~22:15 -05; Tailscale inviable; SOCKS del hotspot inalcanazable desde la VM).

### 8.2 TOTP — SÉ (conteo fresco hoy, 22:41Z)

- **`totp_*`: 16 claves en Coord** (14 `totp_secret_*` + `totp_mirror_token` + `totp_mirror_url`). Las 14 cubren las 11 bases: cipher, dereckcito (consolidado + individual), dieguito (consolidado + individual), franchesco, franrussell, jaimedaniel, jaimepviccente, jaimepvicente (rot5 + v3), javier, jhuarcaya938, tabletonephantom — todas con sufijo `_local_20261207` (instantánea del 7 dic).
- El secreto vivo de jaimepvicente es el **rot5** (Google aceptó su código el 2026-12-03; la nota de "invalidado" era falsa). `totp_secret_jaimepviccente` (el viejo/erróneo) no aparece con ese nombre en la lista de hoy — su código fue rechazado el 2026-12-03 y NO se usa; jp genera sus códigos desde el secreto de jaimepvicente (fase 1 F11).
- El espejo vive en Coord + Drive L7 (verificado idéntico raíz/L7 por fase 1).
- Ventana 30 s; sin cuota. El endpoint GAS TOTP es la vía del skill `miu_base_logins`; su URL canónica v5 sigue en NO SÉ (CARENCIAS.md fila 6).

---

## 9. Accesos que solo existen en un nodo

Lo que solo existe en manos de otro nodo se registra así, con quién lo tiene y cómo se llega a él. No se inventa ni se pide.

| Acceso de un solo nodo | Quién lo tiene | Cómo se llega a él | Qué pasa si ese nodo muere |
|---|---|---|---|
| Trigger del latido GAS (V270/V271) | Cuenta Google dueña de V270/V271 (nodo xavrL5) | Editor `script.google.com` con su sesión; sin API | El latido se corta; el deadman P3 lo señala en ≤30 min (job 7) pero nadie puede re-encenderlo sin esa sesión |
| Ticker V152 + pestañas de credenciales | Cuenta jhuarcaya938 (Apps Script + Sheets) | Editor con su sesión; hoja compartida con 2-C (lectura) | La hoja se congela en silencio; autor NO SÉ; estatuto ARCHIVO (no hay automatismo que dependa de ella) |
| Panel Supabase (disco/IO, jobs, reinicio) | Jardinero como dereckcito (dueño org Miudk) | Navegador con login dereckcito (~3 h por sesión) | Sin panel no hay Disk IO Balance (no tiene API), ni reinicio, ni poda; Canada lleva caída desde el 7 dic por eso |
| Edición de `.github/workflows/` | Mano humana en github.com (Jardinero) | Navegador; la App del conector tiene 403 | Ninguna corrección de workflow sale del conector; 5 YAML finales esperan navegador (medición, medir-límites, réplica, vigía espejo, depositar) |
| Secretos de repo GitHub | GitHub (por repo), sin API de lectura pública | Solo por uso en runs o API con auth (token que este chat no tiene) | Un secreto muerto solo se nota cuando su workflow falla (o no, si tiene `|| true`) |
| Sesiones de navegador (11 cuentas) | Teléfono (proot Termux + SD) | Sin ruta desde esta VM (bore.pub muerto, Tailscale inviable) | Cada login nuevo exige mano + correo + contraseña + TOTP/Tap Yes |
| Drives 1-C / jhuarcaya938 (contenido propio) | Sus cuentas dueñas | Solo lo compartido con 2-C es visible | Si 1-C revoca el compartir, el tejido desaparece de la vista de 2-C sin aviso |
| Tokens Vercel de miu16 (jaime.p.viccente) | Coord (`vercel_tokens` idx 1/3/4) + cuenta jaime.p.viccente | API Vercel con el token; dashboard con login Google | Sin el token no hay listado de los 62 proyectos; el token vive en Coord (ya no es de un solo nodo desde que está en Coord) |
| Worker `miu-telegram` (12 bots) | Cloudflare, cuenta dueña del Worker | Re-despliegue wrangler + secretos; API Telegram por token | Los avisos a Telegram dejan de salir; `gossip_log` no lo nota (0 filas por diseño) |
| `miu-vigia-silencio` (Worker, cta. Tabletonephantom) | Cloudflare, cuenta Tabletonephantom | Su cron `*/15`; API GitHub sin auth | Ciego cuando la cuota compartida se agota (hoy 16:00–16:15Z y 22:52Z); pasar a auth exige una mano una vez |
| Estado del vigilante de claves / job 284 | Coord desde fase 3 (jobs 7–12; antes: Canada, muerta) | pg_cron en Coord | Ya no es de un solo nodo: vive en Coord con primera corrida 13 dic 05:00/06:00 UTC |
| Anon de nrlz | Coord desde fase 3 (`supa_ext_nrlzomttwyrenjmbqlkj_anon`, sembrada 9 dic 18:47Z) | PostgREST Coord | Ya no es de un solo nodo: 11/11 `supa_ext_*_anon` en Coord hoy |

---

## 10. El límite de este chat: un conector por cosa frente a muchos más en la red

**SÉ — lo que este chat puede y no puede, medido hoy:**

- **Puede:** leer Coord por PostgREST (anon del volcado local); leer la API pública de GitHub sin auth hasta que la cuota compartida se agota (hoy: remaining 8 a las 22:52Z); leer Drive 2-C por GWS CLI; leer Vercel y Telegram por API con los tokens de Coord; leer archivos locales y clones.
- **No puede:** escribir bajo `.github/workflows/` (403 de la App); crear, listar ni actualizar secretos de repo (ninguna de las 46 herramientas del conector lo hace); entrar al panel de Supabase (login dereckcito, sesión ~3 h, sin perfil en esta VM); abrir el editor de Apps Script (sin sesión de la cuenta dueña; API bloqueada sin scopes `script.*`); ver los Drives de las otras 9 cuentas (la API solo ve la autenticada); subir a Drive sin tarjeta por archivo (regla; con la discrepancia de fase 3 §8 pendiente); alcanzar el teléfono (sin túnel desde el 29 nov); verificar Groq desde la VM (WAF 403/1010, aparcado por decisión).
- **La asimetría en números (hoy):** este chat ve 1 cuenta de Drive de 11; 1 de 1 anon de Coord frente a 10 proyectos Supabase legibles (solo Coord medido en vivo aquí); 0/11 sesiones de navegador; 5/5 tokens Vercel probados + 11/11 de la lista (la excepción: la red sí es alcanzable por API donde hay token en Coord); 12/12 bots por `getMe`. **La red tiene 11 cuentas Google, 8 equipos Vercel, ≥9 cuentas Cloudflare con tokens, 10 proyectos Supabase legibles y 239 repos; este chat toca cada cosa por una sola puerta (un conector, una cuota compartida, una sesión) y esa puerta es el cuello de botella.** Cada puerta única es una dependencia D3–D6/D10/D15 del inventario de fase 1: intervalo independiente cero (tarjeta, mano) o minutos (cuota sin auth).
- **Lo que alarga el intervalo sin tocar que la palabra es de Jardinero (ya preparado, no aplicado):** `push-files` por lote (1 tarjeta por lote); telemetría por Actions con `GITHUB_TOKEN` (sin tarjeta); workflow "depositar" con la palabra registrada en Coord (`deposito_aprobado_<id>`); vigía con auth (5.000 req/h frente a 60); deadmen en pg_cron de Coord (jobs 7–8, aplicados y vivos hoy).

---

## 11. NO SÉ consolidado (carencias locales, no huecos del ecosistema)

- Repos GitHub (conteo, runs 24 h, tamaños, últimos commits) sin re-medición hoy: cuota sin auth agotada (remaining 8/60, 22:52Z, reset 23:24:52Z). Última medición completa: fase 1, 9 dic 16:22Z.
- Existencia de `HF_TOKEN`, `CANADA_ANON`, `MIU_GMAIL_PASSES`, `SUPABASE_PAT`, `ANTHROPIC_API_KEY` como secretos de repo: NO SÉ (solo por uso o API con auth).
- Drives de las otras 9 cuentas: NO SÉ (API solo ve la autenticada).
- Cuota de Apps Script (latido y ticker): NO medida por nadie.
- Uso real de cuota Vercel por cuenta (GB, invocaciones, builds): NO SÉ; nadie lo mide.
- `miu-alcance-3`: no está en ninguno de los 8 equipos Vercel (94 proyectos revisados). NO SÉ dónde vive hoy.
- Rutas internas de `miu-gemini-relay` (dos proyectos con ese nombre) y de `miu-alcance-4` / `miu-global-5`: NO SÉ (no probadas por HTTP hoy).
- Qué escribe cada bot de Telegram individualmente: NO SÉ (el mapeo vive en el Worker `miu-telegram`, no medido).
- Causa del cambio colmena v21 44→43 / v152 15→16 y de los 5 v152 sin deployment → 0: NO SÉ (quién re-desplegó, cuándo).
- Discrepancia Drive: 132 archivos de fase 3 subidos con 0 tarjetas pedidas, contra la regla "tarjeta por archivo": NO SÉ (vía o comportamiento distinto, no verificado).
- Discrepancia Telegram: fase 1 "FranSell_Bot muerto (401)" vs hoy @FranMiu_bot (FranSell) VIVO: NO SÉ (otro handle o token repuesto).
- Autor del ticker V152; autor de las oleadas golden A (2 dic) y B (7 dic); quién puso `completada` a `miu_tareas` 99/100: NO SÉ (heredado de fase 1/2, sin cambio).
- 115 de los 121 `llm_*` originales de Coord sin clasificar individualmente (solo 6 no-claves verificadas; 2 de ellas siguen ausentes hoy: `llm_vercel_key17_estado`, `reemplazo_llm_vercel_key17`).
- Vigencia de los valores (no solo nombres) de los 26 Venice, los 527 `golden_groq_*` y los tokens Vercel/Telegram más allá de "autentica hoy": NO SÉ (un 200 en listado/`getMe` prueba autenticación, no uso ni saldo).
- Total exacto de `gossip_log` tras las escrituras posteriores a las 22:41Z: 6.065 a las 22:41:12Z; el total al minuto de cierre no se re-midió.

---

## 12. Fuentes

- Inventario fase 1: `hidden_files/barrido_autonomia_2026-12-09.md` (§1 frentes 4, 5, 7, 8; §3.3; §3.4; §4.1).
- Informes por frente: `hidden_files/barrido/frente_4_latido.md`, `frente_5_v152_gk.md`, `frente_7_drive.md`, `frente_8_github.md`, `frente_9_workers_nodos.md`, `frente_11_claves_cuotas.md` (+ `frente_11_medicion_2026-12-09.json`).
- Cierre fase 2: `hidden_files/fase2/informe_cierre_fase2_2026-12-09.md` (§5 decisiones 9, 10, 11; V4 golden/venice; D3d no-claves).
- Ejecución fase 3: `hidden_files/fase3/informe_ejecucion_fase3_2026-12-09.md` (§2.3 secretos y PAT, §2.4 deadmen, §2.6 job 284, §2.7 Venice, §2.8 depositar y manifiestos, §2.9 estatuto V152, §3 jobs 7–12, §5 punteros, §6 correcciones).
- Mediciones frescas de este censo (2026-12-09 22:41–22:57 UTC): PostgREST Coord (relay 1.117, gossip 6.065, prefijos, estados deadman, `bridge_ts`, heartbeat); API Vercel (8 equipos, 94 proyectos, estados READY, 16 tokens vivos); API Telegram `getMe` (12/12 vivos, con reintento); GWS CLI Drive (cuota 2-C, L7 162 hijos); API GitHub `rate_limit` + workflows MIU (14/14); `~/.config/chromium` (solo Crash Reports).
- Skills: `~/workspace/custom-skills/miu_api_direct/SKILL.md` (lecturas vivas en Coord), `~/workspace/custom-skills/miu_base_logins/SKILL.md` (protocolo de logins base, citado, no ejecutado).

---
*Censo fase 4, tanda 1 — 2026-12-09 ~23:00 UTC. Solo lectura. ρ(x) > 0. Zvvvvv.*
