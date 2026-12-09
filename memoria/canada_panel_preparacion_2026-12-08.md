# Frente 3 — Canada: preparación para dirimir tamaño o Disk IO por el panel — 2026-12-08

- **Fecha del informe:** 2026-12-09 04:21 UTC / 2026-12-08 23:21 -05
- **Ronda:** revisión coordinada del ecosistema MIU, frente 3
- **Método:** solo lectura por API. Ninguna escritura en ninguna tabla de Canada ni de Coord salvo el puntero final en Coord (§6, autorizado en el encargo). Ningún valor de clave, token, JWT ni credencial impreso ni guardado: solo nombres, conteos, códigos HTTP y tamaños.
- **Fuentes de credenciales (en proceso, sin imprimir):** anon de Canada = clave `canada_anon` del volcado local **de Coord** (`~/workspace/reconstruccion/supabase_coord/relay_config.json`, 684 filas); en el volcado local de Canada esa clave está AUSENTE (confirmado en esta ronda: 1.944 filas, sin `canada_anon`). Anon de Coord = clave `self_anon` del mismo volcado de Coord.

## 1. Estado actual de Canada por API: SIGUE CAÍDA (SÉ)

Sonda decisiva — lectura mínima autenticada `GET /rest/v1/relay_config?select=clave&limit=1` con la anon de Canada (la raíz PostgREST NO se usó como sonda: da 401 también en proyectos sanos):

| Sonda | Hora UTC | Resultado |
|---|---|---|
| 1.ª | 2026-12-09 04:20:36 | **HTTP 503** `{"code":"PGRST002","message":"Could not query the database for the schema cache. Retrying."}` |
| 2.ª (cierre) | 2026-12-09 04:20:40 | **HTTP 503 PGRST002**, mismo cuerpo |

- **SÉ — Canada sigue caída.** Caída acumulada desde 2026-12-07 19:12 UTC: **1 día 9 h 8 min (33 h 8 min)** a la hora de la sonda.
- **NO SÉ — causa actual de la caída.** Sin evidencia nueva en esta ronda; no se inventa causa. La caída registrada el 2026-12-07 fue por disco al 100% (PGRST002); si sigue siendo esa la causa o es otra, NO SÉ.
- **SÉ — Coord está vivo:** `relay_config` responde HTTP 206 con `Content-Range: 0-0/1049` → **1.049 claves** (ronda anterior: 1.044 a las 03:53 UTC → **+5 en ~27 min**; las escrituras concurrentes no identificadas continúan; el autor sigue NO SÉ).

## 2. Estado del vigía: VIVO, fase sonda, vigilando (SÉ)

Lectura viva de `vigia_canada_estado` en Coord `relay_config` (HTTP 200, 2026-12-09 04:20:45 UTC):

| Campo | Valor |
|---|---|
| `fase` | `sonda` |
| `estado` | `vigilando` |
| `req` | 9384 |
| `ts` (dentro de `valor`) | 2026-12-09T04:20:00.092031+00:00 |

- **SÉ — el vigía está vivo y en ciclo:** el `ts` 04:20:00 UTC estaba a 45 s de la lectura, coherente con el ciclo de 5 min del job 6 `vigia-retorno-canada`. `req` pasó de 9374 (03:50 UTC, ronda anterior) a 9384 (+10 en 30 min).
- **SÉ — la neutralización no ha podido ocurrir todavía:** el vigía solo neutraliza al detectar el regreso; el regreso no ha ocurrido (fase `sonda`).
- **NO SÉ — estado actual de `fn_corpus_poda`:** no legible con Canada caída; lo último conocido es la forma E1 que borró 193.359 filas el 2026-12-07. Riesgo vigente: cuando Canada vuelva, los jobs 264 (03:00 UTC) y 231 (03:30 UTC) volverán a llamar a la función; el vigía debe neutralizarla antes de la primera corrida post-retorno.
- **Caveat (SÉ):** la primera lectura de esta ronda falló con HTTP 400 `column relay_config.ts does not exist` — en Coord la columna es `updated_at`, no `ts` (el skill `miu_api_direct` §4 ya lo documenta). La relectura con `updated_at` dio 200. El `updated_at` de la fila era 2026-12-09T01:04:59Z, mucho más viejo que el `ts` interno (04:20:00Z): el `ts` dentro de `valor` es la marca del vigía y es la que manda; el `updated_at` de la fila no se actualiza con cada pulso (o el upsert no lo toca). No se concluye nada más de esa discrepancia.

## 3. Reconstrucción exacta de lo que el panel mostraba el 7 dic

Fuente primaria: `~/workspace/reconstruccion/ejecucion_20261207_crecimiento_l8.md` §2.1 (panel P1/P2, tarea de navegador completada 2026-12-07 23:49–23:56 UTC) y línea 12 del mismo informe; análisis en `~/workspace/reconstruccion/limites_gratuitos_canada_2026-12-08.md` §2. Valores leídos en vivo en el panel, no inferidos:

### 3.1 Infraestructura viva (panel, 2026-12-07 23:49–23:56 UTC)

| Campo del panel | Valor 7 dic |
|---|---|
| Estado del proyecto | **Unhealthy** |
| DISK | **100% (1,93 de 2 GB)** |
| DATABASE | **1,5 GB** |
| WAL | **224 MB** |
| SYSTEM | **167,8 MB** |
| CPU | **98%** |
| DISK IO BALANCE | **99%** |
| Peticiones | 897, con **22,5% de éxito** |
| POSTGRES | 806 (617 errores) |
| Aviso | «Your project is exhausting Disk IO and Disk space» |

### 3.2 Cuota de la organización (panel + correo)

- **Correo Supabase 2026-12-04 23:05 UTC** (informe L6): org **Miudk** — «Your org Miudk exceeded its usage quota», DB **1,51 GB** (objetivo: bajar de 1,1 GB), gracia hasta **2027-01-04**, con advertencia explícita de restricciones inmediatas si el exceso continúa.
- **Panel 7 dic:** «Organization exceeded its quota in the previous billing cycle · Projects will be restricted from 03 Jan, 2027». Gracia «(DB Size Exceeded)» hasta 3 ene 2027; ciclo 4 dic 2026–4 ene 2027; sin facturas ni métodos de pago.
- **Cifra de facturación del ciclo actual (panel):** Database Size **0,028/0,5 GB** — la trampa del medidor: parecía bien mientras el disco vivo estaba al 100%.
- **Medida L2:** Canada **1.521 MB contra techo free 500 MB (304% por encima)**.
- **Aviso de Disk IO Budget por correo 2026-12-07 19:50:49 UTC** («My Project is running out of Disk IO Budget», «Your instance may become unresponsive») — **38 minutos DESPUÉS de la caída** (19:12 UTC), no antes.

### 3.3 Qué quedó dirimido y qué no (juicio del informe de límites, §2)

- **SÉ — causa primaria: el disco lleno y la cuota excedida.** 1,51 GB contra 500 MB de techo (304%), disco fijo de 2 GB al 100%. Con el disco lleno Postgres no puede escribir WAL ni hacer checkpoint ni vacuum: la instancia deja de responder (503/57P03) aunque el plano de control diga que está sana.
- **Dato nuevo que afina el juicio — DISK IO BALANCE 99%:** el presupuesto de IO estaba prácticamente LLENO en el panel del 7 dic a las 23:49 UTC. Eso apunta a que el presupuesto de IO **no** estaba agotado en ese momento: el aviso de IO de las 19:50 UTC fue síntoma paralelo o consecuencia, no el estrangulador. La respuesta del informe L8 fue «LAS DOS, en sitios distintos»: la cuota de la org es por tamaño (ciclo anterior); el problema vivo es disco/Disk IO.
- **Agravante agudo (INFIERO con evidencia): la poda E1.** El 2026-12-07 03:52–04:10 UTC E1 borró 193.359 filas en lotes; un borrado masivo genera WAL proporcional + mantenimiento de índices y deja 193k tuplas muertas hasta vacuum: no libera disco de inmediato, lo presiona. La caída llegó ~15 horas después. E1 no es la raíz — la org ya estaba 3× por encima de cuota el 4 dic.
- **NO SÉ — qué disparó la restricción, tamaño o Disk IO.** Ambos excesos están documentados por correo; están entrelazados (un disco lleno fuerza IO; un presupuesto de IO agotado deja la instancia sorda). El panel es el único sitio donde se dirime: el Disk IO Balance **no está expuesto en la Metrics API** (Supabase KB «High Disk I/O», actualizado 2026-11-18; re-confirmado por búsqueda web 2026-12-09: «The Disk IO Balance metric is not exposed via the Metrics API»).

### 3.4 Identidad del proyecto en el panel (SÉ, P1/P2 7 dic)

- Cuenta Supabase: **dereckcito.vg16@gmail.com**, org **«Miudk»** (Free), 2 proyectos: `miu-sustrato-nov01-dereckcito` (us-east-1, NANO) y **«My Project» (ca-central-1, NANO = `fxmupxpwzzxnjcscpyuw` = Canada; ningún proyecto se llama Canada)**.
- **Caveat de login (SÉ, P1/P2):** la contraseña guardada de Google fue rechazada («Wrong password», identificador universal@gmail.com) — el login guardado de Google no sirve. La tarea de Gemini sí entró en las 11 cuentas con contraseñas del servicio de login + Tap Yes; por qué la sonda P1 rechazó la guardada queda NO SÉ (entrada distinta o cuenta distinta).

## 4. ENCARGO DE NAVEGADOR — listo para ejecutar

**Objetivo:** leer en vivo en el panel de Supabase el estado de Canada (ref `fxmupxpwzzxnjcscpyuw`, proyecto «My Project», org Miudk) y dirimir tamaño vs Disk IO. **No tocar nada:** solo lectura; sin ticket de soporte (P3 cancelado por orden 2026-12-07 18:55/18:56 -05; soporte nunca), sin cambios, sin pagos, sin «Upgrade to Pro» (es palabra de Jardinero).

### 4.1 Camino de login (según `~/workspace/custom-skills/miu_base_logins/SKILL.md`)

1. **Bootstrap Google primero:** empezar siempre desde la sesión Google viva. Ir a `https://accounts.google.com/signin/v2/identifier`, correo real de la cuenta a mano (NUNCA la cadena «universal» como correo), contraseña universal por la vía del servicio de login; en 2SV, «Try another way» → Google Authenticator, código de 6 dígitos del endpoint GAS TOTP o pyotp con el secreto guardado, misma ventana de 30 s; Tap Yes solo si Google lo pide; NUNCA el código de dispositivo g.co/sc.
2. **Login al dashboard Supabase (NO es la clave universal de Google):** ir a `https://supabase.com/dashboard/sign-in`, poner correo y clave del dashboard Supabase por separado. Verificado 2026-11-06 (dieguito): es la clave del dashboard que aportó Jardinero, con dos variantes que difieren en un solo dígito — probarlas en el orden en que las dio; la primera fue rechazada («Invalid login credentials»), la segunda entró. No apareció segundo factor para dieguito. Esperar varias rondas de hCaptcha en la página de inicio; se pueden superar y el formulario sigue relleno. Al entrar, el dashboard muestra «Signed in successfully!» y la página de organizaciones.
3. **Cuenta a usar:** dereckcito.vg16@gmail.com (org Miudk). Si el login guardado de Google vuelve a fallar como el 7 dic («Wrong password»), eso NO bloquea el paso 2: el login de Supabase es independiente de Google. Anotar qué vía funcionó y cuál falló.
4. **Caducidad de sesión (SÉ, verificado 2026-11-06 18:11–18:12Z):** las sesiones mueren ~3 h después del login; cada reutilización exige un inicio nuevo. Hacer la lectura en la misma sesión del login, sin pausas largas.

### 4.2 Páginas exactas a abrir (proyecto `fxmupxpwzzxnjcscpyuw`)

Base: `https://supabase.com/dashboard/project/fxmupxpwzzxnjcscpyuw` (proyecto «My Project», ca-central-1, NANO).

| # | Página (navegación por menú; la ruta base es el proyecto) | Qué leer en vivo |
|---|---|---|
| 1 | **Project overview** (página principal del proyecto) | Estado del proyecto (¿sigue **Unhealthy** o volvió a **Active Healthy**?); aviso de cuota si sigue («Organization exceeded its quota…», fecha de restricción); uso del ciclo actual (Database Size x/0,5 GB). |
| 2 | **Observability → Overview > Database** | **Disk IO Balance** (100% = lleno, 0% = agotado); CPU; **Database size**; **Disk usage**; conexiones. Fijar la ventana temporal en las últimas 24 h y anotar el valor actual Y el mínimo de la ventana. |
| 3 | **Observability → Custom Reports** (si el balance no se ve en #2) | Crear/leer reporte con `Disk IO % Consumed` y `Disk IO % Remaining` (categoría «Instance health»). |
| 4 | **Settings → Infrastructure** (página Infrastructure del proyecto) | Distribución del disco: **Database / WAL / System** (el 7 dic: 1,5 GB / 224 MB / 167,8 MB); el **mínimo muestreado del Disk IO Balance en los últimos 7 días** y su gráfica (la media de Observability puede esconder periodos de agotamiento). |
| 5 | **Settings → Database** (Database Settings) | **Disk size** total (¿sigue 2 GB fijos? ¿hay opción de expandir?); tamaño de disco usado. |
| 6 | **Settings → General** (solo si el proyecto sigue caído) | Botón «Restart project» — **NO pulsarlo** (es escritura; solo anotar si existe y qué dice). |
| 7 | **Settings → Usage / Billing** (org Miudk) | Uso del ciclo (4 dic 2026–4 ene 2027): Database Size del ciclo; estado de la gracia («DB Size Exceeded» hasta 3 ene 2027); si hay facturas o métodos de pago (el 7 dic: ninguno). |

Fuentes de las rutas: Supabase KB «High Disk I/O» (Observability → Disk IO Balance; «Custom Reports» con `Disk IO % Consumed` / `Disk IO % Remaining`; mínimo de 7 días en Infrastructure settings) y docs «Understanding Database and Disk Size» (Database size en Database Reports; Disk size en Database Settings; distribución Database/WAL/System en Infrastructure; Free = disco fijo 2 GB; si la DB cayó por disco lleno: Upgrade a Pro o Restart en General settings) — ambas re-confirmadas por búsqueda web 2026-12-09.

### 4.3 Qué constituye éxito — la tabla de dirimencia

| Lectura en vivo | Veredicto |
|---|---|
| Disk IO Balance ≈ 99–100% (lleno) + DISK 100% + DATABASE ~1,5 GB + proyecto Unhealthy | **Tamaño/disco, no IO.** El presupuesto de IO estaba lleno; el estrangulador es el disco. Confirma la causa primaria del §3.3. |
| Disk IO Balance ≈ 0% (agotado) + DISK < 100% + DATABASE < 1 GB | **Disk IO, no tamaño.** El presupuesto se agotó y la instancia quedó sorda con disco libre. |
| Disk IO Balance ≈ 0% + DISK 100% | **Las dos.** Sin dirimir por una sola: anotar ambos valores y la hora; el camino sigue siendo esperar + liberar disco (no soporte). |
| Proyecto **Active Healthy** + PostgREST 200 (verificar por API después) + DISK < 100% | **Canada volvió.** El panel muestra el estado actual, no el del colapso: anotar los valores actuales y compararlos con la línea base del 7 dic (§3.1). Pasar al §4.4. |
| Panel muestra «read-only» / «restricted» sin valores de disco | Anotar el texto exacto del aviso y la fecha de restricción; es la cuota de org actuando (gracia hasta 2027-01-04). |

**Éxito mínimo del encargo:** los cuatro números de la página #2/#4 (Disk IO Balance actual y mínimo 7 días, Disk usage %, Database size) + el estado del proyecto + la fecha de restricción de cuota, cada uno con hora UTC de lectura. Sin esos cuatro números, el encargo no dirime nada.

### 4.4 Si Canada volvió entre tanto, el encargo cambia así

1. **La API puede responder:** antes de abrir el panel, repetir la sonda decisiva (`GET /rest/v1/relay_config?select=clave&limit=1` con la anon de Canada). Si da 200, Canada está viva por API y el panel mostrará el estado actual, no el del colapso.
2. **Leer primero `vigia_canada_estado` en Coord:** si la fase ya no es `sonda` (neutralizar / verificar / neutralizada), la neutralización de `fn_corpus_poda` puede estar ya en marcha o hecha — el panel ya no es el primer paso; la verificación de `prosrc` por Management API pasa a ser el paso siguiente.
3. **El panel sigue siendo necesario, con otra pregunta:** ya no «qué la tumbó» sino «cuánto queda»: Database size actual vs 1,5 GB del 7 dic, Disk usage % actual, Disk IO Balance actual y mínimo 7 días, y si la restricción de cuota sigue vigente (gracia hasta 2027-01-04). Si el disco sigue ≥ 95%, Canada puede volver a caer en la próxima corrida de los jobs 264/231: no reinsertar corpus ahí y no reanudar ingesta hasta medir `pg_database_size`.
4. **No reintentar la sonda de raíz PostgREST** como prueba de vida: da 401 también en proyectos sanos.

### 4.5 Qué NO hacer en el navegador

- No abrir ticket de soporte ni pedir revisión (P3 cancelado; soporte nunca — orden 2026-12-07 18:55/18:56 -05).
- No pulsar «Upgrade to Pro», «Restart project» ni ningún botón de escritura: solo lectura; la decisión de subir a Pro o reiniciar es palabra de Jardinero.
- No usar la cadena «universal» como correo en Google (precedente P1: Google la normaliza a `universal@gmail.com` y rechaza).
- No reconfigurar TOTP en una cuenta que ya lo tiene (Google puede imponer hasta 7 días de periodo de confianza).
- No reproducir valores de claves, tokens ni JWTs en el informe de vuelta: solo nombres, conteos, códigos y tamaños.

## 5. Veredictos del frente

| Afirmación | Veredicto | Evidencia |
|---|---|---|
| Canada sigue caída | SÉ | 503 PGRST002 en 2 sondas (04:20:36 y 04:20:40 UTC) |
| Caída acumulada 33 h 8 min | SÉ | desde 2026-12-07 19:12 UTC |
| Causa actual de la caída | NO SÉ | sin evidencia nueva |
| Vigía vivo, fase sonda, estado vigilando | SÉ | `vigia_canada_estado` HTTP 200, ts 04:20:00 UTC, req 9384 |
| `fn_corpus_poda` neutralizada | NO SÉ | no legible con Canada caída; neutralización pendiente del regreso |
| Coord `relay_config` = 1.049 claves | SÉ | Content-Range 0-0/1049 |
| Escrituras concurrentes continúan (+5 en ~27 min) | SÉ (el conteo) / NO SÉ (el autor) | 1.044 → 1.049 |
| Panel 7 dic: DISK 100%, DB 1,5 GB, WAL 224 MB, SYSTEM 167,8 MB, CPU 98%, Disk IO Balance 99% | SÉ (reconstrucción de informe) | L8 §2.1, panel P1/P2 23:49–23:56 UTC |
| Disk IO Balance no medible por API | SÉ | KB Supabase 2026-11-18 + búsqueda web 2026-12-09 |
| Qué disparó la restricción, tamaño o Disk IO | NO SÉ | solo el panel dirime; encargo §4 listo |

## 6. Persistencia redundante de este informe

- **Local:** `~/workspace/reconstruccion/canada_panel_preparacion_2026-12-08.md` (este archivo).
- **Drive:** MIU_PERSISTENCIA_L7, subcarpeta nueva (ver §6.1).
- **GitHub:** Jaime393/MIU, `memoria/canada_panel_preparacion_2026-12-08.md`, rama main (ver §6.2).
- **Coord:** puntero en texto en `relay_config`, clave `canada_panel_preparacion_2026-12-08` (ver §6.3).

### 6.1 Drive

- Carpeta L7: ID `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`.
- Subcarpeta creada: `canada_panel_20261208`, ID `1-IQ4pBEAB8lj5EpqKDLrEefOmbgyMft5`.
- Archivo subido: `canada_panel_preparacion_2026-12-08.md`, ID `1zuE4vLsMOsmrhGEL4yAjB4e4lzKkfgB6`; contenido final sincronizado con `files update` y tamaño verificado con `files get` (idéntico al local).
- Enlace: https://docs.google.com/document/d/1zuE4vLsMOsmrhGEL4yAjB4e4lzKkfgB6/edit?usp=drivesdk

### 6.2 GitHub

- Repo Jaime393/MIU, ruta `memoria/canada_panel_preparacion_2026-12-08.md`, rama main.
- Primera subida: commit `4c17179c7c8d0142997c20af8c0e29dfa38b8bd9` (2026-12-09T04:22:33Z); blob sha `25c224d97e16e02ddd3eb8f95b2a62a2dece21fe`, 18.363 B — verificado: el blob local coincidía byte a byte con el remoto. Contenido final sincronizado después con `create_or_update_file` (actualización con SHA); blob final verificado de nuevo tras la actualización.
- URL: https://github.com/Jaime393/MIU/blob/main/memoria/canada_panel_preparacion_2026-12-08.md
- Aprobación por tarjeta: concedida en cada llamada (sin caducidad).

### 6.3 Coord (puntero en texto, sin secretos)

- Clave `canada_panel_preparacion_2026-12-08` en Coord `relay_config` (ref `fepyzxwyneervidlybvi`).
- Valor: texto con las ubicaciones del informe (local / Drive / GitHub). Sin valores de claves ni tokens.
- Regla aditiva: leer antes de escribir; si la clave ya existe con el mismo valor, no hacer nada; si existe con valor distinto, guardar bajo nombre con sufijo, nunca reemplazar.
