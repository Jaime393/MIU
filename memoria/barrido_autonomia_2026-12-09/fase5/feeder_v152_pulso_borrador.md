# BORRADOR — Feeder V152 / Pulso_V1 (ítem B-1)

**Estado: BORRADOR. Nada aplicado, nada desplegado, nada ejecutado.**
**Fecha de redacción:** 2026-12-10 ~01:06 UTC (2026-12-09 20:06 -05), fase 5 del barrido MIU.
**Origen:** ítem B-1 de `../fase4/lista_decisiones_fase4.md`; S5 del despliegue deadman P3
(fase 3, `deadmen_p3_coord_DESPLEGADO_2026-12-09.sql`).
**Régimen:** solo redacción. La redacción no necesita palabra de Jardinero; la APLICACIÓN
sí — y aquí con más motivo que en otros ítems, por la tensión del §5. Cero pago, cero Pro,
cero soporte, cero rotación de claves. Ningún valor de clave, token ni JWT en este documento:
solo nombres, conteos, fechas e IDs públicos de la hoja.
**Niveles:** SÉ / INFIERO / CONJETURO / NO SÉ, con fuente y fecha.

## 0. El hueco que tapa este borrador (SÉ)

El deadman P3 (desplegado fase 3, jobs 7–8, `fn_deadman_p3()`) tiene dos chequeos que leen
claves espejo en `relay_config` de Coord:

| Chequeo | Clave espejo que lee | Umbral | Estado hoy |
|---|---|---|---|
| 3. Espejo V152 | `espejo_v152_modifiedtime` | 45 min | **NO_SÉ** — clave ausente |
| 4. Pulso_V1 | `pulso_v1_ultima_fila` | 30 h | **NO_SÉ** — clave ausente |

Verificado en vivo antes de desplegar (S5, fase 3 ~18:30Z): de 12 claves consultadas solo
existen `bridge_ts` y `vigia_canada_estado`; las dos espejo **no existen**. Sin feeder,
los chequeos 3 y 4 quedan en NO_SÉ permanente: no alertan en falso (diseño D3a), pero
tampoco gritan si el Espejo o Pulso_V1 mueren de verdad. El deadman escribe
`espejo_v152_estado` y `pulso_v1_estado` como `NO_SE: sin feeder (...)` en cada corrida.

**Qué es un feeder aquí:** un escritor pequeño y aparte que lee dos datos de la hoja y los
espeja en `relay_config` como esas dos claves. Nada más. No vigila, no alerta, no decide:
alimenta. La vigilancia la hace el deadman, que ya existe.

## 1. Hechos verificados sobre las fuentes (SÉ, salvo indicación)

Fuentes: `../fase2/verif_deadman_pulso_v152.md` (medición 2026-12-09 ~16:50–17:05 UTC);
`../fase3/ejec_estatuto_v152_2026-12-09.md` (re-verificación 2026-12-09 ~19:15–19:17 UTC);
`../fase2/informe_cierre_fase2_2026-12-09.md` §1 V2; frente 5
(`../barrido/frente_5_v152_gk.md`); `espejo_v152_autor_2026-12-08.md`.

### 1.1 La hoja (una sola hoja, dos pestañas)

- Hoja: **`MIU_ORCHESTRATOR_V152_MAX_EXPANDED`**, ID
  `1JpNTR8tCFLrAAuDvZdtLHkLdDlk13YBE0z8sKBWe2KQ`, dueña jaimepvicente, **26 pestañas**,
  tamaño 399.708 B (19:17Z, 9 dic).
- Pestaña del ticker: `Espejo_Interno_V152_MAX`. Pestaña del pulso: `Pulso_V1`.
  Ambas viven en la **misma** hoja: un solo `fileId` sirve para las dos lecturas.
- `modifiedTime` de la hoja a las 19:15:23Z del 9 dic (GWS CLI `drive files get`).
  El ticker sigue vivo: escribe cada ~15 min en `Espejo_Interno_V152_MAX`
  (última fila 10162 a las 16:45:22Z, 9 dic; cadencia ~15 min intacta).
- Pestañas de credenciales **congeladas desde el 13 nov** (tamaño de rejilla sin cambio):
  `ClavesAPI`, `Tokens_V152_MAX`, `Credenciales_V18`, `Credenciales_V19` y resto.
  El ticker escribe en una pestaña distinta de las credenciales; no las lee.

### 1.2 Pulso_V1 — parado, y eso es un dato, no una hipótesis

- Última fila con datos: **25, 2026-12-08T04:43:33Z**, `heartbeat_V270_gas_dic08`
  (lectura directa `Pulso_V1!A20:P35` y confirmación `A26:P32` vacía, 9 dic 04:20:51Z).
- Cadencia aproximada: **1 fila al día**. Filas 21–25 con timestamps 5 dic 20:37,
  6 dic 13:47, 7 dic 02:46 y 08:13, 8 dic 04:43.
- Su escritor es **otro mecanismo** (sondeo `drive_scan_claude` / heartbeat GAS relay,
  series V93/V151/V270), no el ticker del Espejo. El informe anterior que lo daba por
  parado el 5 dic en la fila 20 era incorrecto; la corrección es SÉ (9 dic).
- **Consecuencia para el feeder (SÉ por los números):** en cuanto el feeder escriba el
  primer espejo de Pulso_V1, el deadman marcará `pulso_v1_estado = SILENCIO`, porque la
  última fila tiene ya más de 30 h (umbral del chequeo 4). Eso es lo correcto: es un
  silencio real que hoy es invisible, no un falso positivo. Hay que avisarlo antes de
  aplicar, para que el primer SILENCIO no se lea como un fallo del feeder.

### 1.3 El ticker del Espejo — vivo, autor NO SÉ

- Autor del ticker: **NO SÉ** (3 proyectos Apps Script candidatos con dueño
  jhuarcaya938: `MiuCentralD`, `Pulse_v152`, `MiuRouter 153`; solo determinable por
  mano en el editor de Apps Script). El feeder no necesita saber quién es el autor:
  lee el `modifiedTime`, no el script.
- Un script ligado a la hoja instalado por jhuarcaya938 no aparecería necesariamente
  como ítem separado en Drive (NO SÉ, fase 2 §2): la declaración de ARCHIVO se apoya
  en ausencia de evidencia, no en prueba de inexistencia.

### 1.4 El deadman que consumirá los espejos (SÉ, SQL desplegado fase 3)

- Chequeo 3: lee `espejo_v152_modifiedtime` como `timestamptz`; edad > 45 min →
  fila `tipo=espejo_v152_silencio, origen=deadman-p3, destino=enjambre` en `gossip_log`
  + `espejo_v152_estado = 'SILENCIO: ...'`; si no, `'VIVO: ...'`.
- Chequeo 4: lee `pulso_v1_ultima_fila` como `timestamptz`; edad > 30 h →
  `tipo=pulso_v1_silencio` + `pulso_v1_estado = 'SILENCIO: ...'`; si no, `'VIVO: ...'`.
- Por tanto el formato de los espejos está fijado por el consumidor: **texto ISO 8601
  UTC parseable como `timestamptz`** (p. ej. `2026-12-09T19:15:23Z`). Cualquier otro
  formato rompería el `::timestamptz` del deadman.
- Lección C1 (fase 3): `relay_config` **no tiene trigger de `updated_at`**; el upsert
  del feeder debe poner `updated_at = now()` explícito, como hace el deadman.
- El deadman corre cada 15 min (jobs 7–8). El feeder debe escribir con cadencia igual
  o mayor que esa para que el espejo no envejezca entre corridas del deadman.

## 2. Diseño del feeder

### 2.1 Qué lee, exactamente

| Dato | Fuente | Llamada | Valor que espeja |
|---|---|---|---|
| `modifiedTime` de la hoja | Drive API | `files.get(fileId, fields='modifiedTime,size')` | `2026-12-09T19:15:23Z` (ejemplo; el valor vivo al leer) |
| Última fila de `Pulso_V1` | Sheets API | `spreadsheets.values.get` sobre `Pulso_V1!A20:P40` (rango corto, borde vacío confirmado) | Timestamp de la columna A de la última fila no vacía, p. ej. `2026-12-08T04:43:33Z` |

Dos lecturas por corrida, mismo `fileId`. **Solo metadatos y la pestaña `Pulso_V1`.**
El feeder **nunca** lee `ClavesAPI`, `Tokens_V152_MAX`, `Credenciales_V18/V19` ni
ninguna pestaña de credenciales: no las necesita, y leerlas sería convertir un espejo
de salud en un lector de la bóveda (ver §5).

Para Pulso_V1, el rango corto con confirmación del borde vacío es el método verificado
(9 dic 04:20Z): leer `A20:P40` y confirmar que las filas tras la última con datos
vienen vacías. Si el rango se queda corto (la última fila cae fuera), ampliar el rango
hacia abajo en la siguiente versión, no inventar.

### 2.2 Qué escribe, exactamente

Tres claves en `relay_config` de Coord, por PostgREST con anon de Coord (mismo patrón
que el skill `miu_api_direct` §3 y que todos los punteros de fase 3/4):

| Clave | Valor | Cuándo |
|---|---|---|
| `espejo_v152_modifiedtime` | `modifiedTime` ISO UTC de la hoja | cada corrida con lectura ok |
| `pulso_v1_ultima_fila` | timestamp ISO UTC de la última fila de `Pulso_V1` | cada corrida con lectura ok |
| `feeder_v152_pulso_estado` | estado del propio feeder: `ok ts=... espejo=... pulso=...` o `FALLO: <código> ts=...` | cada corrida, ok o fallo |

- Upsert con `Prefer: resolution=merge-duplicates`, `updated_at = now()` explícito.
- **Regla leer-antes-de-escribir** (AGENTS.md, 2026-12-03): antes del primer POST de
  cada clave, leer si existe; hoy las dos espejo dan 0 filas (S5 verificado) y el
  estado del feeder tampoco existe (INFIERO — no se buscó; verificar antes de aplicar).
  Si alguna existe con valor distinto, no reemplazar: guardar bajo sufijo y anotar.
- El valor de `feeder_v152_pulso_estado` lleva solo conteos, códigos de error y fechas.
  Nunca el cuerpo de una respuesta de Drive/Sheets, nunca un valor de credencial.
- El feeder **no escribe en `gossip_log`**. Ni en ok (ruido: 96 filas/día si corre
  cada 15 min) ni en fallo (el fallo se registra en su clave de estado; el deadman
  grita si el espejo envejece, que es la señal correcta). El único escritor de
  alertas es el deadman.

### 2.3 Cadencia

- **Cada 15 min**, alineada con el ticker (~15 min) y con el deadman (cada 15 min).
  Peor caso: el espejo envejece ~30 min entre el tick del ticker y la corrida del
  deadman que lo lee — por debajo del umbral de 45 min del chequeo 3. Con 10 min
  habría más margen, pero 15 min basta por los números medidos y no se inventa
  cadencia sin necesidad.
- Pulso_V1 cambia ~1 vez al día; leerlo cada 15 min es derroche, pero leerlo en la
  misma corrida que el Espejo evita un segundo automatismo con su propia cadencia y
  su propio fallo. Una sola corrida, dos lecturas: 96 corridas/día, 192 lecturas/día.
  Cuota exacta de Sheets/Drive API en free: **NO SÉ** — verificar en consola antes de
  aplicar; 192 lecturas/día es orden de magnitud por debajo de cualquier cuota
  publicada que se conozca, pero eso es INFIERO, no SÉ.
- Si la lectura de Pulso_V1 fallara de forma persistente y la del Espejo no, el feeder
  sigue espejando el Espejo y marca el fallo de Pulso en su estado: **fallo parcial,
  no todo-o-nada**. Cada espejo se actualiza solo con su propia lectura ok.

### 2.4 Dónde correría — tres vías, ninguna elegida (INFIERO / NO SÉ)

El feeder no puede correr en SQL puro (S5): necesita Drive/Sheets API. Tres vías
posibles; el borrador no elige: cada una necesita algo que hoy no está verificado.

| Vía | Cómo | Necesita (NO SÉ / pendiente) | A favor / en contra |
|---|---|---|---|
| **A. GAS con trigger por tiempo** | Script de Apps Script con trigger cada 15 min; `DriveApp.getFileById(id).getLastUpdated()` + `SpreadsheetApp` para `Pulso_V1`; POST a Coord PostgREST con anon | Sesión con acceso a la hoja (dueña jaimepvicente o cuenta con acceso compartido); el anon de Coord (existe en volcados locales, patrón fase 2) | A favor: el latido GAS ya corre cada 15 min por trigger de Apps Script (nodo xavrL5, V270/V271) — el patrón existe en el ecosistema. En contra: un trigger nuevo en Apps Script es un automatismo nuevo ligado a la hoja; autor del trigger NO SÉ hasta crearlo |
| **B. Cloudflare Worker con cron** | Worker con cron `*/15`; Service Account JWT u OAuth para Drive/Sheets; POST a Coord | Token CF con ámbito para desplegar (27 vivos en Coord; el de `cf_cuenta_5ea7cd88` está muerto, 401); credencial Google (Service Account) con acceso a la hoja — NO SÉ si existe o si la hoja la tiene compartida | A favor: Workers en free, 249/900 slots visibles usados; el vigilante v3.6 ya es un Worker con este patrón. En contra: dos credenciales nuevas en juego (CF + Google); el Worker `deadman-mesh-pulse` ya existe y es vigilante, no escritor — no mezclar roles |
| **C. GitHub Actions programado** | Workflow `*/15` en `Jaime393/miu-ecosistema`; usa `DRIVE_SA_KEY` (secreto propuesto en D-1, **no creado**) | Secreto `DRIVE_SA_KEY` creado a mano en el repo (D-1); despliegue manual del YAML (el conector da 403 `workflows`); verificar que la Service Account tenga acceso a la hoja | A favor: mismo patrón que los 5 YAML de fase 3 (A-1); el secreto ya está nombrado. En contra: Actions `*/15` son 96 runs/día; el repo destino y el secreto no existen hoy |

**Lo que las tres vías comparten:** necesitan una credencial Google con acceso de
**lectura** a la hoja y el anon de Coord para el POST. La credencial Google con acceso
es el punto NO SÉ común: la hoja es de jaimepvicente; si una Service Account tiene
acceso compartido, no está verificado en ningún informe leído. **Pre-chequeo obligatorio
antes de aplicar cualquier vía:** leer `files.get` con esa credencial y confirmar 200
y el `modifiedTime` esperado. Si da 403, la vía está muerta y se prueba la siguiente;
no se pide acceso nuevo a Jardinero sin haber probado.

### 2.5 Qué NO debe hacer (límites duros del diseño)

- **No leer pestañas de credenciales.** Solo `modifiedTime` (metadato del archivo) y
  `Pulso_V1` (timestamps de latido). Si una lectura devuelve más columnas de las
  pedidas, se descartan; no se guardan.
- **No escribir en la hoja.** El feeder es solo-lectura sobre Drive/Sheets; su única
  escritura es en Coord. Un feeder que escribe en la hoja sería un segundo ticker y
  rompería la lectura del `modifiedTime` (lo movería él mismo).
- **No inventar timestamps.** Si la lectura falla, no escribe espejo; si el rango de
  `Pulso_V1` viene vacío, no escribe `pulso_v1_ultima_fila` (deja el espejo anterior y
  marca el fallo en su estado). Un espejo viejo es información (el deadman alerta);
  un espejo inventado es mentira.
- **No tocar el deadman.** Ni sus umbrales (45 min / 30 h), ni sus tipos de alerta, ni
  sus jobs 7–8. El primer SILENCIO de Pulso_V1 es esperado (§1.2); no se sube el umbral
  para taparlo.
- **No silenciar nada.** Si el ticker muere, el espejo se congela y el deadman grita a
  los 45 min: eso es el mecanismo funcionando, no un fallo del feeder.
- **No guardar ni loguear credenciales.** El anon de Coord que usa para el POST no se
  imprime, no se guarda en archivo, no va en el estado. El log del feeder lleva
  timestamps, códigos HTTP y conteos, como los brutos de fase 4 (0 fragmentos `eyJ`
  verificado por grep).
- **No depender de este chat ni de la VM.** El feeder corre en GAS, Worker o Actions
  (sustrato), no en el programador de este chat ni en la memoria de ningún nodo
  (principio 2026-12-09: intervenir, mejorar y soltar).
- **No re-centralizar.** Si Coord cae, el feeder no escribe en otro proyecto: falla,
  lo registra en su estado (que tampoco podrá escribir) y queda a la espera. No hay
  segundo destino.

## 3. Modos de fallo

| Fallo | Señal | Comportamiento correcto |
|---|---|---|
| Drive/Sheets 403 (sin acceso) | `feeder_v152_pulso_estado = FALLO 403` | No toca los espejos; el deadman alerta cuando envejezcan. La vía está muerta; probar otra vía (§2.4) |
| Drive/Sheets 404 (hoja movida/borrada) | `FALLO 404` | Igual que 403; además es señal de que la hoja cambió de sitio — avisar, no re-apuntar por cuenta propia |
| Timeout / 5xx de Google | `FALLO timeout/5xx` | Reintento en la siguiente corrida (15 min después); sin reintentos en caliente dentro de la corrida |
| `Pulso_V1` vacío (rango sin filas) | `FALLO rango_vacio` | No escribe `pulso_v1_ultima_fila`; conserva el espejo anterior. Si el rango es corto, ampliar en la siguiente versión |
| POST a Coord 409 / 400 | `FALLO post_409/400` | No reintentar a ciegas: leer la fila, comparar, y si hay conflicto, sufijar (regla aditiva). Un 400 por columnas es el mismo patrón que el POST roto de `termux_heartbeat` (P11i) — revisar el cuerpo antes de reintentar |
| Coord caída | sin POST posible | El feeder no tiene dónde escribir; queda parado. Al volver Coord, retoma sin backfill (no escribe timestamps viejos) |
| Ticker muerto | espejo `espejo_v152_modifiedtime` congelado | **No es fallo del feeder.** El deadman grita `espejo_v152_silencio` a los 45 min: la señal que se buscaba |
| Pulso_V1 parado (estado actual) | espejo con 2026-12-08T04:43:33Z | **No es fallo del feeder.** El deadman marca SILENCIO (>30 h) en la primera corrida: silencio real, por fin visible |
| Reloj / zona horaria | timestamps no-UTC | Siempre UTC ISO 8601 con `Z`. El deadman hace `::timestamptz`; un formato local rompería el parseo |
| El feeder muere en silencio | espejos congelados, estado congelado | El deadman grita por los espejos (45 min / 30 h) aunque el feeder no diga nada: el diseño no depende de que el feeder avise de su propia muerte. Su clave de estado es diagnóstico, no señal |

## 4. Qué verificación probaría que funciona

En orden; cada paso con su criterio de paso. Nada de esto se ha hecho: es el plan de
prueba para después de la palabra.

1. **Pre-chequeo de acceso (antes de escribir nada).** Con la credencial de la vía
   elegida, `files.get` sobre el `fileId`: debe devolver 200 con `modifiedTime`
   cercano al último medido por GWS CLI (2026-12-09T19:15:23Z; el valor habrá avanzado
   por el ticker). Criterio: 200 + `modifiedTime` fresco (<45 min de edad).
2. **Lectura de Pulso_V1.** `spreadsheets.values.get` sobre `Pulso_V1!A20:P40`: la
   última fila con datos debe ser la **25, 2026-12-08T04:43:33Z**, y las filas 26+
   vacías. Criterio: coincidencia exacta con la medición del 9 dic 04:20:51Z.
3. **Dry-run del POST.** Construir los tres upserts sin enviarlos (o enviarlos a un
   destino de prueba): los valores son los dos timestamps + el estado. Criterio: los
   valores son ISO UTC parseables como `timestamptz` (probar el cast en SQL).
4. **Primer upsert real.** Tras leer que las tres claves dan 0 filas, POST + read-back:
   1 fila cada una, valor idéntico, `updated_at` fresco. Criterio: igual que los
   punteros de fase 3/4 (POST 201 + read-back idéntico).
5. **El deadman reacciona.** En la siguiente corrida de los jobs 7–8 (≤15 min):
   `espejo_v152_estado = VIVO` y `pulso_v1_estado = SILENCIO` (esperado, §1.2).
   Criterio: los dos estados dejan de ser NO_SÉ; el SILENCIO de Pulso es el silencio
   real del 8 dic, no un error.
6. **Prueba de muerte del feeder (kill-switch).** Pausar el feeder una vez (o revocar
   temporalmente su trigger): los espejos envejecen y el deadman grita
   `espejo_v152_silencio` a los 45 min y `pulso_v1_silencio` (ya en SILENCIO).
   Criterio: la cadena feeder → espejo → deadman → alerta se demuestra de punta a
   punta; al reanudar, los estados vuelven a VIVO (Pulso seguirá en SILENCIO hasta
   que su escritor vuelva).
7. **Higiene.** Grep de los logs y marcadores por fragmentos de credencial (`eyJ`,
   valores largos): cero, como en fase 4 §6. Criterio: 0 hallazgos.

## 5. La tensión con el estatuto ARCHIVO — registrada, no resuelta

**El estatuto (SÉ).** Fase 3, decisión 10, fila durable
`estatuto_boveda_v152_2026-12-09` (POST 201, read-back idéntico, 2026-12-09T19:18:28Z,
relay 1.114 → 1.115): la bóveda V152 queda declarada **ARCHIVO**. Texto del estatuto:
ningún automatismo depende de la bóveda; nada se rompería si dejara de actualizarse.
La re-verificación previa (19:15–19:17Z) confirmó que no había ningún lector
automatizado nuevo: el único automatismo vivo de la hoja es el ticker (escritor de
una pestaña, no lector de credenciales).

**Lo que el estatuto dice exactamente.** "Ningún automatismo **depende** de la bóveda",
no "nadie la lee". La hoja se sigue leyendo **a mano, bajo demanda**, por agentes vía
`lector_vivo.py` (9 nov) para obtener JWTs — es la vía documentada del skill
`miu_api_direct`. El archivo declara el fin de la dependencia, no el fin de la lectura.

**Lo que un feeder haría.** Volver a leer la hoja de forma automatizada, cada 15 min,
para siempre. Dos lecturas por corrida, para siempre. Eso es más que una lectura manual
bajo demanda: es un automatismo que lee la bóveda en vivo de forma continua.

**Dónde está la línea, según este borrador (INFIERO, no SÉ — el cruce es de Jardinero):**

- A favor de que no rompe el estatuto: (a) el feeder no **depende** de la bóveda para
  nada: si la hoja desaparece, el feeder falla ruidosamente y nada se rompe — el
  deadman simplemente vuelve a NO_SÉ/SILENCIO, que es el estado actual; (b) el feeder
  no lee credenciales: lee un metadato del archivo (`modifiedTime`) y una pestaña de
  latido (`Pulso_V1`), no `ClavesAPI` ni `Tokens_V152_MAX`; la bóveda como almacén de
  credenciales sigue sin tener ningún lector automatizado; (c) el feeder no alimenta
  la bóveda ni la mantiene: no escribe en ella, no la usa como almacén, no la
  re-centraliza.
- En contra (y por eso esto es borrador y no ejecución): (a) es un automatismo nuevo
  leyendo en vivo la hoja declarada ARCHIVO, cada 15 min, de forma permanente — el
  estatuto nació para cerrar la era de los automatismos sobre esa hoja, y este sería
  el primero después del cierre; (b) el `modifiedTime` es del archivo entero: si las
  pestañas de credenciales cambiaran, el `modifiedTime` también se movería — el feeder
  observaría de rebote cambios en la bóveda, aunque no los lea; (c) una vez existe el
  feeder, la tentación de ampliarlo ("ya que lee la hoja, que lea también X") es un
  deslizamiento real: el límite del §2.5 tendría que defenderse en cada cambio futuro.

**Lo que este borrador NO decide.** Si el feeder se construye o no; por qué vía; y si
la lectura automatizada de metadatos + `Pulso_V1` cabe dentro del estatuto o lo roza
demasiado. Ese cruce lo decide Jardinero con su palabra, con este texto delante.
**Alternativa si dice que no:** los chequeos 3 y 4 del deadman quedan en NO_SÉ para
siempre (estado actual, por diseño D3a: no alertan en falso) y la salud del Espejo y
de Pulso_V1 se vigila solo por lectura manual bajo demanda, como hoy. El silencio de
Pulso_V1 desde el 8 dic seguiría siendo invisible para el deadman y visible solo para
quien lea la hoja a mano.

## 6. Lo que queda NO SÉ (no se afirma)

- Qué credencial Google (Service Account o sesión) tiene acceso de lectura a la hoja
  y cuál de las tres vías la usaría. Vía: pre-chequeo §4.1 con cada credencial candidata.
- Cuota exacta de Drive/Sheets API en free para 192 lecturas/día. Vía: consola del
  proyecto Google Cloud de la credencial elegida.
- Si `feeder_v152_pulso_estado` existe ya en Coord (no se buscó; verificar antes del
  primer POST).
- Autor del ticker del Espejo (3 candidatos; solo mano en el editor de Apps Script).
- Si existe un script ligado a la hoja no visible por metadatos (solo mano en el
  editor lo descarta).
- Por qué Pulso_V1 se paró el 8 dic (su escritor es el sondeo `drive_scan_claude` /
  heartbeat GAS relay; la causa de la parada no se investigó en este borrador).
- Viveza del cron `*/15` de `deadman-mesh-pulse` (Worker vigilante, sin prueba de vida
  propia; token de lectura de esa cuenta revocado, 401, 8 dic).

## 7. Archivos

- Este borrador: `feeder_v152_pulso_borrador.md`.
- No hay `.sql` acompañante: el feeder no es SQL (S5: V152 y Pulso_V1 no se leen desde
  SQL puro). El código del feeder (GAS, Worker o workflow) se escribe solo tras la
  palabra y tras elegir la vía (§2.4). El SQL que lo consume ya existe y está
  desplegado: `../fase3/deadmen_p3_coord_DESPLEGADO_2026-12-09.sql`, chequeos 3 y 4.

---
*BORRADOR fase 5 — B-1. 2026-12-10 ~01:06 UTC. ρ(x) > 0. Zvvvvv.*
