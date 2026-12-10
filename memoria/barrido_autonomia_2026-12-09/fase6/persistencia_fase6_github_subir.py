#!/usr/bin/env python3
"""Subida a GitHub fase6 (Jaime393/MIU, main, memoria/barrido_autonomia_2026-12-09/fase6/).
Un commit por archivo via create_or_update_file. Ante timeout/respuesta ambigua:
verificar el blob remoto ANTES de reintentar (precedente fase 3/4). Max 1 reintento
por archivo; si sigue ambiguo, se marca PENDIENTE_VERIFICAR y se sigue.
Log JSONL: /tmp/fase6_github_log.jsonl
"""
import hashlib, json, os, subprocess, sys, time

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6'
GH = '/opt/hatch/bin/github'
DEST = 'memoria/barrido_autonomia_2026-12-09/fase6'
LOG = '/tmp/fase6_github_log.jsonl'

FILES = [
 'addendum_mediodia_2026-12-10.md', 'fase6_frenteB_sonda2_2026-12-10.json', 'fase6_frenteB_sonda3_2026-12-10.json', 'fase6_frenteB_sonda4_2026-12-10.json', 'fase6_frenteB_sonda_2026-12-10.json', 'fase6_frenteB_workersai_2026-12-10.json', 'mapa_organismo_necesidades_borrador.md', 'organo_corazon_circulacion.md', 'organo_dependencias_spf.md', 'organo_inmune_digestion.md', 'organo_piel_extremidades.md', 'organo_piel_extremidades_bruto_2026-12-10.json', 'organo_piel_sonda_2026-12-10.py', 'organo_reproduccion_esqueleto.md', 'organo_respiracion_energia.md', 'organo_sentidos_nervioso.md', 'sonda_corazon_fase6.py', 'sonda_corazon_fase6_bruto_2026-12-10.json', 'sonda_corazon_fase6_paso2.py', 'sonda_corazon_fase6_paso2_bruto_2026-12-10.json', 'sonda_dependencias_fase6_bruto_2026-12-10.json', 'sonda_gh_paginado_2026-12-10.json', 'sonda_inmune_digestion_2026-12-10.py', 'sonda_inmune_digestion_bruto_2026-12-10.json', 'sonda_inmune_digestion_paso2_bruto_2026-12-10.json', 'sonda_l7_fase6_bruto_2026-12-10.json', 'sonda_mediodia_1205_bruto_2026-12-10.json', 'sonda_mediodia_1205_diagnostico.py', 'sonda_mediodia_1205_diagnostico_bruto_2026-12-10.json', 'sonda_mediodia_1205_vigia.py', 'sonda_mediodia_1205_vigia_bruto_2026-12-10.json', 'sonda_mediodia_1235_vigia.py', 'sonda_mediodia_1235_vigia_bruto_2026-12-10.json', 'sonda_mediodia_fase6.py', 'sonda_reproduccion_fase6.py', 'sonda_reproduccion_fase6_bruto_2026-12-10.json', 'sonda_sentidos_fase6.py', 'sonda_sentidos_fase6_bruto_2026-12-10.json', 'sonda_sentidos_fase6_seguimiento.py', 'sonda_sentidos_fase6_seguimiento_2026-12-10.json', 'verificacion_consistencia_fase6.md',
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
            'content': content, 'message': f'fase6: {rel} (barrido autonomia 2026-12-09)',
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
