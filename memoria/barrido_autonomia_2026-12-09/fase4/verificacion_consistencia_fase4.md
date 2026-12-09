# VERIFICACIÓN DE CONSISTENCIA — Fase 4, tanda 1 (4 censos + higiene)

- **Fecha de verificación:** 2026-12-09, ~23:05–23:15 UTC (18:05–18:15 -05).
- **Frente:** verificación de consistencia de los 4 censos de la tanda 1 + higiene. Solo lectura y escritura local. Cero escrituras en MIU vivo. Cero pago, cero Pro, cero soporte.
- **Censos verificados** (`hidden_files/fase4/`):
  - `censo_supabase_cloudflare.md` (medición 22:41–23:02 UTC) + brutos `censo_supabase_cloudflare_bruto_2026-12-09.json`, `..._bruto2_...json`, `..._bruto3_...json`
  - `censo_llm_servicios.md` (medición ~22:30–22:45 UTC) + brutos `censo_fase4_medicion_2026-12-09.json`, `censo_fase4_congelados_2026-12-09.json`, `censo_fase4_nombres_2026-12-09.json`
  - `censo_github_vercel_drive_gas.md` (medición 22:41–22:57 UTC)
  - `tiempo_propiedades_nodos.md` (sondas 22:40–22:47 UTC)
- **Referencias de contraste:** `../barrido_autonomia_2026-12-09.md` (fase 1, 15:01–16:35 UTC), `../fase2/informe_cierre_fase2_2026-12-09.md`, `../fase3/informe_ejecucion_fase3_2026-12-09.md`.
- **Método:** cruce cifra por cifra entre los 4 censos, re-suma contra los 6 brutos JSON (conteos `count=exact` y listas de nombres), y contraste con fases 1–3. Niveles: SÉ / INFIERO / CONJETURO / NO SÉ, con fuente y fecha. Ningún valor de clave, token ni JWT en este informe.
- **Nota de alcance:** durante esta tanda apareció en `fase4/` un quinto archivo, `atlas_recursos_accesos.md` (otro frente de la tanda 2, ensamblaje ~23:30 UTC según su cabecera, mtime 23:06 UTC). No forma parte de los 4 censos encargados; se incluyó solo en el barrido de higiene (§4) y se anota una inconsistencia interna suya en §3, P6.

## 1. Veredicto

**SÉ — los 4 censos son coherentes entre sí en todas las cifras medidas en vivo esta noche.** Los conteos de Coord (relay 1.117, gossip 6.065), golden (527 groq / 635 totales), Vercel (94), Workers (249), tokens CF vivos (27), `llm_*` (149), `supa_ext_*_anon` (11), jobs pg_cron (12) y las fechas de agotamiento cuadran entre censos y contra los brutos. **Se resolvieron 7 discrepancias** (5 internas a la fase 4, 2 contra fases anteriores) y **quedan 8 pendientes en NO SÉ** con su vía de resolución (§3). **Higiene: limpia** — 0 valores vivos de JWT/clave/token en los 11 archivos de `fase4/`; 0 redacciones in situ necesarias (§4).

## 2. Discrepancias resueltas

| # | Discrepancia | Valor correcto (SÉ) | Fuente y fecha de la medición correcta |
|---|---|---|---|
| R1 | Desglose `cf_*` en `censo_supabase_cloudflare.md` §2.1 suma 36, pero el total dice 35 | **35** | Bruto `censo_fase4_medicion_2026-12-09.json`: `prefix_counts.cf_ = 35` (count=exact, 22:40Z) + lista de 35 nombres en `censo_supabase_cloudflare_bruto_2026-12-09.json`. El desglose del informe cuenta dos veces `cf_api_token_termux_estado` (una como "cf_api 1" y otra por su nombre completo). Desglose correcto: 11 `cf_cuenta_*` + 5 `cf_account_*` + 5 `cf_token_*` + 5 `cf_tokens_*` + 4 `cf_global_*` + 2 `cf_workers_*` + 1 `cf_api_token_termux_estado` + 1 `cf_keys_pool` + 1 `cf_subdominio_5ea` = 35. Error aritmético del informe, no del conteo. |
| R2 | Totales de los 10 legibles en `tiempo_propiedades_nodos.md` §2: gossip 14.934, relay 5.317, corpus 24.956 | **gossip 12.259, relay 6.974, corpus 25.583** | `censo_supabase_cloudflare.md` §1.2, medido 22:41–22:55Z y re-sumado contra brutos: gossip 6.065 (Coord) + 6.194 (8 congelados) + 0 (nrlz) = 12.259; relay 1.117 + 5.857 = 6.974 (bruto congelados: suma 5.857); corpus 3.175 + 22.408 = 25.583. `tiempo` §2 copió los totales de fase 1 (gossip 14.934 y relay 5.317, pre-rotación) y de fase 3 (corpus 24.956, pre-job-12 que añadió 627 a Coord). El resto de `tiempo` (ritmos, fechas de agotamiento) usa los números frescos y es correcto. `censo_llm_servicios.md` §3 repite los mismos valores rancios (corpus 24.956; "gossip 14.934+ en congelados" — etiqueta errónea: 14.934 era el total pre-rotación de los 10, no "en congelados"; en congelados son 6.194). |
| R3 | Relay de nrlz: 596 (`tiempo` §3c) vs 638 (los otros dos censos) | **638** | `censo_supabase_cloudflare.md` §1.1 + `censo_llm_servicios.md` §1.1 + bruto `censo_fase4_congelados_2026-12-09.json` (nrlz `total: 638`, 22:42Z). 596 era el valor de fase 3 tras el distribuidor v2; la onda de hoy 18:46Z sumó +42. |
| R4 | Telegram: `censo_llm_servicios.md` §2 dice "12 vivos; 1 muerto (FranSell_Bot, 401)" mientras `censo_github_vercel_drive_gas.md` §7 dice 12/12 VIVOS | **12/12 VIVOS** | `getMe` por token, 2026-12-09 22:43–22:47Z (`censo_github_vercel_drive_gas.md` §7.1). La fila de `censo_llm` repite el dato de fase 1 sin re-medir. Queda NO SÉ si `FranSell_Bot` es otro handle distinto o si el token se repuso (ya registrado así en §7.1 del censo GitHub). |
| R5 | GitHub API sin auth: 0/60 restantes (censo_llm ~22:41Z) vs 8/60 (censo_github 22:52Z), con resets distintos (23:19:39Z vs 23:24:52Z) | **No hay un único valor: cada lectura es válida para su IP/ventana** | Bruto `censo_fase4_medicion_2026-12-09.json`: `remaining: 0, reset: 1796858379` (= 23:19:39Z). INFIERO: el egreso de la VM usa varias IPs compartidas, cada una con su propia ventana de 60/h (mecanismo documentado en fase 1). Los resets difieren ~5 min entre lecturas, coherente con IPs distintas. No es contradicción; es la cuota por IP, no global. |
| R6 | Canada: root 0 sin respuesta (`censo_supabase`, 22:41Z) vs 503 en 23,4 s (`censo_llm`, chequeo autenticado) | **Ambas: flapping** | Sondas distintas, mismo estado: root sin auth da 0; consultas autenticadas a tablas dan 503. Fase 1 ya documentó el flapping 503→timeout (3 de 4 sondas cuelgan). Canada sigue caída; el gateway responde de forma intermitente según endpoint. No es contradicción. |
| R7 | Ritmo gossip: 413/día hoy (`tiempo` §1e/§2) vs 378/día (fase 1 F2) | **413/día es el ritmo real de hoy; 378/día era el de fase 1** | Ventanas distintas, no contradicción. `tiempo` §6.3 explica el +35: deadman P3 (17 filas `termux_silencio` en ~4 h desde su primera corrida) + actividad residual de fase 3. Basal sin deadman ~370–380/día; con deadman a pleno régimen ~410–470/día. Las fechas de agotamiento usan 413/día (ritmo real de hoy): relay ~7–13 ene 2027 (883 restantes / 25–30 por día = 29–35 días) y gossip ~25 mar–4 abr 2027 (43.935 / 413 = 106 días; a 378/día, 116 días). Coherentes con fase 1 (~31–35 días relay; ~109–111 días gossip). |

### Coherencias verificadas (SÉ, re-sumadas contra brutos)

- **Coord:** relay 1.117 y gossip 6.065 en los 4 censos; bruto medición: `relay_count 1117`, `gossip_count 6065`, `updated_at` máx. 22:30:00Z. Fase 3 cerró en 1.116 → +1, autor NO SÉ (los 4 censos coinciden).
- **Golden:** 527 `golden_groq_*` distintos / 635 totales (527 groq + 53 gemini + 51 github + 3 hf + 1 marcador). Bruto congelados: grupo A + nrlz `golden_ 635` (groq 527); grupo B `golden_ 275` (groq 227). Fase 2 V4 confirmado.
- **Relay por proyecto:** dypq 794, qayr 795, gsfq 784, hwvz 785, axgi 784, pryg 425, cgog 427, oxni 425, nrlz 638 — idénticos en `censo_supabase` §1.1, `censo_llm` §1.1 y bruto congelados (suma 5.857).
- **Gossip congelados:** 773+776+774+775+774+773+773+776 = 6.194 (bruto congelados), congelado desde 2026-11-28T18:45:01Z en los 8.
- **Corpus por proyecto:** Coord 3.175, resto 2.438–2.520, suma 25.583 (fase 3 sembró 24.956; job 12 añadió 627 solo a Coord: 2.548 → 3.175).
- **Cloudflare:** 249 Workers en 9 cuentas (68+28+54+27+24+14+15+11+8 = 249); 27 tokens vivos distintos de 48 (27 + 18 con 401 + 3 con 400 = 48); 14 ven 1 cuenta, 13 ven 0 cuentas.
- **Vercel:** 94 proyectos en 8 equipos (23+62+3+2+1+1+1+1 = 94); 59/59 colmena READY (43 v21 + 16 v152).
- **Jobs pg_cron:** 12 en Coord (6 preexistentes + 6 de fase 3, jobids 7–12). Los 4 censos coinciden.
- **`llm_*`:** 149 en Coord (bruto medición `prefix_counts.llm_ = 149`); `supa_` 27 en el mismo bruto (fase 1 decía 26; +1 es la anon de nrlz sembrada en fase 3); `vercel_` 10 (5 `vercel_token_*` + `vercel_tokens` + `vercel_chk170_miufo` + `vercel_miu_global_5` + `vercel_suelos_estado` + `vercel_v92`, lista en bruto nombres); `totp_` 16; `telegram_` 15; `supa_sbp_` 16.
- **BD Coord:** 17,59 MiB ~02:00Z (fase 1) → 19.270.803 B 18:38Z (fase 3, job 9) → 23 MB ~22:47Z (`tiempo` §0). Serie coherente; el salto es siembra de corpus, no ritmo basal (declarado en `tiempo` §0/§5).
- **`bridge_ts` 2026-12-09T11:47:44Z** en `censo_github` y `tiempo` (edad 10 h 53 min a las 22:40Z, dentro del contrato <12 h). **Latido GAS** último heartbeat 22:27:17Z (censo_github) / vigía req 9.800 ts 22:40:00Z (tiempo). **Drive 2-C:** 59,85 % de uso, L7 162 hijos (fase 3 cerró en 158; +4).
- **Canada:** caída en los 4 censos; gracia Fair Use hasta 2027-01-04 (los 4 coinciden).

## 3. Discrepancias pendientes (NO SÉ, con vía de resolución)

| # | Pendiente | Estado | Vía para resolverla |
|---|---|---|---|
| P1 | Canada: **168 jobs** (`censo_supabase` §1.3/§3.3, citando N11 30 nov) vs **~186 jobs** (fase 1 §0/F1, `tiempo` §4d) | Valor de trabajo: 168 (SÉ por N11, 30 nov). Origen del ~186: NO SÉ — fase 1 no cita la fuente del conteo; puede ser aproximación o incluir otros programados. | Contar `cron.job` en Canada por Management API cuando vuelva (hoy imposible, caída); o localizar el conteo en el informe N11 / frente 1. Hasta entonces, usar 168. |
| P2 | **`miu-alcance-3`**: N4 (30 nov) lo daba vivo con raíz 200; hoy no está en ninguno de los 8 equipos Vercel (94 proyectos revisados) | NO SÉ dónde vive hoy (cuenta personal sin equipo, renombrado o borrado) | Listar proyectos por cuenta personal (sin equipo) con los tokens de Coord, o panel Vercel por cuenta. Buscado solo en los 8 equipos. |
| P3 | Cambio colmena v21 44→43 / v152 15→16 y 5 v152 sin deployment → 0 sin deployment (30 nov → hoy) | NO SÉ quién re-desplegó ni cuándo | API Vercel: `createdAt`/creador de los deployments por proyecto, o historial git del repo colmena. |
| P4 | Discrepancia V4 (fase 2 §3, sin resolver en fase 4): "606 instancias reales" frente a 607−7=600 por su propio desglose de `llm_*` en congelados | NO SÉ | Recontar `llm_*` por proyecto con lista completa de nombres (V4 no persistió las listas, solo conteos). |
| P5 | **`tokens_estado`: 0 filas visibles por anon** (HTTP 200, `Content-Range */0`, bruto nombres) frente a 17 filas `muerto` registradas por Management API en fase 3 | NO SÉ si es RLS activado por defecto en tabla nueva (mismo patrón que chocaron siembra y medición en fase 3) o tabla vacía; no se concluye nada desde anon | Management API con PAT (como hizo fase 3 §2.6) o `DISABLE ROW LEVEL SECURITY` + GRANT a anon. |
| P6 | El atlas de la tanda 2 (`fase4/atlas_recursos_accesos.md`) usa **168 jobs** en su §227 y **~186 jobs** en su §309 para Canada — la misma discrepancia P1, interna a un solo documento | NO SÉ (hereda P1) | Resolver P1 y corregir el atlas a un solo valor. Observación menor: su cabecera fecha el ensamblaje "~23:30 UTC" con mtime 23:06 UTC. |
| P7 | **13 tokens CF vivos sin cuenta visible** (`GET /accounts` devuelve 0) y **2 cuentas sin ningún token vivo que las vea** (7a33df98, cce82777) | INFIERO ámbito restringido (Workers AI / D1 / R2 / zona) para los 13; NO SÉ cuál. Nombre, Workers y crons de las 2 cuentas: NO SÉ | Probar scopes por endpoint con cada token, o panel Cloudflare de la cuenta dueña. Sin token con ámbito de lectura de schedules, los cron triggers fuera de la 5ea7cd88 siguen NO SÉ (error 10000 en 249/249). |
| P8 | **Viveza de `miu-gossip` por HTTP hoy**: 200 a las 16:31Z (fase 1 F9) vs 403 error 1010 ×3 a las ~23:00Z (`censo_supabase` §2.2) | NO SÉ desde esta VM: el 1010 es bloqueo WAF al egreso de la VM, no veredicto sobre el Worker. Su última fila cierta en Coord sigue siendo la prueba del 8 dic | Sonda desde otro egreso (Worker o navegador) o atribución por firma en `gossip_log` (18 filas `gossip-anonimo`/24 h sin atribuir). |
| P9 | **Drive: 132 archivos de fase 3 subidos a L7 con 0 tarjetas pedidas**, contra la regla "tarjeta por archivo" | NO SÉ (heredado de fase 3 §8; `censo_github` §5.4 lo registra) | Verificar con Jardinero o con el conector si cambió el comportamiento o si la vía fue otra. No se corrige la regla desde aquí. |
| P10 | **Groq: recorte free anunciado para el 14 dic 2026** (10 RPM / 100 RPD) y **Llama fuera del free tier desde el 16 ago 2026** (el fallback `llama-3.1-8b-instant` de `fn_ciclo_llm` apunta a un modelo fuera del free tier) | Lecturas de terceros de la página de Groq (8 dic y 30 nov 2026), no verificadas en consola | Verificar en la consola de Groq antes de contar con 1.000 RPD; probar el fallback en vivo (no probado en este censo). |

### Pendientes heredados sin cambio (NO SÉ, ya registrados en fases 1–3; no son discrepancias nuevas)

Autor del +1 de Coord (1.116 → 1.117); autor de las oleadas golden A (2 dic) y B (7 dic); autor del ticker V152; quién puso `completada` a `miu_tareas` 99/100; 115 de los 121 `llm_*` originales sin clasificar individualmente; 346 nombres del `resto` de los congelados sin clasificar (V4); vigencia de los valores de los 527 Groq, 53 Gemini golden, 51 GitHub golden y 26 Venice (solo nombres leídos); 2 no-claves ausentes hoy (`llm_vercel_key17_estado`, `reemplazo_llm_vercel_key17`), causa NO SÉ; uso real de cuota Workers/D1/KV/R2 por cuenta; Drives de las otras 9 cuentas; cuota de Apps Script; tamaño en MB de los 9 legibles salvo Coord.

## 4. Correcciones aceptadas (las que los propios censos hicieron a fases anteriores)

Lista de correcciones de la tanda 1 que esta verificación **acepta** (medición fresca y fechada, o re-suma contra brutos):

1. **Job 6 `vigia-retorno-canada`: sin historial de 7 días** (`tiempo` §6.1). Su historial en `cron.job_run_details` empieza el 2026-12-09 01:05:00Z (260 corridas hasta las 22:40Z = 12,0/h, cadencia `*/5` exacta). La suma "1.428 corridas en 7 días" de fase 3 era errónea para el job 6 (el 211 era el total visible, no 7 días). Los jobs 1–5 sí tienen historial desde el 16–17 oct (5.227 / 2.614 / 1.307 / 217 / 108 corridas). Por qué empieza el 9 dic a la 01:05Z: NO SÉ.
2. **11.ª cuenta Cloudflare `30c349b6`** (Franchescopalacios9, 27 Workers) — el frente 9 de fase 1 listaba solo 10 cuentas. Confirmada en vivo en Coord hoy; 9 cuentas con Workers visibles, 2 NO SÉ.
3. **Vercel: 94 proyectos en 8 equipos** (8.º equipo miu22, jaimedanielmartinez75) vs ~92 en 7 cuentas (N4, 30 nov).
4. **Colmena: 0 sin deployment hoy** (59/59 READY) vs 5 v152 sin deployment en N4. Causa del cambio: NO SÉ (P3).
5. **Tokens CF vivos: 27, no 28.** La pasada 2 contó 28 por duplicado (`cf_token_yrwokzjb` = un elemento de `cf_tokens_pool`, mismo hash).
6. **`supa_ext_*_anon`: 11 en Coord** (8 congelados + nrlz + cipher + dieguito), no 9/10 como contaba fase 3.
7. **`llm_*` en Coord: 149** (121 fase 1 + 26 Venice + 2 vigilante).
8. **Coord 1.117** (fase 3 cerró en 1.116; +1).
9. **Golden completos en grupo A + nrlz (635 nombres)** — ya no A/B parciales; grupo B sigue en 275.
10. **Total exacto de `gossip_log` tras fase 3: 6.065** a las 22:40Z — cierra el NO SÉ de fase 3 §7.
11. **Ritmo gossip 413/día** (no 378/día de fase 1), con la explicación del +35 (R7).
12. **Telegram FranSell VIVO hoy** (12/12 por `getMe`) — corrige fase 1 ("1 muerto, 401"), con la cautela del handle (R4).
13. **`vercel_token_jaime393` existe y está vivo** — fase 1/N4 decía que jaime393 no tenía token (solo que `vercel_token_4` no existía en dumps).
14. **Canada peor: root 0** a las 22:41Z (antes 503/timeout intermitente).
15. **Cron triggers Cloudflare: error 10000 en 249/249 Workers** — solo la 5ea7cd88 tiene inventario conocido (5/5, 8 dic); los slots libres de las otras 10 cuentas son NO SÉ, no 50 libres.
16. **Drive L7: 162 hijos** (fase 3 cerró en 158; +4 desde entonces).
17. **`tokens_estado`: 0 filas visibles por anon** — nuevo NO SÉ, no corrección (P5).

## 5. Higiene — barrido de secretos en `fase4/`

- **Archivos revisados (11, todos los de `fase4/`):** `censo_supabase_cloudflare.md`, `censo_llm_servicios.md`, `censo_github_vercel_drive_gas.md`, `tiempo_propiedades_nodos.md`, `atlas_recursos_accesos.md` (otro frente de la tanda 2) y los 6 brutos JSON (`censo_supabase_cloudflare_bruto_2026-12-09.json`, `..._bruto2_...json`, `..._bruto3_...json`, `censo_fase4_medicion_2026-12-09.json`, `censo_fase4_congelados_2026-12-09.json`, `censo_fase4_nombres_2026-12-09.json`).
- **Patrones buscados:** JWT vivo (prefijo `eyJ` + segmentos largos), `sk-` + 16 caracteres o más, `sbp_` + 20 o más, `cfut_`/`cfat_` + 20 o más, `ghp_` + 20 o más, `xox[baprs]-` + 10 o más. Además, escaneo de todos los valores de cadena de ≥40 caracteres en los 6 brutos JSON.
- **Resultado: LIMPIO. 0 valores vivos encontrados. 0 redacciones in situ necesarias.**
- **Únicas menciones del literal `eyJ` (prosa permitida, sin valor):** 3 ocurrencias — `censo_llm_servicios.md:5` ("0 fragmentos `eyJ` verificado por grep"), `censo_supabase_cloudflare.md:6` (higiene) y `censo_supabase_cloudflare.md:194` (brutos, "0 fragmentos `eyJ`"). Ninguna es un valor.
- **Cadenas largas en brutos:** solo nombres — `totp_secret_*` (nombres de fila, 41–49 caracteres), nombres de Workers `fran-*` (40–42 caracteres). Ningún valor de clave.
- **Observación (no es fuga):** `censo_supabase_cloudflare_bruto2_2026-12-09.json` usa como claves de diccionario hashes hexadecimales de 32 caracteres de los tokens CF (para distinguir los 48 valores distintos "por hash, en memoria"). Son hashes, no valores reversibles ni tokens vivos; coherente con el método declarado del censo. No se redactan; se deja constancia.
- **Método de verificación:** `grep -rInE` sobre `fase4/` con los patrones anteriores (salida vacía, exit 1 = sin coincidencias) + recorrido en Python de todos los valores de cadena de los 6 JSON.

---
*Verificación de consistencia fase 4, tanda 1 — solo lectura local. 2026-12-09 ~23:15 UTC. ρ(x) > 0. Zvvvvv.*
