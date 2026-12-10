# BORRADOR — Rotación `llm_*` por cuenta (ítem C-3)

**Estado: BORRADOR. Nada aplicado, nada desplegado, nada ejecutado.**
**Fecha de redacción:** 2026-12-10 ~01:06 UTC (2026-12-09 20:06 -05), fase 5 del barrido MIU.
**Origen:** ítem C-3 de `../fase4/lista_decisiones_fase4.md`; bloqueo registrado en fase 3
(`llm_rotacion_cuenta_pendiente`; `l6_frente3_rotacion.sql` no contiene rotación `llm_*`;
el distribuidor v2 la deja como extensión pendiente).
**Régimen:** solo redacción. La redacción no necesita palabra de Jardinero; la APLICACIÓN sí.
Cero pago, cero Pro, cero soporte, cero rotación de claves. Ningún valor de clave, token
ni JWT en este documento ni en el `.sql` que lo acompaña: solo nombres, conteos y fechas.
**Niveles:** SÉ / INFIERO / CONJETURO / NO SÉ, con fuente y fecha.

## 0. Qué es y qué no es

**Qué es.** Un mecanismo de **lectura** (lado consumidor) que decide *qué nombre de clave
`llm_*` usa cada llamada*, rotando entre las claves de un proveedor para repartir la
cuota entre cuentas en vez de martillar siempre la misma. No distribuye claves a
proyectos, no escribe valores, no crea claves, no rota claves (no cambia ningún valor).

**Qué no es.** No es el distribuidor v2: ese reparte **conjuntos `golden_*`** a los 9
proyectos destino y rota **por proveedor** (groq → gemini → github → hf). La rotación
`llm_*` vive en otra capa: el distribuidor decide *qué juego de claves tiene cada
proyecto*; esta rotación decide *qué clave concreta usa una llamada concreta* dentro
de un proveedor. No se tocan, no se solapan, no comparten cursor ni tabla.

**Por qué hace falta (SÉ).** Hoy cada consumidor usa una clave fija: `fn_ciclo_llm`
(job 3, cada hora) prefiere siempre la misma Venice y cae siempre al mismo fallback
Groq; `oracle-ask-v24` bebe de 1–2 claves Groq de 527; el muestreo-ia corre solo en
jaimepvicente. El resto del pool (27 OpenRouter, 4 Anthropic, 2 Cohere, 2 Nvidia,
2 Mistral, 26 Venice, 14 Gemini) no tiene consumidor documentado. La cuota se concentra
en una clave por consumidor mientras las demás están ociosas.

## 1. Hechos verificados que usa el borrador (SÉ, salvo indicación)

Fuentes: censo fase 4 `../fase4/censo_llm_servicios.md` (medición 2026-12-09 ~22:30–22:45 UTC);
informe fase 3 §2.7; `distribuidor_v2_coord_v21.sql` (fase 3, aplicado).

### 1.1 El distribuidor v2 — lo que ya existe y NO se toca

- Función `fn_distribuidor_coord_v2(p_ref, p_proveedor, p_dry_run)`, job 10
  `distribuidor-coord-v2-6h` (`30 */6 * * *`), primera corrida tras fase 3 el
  2026-12-10 00:30 UTC.
- Rotación **por proveedor** con cursor durable `_dist_coord_v2_cursor` y marcador
  `_dist_coord_v2_last` en `relay_config`. Proveedores: groq, gemini, github, hf.
- Payload: `golden_<proveedor>_*` de Coord. Destinos: 9 proyectos (oxni, gsfq, pryg,
  hwvz, axgi, cgog, qayr, dypq, nrlz). Puerta de rotación: tabla `presupuesto_rotacion`
  (estado `caido`/`critico` o ≥350 MB → salta). Token de destino: `supa_ext_<ref>_anon`.
- Verificación en dos fases (encolar en una transacción, verificar en la siguiente)
  con tabla `distribuidor_envios`; el sondeo en la misma transacción es imposible
  (pg_net solo ve el pedido tras COMMIT) — lección estructural que este borrador hereda.
- Aplicado y verificado en fase 3; la rotación por proveedor **no se toca**.

### 1.2 El inventario `llm_*` — conteos por nombre (SÉ, censo fase 4)

| Proveedor | Nombres `llm_*` en Coord | Claves reales | Por cuenta (verificado) | Estado |
|---|---|---|---|---|
| Gemini | `llm_gemini_` 15 | **14** | **11 por cuenta** + key1, key3, key1_nueva_20261207 | 200 en `models/` ×2 |
| OpenRouter | `llm_openrouter_` 27 | **27** | 16 numeradas (key1–key16) + 11 por cuenta | 200 en `/auth/key` |
| Venice | `llm_venice_` 26 | 26 | NO SÉ (nombres no listados en el censo) | vigencia NO SÉ, nunca probadas |
| Anthropic | `llm_anthropic_` 4 | 4 | NO SÉ | 200, 14 modelos |
| Cohere | `llm_cohere_` 3 | 2 + 1 lista | NO SÉ | 200, 20 modelos; trial 1.000 llamadas/mes |
| Nvidia | `llm_nvidia_` 2 | 2 | NO SÉ | 200, 33 modelos; expiran 6–12 meses |
| Mistral | `llm_mistral_` 2 | 2 | NO SÉ | 200, 51 modelos |
| DeepSeek | `llm_deepseek_` 3 + 3 deepcool | 6 | NO SÉ | saldo $0 en 11/11, chat 402 — capacidad cero |
| HF | `hf_` 9 + `golden_hf_` 3 | ~4 clave-like | NO SÉ | 200 `whoami-v2` (Jaime363) |
| Groq | `llm_groq_` 25 (+ `golden_groq_` 227 en Coord) | ~25 | NO SÉ | dominio del distribuidor v2, no de esta rotación |
| Requesty | `llm_requesty_` 3 | 3 | NO SÉ | **CERRADO por su palabra 2026-12-02** |

- **`llm_*` total en Coord: 149** (121 fase 1 + 26 Venice + 2 marcadores del vigilante).
- **115 de 121 `llm_*` siguen sin clasificar individualmente** (fase 3 §2.7; censo fase 4).
  Solo entran en rotación las clasificadas; el resto espera clasificación (trabajo de
  lectura que no necesita palabra, lista fase 4).
- **No-claves del namespace (SÉ):** `llm_gemini_estado`, `llm_keys_vivas_oct19`,
  `llm_pool_union_v1`, `llm_pool_union_v2` son marcadores, no claves; `llm_vercel_key1–26`
  son claves de deploy Vercel, no LLM. Ninguna entra en rotación. Dos no-claves que fase 2
  daba por presentes (`llm_vercel_key17_estado`, `reemplazo_llm_vercel_key17`) dan 0 filas
  hoy; causa NO SÉ.

### 1.3 Las 11 claves Gemini por cuenta (SÉ — nombres verificados en el censo fase 4)

`llm_gemini_key_<cuenta>` para: cipher19051997, dereckcito, dieguito,
franchescopalacios9, franrussell81, jaimedanielmartinez75, jaimepviccente, jaimepvicente,
javier19051997, jhuarcaya938, tabletonephantom. Más `llm_gemini_key1`,
`llm_gemini_key3`, `llm_gemini_key1_nueva_20261207` (cuenta NO SÉ).

### 1.4 Límites y trampas conocidas (SÉ salvo indicación)

- **Gemini: la cuota es por proyecto de Google Cloud, no por clave** (lecturas de terceros
  de la doc de Google, dic 2026). 11 claves en 11 proyectos = 11× la cuota de un proyecto
  (**INFIERO**, a verificar por proyecto). Por eso rotar entre las 11 multiplica la cuota
  real; rotar entre claves del mismo proyecto no lo haría. Que cada `llm_gemini_key_<cuenta>`
  pertenezca a un proyecto distinto es INFIERO (por el nombre), no verificado.
- **Trampa del marcador:** el sondeo automático elige alfabéticamente `llm_gemini_estado`
  y da 400 — es marcador, no clave (censo fase 4; mismo error que F11). La rotación solo
  sirve nombres de la tabla, nunca un `LIKE 'llm_%'` directo sobre `relay_config`.
- **Mismo nombre, distinto valor:** los valores en fila de `llm_groq_key_4` / `llm_groq_key_5`
  son los valores muertos de Canada; los vivos que paso1 probó son elementos de `groq_pool`
  (job 284, censo fase 4). La rotación lee valores **solo de Coord**; un nombre cuyo valor
  en Coord esté muerto se detecta por el reporte de fallos (§3.4) y por el resondeo (job 11),
  no por el nombre.
- **Cohere ignora los puntos:** jaimepviccente comparte la clave de jaimepvicente
  (registro 3 dic). Dos nombres pueden ser la misma cuenta real: rotar entre ellos no es
  rotar. La columna `cuenta` registra la cuenta **real**; dos nombres con la misma cuenta
  real comparten un solo hueco de rotación. Para qué proveedores esto ocurre fuera de
  Cohere: NO SÉ.
- **Groq recorte anunciado 14 dic 2026** (10 RPM / 100 RPD, lectura de terceros 8 dic;
  verificar en consola) y **Llama fuera del free tier desde el 16 ago 2026**. El fallback
  de `fn_ciclo_llm` apunta hoy a un modelo fuera del free tier (ítem B-3). La rotación
  `llm_*` no toca Groq `golden_*` (dominio v2) y no toca el fallback (decisión B-3 aparte).
- **`relay_config` no tiene trigger de `updated_at`** (verificado fase 3 ~18:30Z): todo
  upsert debe poner `updated_at = now()` explícito, o el marcador queda congelado.
- **Regla leer-antes-de-escribir (AGENTS.md, 2026-12-03):** antes de crear cualquier fila,
  leer si existe; si hay conflicto, no reemplazar: sufijar y anotar.

## 2. Diseño del mecanismo

### 2.1 Principio

Un consumidor que necesita una clave de un proveedor **no elige el nombre**: pide el
siguiente a la función de rotación, que le devuelve **solo el nombre** (nunca el valor).
El consumidor resuelve el valor desde `relay_config` por ese nombre, llama al proveedor
y reporta el resultado (ok/fallo) a la rotación. La rotación avanza en round-robin por
proveedor y salta las claves marcadas no-activas. Los valores nunca pasan por la
rotación, nunca se registran en sus tablas y nunca aparecen en sus marcadores.

### 2.2 Tablas nuevas (solo en Coord; el `.sql` adjunto las define)

**`llm_rotacion_cuenta`** — una fila por nombre de clave que participa:

| Columna | Tipo | Contenido |
|---|---|---|
| `proveedor` | text | gemini, openrouter, venice, anthropic, cohere, nvidia, mistral (ver §2.5) |
| `nombre_clave` | text PK junto con proveedor | p. ej. `llm_gemini_key_jaimepvicente` |
| `cuenta` | text | cuenta real a la que pertenece; `'NO_SE'` si no se sabe |
| `estado` | text | `activa` / `sospechosa` / `muerta` / `pendiente` |
| `usos_ok` | int | reportes ok acumulados |
| `usos_fallo` | int | reportes de fallo acumulados |
| `fallos_seguidos` | int | fallos consecutivos (resetea a 0 con un ok) |
| `ultimo_uso` | timestamptz | última vez servida |
| `ultimo_resultado` | text | `ok` / `fallo` / `nunca` |
| `origen` | text | dónde se verificó el nombre (censo fase 4, etc.) |

**`llm_rotacion_cursor`** — un cursor por (proveedor, consumidor):

| Columna | Tipo | Contenido |
|---|---|---|
| `proveedor` | text | |
| `consumidor` | text | nombre del consumidor, p. ej. `fn_ciclo_llm`, `muestreo-ia` |
| `ultimo_nombre_clave` | text | último nombre servido a ese consumidor |
| `actualizado` | timestamptz | |

Cursor por consumidor, no global: dos consumidores no comparten cursor y no se pisan
el turno el uno al otro. Un consumidor nuevo empieza sin cursor (primera servida =
primera clave activa en orden alfabético).

### 2.3 Funciones nuevas

**`fn_llm_clave_siguiente(p_proveedor text, p_consumidor text) RETURNS text`**
— devuelve el siguiente **nombre** de clave activa para ese proveedor y consumidor,
en round-robin (siguiente en orden alfabético tras el cursor; al final de la lista,
vuelve al principio). Salta `estado <> 'activa'`. Actualiza el cursor y `ultimo_uso`.
Si no hay ninguna activa, devuelve `NULL` y no inventa nada. No lee valores de claves.
No escribe en `relay_config` salvo el marcador de estado (§2.4).

**`fn_llm_clave_reportar(p_proveedor text, p_nombre_clave text, p_ok boolean) RETURNS void`**
— el consumidor reporta el resultado de su llamada. `ok` suma `usos_ok` y resetea
`fallos_seguidos`; fallo suma `usos_fallo` y `fallos_seguidos`. A los **3 fallos
seguidos**, `estado` pasa a `sospechosa` (sale de la rotación, no se borra). Solo el
resondeo (job 11, semanal, domingos 05:00 UTC) o una verificación manual con palabra
puede marcar `muerta` o devolver una `sospechosa` a `activa`: la rotación no entierra
claves por su cuenta, porque un fallo puede ser del proveedor, de la red o del modelo
— no de la clave. (Precedente: el vigilante del 1 dic probó 30/30 Groq vivos; un 401
aislado no es veredicto.)

**Modo dry-run.** Ambas funciones aceptan el patrón del distribuidor: un parámetro
`p_dry_run boolean DEFAULT true` en una envoltura de prueba (`fn_llm_clave_siguiente_dry`)
que calcula qué nombre serviría **sin** avanzar el cursor ni escribir nada. La primera
prueba es siempre en seco.

### 2.4 Marcador en `relay_config` (una sola fila, lectura-antes-de-escritura)

Clave `llm_rotacion_cuenta_estado`, valor de texto corto, p. ej.:
`2026-12-10|prov=gemini,openrouter|activas=25|pendientes=...|ultimo=...`.
Solo conteos y fechas, nunca nombres de más ni valores. `updated_at = now()` explícito.
Si la clave ya existe con otro valor al aplicar, no se reemplaza: se lee, se compara y,
si difiere, se guarda bajo sufijo (regla aditiva).

### 2.5 Alcance por proveedor — qué entra, qué espera

| Proveedor | Entra en la siembra inicial | Motivo |
|---|---|---|
| Gemini | **Sí, 11 por cuenta** (`estado='activa'`) + key1/key3/key1_nueva como `pendiente` (cuenta NO SÉ) | Nombres y cuentas verificados; cuota por proyecto (INFIERO 11×) |
| OpenRouter | **Sí, 27** — 16 numeradas key1–key16 como `pendiente` (cuenta NO SÉ) + 11 por cuenta como `pendiente` hasta listar sus nombres exactos | El censo verifica el conteo y el patrón, no los 11 nombres por cuenta; no se inventan |
| Venice | **No** — `pendiente` sin filas hasta clasificar los 26 nombres | Nombres NO SÉ; vigencia NO SÉ; es además el preferido actual de `fn_ciclo_llm` |
| Anthropic, Cohere, Nvidia, Mistral | **No** — sin filas hasta clasificar cuentas reales | Pocas claves (4/2/2/2); cuenta real NO SÉ; Cohere tiene el colapso por puntos |
| DeepSeek | **No** — excluido | Saldo $0, capacidad cero por su palabra 2026-12-03; rotar entre claves sin saldo no es rotar |
| Requesty | **No** — excluido | Cerrado por su palabra 2026-12-02 |
| Groq `llm_*` / `golden_*` | **No** — dominio del distribuidor v2 | La rotación por proveedor ya está aplicada; no se duplica |
| HF | **No** — sin filas | ~4 clave-like, sin consumidor, sin créditos de inferencia desde otoño 2026 |

La siembra inicial es, por tanto, **11 filas activas (Gemini por cuenta)** + 19 pendientes
(3 Gemini sin atribuir + 16 OpenRouter numeradas). Las 11 OpenRouter por cuenta se
siembran cuando un frente liste sus nombres exactos desde Coord (trabajo de lectura,
sin palabra). Venice y el resto, tras clasificación individual (115 sin clasificar).

### 2.6 Composición con el distribuidor v2 — sin romperlo

1. **Nada del v2 cambia.** Ni su función, ni su cursor, ni sus tablas
   (`distribuidor_rotacion`, `distribuidor_envios`, `presupuesto_rotacion`), ni el
   job 10, ni su marcador. La rotación `llm_*` no llama a `fn_distribuidor_coord_v2`
   ni viceversa.
2. **Superficie compartida mínima:** solo lectura de `relay_config` (resolver el valor
   por nombre, en el consumidor) y una fila de marcador propia. La rotación no escribe
   en las filas del distribuidor y el distribuidor no escribe en las tablas de rotación.
3. **Sin colisión de nombres:** los prefijos son distintos (`llm_*` frente a
   `golden_*`); la rotación nunca sirve un `golden_*` y el distribuidor nunca reparte
   un `llm_*`.
4. **Sin colisión de ritmo:** el distribuidor corre cada 6 h (job 10); la rotación
   actúa por llamada, no por cron propio. No se crea ningún job pg_cron nuevo para
   rotar: la rotación no tiene cadencia, tiene demanda.
5. **La puerta del v2 no se hereda:** `presupuesto_rotacion` (tamaño/estado de los
   proyectos destino) no tiene nada que ver con la cuota de un proveedor LLM; no se
   reutiliza ni se copia. La salud de una clave LLM la decide el reporte de fallos
   (§2.3) y el resondeo (job 11), no el tamaño de una base.
6. **El defecto estructural del v2 no se repite:** la rotación no hace HTTP ni sondea
   nada dentro de su transacción; solo lee y escribe tablas locales. No hay
   `net.http_post` ni `net._http_response` en este mecanismo.

### 2.7 Consumidor piloto (propuesta, no orden)

`fn_ciclo_llm` (job 3, cada hora) es el único consumidor con llamada LLM horaria
documentada. Como piloto: en vez de preferir siempre la misma Venice y caer al mismo
fallback Groq, pediría `fn_llm_clave_siguiente('gemini', 'fn_ciclo_llm')` y usaría
esa clave Gemini para su llamada, reportando el resultado. **Condiciones:**
- Cambiar `fn_ciclo_llm` es cambiar código en vivo de un job horario: necesita palabra
  aparte (régimen de B-3; el fallback fuera del free tier es decisión suya).
- El piloto usa **Gemini**, no Venice: Venice no tiene sus 26 nombres clasificados y
  es el preferido actual; no se mueve el preferido sin clasificarlo antes.
- El piloto no cambia el modelo llamado ni el descarte del resultado: solo cambia
  *qué clave* se usa. El resultado se sigue descartando hoy (`v_resp` declarada, nunca
  asignada — fase 2 V3); darle uso al resultado es otra decisión, no esta.
- Si el piloto no se aprueba, la rotación queda como mecanismo listo sin consumidor:
  útil, no roto.

## 3. Qué verificación probaría que funciona

En orden, cada paso con su criterio de paso. Todo con `p_dry_run = true` primero.

1. **Listado previo.** `SELECT` sobre `relay_config` confirma los 14 nombres Gemini y
   los 27 OpenRouter en Coord (conteo exacto; si algún nombre falta, la siembra se
   ajusta a lo que hay, no se inventa). Criterio: conteos iguales a los del censo fase 4.
2. **Dry-run de secuencia.** Llamar a la envoltura en seco 12 veces seguidas para
   Gemini: debe devolver los 11 nombres por cuenta en orden y volver al primero en
   la 12.ª, sin escribir nada (cursor intacto, `ultimo_uso` intacto).
   Criterio: secuencia exacta 11 + repetición; cero escrituras.
3. **Avance del cursor en vivo.** Dos llamadas reales seguidas con consumidor de
   prueba (`'prueba_fase5'`): devuelven dos nombres distintos y el cursor apunta al
   segundo. Criterio: `llm_rotacion_cursor` con `ultimo_nombre_clave` = segundo nombre.
4. **Salto de no-activa.** Marcar una clave `sospechosa` (fila de prueba) y pedir 11
   nombres: la sospechosa no aparece en la secuencia. Criterio: 10 nombres distintos.
5. **Reporte de fallos.** Tres reportes de fallo seguidos sobre una clave de prueba:
   `estado` pasa a `sospechosa` y sale de la rotación; un reporte ok resetea
   `fallos_seguidos` a 0. Criterio: transiciones exactas, sin borrado de filas.
6. **El valor nunca aparece.** Tras las pruebas, grep de los archivos y marcadores por
   fragmentos de clave (`eyJ`, longitudes sospechosas): cero. La función devuelve
   nombres; los marcadores llevan conteos. Criterio: 0 hallazgos (misma higiene que
   fase 4 §6).
7. **El distribuidor v2 sigue intacto.** Tras aplicar la rotación, la siguiente corrida
   del job 10 (2026-12-10 00:30 UTC en adelante) corre normal y `_dist_coord_v2_last`
   no menciona la rotación; `distribuidor_rotacion` sin cambios atribuibles a este
   mecanismo. Criterio: job 10 `succeeded`, marcador v2 sin alteración.
8. **Piloto (solo con palabra).** `fn_ciclo_llm` con la rotación: 11 llamadas horarias
   seguidas usan 11 nombres Gemini distintos (verificable por los reportes de uso en
   `llm_rotacion_cuenta`, no por el resultado, que se descarta). Criterio: 11 nombres
   distintos en 11 horas, 0 fallos atribuibles a la rotación.

## 4. Modos de fallo y qué NO debe hacer

- **Sin claves activas:** la función devuelve `NULL`; el consumidor usa su
  comportamiento anterior (clave fija) o no llama. Nunca inventa un nombre.
- **Clave muerta en Coord:** el reporte de fallos la aparta a los 3 fallos seguidos;
  el resondeo semanal (job 11) es la autoridad para declararla muerta.
- **Dos consumidores, un cursor:** no ocurre — el cursor es por consumidor (§2.2).
- **Caída de Coord:** la rotación es tabla local de Coord; si Coord cae, no hay
  rotación y no hay consumidor. No hay fallback a otro proyecto: el mecanismo no
  re-centraliza nada (Canada caída; no se re-centraliza).
- **NO debe:** servir valores (solo nombres); servir `golden_*`; servir marcadores
  (`llm_gemini_estado`, `llm_pool_union_*`) ni `llm_vercel_*`; incluir DeepSeek o
  Requesty; borrar filas; tocar el distribuidor v2, sus tablas o su job; crear un
  job pg_cron propio; escribir en `gossip_log` (la rotación no grita: el deadman ya
  existe para eso); loguear un valor de clave en ningún sitio.

## 5. Lo que queda NO SÉ (no se afirma)

- Los 11 nombres exactos OpenRouter por cuenta (conteo y patrón verificados; nombres no
  listados en el censo fase 4). Vía: listado directo de `llm_openrouter_*` en Coord.
- Los 26 nombres `llm_venice_*` y su cuenta real. Vía: clasificación individual.
- Cuenta real y proyecto Google Cloud de cada clave Gemini (INFIERO 11 proyectos
  distintos por el nombre; verificar por proyecto).
- Saldo/límites por clave en OpenRouter, Anthropic, Cohere, Nvidia, Mistral
  (sin medidor; el medidor semanal de fase 2/3 los incluye cuando se despliegue).
- Si alguna pareja de nombres fuera de Cohere comparte cuenta real por los puntos
  (solo verificado jaimepviccente/jaimepvicente).
- Vigencia de los valores de las 527 Groq, 53 Gemini golden, 51 GitHub golden y 26 Venice
  (solo nombres leídos; sondeo de 1 clave por proveedor, salvo Groq por WAF).
- Contenido de `groq_pool` (1 fila array; tamaño real NO SÉ sin leer el valor).

## 6. Archivos

- Este borrador: `rotacion_llm_por_cuenta_borrador.md`.
- SQL acompañante: `rotacion_llm_por_cuenta_borrador.sql` — tablas, funciones, siembra
  inicial (11 Gemini activas + pendientes), consultas de verificación. **BORRADOR:
  no ejecutar sin palabra.**

---
*BORRADOR fase 5 — C-3. 2026-12-10 ~01:06 UTC. ρ(x) > 0. Zvvvvv.*
