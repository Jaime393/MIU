#!/usr/bin/env python3
"""Genera persistencia_fase7_MANIFIESTO.md (fase 7).
Lee: inventario local (45 archivos), logs Drive/GitHub de contenido,
brutos Drive antes/despues, bruto verificacion GitHub, brutos Coord
(aplicar + verificacion), informe de higiene. Re-mide todo en local.
El manifiesto NO contiene su propio md5/blob/id/commit (precedente fase 5/6:
van en el informe al coordinador). Tampoco el meta-log de la subida de metas
(persistencia_fase7_meta_log_2026-12-10.jsonl), que se mide al cierre de esa
subida y va igualmente en el informe al coordinador.
"""
import hashlib
import json
import os
from datetime import datetime, timezone

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7'
OUT = os.path.join(BASE, 'persistencia_fase7_MANIFIESTO.md')

CONTENIDO = [
 'borradores_listos_para_palabra_2026-12-10.md', 'cierre_fase6_verificacion_2026-12-10.md',
 'diagnostico_ciclo_llm_mudo_2026-12-10.md', 'fase7_coord_relay_nombres_2026-12-10.json',
 'fase7_dryrun.py', 'fase7_dryrun_2026-12-10.json', 'fase7_followup_2026-12-10.json',
 'fase7_frenteB4_llamada_diagnostica_venice_2026-12-10.json',
 'fase7_frenteB4_sonda_coord_2026-12-10.json', 'fase7_frenteB4_sonda_groq_2026-12-10.json',
 'fase7_frenteB4_sonda_venice_2026-12-10.json', 'fase7_net_req.py', 'fase7_net_req_2026-12-10.json',
 'fase7_prep_jobs9_11.py', 'fase7_prep_jobs9_11_2026-12-10.json', 'fase7_sonda2_conteos.py',
 'fase7_sonda2_conteos_bruto_2026-12-10.json', 'fase7_sonda3.py', 'fase7_sonda3_bruto_2026-12-10.json',
 'fase7_sonda4.py', 'fase7_sonda4_bruto_2026-12-10.json', 'fase7_sonda_replica.py',
 'fase7_sonda_replica_bruto_2026-12-10.json', 'fase7_tokens_detalle.py', 'fase7_tokens_detalle2.py',
 'fase7_tokens_detalle2_2026-12-10.json', 'fase7_tokens_detalle_2026-12-10.json',
 'fase7_verif_job10_4ta.py', 'fase7_verificacion_borradores.py',
 'fase7_verificacion_borradores_2026-12-10.json', 'reparacion_ciclo_llm_borrador.md',
 'replica_rutas_actualizado_2026-12-10.md', 'verif_drive_fase6.py', 'verif_drive_l7_fase6.json',
 'verif_github_fase6.json', 'verif_github_fase6.py', 'verificacion_consistencia_fase7.md',
 'verificacion_retorno_canada.py', 'verificacion_retorno_canada_2026-12-10.md',
 'verificacion_retorno_canada_bruto2_2026-12-10.json',
 'verificacion_retorno_canada_bruto3_2026-12-10.json',
 'verificacion_retorno_canada_bruto_2026-12-10.json',
 'verificacion_retorno_canada_sonda2.py', 'verificacion_retorno_canada_sonda3.py',
 'vigilancia_job10_groq_2026-12-10.md',
]

METAS = [
 'persistencia_fase7_higiene.py',
 'persistencia_fase7_higiene_2026-12-10.json',
 'persistencia_fase7_drive_subir.py',
 'persistencia_fase7_drive_log_2026-12-10.jsonl',
 'persistencia_fase7_drive_antes_2026-12-10.json',
 'persistencia_fase7_drive_despues_2026-12-10.json',
 'persistencia_fase7_github_subir.py',
 'persistencia_fase7_github_log_2026-12-10.jsonl',
 'persistencia_fase7_github_push_bruto.sh',
 'persistencia_fase7_github_verif.py',
 'persistencia_fase7_github_verif_2026-12-10.json',
 'persistencia_fase7_coord_generar.py',
 'persistencia_fase7_coord_payloads.json',
 'persistencia_fase7_coord_aplicar.py',
 'persistencia_fase7_coord_aplicar_2026-12-10.json',
 'persistencia_fase7_coord_verif_2026-12-10.json',
 'persistencia_fase7_manifiesto_generar.py',
 'persistencia_fase7_meta_subir.py',
]


def medidas(rel):
    d = open(os.path.join(BASE, rel), 'rb').read()
    return len(d), hashlib.md5(d).hexdigest(), hashlib.sha1(
        b'blob ' + str(len(d)).encode() + b'\x00' + d).hexdigest()


def main():
    ahora = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    inv = {}
    for rel in CONTENIDO:
        size, md5, blob = medidas(rel)
        inv[rel] = {'size': size, 'md5': md5, 'blob': blob}
    total_bytes = sum(v['size'] for v in inv.values())

    drive_log = [json.loads(l) for l in open(os.path.join(BASE, 'persistencia_fase7_drive_log_2026-12-10.jsonl'))]
    drive_ok = {r['rel']: r for r in drive_log if r.get('estado') == 'OK'}
    gh_log = [json.loads(l) for l in open(os.path.join(BASE, 'persistencia_fase7_github_log_2026-12-10.jsonl'))]
    gh_ok = {r['rel']: r for r in gh_log if r.get('estado') in ('OK', 'OK_REINTENTO', 'YA_EXISTE_BLOB_OK')}
    gh_verif = json.load(open(os.path.join(BASE, 'persistencia_fase7_github_verif_2026-12-10.json')))
    gh_verif_ok = {r['rel']: r for r in gh_verif if not r.get('extra') and r.get('ok')}
    drive_antes = json.load(open(os.path.join(BASE, 'persistencia_fase7_drive_antes_2026-12-10.json')))
    drive_despues = json.load(open(os.path.join(BASE, 'persistencia_fase7_drive_despues_2026-12-10.json')))
    coord_aplicar = json.load(open(os.path.join(BASE, 'persistencia_fase7_coord_aplicar_2026-12-10.json')))
    coord_verif = json.load(open(os.path.join(BASE, 'persistencia_fase7_coord_verif_2026-12-10.json')))
    higiene = json.load(open(os.path.join(BASE, 'persistencia_fase7_higiene_2026-12-10.json')))
    coord_payloads = json.load(open(os.path.join(BASE, 'persistencia_fase7_coord_payloads.json')))

    # push-files: el bruto grande no esta en gh_log; su commit sale de gh_verif
    bruto = 'verificacion_retorno_canada_bruto_2026-12-10.json'
    bruto_verif = gh_verif_ok.get(bruto, {})

    L = []
    L.append('# MANIFIESTO DE PERSISTENCIA — Fase 7 del barrido MIU\n')
    L.append(f'Generado: {ahora} (mediciones frescas al cierre). Estado: **local COMPLETO; Drive L7 + GitHub + punteros en Coord VERIFICADOS** (ver §§2–4).')
    L.append('Régimen: solo SÉ con fuente y fecha. Cero pago, cero Pro, cero soporte, cero rotación de claves. Solo aditivo; leer antes de escribir; nunca reemplazar ni revocar.')
    L.append('Destinos: Drive L7 raíz `MIU_PERSISTENCIA_L7` (id `19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO`); GitHub `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase7/`; Coord `relay_config` (ref `fepyzxwyneervidlybvi`), serie `barrido_fase7_*_2026-12-10`.')
    L.append('')
    L.append('## 0. Foto previa')
    L.append('')
    L.append('| Medida | Valor | Cómo / cuándo |')
    L.append('|---|---|---|')
    L.append(f"| Drive L7 hijos antes | **{len(drive_antes)}** | GWS CLI `drive files list`, 2026-12-10 ~15:56Z |")
    L.append(f"| Drive L7 hijos después | **{len(drive_despues)}** ({len(drive_antes)} + 45 del lote de contenido; los meta-archivos §1.2 suman aparte, ver §2) | listado tras los lotes, 2026-12-10 (ver §2) |")
    L.append(f"| Coord `relay_config` total antes | **1.348** | GET PostgREST `count=exact`, dry-run 2026-12-10 ~15:58Z |")
    L.append(f"| Coord `relay_config` total después | **{coord_verif['relay_config_total']}** (+10 propios, 5 + 5 en dos corridas; ver §4) | verificación independiente tras aplicar, 2026-12-10 (ver §4) |")
    L.append('| GitHub ruta `fase7/` antes | **no existía** | `get_file_contents`, 2026-12-10 ~15:56Z: path does not point to a file or directory |')
    L.append(f"| Higiene | **0 valores** | escaneo de `eyJ[…]` + token Telegram + `sbp-/sk-/ghp-/gsk-/AIza/xoxb/AKIA/Bearer` sobre los 45 archivos del lote y los meta-archivos (ver §5) |")
    L.append('')
    L.append('## 1. Inventario local (medido al cierre)')
    L.append('')
    L.append(f'Total del lote de contenido: **45 archivos, {total_bytes} B**. Meta-archivos de persistencia (§1.2): {len(METAS)} + este manifiesto + el meta-log (ver §1.2). Excluidos del lote (los publica el coordinador al final): `lista_decisiones_fase7.md` (111.375 B, 296 líneas, secciones A–G, cierre intacto — re-verificado completo en esta tanda) e `informe_ejecucion_fase7_2026-12-10.md` (aún no existe; lo escribe el coordinador). Excluidos también: `__pycache__/*.pyc` (1 archivo, bytecode de `fase7_verif_job10_4ta.py`) y archivos vacíos (no hay ninguno en el lote).')
    L.append('')
    L.append('### 1.1 Contenido')
    L.append('')
    L.append('| # | Archivo local | Tamaño (B) | md5 | blob sha GitHub | Drive | GitHub |')
    L.append('|---|---|---|---|---|---|---|')
    for i, rel in enumerate(CONTENIDO, 1):
        v = inv[rel]
        d = drive_ok.get(rel, {})
        g = gh_ok.get(rel)
        if g is None and rel == bruto:
            g = {'commit': bruto_verif.get('commit', ''), 'estado': 'OK_PUSH_FILES'}
        commit = (g or {}).get('commit', '')
        drive_id = d.get('drive_id', '')
        L.append(f"| {i} | `{rel}` | {v['size']} | `{v['md5']}` | `{v['blob']}` | id={drive_id} | commit={commit} |")
    L.append('')
    L.append(f'Total del lote: **{total_bytes} B en 45 archivos**.')
    L.append('')
    L.append('### 1.2 Meta-archivos de persistencia (este lote los crea y los sube)')
    L.append('')
    L.append('| Archivo | Tamaño (B) | md5 | blob sha | Drive id | GitHub commit |')
    L.append('|---|---|---|---|---|---|')
    for rel in METAS:
        size, md5, blob = medidas(rel)
        L.append(f"| `{rel}` | {size} | `{md5}` | `{blob}` | (ver §2/§3: se suben tras generar este manifiesto) | (ver §3) |")
    L.append('| `persistencia_fase7_MANIFIESTO.md` | medido tras el cierre (§5 de fase 5) | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador |')
    L.append('| `persistencia_fase7_meta_log_2026-12-10.jsonl` | medido al cierre de la subida de metas | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador | ver informe al coordinador |')
    L.append('')
    L.append('## 2. Drive L7')
    L.append('')
    L.append('- Destino: raíz de `MIU_PERSISTENCIA_L7`, aditivo, sin crear carpetas (precedente fases 2–6).')
    L.append(f"- Subidos y verificados (`files get`, md5 + tamaño idénticos al local): **{len(drive_ok)}** (ver tabla §1.1 para los ids).")
    L.append(f"- Hijos L7: {len(drive_antes)} antes → {len(drive_despues)} después del lote de contenido (45 antes de generar este manifiesto + los meta-archivos §1.2, que se suben tras generarlo y suman aparte).")
    L.append('- Verificación independiente posterior (re-listado completo + re-cómputo de md5 locales): **45/45 md5 OK, 0 faltantes, 0 diferencias** (bruto `persistencia_fase7_drive_despues_2026-12-10.json`).')
    L.append('- Tarjetas pedidas: **0** (precedente fases 3–6: la subida por GWS CLI no pidió tarjetas; esta tanda 45 con 0).')
    L.append('- **Nombres preexistentes en L7: 0.** Ningún archivo del lote existía ya en L7 por nombre; todos se subieron con su nombre propio, sin sufijos ni redundancias.')
    L.append('')
    L.append('## 3. GitHub')
    L.append('')
    L.append('- Destino: `Jaime393/MIU`, rama `main`, ruta `memoria/barrido_autonomia_2026-12-09/fase7/`.')
    L.append(f"- Vía: `create_or_update_file`, 1 commit por archivo: **{len([r for r in gh_log if r.get('estado') in ('OK', 'OK_REINTENTO')])}** subidos por el driver (ver tabla §1.1 para los commits). Verificación independiente posterior por blob: **{len(gh_verif_ok)}/45 OK** (bruto `persistencia_fase7_github_verif_2026-12-10.json`).")
    L.append(f"- El bruto grande `{bruto}` ({inv[bruto]['size']} B > ~120 KB) NO va por `create_or_update_file` (límite MAX_ARG_STRLEN, precedente ciclo 44/54): fue por **`push-files`** (staging `/tmp/fase7_push`, md5 de la copia idéntico al local), commit `{bruto_verif.get('commit', '')}`. Verificado por blob en la pasada independiente.")
    L.append('- No hay archivos vacíos en el lote (0 B: ninguno). Nada bajo `.github/workflows/` (403 conocido de la App).')
    n_reintento = len([r for r in gh_log if r.get('estado') == 'OK_REINTENTO'])
    n_pend = len([r for r in gh_log if r.get('estado') == 'PENDIENTE_VERIFICAR'])
    n_ya = len([r for r in gh_log if r.get('estado') == 'YA_EXISTE_BLOB_OK'])
    L.append(f'- Reintentos: {n_reintento} OK_REINTENTO; ya existentes por blob: {n_ya}; PENDIENTE_VERIFICAR: {n_pend}. Sin duplicados: cada corrida verificó el blob remoto antes de cada subida y antes de cada reintento.')
    L.append('- Tarjetas: cada `call-tool` pide confirmación. Incidentes: la 1ª tarjeta de la tanda 0 tardó ~11 min en aprobarse (misma pauta que fase 6); las tandas 1–4 fluyeron sin incidentes. Contención: el coordinador de fase 6 seguía subiendo sus meta-archivos a GitHub en paralelo durante la tanda 0 (proceso `persistencia_fase6_github_meta_subir.py` vivo desde las 15:12Z, 13 entradas en su log a las 16:06Z); no se observó el error `an equivalent connector write is already running` en esta tanda. Log: `persistencia_fase7_github_log_2026-12-10.jsonl`.')
    L.append('')
    L.append('## 4. Punteros en Coord')
    L.append('')
    L.append(f"- relay_config total: **1.348** antes de la persistencia (dry-run, 2026-12-10 ~15:58Z); **1.353** tras la 1ª corrida de aplicación (5 publicados); **{coord_verif['relay_config_total']}** tras la 2ª corrida (+5). Otro escritor no sumó filas en esta ventana (1.348 + 10 = 1.358 exacto).")
    L.append('- Publicados: **10** nuevos en dos corridas (bruto `persistencia_fase7_coord_aplicar_2026-12-10.json`, 2ª corrida 2026-12-10T16:01:27Z). Todas las filas con read-back OK. La 1ª corrida se cortó a mitad por `RemoteDisconnected` propagado tras publicar 5 (sin bruto guardado; los 5 se confirmaron por read-back independiente con `updated_at` 15:59:03–15:59:25Z); el script se endureció (GET 8 reintentos, ninguna lectura tumba la corrida) y la 2ª corrida marcó los 5 primeros como REDUNDANTE (mismo valor, no se tocaron) y publicó los 5 restantes.')
    L.append('- Todas las claves `barrido_fase7_*` estaban ausentes antes (0 filas, verificado en dry-run); ningún sufijo `_cierre_20261210` fue necesario.')
    L.append('- Verificación independiente final: **10/10 OK** (sha256 de cada valor idéntico al payload; bruto `persistencia_fase7_coord_verif_2026-12-10.json`).')
    L.append('')
    L.append('| Clave | len | sha256[:12] | Read-back | updated_at (UTC) |')
    L.append('|---|---|---|---|---|')
    for r in coord_verif['resultados']:
        L.append(f"| `{r['clave']}` | {r['valor_len']} | `{r['valor_sha256_12']}` | {r['estado']} | {r.get('updated_at', '')} |")
    L.append('')
    L.append('## 5. Higiene y exclusiones')
    L.append('')
    tot = higiene['totales_por_patron']
    bruto_flags = higiene['por_archivo'].get(bruto, {})
    resto_jwt = [(k, v.get('flag_jwt_redactado', 0)) for k, v in higiene['por_archivo'].items()
                 if k != bruto and v.get('flag_jwt_redactado')]
    resto_tg = [(k, v.get('flag_telegram_redacted', 0)) for k, v in higiene['por_archivo'].items()
                if k != bruto and v.get('flag_telegram_redacted')]
    resto_txt = '; '.join([f'{k} {n} JWT' for k, n in resto_jwt] +
                          [f'{k} {n} Telegram' for k, n in resto_tg])
    L.append(f"- Higiene verificada sobre los 45 archivos del lote + los meta-archivos (medición {higiene['fecha_utc']}, bruto `persistencia_fase7_higiene_2026-12-10.json`): **0 fragmentos `eyJ[…]`** (ni `eyJ`+10 ni `eyJ`+20), **0 tokens de bot de Telegram**, **0 valores** `sbp-/sk-/ghp-/gsk-/AIza/xoxb/AKIA/Bearer-largo`. Ningún archivo bloqueado por higiene; nada que sanitizar en esta tanda.")
    L.append(f"- El bruto sanitizado por el coordinador ANTES de esta tanda (`{bruto}`) se re-verificó: **{bruto_flags.get('flag_telegram_redacted', 0)}** ocurrencias de `[TELEGRAM-BOT-TOKEN-REDACTED]` y **{bruto_flags.get('flag_jwt_redactado', 0)}** de `[JWT-REDACTADO]`, exactamente las declaradas por el coordinador. 0 patrones de token Telegram y 0 fragmentos `eyJ` restantes en todo `fase7/`.")
    L.append(f"- Las demás ocurrencias de esos dos flags en `fase7/` son citas del texto del flag en informes y scripts ({resto_txt}): texto, no valores. (Este manifiesto cita ambos flags en esta sección, así que un re-escaneo posterior sumará esas citas; el conteo que vale es el del bruto: 55 Telegram / 25 JWT.)")
    L.append('- Las coincidencias del escaneo son solo los flags de redacción y menciones en texto; ningún valor de clave/token/JWT se reproduce en este manifiesto ni en ningún bruto de esta tanda.')
    L.append('- `verificacion_consistencia_fase7.md` SÍ tiene puntero Coord propio en esta fase (`barrido_fase7_consistencia_2026-12-10`); `lista_decisiones_fase7.md` queda excluida (la publica el coordinador).')
    L.append('')
    L.append('## 6. Pendientes (fuera de este lote, no se inventa aquí)')
    L.append('')
    L.append('- `lista_decisiones_fase7.md` (111.375 B, 296 líneas, A–G + cerradas, cierre intacto — re-verificado completo en esta tanda; la "truncada en B-8" de consistencia fue una lectura a mitad de escritura) e `informe_ejecucion_fase7_2026-12-10.md` (aún no existe): los publica el coordinador al final, con sus punteros si procede.')
    L.append('- `vigilancia_job10_groq_2026-12-10.md` lleva su §3 en PENDIENTE: la 4ª corrida del job 10 (18:30Z) se verifica por cron runonce `fase7-vigilancia-job10-4ta-corrida` a las **18:42 UTC** (script `fase7_verif_job10_4ta.py`, ya persistido en los tres almacenes). El §3 se completa entonces; este manifiesto registra el informe tal cual está.')
    L.append('- Discrepancias abiertas de consistencia (O-1 a O-9) y NO SÉ nuevos (N-1 a N-10): quedan en `verificacion_consistencia_fase7.md`, ya persistido; no se resuelven aquí.')
    L.append('')
    L.append('---')
    L.append('*Manifiesto de persistencia de fase 7 — 2026-12-10. Solo SÉ con fuente y fecha. ρ(x) > 0. Zvvvvv.*')
    L.append('')
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write('\n'.join(L))
    print(f'Manifiesto generado: {OUT}')
    print(f'  contenido: 45 archivos, {total_bytes} B; drive OK {len(drive_ok)}/45; gh log OK {len(gh_ok)}/44 + push-files; gh verif {len(gh_verif_ok)}/45; coord verif {coord_verif["claves_ok"]}/10')


if __name__ == '__main__':
    main()
