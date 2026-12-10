#!/usr/bin/env python3
"""Subida a GitHub fase5 (Jaime393/MIU, main, memoria/barrido_autonomia_2026-12-09/fase5/).
Un commit por archivo via create_or_update_file. Ante timeout/respuesta ambigua:
verificar el blob remoto ANTES de reintentar (precedente fase 3/4). Max 1 reintento
por archivo; si sigue ambiguo, se marca PENDIENTE_VERIFICAR y se sigue.
Log JSONL: /tmp/fase5_github_log.jsonl
"""
import hashlib, json, os, subprocess, sys, time

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase5'
GH = '/opt/hatch/bin/github'
DEST = 'memoria/barrido_autonomia_2026-12-09/fase5'
LOG = '/tmp/fase5_github_log.jsonl'

FILES = [
 'borrador_fallback_ciclo_llm.md', 'borrador_fallback_ciclo_llm.sql',
 'borradores_rotacion_feeder.md', 'coord_nombres_origen_2026-12-10.json',
 'desbloqueo_replica_rutas.md', 'enganche_serie_canada_job6.sql',
 'enganche_serie_canada_job6_borrador.md', 'fase5_diff_enganche.json',
 'fase5_lectura_vigia.py', 'fase5_lectura_vigia_2026-12-10.json',
 'fase5_verif_job10.py', 'fase5_verif_job10_2026-12-10.json',
 'fase5_verif_job10_paso2.py', 'fase5_verif_job10_paso2_2026-12-10.json',
 'fase5_verif_job10_paso3.py', 'fase5_verif_job10_paso3_2026-12-10.json',
 'feeder_v152_pulso_borrador.md', 'fn_vigia_retorno_canada_ORIGINAL_2026-12-10.sql',
 'frente_ajeno_motor_cloudflare.md', 'frente_ajeno_sonda_2026-12-10.json',
 'frente_ajeno_sonda_2026-12-10_reintento.json', 'frente_ajeno_sonda_fase5.py',
 'frente_ajeno_sonda_fase5_reintento.py', 'paquete_yaml_navegador.md',
 'rotacion_llm_por_cuenta_borrador.md', 'rotacion_llm_por_cuenta_borrador.sql',
 'sonda_err.txt', 'sonda_err2.txt', 'sonda_piezas_v36.py',
 'sonda_piezas_v36_bruto.json', 'sonda_piezas_v36_run2.log',
 'sonda_politicas_v36.py', 'sonda_politicas_v36_bruto.json',
 'verificacion_groq_free_tier.md', 'verificacion_primeras_corridas.md',
 'verificacion_termux.md', 'verificacion_termux_bruto_2026-12-10.json',
 'verificacion_termux_sonda.py', 'vigilante_v36_piezas.md',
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
                import re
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
            import re
            m = re.search(r'"sha"\s*:\s*"([0-9a-f]{40})"', txt)
            if m: return m.group(1)
        return ''
    except Exception:
        return ''

def upload(rel, content):
    args = {'owner': 'Jaime393', 'repo': 'MIU', 'path': f'{DEST}/{rel}',
            'content': content, 'message': f'fase5: {rel} (barrido autonomia 2026-12-09)',
            'branch': 'main'}
    try:
        r = subprocess.run([GH, 'call-tool', '--name', 'create_or_update_file',
                            '--arguments-json', json.dumps(args)],
                           capture_output=True, text=True, timeout=600)
        return r.returncode, r.stdout, r.stderr, None
    except subprocess.TimeoutExpired as e:
        return -1, (e.stdout or b'').decode('utf-8', 'replace') if isinstance(e.stdout, bytes) else (e.stdout or ''), 'TIMEOUT_600s', 'timeout'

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
