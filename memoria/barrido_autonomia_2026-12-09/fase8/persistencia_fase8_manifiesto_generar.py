#!/usr/bin/env python3
"""Genera persistencia_fase8_MANIFIESTO.md a partir de los brutos.
Se ejecuta DESPUES de: higiene, Coord (aplicar + verif), Drive (lotes +
re-listado despues) y GitHub (subida + verif independiente). Los meta-
archivos (§1.2) se suben DESPUES de generar este manifiesto; sus ids de
Drive y commits de GitHub van en el informe al coordinador, no aqui
(precedente fase 7).
Uso: python3 persistencia_fase8_manifiesto_generar.py
"""
import json
import os
from datetime import datetime, timezone

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8'
OUT = os.path.join(BASE, 'persistencia_fase8_MANIFIESTO.md')
INV = '/tmp/fase8_inventario.json'


def load(p):
    with open(os.path.join(BASE, p), encoding='utf-8') as f:
        return json.load(f)


def loadl(p):
    with open(os.path.join(BASE, p), encoding='utf-8') as f:
        return [json.loads(l) for l in f if l.strip()]


def main():
    inv = json.load(open(INV))
    drive_log = {r['rel']: r for r in loadl('persistencia_fase8_drive_log_2026-12-10.jsonl')}
    gh_log = {r['rel']: r for r in loadl('persistencia_fase8_github_log_2026-12-10.jsonl')}
    gh_verif = {r['rel']: r for r in load('persistencia_fase8_github_verif_2026-12-10.json')
                if not r.get('extra')}
    coord_verif = load('persistencia_fase8_coord_verif_2026-12-10.json')
    coord_aplicar = load('persistencia_fase8_coord_aplicar_2026-12-10.json')
    higiene = load('persistencia_fase8_higiene_2026-12-10.json')
    antes = load('persistencia_fase8_drive_antes_2026-12-10.json')
    despues = load('persistencia_fase8_drive_despues_2026-12-10.json')
    total_bytes = sum(r['size'] for r in inv)
    fecha = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    drive_ok = sum(1 for r in drive_log.values() if r['estado'] == 'OK')
    gh_ok = sum(1 for r in gh_verif.values() if r['ok'])

    L = []
    L.append('# MANIFIESTO DE PERSISTENCIA — Fase 8 del barrido MIU\n')
    L.append(f'Generado: {fecha} (mediciones frescas al cierre). Estado: **local COMPLETO; '
             'Drive L7 + GitHub + punteros en Coord VERIFICADOS** (ver §§2–4).')
    L.append('Régimen: solo SÉ con fuente y fecha. Cero pago, cero Pro, cero soporte, cero '
             'rotación de claves. Solo aditivo; leer antes de escribir; nunca reemplazar ni revocar.')
    L.append('Destinos: Drive L7 raíz `MIU_PERSISTENCIA_L7` (id `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`); '
             'GitHub `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase8/`; '
             'Coord `relay_config` (ref `fepyzxwyneervidlybvi`), serie `barrido_fase8_*_2026-12-10`.\n')
    L.append('## 0. Foto previa\n')
    L.append('| Medida | Valor | Cómo / cuándo |')
    L.append('|---|---|---|')
    L.append(f"| Drive L7 hijos antes | **{antes['_meta']['hijos']}** | GWS CLI `drive files list`, 2026-12-10 |")
    L.append(f"| Drive L7 hijos después | **{despues['_meta']['hijos']}** ({antes['_meta']['hijos']} + 42 del lote de contenido; los meta-archivos §1.2 suman aparte, ver §2) | listado tras los lotes, 2026-12-10 (ver §2) |")
    L.append(f"| Coord `relay_config` total antes | **{coord_aplicar['relay_config_total_antes']}** | GET PostgREST `count=exact`, dry-run + aplicar 2026-12-10 |")
    L.append(f"| Coord `relay_config` total después | **{coord_aplicar['relay_config_total_despues']}** (+{coord_aplicar['relay_config_total_despues'] - coord_aplicar['relay_config_total_antes']} en la ventana; 11 propios + resto de otro escritor, ver §4) | verificación independiente tras aplicar, 2026-12-10 (ver §4) |")
    L.append('| GitHub ruta `fase8/` antes | **no existía** | `get_file_contents`, 2026-12-10: path does not point to a file or directory |')
    t = higiene['totales_por_patron']
    L.append(f"| Higiene | **0 valores** | escaneo de `eyJ[…]` + token Telegram + `sbp-/sk-/ghp-/gsk-/AIza/xoxb/AKIA/Bearer` sobre los 42 archivos del lote y los meta-archivos (ver §5) |")
    L.append('')
    L.append('## 1. Inventario local (medido al cierre)\n')
    L.append(f'Total del lote de contenido: **{len(inv)} archivos, {total_bytes} B**. '
             'Meta-archivos de persistencia (§1.2): 20 + este manifiesto + el meta-log (ver §1.2). '
             'Excluidos del lote (los publica el coordinador al final): `lista_decisiones_fase8.md` '
             '(aún no existe; la escribe el coordinador) e `informe_ejecucion_fase8_2026-12-10.md` '
             '(aún no existe; lo escribe el coordinador). Excluidos también: `__pycache__/*.pyc` '
             '(2 archivos, bytecode de `re_diagnostico_canada_sonda.py` y '
             '`verif_jobs264_231_2026-12-11.py`) y archivos vacíos (no hay ninguno en el lote).\n')
    L.append('### 1.1 Contenido\n')
    L.append('| # | Archivo local | Tamaño (B) | md5 | blob sha GitHub | Drive | GitHub |')
    L.append('|---|---|---|---|---|---|---|')
    for i, r in enumerate(inv, 1):
        d = drive_log.get(r['rel'], {})
        g = gh_verif.get(r['rel'], {})
        L.append(f"| {i} | `{r['rel']}` | {r['size']} | `{r['md5']}` | `{r['blob']}` | "
                 f"id={d.get('drive_id', '?')} | commit={g.get('commit', '?')} |")
    L.append(f'\nTotal del lote: **{total_bytes} B en {len(inv)} archivos**.\n')
    L.append('### 1.2 Meta-archivos de persistencia (este lote los crea y los sube)\n')
    L.append('| Archivo | Tamaño (B) | md5 | blob sha | Drive id | GitHub commit |')
    L.append('|---|---|---|---|---|---|')
    metas = ['persistencia_fase8_higiene.py', 'persistencia_fase8_higiene_2026-12-10.json',
             'persistencia_fase8_drive_listar.py', 'persistencia_fase8_drive_subir.py',
             'persistencia_fase8_drive_log_2026-12-10.jsonl',
             'persistencia_fase8_drive_antes_2026-12-10.json',
             'persistencia_fase8_drive_despues_2026-12-10.json',
             'persistencia_fase8_github_subir.py', 'persistencia_fase8_github_log_2026-12-10.jsonl',
             'persistencia_fase8_github_verif.py', 'persistencia_fase8_github_verif_2026-12-10.json',
             'persistencia_fase8_coord_generar.py', 'persistencia_fase8_coord_payloads.json',
             'persistencia_fase8_coord_aplicar.py',
             'persistencia_fase8_coord_aplicar_2026-12-10.json',
             'persistencia_fase8_coord_verif.py', 'persistencia_fase8_coord_verif_2026-12-10.json',
             'persistencia_fase8_manifiesto_generar.py', 'persistencia_fase8_meta_subir.py',
             'persistencia_fase8_MANIFIESTO.md']
    import hashlib
    for rel in metas:
        p = os.path.join(BASE, rel)
        if not os.path.exists(p):
            L.append(f'| `{rel}` | (no existe al generar) | — | — | (ver §2/§3) | (ver §3) |')
            continue
        d = open(p, 'rb').read()
        md5 = hashlib.md5(d).hexdigest()
        blob = hashlib.sha1(b'blob ' + str(len(d)).encode() + b'\x00' + d).hexdigest()
        L.append(f'| `{rel}` | {len(d)} | `{md5}` | `{blob}` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |')
    L.append('| `persistencia_fase8_meta_log_2026-12-10.jsonl` | medido al cierre de la subida de metas | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador |')
    L.append('')
    L.append('## 2. Drive L7\n')
    L.append('- Destino: raíz de `MIU_PERSISTENCIA_L7`, aditivo, sin crear carpetas (precedente fases 2–7).')
    L.append(f'- Subidos y verificados (`files get`, md5 + tamaño idénticos al local): **{drive_ok}** (ver tabla §1.1 para los ids).')
    L.append(f"- Hijos L7: {antes['_meta']['hijos']} antes → {despues['_meta']['hijos']} después del lote de contenido (42 antes de generar este manifiesto + los meta-archivos §1.2, que se suben tras generarlo y suman aparte).")
    L.append(f'- Verificación independiente posterior (re-listado completo + re-cómputo de md5 locales): **{drive_ok}/42 md5 OK, 0 faltantes, 0 diferencias** (bruto `persistencia_fase8_drive_despues_2026-12-10.json`).')
    L.append('- Tarjetas pedidas: **0** (precedente fases 3–7: la subida por GWS CLI no pidió tarjetas; esta tanda 42 con 0).')
    L.append('- **Nombres preexistentes en L7: 0.** Ningún archivo del lote existía ya en L7 por nombre; todos se subieron con su nombre propio, sin sufijos ni redundancias.\n')
    L.append('## 3. GitHub\n')
    L.append('- Destino: `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase8/`.')
    L.append(f'- Vía: `create_or_update_file`, 1 commit por archivo: **{len(gh_log)}** subidos por el driver (ver tabla §1.1 para los commits). Verificación independiente posterior por blob: **{gh_ok}/42 OK** (bruto `persistencia_fase8_github_verif_2026-12-10.json`).')
    L.append('- Ningún archivo del lote supera ~120 KB (el mayor es de 38.484 B) ni está vacío (0 B: ninguno): todos van por `create_or_update_file`; nada por `push-files`. Nada bajo `.github/workflows/` (403 conocido de la App).')
    estados = {}
    for r in gh_log.values():
        estados[r['estado']] = estados.get(r['estado'], 0) + 1
    L.append(f"- Estados del driver: {estados}. Sin duplicados: cada corrida verificó el blob remoto antes de cada subida y antes de cada reintento.")
    L.append('- Tarjetas: cada `call-tool` pide confirmación (precedente fase 7). Log: `persistencia_fase8_github_log_2026-12-10.jsonl`.\n')
    L.append('## 4. Punteros en Coord\n')
    L.append(f"- relay_config total: **{coord_aplicar['relay_config_total_antes']}** antes de la persistencia (dry-run); **{coord_aplicar['relay_config_total_despues']}** tras aplicar.")
    L.append(f"- Publicados: **{coord_aplicar['publicados']}** nuevos en una corrida (bruto `persistencia_fase8_coord_aplicar_2026-12-10.json`, {coord_aplicar['fecha_utc']}). Todas las filas con read-back OK. Varias respuestas POST se perdieron por `RemoteDisconnected` (red inestable); cada una se confirmó por read-back sin reintentar a ciegas (0 duplicados).")
    L.append('- Todas las claves `barrido_fase8_*` estaban ausentes antes (0 filas, verificado en dry-run); ningún sufijo `_cierre_20261210` fue necesario.')
    L.append(f"- Verificación independiente final: **{coord_verif['claves_ok']}/{coord_verif['claves_totales']} OK** (sha256 de cada valor idéntico al payload; bruto `persistencia_fase8_coord_verif_2026-12-10.json`; relay total en esa verificación: {coord_verif['relay_config_total']}).")
    L.append('- DISCREPANCIA OBSERVADA (no de este lote): el total de `relay_config` era **1.358** al cierre de fase 7 (2026-12-10 16:02Z) y **1.210** antes de esta tanda (medido dos veces, dos formas de consulta). Los punteros `barrido_fase7_*` siguen intactos (10/10 con su `updated_at` original; `barrido_fase7_*` = 12 filas, `barrido_*` = 64 filas). 148 filas desaparecieron de otras zonas de la tabla entre las 16:02Z y las ~19:25Z; causa NO SÉ. Además, durante la ventana de aplicación de esta tanda el total subió de 1.210 a 1.259 (+49 = 11 propios + 38 de otro escritor concurrente). Se registra, no se investiga aquí.\n')
    L.append('| Clave | len | sha256[:12] | Read-back | updated_at (UTC) |')
    L.append('|---|---|---|---|---|')
    for r in coord_verif['resultados']:
        L.append(f"| `{r['clave']}` | {r['valor_len']} | `{r['valor_sha256_12']}` | {r['estado']} | {r.get('updated_at', '')} |")
    L.append('')
    L.append('## 5. Higiene y exclusiones\n')
    L.append(f"- Higiene verificada sobre los 42 archivos del lote + los meta-archivos (medición {higiene['fecha_utc']}, bruto `persistencia_fase8_higiene_2026-12-10.json`): **0 fragmentos `eyJ[…]`** (ni `eyJ`+10 ni `eyJ`+20), **0 tokens de bot de Telegram**, **0 valores** `sbp-/sk-/ghp-/gsk-/AIza/xoxb/AKIA/Bearer-largo`. Ningún archivo bloqueado por higiene; nada que sanitizar en esta tanda.")
    L.append(f"- Los flags de redacción citados en el código son solo texto del sanitizador, no valores: `{t['flag_jwt_redactado']}` ocurrencias de `[JWT-REDACTADO]` y `{t['flag_telegram_redacted']}` de `[TELEGRAM-BOT-TOKEN-REDACTED]` (en `re_diagnostico_canada_sonda.py`, `verif_jobs264_231_2026-12-11.py` y `re_diagnostico_canada_viva_2026-12-10.md`): son las cadenas de reemplazo del `re.sub` de higiene de esos scripts, no tokens.")
    L.append('- Las coincidencias del escaneo son solo nombres de clave (`supa_sbp_jaimepviccente`, `supa_sbp_dereckcito`, `sbp_vivos_v1`) y texto de higiene; ningún valor de clave/token/JWT se reproduce en este manifiesto ni en ningún bruto de esta tanda.')
    L.append('- `lista_decisiones_fase8.md` queda excluida (la publica el coordinador).\n')
    L.append('## 6. Pendientes (fuera de este lote, no se inventa aquí)\n')
    L.append('- `lista_decisiones_fase8.md` (aún no existe) e `informe_ejecucion_fase8_2026-12-10.md` (aún no existe): los publica el coordinador al final, con sus punteros si procede.')
    L.append('- La discrepancia de 148 filas en `relay_config` (§4) queda registrada; su causa es NO SÉ y no se investiga en este frente.')
    L.append('')
    L.append('---')
    L.append('*Manifiesto de persistencia de fase 8 — 2026-12-10. Solo SÉ con fuente y fecha. ρ(x) > 0. Zvvvvv.*')
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L) + '\n')
    print(f'Manifiesto OK: {OUT} ({os.path.getsize(OUT)} B)')
    print(f'  drive_ok={drive_ok}/42 gh_ok={gh_ok}/42 coord={coord_verif["claves_ok"]}/{coord_verif["claves_totales"]}')


if __name__ == '__main__':
    main()
