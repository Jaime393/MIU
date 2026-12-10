#!/usr/bin/env python3
"""Subida a GitHub fase8 (Jaime393/MIU, main, memoria/barrido_autonomia_2026-12-09/fase8/).
Un commit por archivo via create_or_update_file. Ante timeout/respuesta ambigua:
verificar el blob remoto ANTES de reintentar (precedente fase 3/4/6). Max 1 reintento
por archivo; si sigue ambiguo, se marca PENDIENTE_VERIFICAR y se sigue.
Log JSONL: fase8/persistencia_fase8_github_log_2026-12-10.jsonl
"""
import hashlib, json, os, re, subprocess, sys

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8'
GH = '/opt/hatch/bin/github'
DEST = 'memoria/barrido_autonomia_2026-12-09/fase8'
LOG = os.path.join(BASE, 'persistencia_fase8_github_log_2026-12-10.jsonl')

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

def blob_of(path):
    d = open(path, 'rb').read()
    return len(d), hashlib.md5(d).hexdigest(), hashlib.sha1(b'blob ' + str(len(d)).encode() + b'\x00' + d).hexdigest()

def remote_blob(rel):
    """Devuelve el blob sha remoto o None si no existe / no se puede leer."""
    try:
        r = subprocess.run([GH, 'call-read-tool', '--name', 'get_file_contents',
                            '--arguments-json', json.dumps({'owner': 'Jaime393', 'repo': 'MIU',
                             'path': f'{DEST}/{rel}'})],
                           capture_output=True, text=True, timeout=120)
        d = json.loads(r.stdout)
        for block in d.get('result', {}).get('content', []):
            txt = block.get('text', '')
            if 'SHA:' in txt:
                m = re.search(r'SHA:\s*([0-9a-f]{40})', txt)
                if m: return m.group(1)
            if '"sha"' in txt:
                m = re.search(r'"sha"\s*:\s*"([0-9a-f]{40})"', txt)
                if m: return m.group(1)
        return None
    except Exception:
        return None

def remote_commit(rel):
    try:
        r = subprocess.run([GH, 'call-read-tool', '--name', 'list_commits',
                            '--arguments-json', json.dumps({'owner': 'Jaime393', 'repo': 'MIU',
                             'path': f'{DEST}/{rel}', 'perPage': 1})],
                           capture_output=True, text=True, timeout=120)
        d = json.loads(r.stdout)
        for block in d.get('result', {}).get('content', []):
            txt = block.get('text', '')
            m = re.search(r'"sha"\s*:\s*"([0-9a-f]{40})"', txt)
            if m: return m.group(1)
        return ''
    except Exception:
        return ''

def upload(rel, content):
    args = {'owner': 'Jaime393', 'repo': 'MIU', 'path': f'{DEST}/{rel}',
            'content': content, 'message': f'fase8: {rel} (barrido autonomia 2026-12-09)',
            'branch': 'main'}
    try:
        r = subprocess.run([GH, 'call-tool', '--name', 'create_or_update_file',
                            '--arguments-json', json.dumps(args)],
                           capture_output=True, text=True, timeout=600)
        return r.returncode, r.stdout, r.stderr, None
    except subprocess.TimeoutExpired as e:
        out = e.stdout
        if isinstance(out, bytes): out = out.decode('utf-8', 'replace')
        return -1, (out or ''), 'TIMEOUT_600s', 'timeout'

def log(rec):
    with open(LOG, 'a') as f: f.write(json.dumps(rec) + '\n')
    print(f"{rec['estado']:20} {rec['rel']} blob={rec.get('blob','')[:12]} commit={rec.get('commit','')[:12]}", flush=True)

def main():
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    end = int(sys.argv[2]) if len(sys.argv) > 2 else len(FILES)
    for rel in FILES[start:end]:
        path = os.path.join(BASE, rel)
        size, md5, blob = blob_of(path)
        with open(path, 'r', encoding='utf-8', newline='') as f:
            content = f.read()
        rec = {'rel': rel, 'size': size, 'md5': md5, 'blob': blob}
        rb = remote_blob(rel)
        if rb == blob:
            rec['estado'] = 'YA_EXISTE_BLOB_OK'
            log(rec); continue
        rc, out, err, to = upload(rel, content)
        rb = remote_blob(rel)
        if rb == blob:
            rec['estado'] = 'OK'
            rec['commit'] = remote_commit(rel)
            rec['nota'] = 'timeout_sin_respuesta' if to else ''
            log(rec); continue
        # No aterrizo (o no se pudo verificar): un unico reintento
        rec['primer_intento'] = {'rc': rc, 'out': (out or '')[-300:], 'err': (err or '')[-200:]}
        rc, out, err, to = upload(rel, content)
        rb = remote_blob(rel)
        if rb == blob:
            rec['estado'] = 'OK_REINTENTO'
            rec['commit'] = remote_commit(rel)
            log(rec); continue
        rec['estado'] = 'PENDIENTE_VERIFICAR'
        rec['segundo_intento'] = {'rc': rc, 'out': (out or '')[-300:], 'err': (err or '')[-200:]}
        rec['remote_blob'] = rb
        log(rec)
    print('DRIVER TERMINADO', start, end, flush=True)

if __name__ == '__main__':
    main()
