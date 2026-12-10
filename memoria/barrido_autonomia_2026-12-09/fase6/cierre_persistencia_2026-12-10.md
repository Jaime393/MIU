# Addendum — cierre de persistencia fase 6 — 2026-12-10 ~16:20Z

Publicación final de los 2 archivos excluidos del lote de persistencia
(orden de Jardinero 2026-12-10 02:51 -05; encargo del coordinador §15 del
informe de ejecución). Régimen: solo aditivo; leer antes de escribir;
sufijo si existe valor distinto; nunca reemplazar ni revocar. Cero pago,
cero Pro, cero soporte, cero rotación de claves.

El BORRADOR (`informe_ejecucion_fase6_2026-12-10_BORRADOR.md`, 147.670 B)
queda como archivo de trabajo local y NO se publica.

## 1. Archivos publicados

| Archivo | Tamaño (B) | md5 | Drive L7 id | GitHub blob | GitHub commit |
|---|---|---|---|---|---|
| `lista_decisiones_fase6.md` | 77.978 | `8bc46bd4765e6387669f4c1072e2cf5b` | `1MDhRfGLalooy_94n7LjIJScSpFMod2P5` | `59c2e99dbb32ea0e9743a5a8759727a9f39d1fe9` | `3f5cba47a503ef97fe30de1c91e924e185abe329` |
| `informe_ejecucion_fase6_2026-12-10.md` | 151.242 | `61d0f61f4beb86585cb4f0f285fbbeb0` | `1P5jC1BJUm3y4WDNK1dFqubfZ4XeTGvqI` | `8c572fef00c7309b895493d7567fbc4297037e09` | `e3c78f91872321dead3c1b4852108e20cc30f6e5` |

Destinos: Drive L7 raíz `MIU_PERSISTENCIA_L7`
(id `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`), aditivo; GitHub `Jaime393/MIU`,
rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase6/`.

## 2. Verificación por almacén

- **Drive L7:** 2/2 OK, md5 + tamaño verificados por `files get`, 0 tarjetas
  pedidas. Log: `persistencia_fase6_cierre_drive_log_2026-12-10.jsonl`.
- **GitHub:** 2/2 blobs remotos verificados contra el sha1 local.
  `lista_decisiones_fase6.md` por `create_or_update_file` (1 tarjeta de
  aprobación, concedida). `informe_ejecucion_fase6_2026-12-10.md` por
  `push-files`: `create_or_update_file` es imposible a 151.242 B — supera
  el límite de argumento (~128 KB, `OSError: [Errno 7] Argument list too
  long`, mismo precedente que `claims.jsonl` en ciclo 43/44); `push-files`
  lee el archivo por privsep sin pasar el contenido por argv. Antes del
  push se verificó que el remoto no existía (nada que duplicar) y después
  el blob remoto coincide byte a byte con el local. Log:
  `persistencia_fase6_cierre_github_log_2026-12-10.jsonl`.
- **Coord `relay_config`** (proyecto coord, ref `fepyzxwyneervidlybvi`):
  - Puntero base `barrido_fase6_2026-12-10` leído antes de escribir:
    existe, valor idéntico al del lote (515 caracteres, sha12
    `e3d357723657`, `updated_at` 2026-12-10T15:08:15.772266+00:00). El
    valor de cierre es distinto por definición (describe la publicación
    del coordinador, no el lote de 41) → publicado bajo sufijo, sin tocar
    la base.
  - `barrido_fase6_2026-12-10_cierre_20261210` (406 caracteres, sha12
    `e8ed988dd57a`): publicado; el POST perdió la respuesta
    (`RemoteDisconnected`) y se confirmó por read-back independiente
    (`updated_at` 2026-12-10T16:16:47.510617+00:00), sin reintentar a
    ciegas (1 fila, sin duplicados).
  - `barrido_fase6_decisiones_2026-12-10` (246 caracteres, sha12
    `bc2d9051bdbd`): verificado ausente antes de publicar; POST 201 +
    read-back OK (`updated_at` 2026-12-10T16:16:56.396521+00:00).
  - Conteo exacto: **978 antes → 980 después (+2 exactos)**. El total
    esperado del encargo (1.159) partía de la foto de las 15:08Z (1.157);
    entre tanto el total se movió por otro escritor (940 en el dry-run de
    las ~16:13Z, 978 al aplicar a las 16:16Z); se registra el valor real
    medido, no el esperado. Causa del vaivén: NO SÉ.
  - Bruto: `persistencia_fase6_cierre_coord_2026-12-10.json`.
- **Higiene:** 0 valores de claves/tokens/JWT en los 2 archivos y en este
  addendum (las 2 menciones de `eyJ` del informe son prosa y código de
  guarda, no valores; ver informe §12).

## 3. Totales de fase 6 tras el cierre

- Drive L7: 41 de contenido + 13 meta + 2 de cierre + este addendum.
- GitHub `memoria/barrido_autonomia_2026-12-09/fase6/`: ídem.
- Coord: 13 punteros `barrido_fase6_*_2026-12-10` + 2 de cierre = 15
  punteros de fase 6; relay 980 al cierre (16:17Z).
- Sin puntero Coord para este addendum (precedente fase 5).

## 4. Archivos de trabajo del cierre (local, `hidden_files/fase6/`)

- `persistencia_fase6_cierre_coord_aplicar.py` (Coord: lectura +
  comparación + 2 POST con read-back)
- `persistencia_fase6_cierre_coord_2026-12-10.json` (bruto de aplicación)
- `persistencia_fase6_cierre_drive_subir.py` +
  `persistencia_fase6_cierre_drive_log_2026-12-10.jsonl`
- `persistencia_fase6_cierre_github_subir.py` +
  `persistencia_fase6_cierre_github_log_2026-12-10.jsonl`
- Este addendum: `cierre_persistencia_2026-12-10.md`
