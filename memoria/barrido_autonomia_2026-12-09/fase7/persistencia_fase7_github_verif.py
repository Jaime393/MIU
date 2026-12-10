#!/usr/bin/env python3
"""Verificacion independiente GitHub fase 7 (solo lectura).
Para cada uno de los 45 archivos del lote: blob local vs blob remoto
(get_file_contents) + commit. Guarda el bruto en el mismo directorio.
"""
import hashlib, json, os, re, subprocess, sys

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7'
GH = '/opt/hatch/bin/github'
DEST = 'memoria/barrido_autonomia_2026-12-09/fase7'
FILES = ['borradores_listos_para_palabra_2026-12-10.md', 'cierre_fase6_verificacion_2026-12-10.md', 'diagnostico_ciclo_llm_mudo_2026-12-10.md', 'fase7_coord_relay_nombres_2026-12-10.json', 'fase7_dryrun.py', 'fase7_dryrun_2026-12-10.json', 'fase7_followup_2026-12-10.json', 'fase7_frenteB4_llamada_diagnostica_venice_2026-12-10.json', 'fase7_frenteB4_sonda_coord_2026-12-10.json', 'fase7_frenteB4_sonda_groq_2026-12-10.json', 'fase7_frenteB4_sonda_venice_2026-12-10.json', 'fase7_net_req.py', 'fase7_net_req_2026-12-10.json', 'fase7_prep_jobs9_11.py', 'fase7_prep_jobs9_11_2026-12-10.json', 'fase7_sonda2_conteos.py', 'fase7_sonda2_conteos_bruto_2026-12-10.json', 'fase7_sonda3.py', 'fase7_sonda3_bruto_2026-12-10.json', 'fase7_sonda4.py', 'fase7_sonda4_bruto_2026-12-10.json', 'fase7_sonda_replica.py', 'fase7_sonda_replica_bruto_2026-12-10.json', 'fase7_tokens_detalle.py', 'fase7_tokens_detalle2.py', 'fase7_tokens_detalle2_2026-12-10.json', 'fase7_tokens_detalle_2026-12-10.json', 'fase7_verif_job10_4ta.py', 'fase7_verificacion_borradores.py', 'fase7_verificacion_borradores_2026-12-10.json', 'reparacion_ciclo_llm_borrador.md', 'replica_rutas_actualizado_2026-12-10.md', 'verif_drive_fase6.py', 'verif_drive_l7_fase6.json', 'verif_github_fase6.json', 'verif_github_fase6.py', 'verificacion_consistencia_fase7.md', 'verificacion_retorno_canada.py', 'verificacion_retorno_canada_2026-12-10.md', 'verificacion_retorno_canada_bruto2_2026-12-10.json', 'verificacion_retorno_canada_bruto3_2026-12-10.json', 'verificacion_retorno_canada_bruto_2026-12-10.json', 'verificacion_retorno_canada_sonda2.py', 'verificacion_retorno_canada_sonda3.py', 'vigilancia_job10_groq_2026-12-10.md']
EXTRAS = ['lista_decisiones_fase7.md', 'informe_ejecucion_fase7_2026-12-10.md',
          'persistencia_fase7_MANIFIESTO.md']


def blob_of(path):
    d = open(path, 'rb').read()
    return len(d), hashlib.md5(d).hexdigest(), hashlib.sha1(
        b'blob ' + str(len(d)).encode() + b'\x00' + d).hexdigest()


def remote_blob(rel):
    try:
        r = subprocess.run([GH, 'call-read-tool', '--name', 'get_file_contents',
                            '--arguments-json', json.dumps(
                                {'owner': 'Jaime393', 'repo': 'MIU',
                                 'path': f'{DEST}/{rel}'})],
                           capture_output=True, text=True, timeout=120)
        d = json.loads(r.stdout)
        for block in d.get('result', {}).get('content', []):
            txt = block.get('text', '')
            m = re.search(r'SHA:\s*([0-9a-f]{40})', txt)
            if m:
                return m.group(1)
            m = re.search(r'"sha"\s*:\s*"([0-9a-f]{40})"', txt)
            if m:
                return m.group(1)
        return None
    except Exception:
        return None


def remote_commit(rel):
    try:
        r = subprocess.run([GH, 'call-read-tool', '--name', 'list_commits',
                            '--arguments-json', json.dumps(
                                {'owner': 'Jaime393', 'repo': 'MIU',
                                 'path': f'{DEST}/{rel}', 'perPage': 1})],
                           capture_output=True, text=True, timeout=120)
        d = json.loads(r.stdout)
        for block in d.get('result', {}).get('content', []):
            m = re.search(r'"sha"\s*:\s*"([0-9a-f]{40})"', block.get('text', ''))
            if m:
                return m.group(1)
        return ''
    except Exception:
        return ''


def main():
    out = []
    for rel in FILES:
        size, md5, blob = blob_of(os.path.join(BASE, rel))
        rb = remote_blob(rel)
        commit = remote_commit(rel) if rb == blob else ''
        out.append({'rel': rel, 'size': size, 'md5': md5, 'blob': blob,
                    'remote_blob': rb, 'ok': rb == blob, 'commit': commit})
        print(('OK ' if rb == blob else 'FALTA ') + rel + ' commit=' + commit[:12], flush=True)
    print('verificados OK:', sum(1 for r in out if r['ok']), '/', len(out))
    for rel in EXTRAS:
        rb = remote_blob(rel)
        print(('PRESENTE ' if rb else 'AUSENTE ') + rel + ' blob=' + (rb or '')[:12], flush=True)
        out.append({'rel': rel, 'extra': True, 'remote_blob': rb, 'ok': bool(rb)})
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        'persistencia_fase7_github_verif_2026-12-10.json')
    json.dump(out, open(dest, 'w'), indent=1)
    print('bruto:', dest)


if __name__ == '__main__':
    main()
