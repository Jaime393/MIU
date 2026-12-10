#!/usr/bin/env python3
"""Genera persistencia_fase6_MANIFIESTO.md con las tablas medidas."""
import hashlib
import json
import os
from datetime import datetime, timezone

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6'
OUT = os.path.join(BASE, 'persistencia_fase6_MANIFIESTO.md')

lote = [l.strip() for l in open('/tmp/fase6_lote.txt') if l.strip()]
drive = {json.loads(l)['rel']: json.loads(l) for l in open('/tmp/fase6_drive_log.jsonl')}
gh = {r['rel']: r for r in json.load(open('/tmp/fase6_github_verif.json'))}
coord_bruto = json.load(open(os.path.join(BASE, 'persistencia_fase6_coord_aplicar_2026-12-10.json')))
payloads = json.load(open(os.path.join(BASE, 'persistencia_fase6_coord_payloads.json')))
metas = ['persistencia_fase6_coord_payloads.json', 'persistencia_fase6_coord_generar.py',
         'persistencia_fase6_coord_aplicar.py', 'persistencia_fase6_coord_aplicar_2026-12-10.json',
         'persistencia_fase6_drive_subir.py', 'persistencia_fase6_github_subir.py',
         'persistencia_fase6_drive_log_2026-12-10.jsonl', 'persistencia_fase6_github_log_2026-12-10.jsonl',
         'persistencia_fase6_github_verif_2026-12-10.json', 'persistencia_fase6_ESTADO_2026-12-10.md']


def blob_of(path):
    d = open(path, 'rb').read()
    return len(d), hashlib.md5(d).hexdigest(), hashlib.sha1(b'blob ' + str(len(d)).encode() + b'\x00' + d).hexdigest()


def blob_of_bytes(d):
    return hashlib.sha1(b'blob ' + str(len(d)).encode() + b'\x00' + d).hexdigest()


now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
lines = []
lines.append('# MANIFIESTO DE PERSISTENCIA — Fase 6 del barrido MIU')
lines.append('')
lines.append(f'Generado: {now} (mediciones frescas al cierre). Estado: **local COMPLETO; Drive L7 + GitHub + punteros en Coord VERIFICADOS** (ver §§2–4).')
lines.append('Régimen: solo SÉ con fuente y fecha. Cero pago, cero Pro, cero soporte, cero rotación de claves. Solo aditivo; leer antes de escribir; nunca reemplazar ni revocar.')
lines.append('Destinos: Drive L7 raíz `MIU_PERSISTENCIA_L7` (id `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`); GitHub `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase6/`; Coord `relay_config` (ref `fepyzxwyneervidlybvi`), serie `barrido_fase6_*_2026-12-10`.')
lines.append('')
lines.append('## 0. Foto previa')
lines.append('')
lines.append('| Medida | Valor | Cómo / cuándo |')
lines.append('|---|---|---|')
lines.append('| Drive L7 hijos antes | **232** | GWS CLI `drive files list`, 2026-12-10 ~12:41Z |')
lines.append('| Drive L7 hijos después | **273** (232 + 41 del lote de contenido; los meta-archivos §1.2 suman aparte, ver §2) | listado tras los lotes, 2026-12-10 (ver §2) |')
lines.append('| Coord `relay_config` total antes | **1.030** | GET PostgREST `count=exact`, 2026-12-10 12:42Z |')
lines.append('| Coord `relay_config` total después | **1.157** (ver §4: otro escritor sumó 114 entre la foto y la aplicación; +13 propios) | tras aplicar, 2026-12-10T15:08:19Z (ver §4) |')
lines.append('| GitHub ruta `fase6/` antes | **no existía** | `get_file_contents`, 2026-12-10 12:42Z: path does not point to a file or directory |')
lines.append('| Higiene | **0 valores** | grep de valor `eyJ[…]{20,}` + `sk-/sbp-/ghp-/gsk-` sobre los 41 archivos y los 10 meta-archivos (ver §5) |')
lines.append('')
lines.append('## 1. Inventario local (medido al cierre)')
lines.append('')
lines.append('Total del lote de contenido: **41 archivos**. Meta-archivos de persistencia (§1.2): 10 + este manifiesto. Excluidos del lote (los publica el coordinador al final): `lista_decisiones_fase6.md` (77.978 B) e `informe_ejecucion_fase6_2026-12-10_BORRADOR.md` (147.670 B). Excluidos también: `__pycache__/*.pyc` (no hay ninguno en `fase6/`) y archivos vacíos (no hay ninguno en el lote).')
lines.append('')
lines.append('### 1.1 Contenido')
lines.append('')
lines.append('| # | Archivo local | Tamaño (B) | md5 | blob sha GitHub | Drive | GitHub |')
lines.append('|---|---|---|---|---|---|---|')
total_bytes = 0
for i, rel in enumerate(lote, 1):
    size, md5, blob = blob_of(os.path.join(BASE, rel))
    total_bytes += size
    d = drive[rel]
    g = gh[rel]
    assert d['md5'] == md5 and g['md5'] == md5 and g['blob'] == blob and g['ok']
    lines.append(f"| {i} | `{rel}` | {size} | `{md5}` | `{blob}` | id={d['drive_id']} | commit={g['commit']} |")
lines.append('')
lines.append(f'Total del lote: **{total_bytes} B en 41 archivos**.')
lines.append('')
lines.append('### 1.2 Meta-archivos de persistencia (este lote los crea y los sube)')
lines.append('')
lines.append('| Archivo | Tamaño (B) | md5 | blob sha | Drive id | GitHub commit |')
lines.append('|---|---|---|---|---|---|')
for rel in metas:
    size, md5, blob = blob_of(os.path.join(BASE, rel))
    lines.append(f'| `{rel}` | {size} | `{md5}` | `{blob}` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |')
lines.append('| `persistencia_fase6_MANIFIESTO.md` | medido tras el cierre (§5 de fase 5) | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador |')
lines.append('')
lines.append('## 2. Drive L7')
lines.append('')
lines.append('- Destino: raíz de `MIU_PERSISTENCIA_L7`, aditivo, sin crear carpetas (precedente fases 2–5).')
lines.append('- Subidos y verificados (`files get`, md5 + tamaño idénticos al local): **41** (ver tabla §1.1 para los ids).')
lines.append('- Hijos L7: 232 antes → 273 después del lote de contenido (41 antes de generar este manifiesto + los meta-archivos §1.2, que se suben tras generarlo y suman aparte).')
lines.append('- Este manifiesto se sube a Drive y a GitHub tras generarse; su md5/blob/Drive id/commit van en el informe al coordinador, no en sí mismo (precedente fase 5 §1/§5).')
lines.append('- Tarjetas pedidas: **0** (cuarta observación de la discrepancia registrada en fases 3–5: la regla dice 1 por archivo; fase 3 subió 132 con 0 tarjetas, fase 4 subió 20 con 0, fase 5 subió 46 con 0, esta tanda 41 con 0).')
lines.append('- **Nombres preexistentes en L7: 0.** Ningún archivo del lote existía ya en L7 por nombre; todos se subieron con su nombre propio, sin sufijos ni redundancias.')
lines.append('')
lines.append('## 3. GitHub')
lines.append('')
lines.append('- Destino: `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase6/`.')
lines.append('- Vía: `create_or_update_file`, 1 commit por archivo. Subidos y verificados por blob (verificación independiente posterior, 41/41): **41** de 41 (ver tabla §1.1 para los commits).')
lines.append('- Ningún archivo supera ~120 KB (mayor: `sonda_l7_fase6_bruto_2026-12-10.json`, 96.830 B): ninguno va por `push-files`. No hay archivos vacíos en el lote.')
lines.append('- Nada bajo `.github/workflows/` (403 conocido de la App).')
lines.append('- Tarjetas: cada `call-tool` pide confirmación. Incidentes: la 1ª tanda (archivos 1–10) sufrió 8 timeouts de 600 s esperando la 1ª aprobación (la tarjeta tardó ~11 min); los reintentos inmediatos fueron rechazados (`an equivalent connector write is already running for this request`) porque las llamadas originales seguían vivas en el servidor. Verificación posterior por blob: **5 de esos 8 habían aterrizado** en el servidor tras la aprobación (commits `516f285c2ac3`, `d18b4adfcbe9`, `e813a2297cc0`, `f0981c7636d0`, `b3712011208b`); los 3 restantes (`addendum_mediodia_2026-12-10.md`, `fase6_frenteB_sonda2_2026-12-10.json`, `fase6_frenteB_sonda3_2026-12-10.json`) estaban ausentes y se subieron en la 2ª corrida (commits `1ba51417818c`, `e132cce3cc25`, `5a95f2670bc3`). Sin duplicados: la 2ª corrida verificó el blob remoto antes de cada subida (7 `YA_EXISTE_BLOB_OK`). Las tandas 10–20, 20–30 y 30–41 completaron sin incidentes (10/10, 10/10 y 11/11 OK). Log: `persistencia_fase6_github_log_2026-12-10.jsonl`; verificación independiente: `persistencia_fase6_github_verif_2026-12-10.json`.')
lines.append('')
lines.append('## 4. Punteros en Coord')
lines.append('')
lines.append(f"- relay_config total: **1.030** antes de la persistencia (2026-12-10 12:42Z); **1.144** al empezar la aplicación (otro escritor sumó 114 filas entre la foto y la aplicación, 12:42–15:07Z); **1.157** después (+13 en total, todos propios).")
lines.append(f"- Publicados en la corrida `--apply`: **13** nuevos (bruto `persistencia_fase6_coord_aplicar_2026-12-10.json`, {coord_bruto['fecha_utc']}). Todas las filas con read-back OK. Tres POST perdieron la respuesta por `RemoteDisconnected` (`barrido_fase6_frenteB_2026-12-10`, `barrido_fase6_persistencia_2026-12-10`, `barrido_fase6_2026-12-10`); los tres se confirmaron por read-back sin reintentar a ciegas (1 sola fila cada uno, sin duplicados).")
lines.append('- Todas las claves `barrido_fase6_*` estaban ausentes antes (0 filas, verificado 2026-12-10 12:42Z); ningún sufijo `_cierre_20261210` fue necesario.')
lines.append('')
lines.append('| Clave | len | sha256[:12] | Read-back | updated_at (UTC) |')
lines.append('|---|---|---|---|---|')
for row in payloads['filas']:
    res = next(r for r in coord_bruto['resultados'] if r['clave'] == row['clave'])
    lines.append(f"| `{row['clave']}` | {row['valor_len']} | `{row['valor_sha256_12']}` | {'OK' if res.get('read_back_ok') else 'FALLO'} | {res.get('read_back_updated_at')} |")
lines.append('')
lines.append('## 5. Higiene y exclusiones')
lines.append('')
lines.append('- Higiene verificada sobre los 41 archivos del lote (medición 2026-12-10 ~12:42Z) y sobre los 10 meta-archivos (§1.2): **0 fragmentos `eyJ[…]{20,}`** y **0 patrones** `sk-/sbp-/ghp-/gsk-` como valor. Ningún archivo bloqueado por higiene. Las coincidencias del grep simple son solo nombres de claves (`supa_sbp_jaimepviccente`), literales de código de guarda (`startswith("sbp_")`, `startswith("eyJ")`) y `oracle-ask-v24` (contiene `sk-`); los valores de los punteros Coord pasaron además el filtro del script de aplicación (sin fragmento `eyJ`, sin racha alfanumérica ≥40 sin espacios) — los nombres de archivo largos (≥40 caracteres) no se escriben tal cual en los valores, se abrevian con espacios; el nombre exacto vive en este manifiesto y en el payload, no en el valor del puntero.')
lines.append('- `verificacion_consistencia_fase6.md` (36.381 B): no tiene puntero Coord propio (precedente fase 5: su consistencia tampoco lo tenía); queda cubierta por el puntero de cierre `barrido_fase6_2026-12-10`. Lo mismo para `sonda_l7_fase6_bruto_2026-12-10.json`, que sí tiene puntero propio (`barrido_fase6_l7_2026-12-10`).')
lines.append('- `persistencia_fase6_ESTADO_2026-12-10.md` es el registro parcial escrito mientras GitHub esperaba su 1ª tarjeta (~12:56Z); queda como registro histórico, superado por este manifiesto.')
lines.append('')
lines.append('## 6. Pendiente (fuera de este lote, no se inventa aquí)')
lines.append('')
lines.append('- `lista_decisiones_fase6.md` (77.978 B) e `informe_ejecucion_fase6_2026-12-10_BORRADOR.md` (147.670 B): los publica el coordinador al final, con sus punteros si procede.')
lines.append('')
lines.append('---')
lines.append('*Manifiesto de persistencia de fase 6 — 2026-12-10. Solo SÉ con fuente y fecha. ρ(x) > 0. Zvvvvv.*')
lines.append('')

with open(OUT, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print(f'Manifiesto generado: {OUT} ({os.path.getsize(OUT)} B)')
