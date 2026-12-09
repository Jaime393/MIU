# MANIFIESTO DE PERSISTENCIA — Fase 4 del barrido MIU, bloque económico (2026-12-09)

Estado: **local COMPLETO (verificado); Drive L7 + GitHub + punteros en Coord
PENDIENTES de la tanda 3, con la palabra de Jardinero**.
Las escrituras por conector (GitHub) piden tarjeta de Jardinero, una por
llamada. Si una tarjeta caduca, el resto sigue y el lote se reintenta entero,
sin bucle. Los archivos bajo `.github/workflows/` dan 403 por conector: no se
intentan; no hay workflows en este lote. El puntero en Coord se publica con el
script `despliegue_coord_aplicar.py` (dry-run por defecto).

## 1. Origen local (todo en `~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase4/`)

Medido 2026-12-09 ~23:12 UTC (última re-medición antes del cierre; ver nota de
frentes paralelos al final de esta sección).

### Tanda 1 — 4 censos + 6 brutos JSON (medidos 2026-12-09 22:30–23:02 UTC)

| # | Archivo local | Tamaño (B) | md5 | blob sha GitHub |
|---|---|---|---|---|
| 1 | `censo_supabase_cloudflare.md` | 25.576 | `258393e35e7a9329d3441d0950af88dd` | `a84ce602c4a7e9c2411acf8cdb718797b01d0d7b` |
| 2 | `censo_llm_servicios.md` | 24.500 | `ca0fe9036c4a175afb6a92aa980e6983` | `2ac55de228fd49b240657fc78686ece438e1ee2d` |
| 3 | `censo_github_vercel_drive_gas.md` | 40.199 | `4861e82e623f6b84a25934781b167d0d` | `2f61d33f1179611632de07026ae8e2bc4bc5d0c8` |
| 4 | `tiempo_propiedades_nodos.md` | 33.194 | `5d20cc4632123f38ce61740f2c2649f2` | `9cc89d2822ed12fc6bd790a43cf425c530f8e240` |
| 5 | `censo_fase4_medicion_2026-12-09.json` | 9.826 | `254fae191adb042fa620dd5379382db6` | `dfd84bde264b3b5249cf777bf3516b6dd586b0dc` |
| 6 | `censo_fase4_congelados_2026-12-09.json` | 6.021 | `30fb4171043cefdb81b992ad527a9b63` | `8ca83347d0f5098833f42245f4fa53ab559f8b12` |
| 7 | `censo_fase4_nombres_2026-12-09.json` | 5.569 | `d23faccced1d4049793e6bec947998a6` | `f8e64fed6d7272d22a5bd9f6d16ff8b9bf35f2ad` |
| 8 | `censo_supabase_cloudflare_bruto_2026-12-09.json` | 11.687 | `163e76a66a05bef132af7c03e07ec67f` | `057b5e6bab080ea72fffea5d6234dd2873ff295e` |
| 9 | `censo_supabase_cloudflare_bruto2_2026-12-09.json` | 52.466 | `cf8116232ed144700579264c59cf92ec` | `93e6100fd0728cbc060a4c14494c18f0d6b5a8fa` |
| 10 | `censo_supabase_cloudflare_bruto3_2026-12-09.json` | 91.955 | `9e82cf25a23a905141ce630a611685ff` | `c36fc950c253125e597e0a223e84575b5579bfa0` |

### Tanda 2 — frentes paralelos (atlas, decisiones, frente ajeno, consistencia)

| # | Archivo local | Tamaño (B) | md5 | blob sha GitHub |
|---|---|---|---|---|
| 11 | `atlas_recursos_accesos.md` | 89.133 | `f243237cf4fa2ff2d1c079ba6896bcf1` | `225c9617832a50d78a2b293546e2672144b67793` |
| 12 | `atlas_indice.json` | 4.366 | `aec80c022ec2bb018d917d3e4ae16348` | `86282ab2d5498491cc7f791d0a7ad6762916bb81` |
| 13 | `frente_ajeno_motor_cloudflare.md` | 5.404 | `1857a6e50ab7a2fa9dd532ff4315ebb9` | `e1a0185371ebda27af29478d5715bf36f46e484b` |
| 14 | `frente_ajeno_sonda_2026-12-09.json` | 16.067 | `916f00c795343924ab7f888bf7e0ab72` | `62422909aa931a0198dfdcc2deafb40976a28001` |
| 15 | `lista_decisiones_fase4.md` | 9.653 | `b0b17d9070423ca183be917d36426d9c` | `3e9cd391fdfdb259118bc7c0d3608ec1d079f230` |
| 16 | `verificacion_consistencia_fase4.md` | 18.105 | `3dcd2200648fc822a473bea84edba7c7` | `2e5db5ca5b379b3a344e0daf722617a1e6419ef1` |

### Tanda 2 — preparación del despliegue (este lote)

| # | Archivo local | Tamaño (B) | md5 | blob sha GitHub |
|---|---|---|---|---|
| 17 | `despliegue_coord_payloads.json` | 12.182 | `9e39507d248ef19f2d703249f83ec22d` | `f62a2011aab78ca7e4d39eaa3b74a66e5e7c028d` |
| 18 | `despliegue_coord_aplicar.py` | 7.954 | `223968f444779bebeb0451c689c0a65a` | `4078591fe9f434a981d2aa5ac32f4d6b4be52b93` |
| 19 | `despliegue_manifiesto.md` | 12.927 | no autocontenido (medir tras el cierre, §5) | no autocontenido (medir tras el cierre, §5) |
| 20 | `verificacion_post_despliegue.md` | 12.932 | `7fed3ff85a0bd47f8031e70332985c6f` | `0564ff7eda70b1eb8ca06237d1ac992ee05ef7dd` |

**Total del lote: 20 archivos, 489.716 B.** Ningún archivo supera ~120 KB:
**ninguno va por `push-files`**; los 20 van por `create_or_update_file`
(1 tarjeta por llamada). El mayor es el bruto3 (91.955 B), por debajo del umbral.

**Archivo 21 (condicional):** `despliegue_coord_aplicar_2026-12-09.json`, el
bruto que el script guarda solo en modo `--apply`. No existe todavía (el
dry-run no lo genera, por diseño). Cuando exista, se añade al lote en Drive L7
y en GitHub con su tamaño/md5/blob medidos en ese momento; el conteo de L7
pasa de 182 a 183 hijos y el de GitHub de 20 a 21 archivos.

**Nota — frentes paralelos siguen escribiendo en `fase4/`:** durante esta
preparación el atlas creció de 51.406 B a 89.133 B y aparecieron 5 archivos de
otros frentes de la tanda 2 (filas 12–16). La tabla de arriba es una foto con
hora (~23:12 UTC). **La tanda 3 DEBE re-medir tamaño/md5/blob de cada archivo
con el comando del §5 inmediatamente antes de subir; si un archivo cambió
desde esta foto, vale la medición fresca, no la tabla.** Lo mismo vale para
`lista_decisiones_fase4.md`: está EN CURSO (termina a mitad de la sección B-2;
el ítem C-1 anunciado en su cabecera aún no está escrito).

Higiene verificada 2026-12-09 ~23:12 UTC: 0 fragmentos `eyJ` como valor en los
20 archivos. Las únicas ocurrencias del literal son menciones en prosa ("0
fragmentos `eyJ`") en los censos y el literal del regex de higiene en
`despliegue_coord_aplicar.py` — mismo patrón que fase 3, no valores. La
verificación de consistencia (§5 de su informe) llegó al mismo veredicto
(LIMPIO) con patrones adicionales (`sk-`, `sbp_`, `cfut_`/`cfat_`, `ghp_`,
`xox[baprs]-`).

## 2. Destino Drive L7 (carpeta `MIU_PERSISTENCIA_L7`, id `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`)

**Destino: raíz de L7, aditivo; nunca sobrescribir ni borrar.**

La subcarpeta propuesta `MIU_PERSISTENCIA_L7/barrido_autonomia_2026-12-09/fase4/`
**no existe** — verificado en vivo 2026-12-09 23:05:51Z por listado de carpetas
de L7 (12 subcarpetas, ninguna con ese nombre ni con `fase2`/`fase3`):
`espejo_v152_autor_20261208`, `nivel3_hashes_drive_20261208`,
`canada_panel_20261208`, `duplicados_rondas_20261208`,
`contradiccion_gk_20261208`, `latido_gas_20261208`, `canada_vigia_20261208`,
`inventario_orquestador_v152_20261208`, `frente_a_reapunte_20261208`,
`inventario_supervivencia_20261208`, `neutralizacion_canada_20261208`,
`rescate_corpus_20261208`.

**Decisión (aditiva, sin crear carpetas):** los 20 archivos van a la raíz de L7,
como los de fase 2 y fase 3 (sus subcarpetas propuestas tampoco existían y sus
archivos quedaron en la raíz). Crear la subcarpeta sería una escritura
estructural sin orden y rompería la serie: fase 2 (3 manifiestos en raíz) y
fase 3 (132 archivos en raíz) ya fijaron el precedente. Si Jardinero ordena la
subcarpeta en el futuro, los archivos se mueven entonces, no ahora.

- L7 antes: **162 hijos** (150 archivos + 12 carpetas, 22:42:39Z).
- L7 después: **182 hijos** (162 + 20; 183 con el bruto de aplicación).
- Verificación: `drive files get` por archivo con `md5Checksum` y tamaño
  idénticos a la tabla §1 (guion: `verificacion_post_despliegue.md` §2).
- Tarjetas: la regla dice 1 por archivo; fase 3 subió 132 archivos con 0
  tarjetas pedidas (discrepancia registrada, NO SÉ el motivo). Registrar
  cuántas pide esta tanda.

## 3. Destino GitHub (repo `Jaime393/MIU`, rama `main`, bajo `memoria/`)

Ruta: **`memoria/barrido_autonomia_2026-12-09/fase4/`** (mismo árbol que el
local). Los 20 archivos de la tabla §1, con sus blob sha locales para verificar
cada subida.

- **Vía:** `create_or_update_file`, 1 tarjeta por llamada (20 tarjetas). Nada
  por `push-files` (ningún archivo supera ~120 KB). Nada bajo
  `.github/workflows/` (403 de la App; no hay workflows en este lote).
- **Verificación:** comparar el blob sha remoto con el local de la tabla §1.
  El blob es la verdad: si coincide, el archivo está subido aunque la
  respuesta del conector diga fallo o llegue vacía (precedente fase 3 §2.1:
  un reenvío sin verificar creó un segundo commit idéntico). Antes de
  reintentar, verificar el blob.
- **Existencia de la ruta NO verificada en vivo en la tanda 2:** la API pública
  sin auth estaba agotada (0/60, reset 2026-12-09 23:55:02 UTC) cuando se
  intentó. La tanda 3 debe verificarla primero con
  `GET /repos/Jaime393/MIU/contents/memoria/barrido_autonomia_2026-12-09`
  tras el reset. NO SÉ si `fase2/` o `fase3/` existen ya en el repo: sus
  manifiestos los dejaron PENDIENTE DE TARJETA. `create_or_update_file` crea
  las carpetas padre implícitamente al crear el primer archivo: no hace falta
  pre-crear `fase4/`.
- **Estado anterior:** fase 1, fase 2 y fase 3 en GitHub siguen pendientes
  desde sus manifiestos (no son de esta tanda; no se re-listar aquí).

## 4. Punteros en Coord — PREPARADOS, NO PUBLICADOS

- Payload: `despliegue_coord_payloads.json` (9 filas, 9 listas).
- Script: `despliegue_coord_aplicar.py` (dry-run por defecto; `--apply` publica).
- Verificación previa (SÉ, 2026-12-09 23:09Z, GET PostgREST con anon Coord):
  las 9 claves **ausentes** (0 filas); `relay_config` total **1.117**. También
  ausente la clave propia propuesta por el frente del atlas,
  `atlas_recursos_accesos_2026-12-09` (ver nota abajo).
- Esperado tras publicar las 9: **1.126**.
- Regla: leer antes de escribir; mismo valor → nada; valor distinto → sufijo
  `_cierre_20261209`, nunca reemplazar. Publicar solo con la palabra de
  Jardinero (skill `miu_api_direct` §3).

| Clave | len | sha256[:12] | Estado |
|---|---|---|---|
| `barrido_fase4_atlas_2026-12-09` | 572 | `f73f4ee27e06` | listo |
| `barrido_fase4_censo_supabase_cloudflare_2026-12-09` | 429 | `93ea06d0c217` | listo |
| `barrido_fase4_censo_llm_servicios_2026-12-09` | 478 | `bc2829f2eee4` | listo |
| `barrido_fase4_censo_github_vercel_drive_gas_2026-12-09` | 459 | `6e8b690e133b` | listo |
| `barrido_fase4_tiempo_propiedades_nodos_2026-12-09` | 414 | `814d17b893a2` | listo |
| `barrido_fase4_rotacion_reparto_2026-12-09` | 562 | `dfb574a594a1` | listo |
| `barrido_fase4_frente_ajeno_2026-12-09` | 555 | `e86ca801aa90` | listo |
| `barrido_fase4_decisiones_2026-12-09` | 524 | `f24ac92d1c59` | listo |
| `barrido_fase4_2026-12-09` | 633 | `37b6132afc24` | listo |

Valores (solo nombres/rutas/conteos, sin secretos): en
`despliegue_coord_payloads.json`. Interpretaciones registradas ahí:
el "atlas" es `atlas_recursos_accesos.md` (tanda 2, frente paralelo; el frente
del atlas propone como clave propia `atlas_recursos_accesos_2026-12-09` —
también ausente a las 23:09Z — y el coordinador decide si se publica una, la
otra, o ambas; precedente fase 3: estatuto con clave propia + puntero de
cierre); el "frente ajeno" es el motor Cloudflare re-apuntado a Coord por otro
chat (sonda ~23:05Z: nada publicado por ese chat; solo 2 filas gossip
`navegador@cloudflare`); la "lista de decisiones" es `lista_decisiones_fase4.md`
(EN CURSO, termina a mitad de B-2); las "reglas de rotación/reparto" no existen
como documento aparte — viven en el atlas §3 y en `tiempo_propiedades_nodos.md`
§4, y el valor del puntero las resume.

## 5. Cómo re-medir este manifiesto tras el cierre

```bash
cd ~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase4
python3 - <<'EOF'
import hashlib, os
for f in sorted(os.listdir('.')):
    if not os.path.isfile(f): continue
    d = open(f,'rb').read()
    print(f"{f:55} {len(d):>6}  {hashlib.md5(d).hexdigest()}  "
          f"{hashlib.sha1(b'blob '+str(len(d)).encode()+b'\x00'+d).hexdigest()}")
EOF
grep -c eyJ *.md *.json *.py  # solo literales en prosa / regex; 0 valores
```

Si el tamaño de este manifiesto difiere del de la tabla §1, es porque la fila
19 se rellenó tras medirlo: el valor de la tabla es el medido en el cierre
(ver §1, nota de la fila 19) y el comando de arriba es la autoridad. Lo mismo
vale para cualquier archivo que un frente paralelo siga editando: la medición
fresca manda sobre la tabla.

## 6. Pendiente fuera de este lote (no se inventa aquí)

- Los 5 YAML finales + 10 secretos de Actions para navegador (6 secretos sin
  origen accesible, solo en Canada) — fase 3 §2.3/§2.8, manifiesto fase 3 §5.
- Inventario de cron triggers Cloudflare fuera de la cuenta 5ea7cd88
  (error 10000 en 249/249 Workers).
- Primeras corridas del job 284 (dom 2026-12-13 05:00 UTC) y del job 9
  (dom 2026-12-13 06:00 UTC); primera fila `heartbeat_vigia_prueba`
  (2026-12-10 12:00 UTC).
- Segunda copia del corpus limpio en L7 (P5 fase 1, pendiente).
- Fase 1 + fase 2 + fase 3 en GitHub (pendientes desde sus manifiestos).
- El frente ajeno (motor Cloudflare) aún no ha publicado su puntero en Coord:
  su avance solo es verificable por la sonda local hasta que lo publique.

---
*Manifiesto preparado en la tanda 2 de fase 4 — 2026-12-09 ~23:12 UTC. Solo
lectura y escritura local. ρ(x) > 0. Zvvvvv.*
