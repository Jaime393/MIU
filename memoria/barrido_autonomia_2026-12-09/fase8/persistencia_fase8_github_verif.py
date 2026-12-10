#!/usr/bin/env python3
"""Verificacion independiente GitHub fase 8 (solo lectura).
Para cada uno de los 42 archivos del lote: blob local vs blob remoto
(get_file_contents) + commit. Guarda el bruto en el mismo directorio.
"""
import hashlib, json, os, re, subprocess, sys

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8'
GH = '/opt/hatch/bin/github'
DEST = 'memoria/barrido_autonomia_2026-12-09/fase8'
FILES = [
 'b3_fallback_gpt_oss_20b.sql',
 'fase8_baseline_job12.py',
 'fase8_baseline_job12_2026-12-10.json',
 'fase8_fn_vigia_sonda_canada_2026-12-10.json',
 'fase8_job12_basal.py',
 'fase8_job12_basal_2026-12-10.json',
 'fase8_job12_funcion.py',
 'fase8_job12_funcion_2026-12-10.json',
 'fase8_prep_jobs9_11.py',
 'fase8_prep_jobs9_11_2026-12-10.json',
 'fase8_relay_diff.py',
 'fase8_relay_diff_2026-12-10.json',
 'fase8_reverificacion_2026-12-10.json',
 'fase8_sonda_canada_vigia.py',
 'fase8_sonda_canada_vigia_2026-12-10.json',
 'fase8_sonda_complemento2_2026-12-10.json',
 'fase8_sonda_complemento3_2026-12-10.json',
 'fase8_sonda_complemento_2026-12-10.json',
 'fase8_sonda_lote1830.py',
 'fase8_sonda_lote1830_2026-12-10.json',
 'fase8_sonda_lote1830_verif_2026-12-10.json',
 'fase8_verif_job10_4ta.py',
 'fase8_verif_job10_4ta_2026-12-10.json',
 'fase8_verif_job10_correccion.py',
 'fase8_verif_job10_correccion_2026-12-10.json',
 'fase8_verif_job12_1800.py',
 'fase8_verif_job12_1800_2026-12-10.json',
 'preparacion_a12_c5_duplicados_d2_2026-12-10.md',
 're_diagnostico_canada_relay_probe_2026-12-10.json',
 're_diagnostico_canada_sonda.py',
 're_diagnostico_canada_sonda1_2026-12-10.json',
 're_diagnostico_canada_sonda2_2026-12-10.json',
 're_diagnostico_canada_viva_2026-12-10.md',
 'reparacion_ciclo_llm_vias_sql_2026-12-10.md',
 'rollback_fn_ciclo_llm_original.sql',
 'verif_jobs264_231_2026-12-11.py',
 'via1_diagnosticar_venice.sql',
 'via2_caida_http_groq.sql',
 'via2_prueba_pgnet.sql',
 'via2b_maquina_estados.sql',
 'via3_invertir_preferencia.sql',
 'vigilancia_job10_job12_groq_2026-12-10.md',
]
EXTRAS = ['lista_decisiones_fase8.md', 'informe_ejecucion_fase8_2026-12-10.md',
          'persistencia_fase8_MANIFIESTO.md']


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
                        'persistencia_fase8_github_verif_2026-12-10.json')
    json.dump(out, open(dest, 'w'), indent=1)
    print('bruto:', dest)


if __name__ == '__main__':
    main()
