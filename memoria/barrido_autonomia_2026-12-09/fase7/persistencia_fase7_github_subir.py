#!/usr/bin/env python3
"""Subida a GitHub fase7 (Jaime393/MIU, main, memoria/barrido_autonomia_2026-12-09/fase7/).
Un commit por archivo via create_or_update_file. Ante timeout/respuesta ambigua:
verificar el blob remoto ANTES de reintentar (precedente fase 3/4/6). Max 1 reintento
por archivo; si sigue ambiguo, se marca PENDIENTE_VERIFICAR y se sigue.
EXCLUIDO de esta lista: verificacion_retorno_canada_bruto_2026-12-10.json
(233.901 B > ~120 KB: va por push-files, ver persistencia_fase7_github_push_bruto.sh).
Log JSONL: fase7/persistencia_fase7_github_log_2026-12-10.jsonl
"""
import hashlib, json, os, re, subprocess, sys

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7'
GH = '/opt/hatch/bin/github'
DEST = 'memoria/barrido_autonomia_2026-12-09/fase7'
LOG = os.path.join(BASE, 'persistencia_fase7_github_log_2026-12-10.jsonl')

FILES = [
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
 'verificacion_retorno_canada_sonda2.py', 'verificacion_retorno_canada_sonda3.py',
 'vigilancia_job10_groq_2026-12-10.md',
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
            'content': content, 'message': f'fase7: {rel} (barrido autonomia 2026-12-09)',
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
