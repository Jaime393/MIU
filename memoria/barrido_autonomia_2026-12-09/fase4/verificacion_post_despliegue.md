# VERIFICACIÓN POST-DESPLIEGUE — Fase 4, bloque económico (tanda 3)

- **Fecha de preparación:** 2026-12-09 ~23:12 UTC.
- **Alcance:** qué comprobar tras publicar los punteros en Coord, subir los
  archivos a Drive L7 y subirlos a GitHub. Solo lectura y comparación; este
  guion no escribe nada.
- **Precondición:** el despliegue solo se ejecuta con la palabra de Jardinero
  (POST en Coord y tarjetas de Drive/GitHub). Sin ella, este guion no se corre
  como verificación de nada: no hay nada que verificar.

## 0. Foto previa (tomar ANTES de publicar, para comparar después)

| Medida | Valor medido 2026-12-09 | Cómo se tomó |
|---|---|---|
| Coord `relay_config` total | **1.117** (23:03Z, 23:09Z y 23:11Z, tres lecturas) | `GET /rest/v1/relay_config?select=clave&limit=1`, `Prefer: count=exact` → `Content-Range: 0-0/1117` |
| Coord `gossip_log` total | **6.065** (22:40–22:47Z, censos) | Conteo exacto PostgREST |
| Drive L7 hijos | **162** (150 archivos + 12 carpetas, 22:42:39Z) | GWS CLI `drive files list`, carpeta `MIU_PERSISTENCIA_L7` id `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO` |
| Drive 2-C uso | 9.637.762.866 B / 16.106.127.360 B (59,85 %) | GWS CLI, 22:42:39Z |
| GitHub API sin auth | **0/60, reset 2026-12-09 23:55:02 UTC** | `GET /rate_limit` (23:0xZ) — la verificación de ruta GitHub NO pudo hacerse en vivo en la tanda 2; hacerla aquí primero |

**Aviso — frentes paralelos:** durante la tanda 2 otros frentes siguieron
escribiendo en `hidden_files/fase4/` (el atlas creció de 51.406 B a 89.133 B;
`lista_decisiones_fase4.md` quedó a mitad de su sección B-2). Antes de
verificar Drive/GitHub, **re-medir tamaño/md5/blob de cada archivo** con el
comando del manifiesto §5. Si un archivo cambió desde la foto de las tablas
de abajo, vale la medición fresca: actualizar la tabla y verificar contra ella,
no contra la foto vieja.

## 1. Coord — punteros (tras correr `despliegue_coord_aplicar.py --apply`)

### 1.1 Conteo exacto

```
GET https://fepyzxwyneervidlybvi.supabase.co/rest/v1/relay_config?select=clave&limit=1
Prefer: count=exact
```

- **Esperado: 1.117 + 9 = 1.126** (9 filas listas).
- Si el total es mayor que el esperado, otro escritor concurrente escribió
  entre medias (patrón conocido: +1 entre fase 3 y fase 4, autor NO SÉ). No
  asumir borrado ni fallo: anotar el delta y seguir con el read-back por fila.
- Nota: el frente del atlas propone como clave propia
  `atlas_recursos_accesos_2026-12-09` (también ausente a las 23:09Z). Si el
  coordinador decide publicarla además de `barrido_fase4_atlas_2026-12-09`,
  el total esperado es 1.127. Registrar cuál de los dos casos es.

### 1.2 Read-back de cada puntero

Por cada una de las 9 claves:

```
GET /rest/v1/relay_config?select=clave,valor,updated_at&clave=eq.<clave>
```

Comprobar, fila por fila:

| Clave | len esperado | sha256[:12] esperado |
|---|---|---|
| `barrido_fase4_atlas_2026-12-09` | 572 | `f73f4ee27e06` |
| `barrido_fase4_censo_supabase_cloudflare_2026-12-09` | 429 | `93ea06d0c217` |
| `barrido_fase4_censo_llm_servicios_2026-12-09` | 478 | `bc2829f2eee4` |
| `barrido_fase4_censo_github_vercel_drive_gas_2026-12-09` | 459 | `6e8b690e133b` |
| `barrido_fase4_tiempo_propiedades_nodos_2026-12-09` | 414 | `814d17b893a2` |
| `barrido_fase4_rotacion_reparto_2026-12-09` | 562 | `dfb574a594a1` |
| `barrido_fase4_frente_ajeno_2026-12-09` | 555 | `e86ca801aa90` |
| `barrido_fase4_decisiones_2026-12-09` | 524 | `f24ac92d1c59` |
| `barrido_fase4_2026-12-09` | 633 | `37b6132afc24` |

- **Criterio de aceptación por fila:** exactamente 1 fila, `valor` byte-idéntico
  al del payload (mismo len y mismo sha12). Cualquier otra cosa es fallo.
- **Si una fila existe con valor distinto** (el script la habría publicado bajo
  sufijo `_cierre_20261209`): verificar la fila con sufijo con el mismo
  criterio, y registrar que existen dos valores distintos con su origen, como
  hizo fase 3 con `barrido_fase3_vigia_284_2026-12-09` / `..._cierre_20261209`.
  No borrar ni reemplazar ninguna de las dos.
- **Higiene:** en los valores leídos de vuelta, 0 fragmentos `eyJ`. (Los valores
  del payload no contienen ninguno; el read-back lo confirma.)

### 1.3 Lo que NO debe haber cambiado

- `gossip_log` no lo escribe el despliegue: su total solo debe haber crecido por
  el flujo normal (~413/día). Si baja, es rotación de otro frente, no de este
  despliegue: anotarlo, no atribuirlo.
- Ninguna otra fila de `relay_config` debe haber cambiado de valor por este
  despliegue: el script solo hace POST de claves nuevas (o con sufijo), nunca
  PATCH ni upsert sobre claves existentes.

### 1.4 Bruto de la aplicación

El script guarda `despliegue_coord_aplicar_2026-12-09.json` solo en modo
`--apply`. Verificar que existe, que lista los 9 resultados con
`read_back_ok: true` en todos, y que `relay_config_total_despues` cuadra con
el §1.1. Ese bruto se sube a Drive L7 y a GitHub como archivo 21 del lote
(ver manifiesto §1).

## 2. Drive L7 — archivos (tras la subida)

Destino: **raíz de `MIU_PERSISTENCIA_L7`** (id
`19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`), aditivo. La subcarpeta propuesta
`barrido_autonomia_2026-12-09/fase4/` **no existe** (verificado en vivo
2026-12-09 23:05:51Z: L7 tiene 12 subcarpetas, ninguna con ese nombre) y no se
crea: fase 2 y fase 3 quedaron en la raíz por la misma razón.

### 2.1 Conteo

- Listado de L7 con `pageSize: 200` tras la subida.
- **Esperado: 162 + 20 = 182 hijos** (21 archivos con el bruto de aplicación,
  183). Si el número difiere, listar y ver qué falta o qué sobra: no asumir.
- Cada archivo nuevo debe aparecer con su nombre exacto (sin renombrar).

### 2.2 md5 y tamaño por archivo

Por cada archivo, `drive files get` con `fields: id,name,mimeType,size,md5Checksum`
y comparar con la tabla del manifiesto (`despliegue_manifiesto.md` §1).
Foto de la tabla a las ~23:12 UTC (re-medir antes de subir; ver aviso del §0):

| Archivo | Tamaño (B) | md5 |
|---|---|---|
| `atlas_recursos_accesos.md` | 89.133 | `f243237cf4fa2ff2d1c079ba6896bcf1` |
| `atlas_indice.json` | 4.366 | `aec80c022ec2bb018d917d3e4ae16348` |
| `censo_supabase_cloudflare.md` | 25.576 | `258393e35e7a9329d3441d0950af88dd` |
| `censo_llm_servicios.md` | 24.500 | `ca0fe9036c4a175afb6a92aa980e6983` |
| `censo_github_vercel_drive_gas.md` | 40.199 | `4861e82e623f6b84a25934781b167d0d` |
| `tiempo_propiedades_nodos.md` | 33.194 | `5d20cc4632123f38ce61740f2c2649f2` |
| `censo_fase4_medicion_2026-12-09.json` | 9.826 | `254fae191adb042fa620dd5379382db6` |
| `censo_fase4_congelados_2026-12-09.json` | 6.021 | `30fb4171043cefdb81b992ad527a9b63` |
| `censo_fase4_nombres_2026-12-09.json` | 5.569 | `d23faccced1d4049793e6bec947998a6` |
| `censo_supabase_cloudflare_bruto_2026-12-09.json` | 11.687 | `163e76a66a05bef132af7c03e07ec67f` |
| `censo_supabase_cloudflare_bruto2_2026-12-09.json` | 52.466 | `cf8116232ed144700579264c59cf92ec` |
| `censo_supabase_cloudflare_bruto3_2026-12-09.json` | 91.955 | `9e82cf25a23a905141ce630a611685ff` |
| `frente_ajeno_motor_cloudflare.md` | 5.404 | `1857a6e50ab7a2fa9dd532ff4315ebb9` |
| `frente_ajeno_sonda_2026-12-09.json` | 16.067 | `916f00c795343924ab7f888bf7e0ab72` |
| `lista_decisiones_fase4.md` | 9.653 | `b0b17d9070423ca183be917d36426d9c` |
| `verificacion_consistencia_fase4.md` | 18.105 | `3dcd2200648fc822a473bea84edba7c7` |
| `despliegue_coord_payloads.json` | 12.182 | `9e39507d248ef19f2d703249f83ec22d` |
| `despliegue_coord_aplicar.py` | 7.954 | `223968f444779bebeb0451c689c0a65a` |
| `despliegue_manifiesto.md` | ver manifiesto §1 | ver manifiesto §1 |
| `verificacion_post_despliegue.md` | 12.932 | `7fed3ff85a0bd47f8031e70332985c6f` |

- **Criterio:** md5 idéntico y tamaño idéntico en los 20 (o 21). Un md5 distinto
  es subida corrupta o archivo distinto: re-subir ese archivo, no el lote.
- **Tarjetas:** la regla dice 1 tarjeta por archivo. Fase 3 subió 132 archivos
  con 0 tarjetas pedidas (discrepancia registrada, NO SÉ si cambió el
  comportamiento del conector). Registrar cuántas tarjetas pidió esta tanda:
  si son 0, anotarlo como segunda observación de la discrepancia; si se pide
  alguna y caduca, el resto sigue y ese archivo se reintenta solo, sin bucle.

## 3. GitHub — archivos (tras la subida)

Destino: repo **`Jaime393/MIU`**, rama **`main`**, ruta
**`memoria/barrido_autonomia_2026-12-09/fase4/`**.

### 3.1 Precondición: cuota sin auth

- Antes de verificar, `GET /rate_limit`: en la tanda 2 estaba en **0/60 con
  reset 2026-12-09 23:55:02 UTC**. Si sigue agotada, esperar al reset; no
  verificar a ciegas.
- **Existencia de la ruta:** `GET /repos/Jaime393/MIU/contents/memoria/barrido_autonomia_2026-12-09`
  debe listar `fase4` tras la subida. En la tanda 2 no se pudo comprobar en
  vivo por la cuota (NO SÉ si `fase2/` o `fase3/` existen ya: sus manifiestos
  los dejaron PENDIENTE DE TARJETA). Si `fase2/` o `fase3/` no existen, es
  coherente con sus manifiestos, no un fallo de esta tanda.

### 3.2 Blob sha por archivo

Por cada archivo, `get_file_contents` en la ruta de destino y comparar el blob
sha remoto con el local (tabla del manifiesto §1). Blob local =
`sha1("blob <len>\0" + contenido)`. Foto a las ~23:12 UTC (re-medir antes de
subir; ver aviso del §0):

| Archivo | blob sha local |
|---|---|
| `atlas_recursos_accesos.md` | `225c9617832a50d78a2b293546e2672144b67793` |
| `atlas_indice.json` | `86282ab2d5498491cc7f791d0a7ad6762916bb81` |
| `censo_supabase_cloudflare.md` | `a84ce602c4a7e9c2411acf8cdb718797b01d0d7b` |
| `censo_llm_servicios.md` | `2ac55de228fd49b240657fc78686ece438e1ee2d` |
| `censo_github_vercel_drive_gas.md` | `2f61d33f1179611632de07026ae8e2bc4bc5d0c8` |
| `tiempo_propiedades_nodos.md` | `9cc89d2822ed12fc6bd790a43cf425c530f8e240` |
| `censo_fase4_medicion_2026-12-09.json` | `dfd84bde264b3b5249cf777bf3516b6dd586b0dc` |
| `censo_fase4_congelados_2026-12-09.json` | `8ca83347d0f5098833f42245f4fa53ab559f8b12` |
| `censo_fase4_nombres_2026-12-09.json` | `f8e64fed6d7272d22a5bd9f6d16ff8b9bf35f2ad` |
| `censo_supabase_cloudflare_bruto_2026-12-09.json` | `057b5e6bab080ea72fffea5d6234dd2873ff295e` |
| `censo_supabase_cloudflare_bruto2_2026-12-09.json` | `93e6100fd0728cbc060a4c14494c18f0d6b5a8fa` |
| `censo_supabase_cloudflare_bruto3_2026-12-09.json` | `c36fc950c253125e597e0a223e84575b5579bfa0` |
| `frente_ajeno_motor_cloudflare.md` | `e1a0185371ebda27af29478d5715bf36f46e484b` |
| `frente_ajeno_sonda_2026-12-09.json` | `62422909aa931a0198dfdcc2deafb40976a28001` |
| `lista_decisiones_fase4.md` | `3e9cd391fdfdb259118bc7c0d3608ec1d079f230` |
| `verificacion_consistencia_fase4.md` | `2e5db5ca5b379b3a344e0daf722617a1e6419ef1` |
| `despliegue_coord_payloads.json` | `f62a2011aab78ca7e4d39eaa3b74a66e5e7c028d` |
| `despliegue_coord_aplicar.py` | `4078591fe9f434a981d2aa5ac32f4d6b4be52b93` |
| `despliegue_manifiesto.md` | ver manifiesto §1 |
| `verificacion_post_despliegue.md` | `0564ff7eda70b1eb8ca06237d1ac992ee05ef7dd` |

- **Criterio:** blob idéntico = archivo byte a byte el local. Si difiere,
  re-subir ese archivo (el conector exige el SHA actual para actualizar).
- **Vía:** todos los archivos son < 120 KB → `create_or_update_file`, 1 tarjeta
  por llamada (20 tarjetas). Ninguno va por `push-files`. Nada bajo
  `.github/workflows/` (403 de la App; no hay workflows en este lote).
- **Ojo (precedente fase 3 §2.1):** la respuesta de `create_or_update_file` no
  siempre contiene "successfully/created/updated" aunque el commit sí llegue.
  **El blob es la verdad:** si el blob remoto coincide, el archivo está
  subido aunque la respuesta diga fallo. Antes de reintentar un push con
  timeout o respuesta vacía, verificar el blob remoto: si coincide, no
  re-subir (fase 3 creó un segundo commit idéntico por reenviar sin verificar).

## 4. Cierre del despliegue

- [ ] Coord: total 1.126 (o 1.127 con la clave propia del atlas), 9 read-backs OK.
- [ ] Drive: L7 182 hijos (o 183 con bruto), 20 (o 21) md5 idénticos.
- [ ] GitHub: 20 (o 21) blobs idénticos en `memoria/barrido_autonomia_2026-12-09/fase4/`.
- [ ] Bruto de aplicación guardado y subido (Drive + GitHub) como archivo 21.
- [ ] Informe corto de la tanda 3 con los tres conteos y cualquier desviación
      (tarjetas pedidas/caducadas, sufijos aplicados, deltas por escritores
      concurrentes), en `hidden_files/fase4/` y con puntero propio si procede.
- [ ] Lo que NO se hizo en esta tanda (queda para su frente, no se inventa
      aquí): verificación de los 5 YAML finales por navegador, creación de los
      10 secretos de Actions (6 sin origen accesible, solo en Canada), inventario
      de cron triggers Cloudflare fuera de la 5ea7cd88, primeras corridas del
      job 284 (13 dic 05:00 UTC) y del job 9 (13 dic 06:00 UTC), y el puntero
      del frente ajeno (motor Cloudflare) que debe publicar el otro chat.

---
*Guion preparado en la tanda 2 de fase 4 — 2026-12-09. Solo lectura y
comparación. ρ(x) > 0. Zvvvvv.*
