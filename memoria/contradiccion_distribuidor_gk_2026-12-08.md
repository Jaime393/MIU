# Contradicción del distribuidor GK: 10/10 (2026-10-17) frente a 4/10 (L1D, 2026-12-07)

**Fecha:** 2026-12-08 ~23:00 -05 · **Frente 3, ronda coordinada** · **Régimen:** solo lectura.
No se tocó el distribuidor, no se re-apuntó nada, no se escribió en ninguna base.
Sin valores de claves, tokens, JWT ni credenciales en este informe: solo nombres,
conteos, códigos HTTP, tamaños y fechas.

## 0. Veredicto

**No hay contradicción entre el 10/10 del 2026-10-17 y el 4/10 de L1D.**
Miden cosas distintas, en fechas distintas, con código distinto. Ambas pueden ser
correctas en su fecha.

La contradicción **real** y sin resolver es otra, entre dos mediciones del
**mismo** distribuidor v1 con seis días de diferencia: **10/10 verificado el
2026-12-01 frente a 4/10 medido el 2026-12-07**. Seis filas de token
(`supa_ext_*_anon` de gsfq, hwvz, axgi, qayr, dypq y nrlz) estaban presentes y
verificadas por uso el 1 dic y ya no estaban el 7 dic. Ninguna función del
código volcado de Canada borra esas filas. La causa de su desaparición es NO SÉ.

| Medición | Fecha | Código | Payload | Refs | Cómo se midió | Estado |
|---|---|---|---|---|---|---|
| 10/10 201 OK | 2026-10-17T20:07Z | Distribuidor V271 (código no localizado) | 25 claves reales, 8 proveedores | 10 (con qtmc, sin nrlz) | Marcador auto-reportado `_dist_v271_resultado` | NO VERIFICADO (sin código ni verificación por destino en local) |
| 10/10 aterrizaje | 2026-12-01 06:01–06:06 UTC | `fn_distribuidor_canada_v1`, job 275 | marcadores `golden_*` (35 filas) | 10 (con nrlz, sin qtmc) | Re-lectura de los 10 destinos, 35/35 idénticas | SÉ (verificado por destino) |
| 4/10 efectivo | 2026-12-07 15:07–15:24 UTC | `fn_distribuidor_canada_v1`, job 275 | marcadores `golden_*` | 4 (oxni, pryg, fepy=Coord, cgog) | Lectura en vivo de Canada + 3 conteos | SÉ (corroborado, ver §4) |

Precisión sobre el encargo: ningún informe del 7 dic afirma un 10/10. El
10/10 del 2026-10-17 se cita por primera vez el 1 dic
(`pendientes_api_frente2_distribuidor.md` §1) y se repite el 8 dic
(`puntos_ciegos_supabase_2026-12-08.md:79`). Los informes del 7 dic (L1D y L6
frente 3) dicen 4/10. La fecha "7 dic" del encargo no corresponde a la fuente
del 10/10; el 10/10 es un marcador del 17 oct citado en informes posteriores.

## 1. Qué significa "distribuir" en cada generación

Tres generaciones distintas; confundirlas es el origen de la contradicción
aparente.

### 1.1 V271 (octubre 2026) — el 10/10 del 2026-10-17

- **Evidencia primaria (leída en el volcado, no en resúmenes):**
  `supabase_canada/relay_config.json` (volcado 29 nov, 1.944 filas), tres filas:
  - `_dist_v271_resultado` = `10/10_201_ok_2026-10-17T20:07Z`,
    ts 2026-10-17T20:12:06Z.
  - `_dist_v271_req_ids` = 16 ids de petición pg_net secuenciales (34488–34503),
    ts 2026-10-17T20:10:54Z: 10 refs (oxni, gsfq, pryg, hwvz, axgi, qtmc, fepy,
    cgog, qayr, dypq) + 6 reintentos (gsfq, hwvz, axgi, qtmc, qayr, dypq).
  - `_dist_v271_claves_distribuidas` =
    `25_keys_anthropic4+cohere2+gemini5+mistral2+requesty2+sk3+deepcool3+groq_extra4`
    (4+2+5+2+2+3+3+4 = 25), ts 2026-10-17T20:12:06Z.
- **Qué distribuía:** 25 claves reales de 8 proveedores, no marcadores
  `golden_*`. Conjunto de refs con **qtmc** (proyecto luego borrado) y sin
  **nrlz** (Dieguito, creado el 1 dic).
- **Código que lo escribió: NO localizado.** No aparece en
  `huerfanas/pg_proc_canada_prosrc.txt` (114 funciones; 0 menciones a
  `_dist_v271`): las únicas funciones de distribución ahí son
  `fn_distribuidor_canada_v1` (línea 1593), `fn_golden_key_distribute`
  (línea 2047) y `fn_malla_distribuir` (línea 2629). `V271` es también la
  versión del GAS vivo (`V271_DARWIN`, nodo xavrL5), pero los ids registrados
  son de pg_net (secuenciales, propios de SQL), no de GAS. Autoría: NO SÉ.
- **Verificación por destino: ninguna en local.** F2 verificó 0 filas
  `golden_*` en los destinos, pero eso no cubre estas 25 claves (otros
  nombres). El "201 OK" es lo que el marcador dice de sí mismo.

### 1.2 `fn_golden_key_distribute` (job 204, la vieja) — el `sent=10` falso

- **Código:** `gk_disparadores/fn_golden_key_src.json` y prosrc línea 2047.
  Array de 10 refs con qtmc, sin nrlz. URL con **ref corto**:
  `https://<corto>.supabase.co/rest/v1/relay_config`. Cuenta `sent++` tras
  `net.http_post` asíncrono **sin leer `net._http_response`**: `sent` cuenta
  intentos, no entregas.
- **Medición F2 (2026-12-01, `pendientes_api_frente2_distribuidor.md` §1 y §5):**
  HTTP 0 en 10/10 refs (3 reintentos por ref); Coord tenía 0 filas `golden_*`
  en vivo y en el volcado del 30 nov; ningún destino tenía nada. El marcador
  `_gk_dist_last` decía `11-30 02:26|sent=10|keys=12` con ts 2026-10-17: el
  valor es fresco (el upsert `ON CONFLICT DO UPDATE` no toca `ts`), el `sent=10`
  es falso. La función "succeeds" cada 10 min distribuyendo al vacío desde que
  se escribió.
- **Retiro:** 2026-12-01, job 204 unscheduled tras verificar creado el 275
  (`despliegue_distribuidor_2026-12-01.md` §1). Última corrida 05:56 UTC.

### 1.3 `fn_distribuidor_canada_v1` (job 275, la vigente) — el 10/10 del 1 dic y el 4/10 del 7 dic

- **Código leído:** `gk_def_fn_distribuidor_canada_v1.sql` (copia local) y
  `despliegue_distribuidor/d2_fn_distribuidor_canada_v2.sql.json` (el nombre
  del archivo dice "v2" pero define `fn_distribuidor_canada_v1`; 10 refs con
  nrlz, sin qtmc, URL con ref completo). Coincide con el prosrc volcado
  (línea 1593).
- **Qué hace:** payload = filas `golden_%` de Canada `relay_config` cuyo valor
  no empieza por `_gk_%` (marcadores nombre+`|200|`+marca de tiempo, no valores
  de secreto). Por cada ref del array: lee `supa_ext_<ref-completo>_anon` de
  Canada `relay_config`; **si el token es no-NULL**, emite `net.http_post` a
  `https://<ref-completo>.supabase.co/rest/v1/relay_config` con
  `Prefer: resolution=merge-duplicates,return=minimal` y suma 1 a `sent`; si es
  NULL, salta el ref en silencio. Escribe `_gk_dist_canada_v1_last` =
  `MM-DD HH24:MI|sent=N|keys=M|ref=all` y devuelve `N sustratos notified, M
  golden keys`.
- **Qué cuenta como éxito en este código:** que el token exista (no-NULL) y el
  POST se emita. La función **tampoco lee la respuesta HTTP**: `sent=10`
  significa "10 POST emitidos", no "10 entregas 201 confirmadas". El 10/10 del
  1 dic es sólido no por el marcador, sino por la re-lectura de destinos (§3).
- **Ciclo GK completo:** observe 202 → harvest 203 → distribute 275, cada
  10 min (`6,16,26,36,46,56` para el 275); limpieza jobs 221 + 277 cada 2 h
  (`fn_cleanup_golden_destinos_proc`, prosrc línea 1237; su puerta de token es
  la misma: reporta `SIN TOKEN supa_ext_<ref>_anon; saltado`).

### 1.4 `fn_distribuidor_canada_v2` con filtro de rotación (preparado, sin aplicar)

- **Código:** `l6_frente3/l6_frente3_rotacion.sql` (2026-12-07 ~23:30 UTC, L6
  frente 3). Función **nueva**, v1 intacta en su sitio; validada 21/21
  (`l6_frente3_validar.py`, 2026-12-07 ~23:35 UTC).
- **Filtro que añade:** antes de enviar a cada ref, lee `presupuesto_rotacion`:
  salta el ref si está `caido` o con `mb_actual >= 350` (70% del techo de
  500 MB) y lo cuenta en `v_saltados`; marcador `_gk_dist_canada_v2_last`
  con enviados y saltados; si no queda destino sano, no envía nada
  (fail-closed, `SIN_DESTINO`). Mismo array de 10 refs; cipher fuera.
  Tablas `presupuesto_rotacion` + `presupuesto_rotacion_hist`,
  `fn_rotacion_destino`, `fn_rotacion_registrar`; job de medición comentado
  (no se crea sin palabra).
- **Relevancia para el veredicto: ninguna en el pasado.** La v2 no corría en
  ninguna de las dos mediciones. Y no habría cambiado el 4/10: v2 conserva la
  misma puerta de token que v1 (salta sin token) y su filtro es por
  salud/tamaño, no por token. La v2 lee tokens y tabla de rotación desde
  **Canada**, así que la reintegración de accesos en Coord no la afecta.

## 2. La medición 10/10 del 2026-10-17 (fuente y método)

- **Archivo y fecha:** filas `_dist_v271_*` en `supabase_canada/relay_config.json`
  (volcado 29 nov), ts 2026-10-17T20:10:54Z y 20:12:06Z. Primera cita en
  informe: `pendientes_api_frente2_distribuidor.md` §1 (2026-12-01 ~05:35–06:00
  UTC). Repetida en `puntos_ciegos_supabase_2026-12-08.md:79` (2026-12-08).
- **Método:** desconocido (código no localizado). Lo que el marcador muestra:
  16 POST pg_net (10 + 6 reintentos) y resultado auto-reportado `10/10_201_ok`.
  Los 6 refs reintentados (gsfq, hwvz, axgi, qtmc, qayr, dypq) son exactamente
  los 6 que L1D encuentra saltados 51 días después — coincidencia registrada,
  sin explicación: los 6 ya eran los que fallaban en octubre, o es azar sobre
  un conjunto de 10.
- **Alcance del veredicto:** el marcador existe (SÉ) y dice 10/10 201 OK (SÉ
  que lo dice). Que la entrega fuera real en los 10 destinos **no se puede
  confirmar ni refutar** con el material local: sin código y sin lectura de
  destinos de esa fecha. Se registra como NO VERIFICADO, no como falso.

## 3. La medición 10/10 del 2026-12-01 (fuente y método)

- **Archivo y fecha:** `despliegue_distribuidor_2026-12-01.md` §§1–4
  (2026-12-01 ~06:00–06:10 UTC).
- **Método (SÉ):** llamada manual `SELECT fn_distribuidor_canada_v1()` →
  `10 sustratos notified, 6 golden keys`, marcador `12-01 06:01|sent=10|keys=6`;
  primera corrida programada del job 275 a las 06:06 UTC `succeeded`,
  marcador `12-01 06:06|sent=10|keys=35|ref=all`; **verificación por re-lectura
  de los 10 destinos**: cada uno con las 35 filas del snapshot idénticas valor
  por valor (fepy/Coord 81 filas: 35 idénticas + 46 stale de una prueba previa;
  los otros 9, 35/35 con 0 extra). Prueba previa en un ref (fepy, 05:49 UTC):
  52/52 idénticas.
- **Tokens ese día (SÉ):** 14 filas `supa_ext_*_anon` en Canada (10 del
  distribuidor + cipher + Panteón ×2 + 1 extra); los 10 del distribuidor
  presentes y verificados por uso. La décima (nrlz/Dieguito) se añadió ese
  día: tabla `relay_config` creada en Dieguito + anon guardado en Canada +
  array ampliado a 10 refs.

## 4. La medición 4/10 de L1D (fuente y método)

- **Archivo y fecha:** `ejecucion_20261207_crecimiento_l1_historia.md` (L1D),
  2026-12-07 ~10:07–10:24 -05 (15:07–15:24 UTC), §2. Medición **en vivo** en
  Canada, antes de su caída (~19:35 UTC ese día).
- **Método (SÉ):** lectura de Canada `relay_config`: solo 4 refs tienen token
  `supa_ext_*_anon` (oxni, pryg, fepy=Coord, cgog); los otros 6 del array se
  saltan (gsfq, hwvz, axgi, qayr, dypq, nrlz). El distribuidor también reparte
  a 4 (`gk_distribuye {sustratos: 4}`).
- **Corroboraciones en el mismo informe:**
  - Limpieza job 277, último ciclo real 08:05 UTC: `borradas_ok: 20` = 4 refs ×
    5 lotes DELETE 2xx (el procedure cuenta peticiones, no filas);
    `obsoletas: 1824` = 4 refs × 456.
  - Conteo directo: fepy (Coord) 458 golden, 442 obsoletas; oxni 458 golden,
    442 obsoletas. 442 = 418 (limpieza 10:00) + 12 (12:00) + 12 (14:00).
  - Job 277: 74 runs, 74 succeeded, 0 fallidos; primer run 2026-12-01 12:05.
- **Caveat honesto:** las tres corroboraciones comparten la misma puerta de
  token (`fn_cleanup_golden_destinos_proc` también salta sin token). Confirman
  4 refs efectivos, pero no son tres mediciones independientes de la presencia
  del token. La consulta exacta de L1D no se puede re-leer: sus scripts
  (`sondeo/l1_*.py`) se listan en el informe §6 y sus salidas estaban en
  `/tmp` (perdidas).
- **Repetida en:** `ejecucion_20261207_crecimiento_l6_frente3.md` §1.1 fila 5
  (2026-12-07 23:15 UTC) y `mapa_escritores_canada_2026-12-08.md` §3
  (2026-12-08 ~18:35 -05).

## 5. El puente: qué había entre ambas fechas

- **Volcado 29 nov (`supabase_canada/relay_config.json`, 1.944 filas):**
  13 filas `supa_ext_*_anon` (10 refs del array viejo + tpfiy ×2 + fzdy),
  incluidas las 9 de los 10 refs v1 (todas menos nrlz), todas con
  ts 2026-10-14T13:01:33Z, len 208. Confirmado por cruce independiente en
  `puntos_ciegos_supabase_2026-12-08.md` §5: los 251 nombres reintegrados a
  Coord el 8 dic ya existían en el volcado Canada, incluidas las anon de los
  6 saltados. El reintegro a Coord **no amplía** el alcance del distribuidor
  v1, que lee desde Canada.
- **Cronología del token (SÉ):** 29 nov → 9/10 presentes; 1 dic → 10/10
  presentes y aterrizaje verificado; 7 dic → 4/10. Seis filas desaparecen o
  se anulan entre el 1 y el 7 dic.
- **Búsqueda del deleter (SÉ, por lectura del prosrc):** en las 114 funciones
  volcadas, ningún `DELETE FROM relay_config` toca `supa_ext_*`. Los DELETE
  existentes son: `_bot_resp_%` (telegram), `golden_(groq|gemini|hf|github)_[0-9]+`
  (`fn_cleanup_golden_noise`), dedup de `golden_%` (`fn_consolidar_golden`),
  `_gko_*` (harvest) y `_gk_fail_%`. Tampoco el harvest marca muertas las
  `supa_ext_*` (marca `_gk_dead_*` sobre claves LLM). No hay deleter conocido
  en el código volcado.
- **Por qué no se puede cerrar hoy:** Canada caída desde 2026-12-07 ~19:35 UTC;
  sus marcadores (`_gk_dist_canada_v1_last`) y su `cron.job` / `job_run_details`
  de la ventana 1–7 dic no son legibles. Los volcados locales son del 29 nov,
  anteriores a la desaparición. `net._http_response` se vació a 0 filas el
  7 dic 19:21 (L4-1), así que tampoco queda el registro de respuestas de esa
  ventana.

## 6. Qué queda en NO SÉ

1. **Qué borró o anuló las 6 filas `supa_ext_*_anon` entre el 1 y el 7 dic**
   (gsfq, hwvz, axgi, qayr, dypq, nrlz). Sin deleter en el código volcado.
   Hipótesis no verificadas (no se afirman): borrado manual, otro job no
   volcado, rotación con cambio de nombre de clave. Dónde estaría: `cron.job`
   + `job_run_details` 1–7 dic y `relay_config` en vivo cuando Canada vuelva.
2. **Qué código escribió `_dist_v271_*` y si su 10/10 201 OK fue real.**
   No está en el prosrc volcado ni en local. Dónde estaría: funciones del
   Panteón (muertas con él el 28 nov) o del GAS V271, o volcados viejos de
   `pg_proc` anteriores al 29 nov.
3. **La consulta exacta de L1D** para el conteo de tokens (scripts en
   `sondeo/l1_*.py`, salidas en `/tmp`, perdidas). El hallazgo está
   corroborado por la puerta compartida (§4), pero la consulta literal no se
   puede re-leer.
4. **Si los 6 tokens ausentes eran inválidos/rotados además de ausentes.**
   L1D midió presencia, no validez. Un token presente pero inválido también
   saltaría en la práctica (POST con 401), pero el código v1 no distingue:
   solo mira no-NULL. Dónde estaría: probar cada anon contra su proyecto
   cuando Canada vuelva (o desde Coord, donde el reintegro del 8 dic ya los
   tiene por nombre — 1.040 claves — pero eso no dice nada de Canada).
5. **Alcance real efectivo hoy.** Con Canada caída, el distribuidor no corre;
   su alcance cuando vuelva depende de si las 6 filas siguen ausentes. La
   propuesta de `puntos_ciegos_supabase_2026-12-08.md:81` sigue vigente:
   leer `_gk_dist_canada_v1_last` y `_dist_v271_*` en vivo y ejecutar una
   distribución de prueba con registro por ref; si el salto persiste con
   claves presentes, leer el cuerpo de `fn_distribuidor_canada_v1` en `pg_proc`.
