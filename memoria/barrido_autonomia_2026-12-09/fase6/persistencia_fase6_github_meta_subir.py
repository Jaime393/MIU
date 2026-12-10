#!/usr/bin/env python3
"""Subida de los 12 meta-archivos de persistencia fase 6 a GitHub.
Reutiliza remote_blob/blob_of del driver principal; verifica el blob remoto
antes de cada subida y antes de reintentar. Log: /tmp/fase6_github_meta_log.jsonl
"""
import hashlib, json, os, subprocess, importlib.util
spec = importlib.util.spec_from_file_location('gh', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'persistencia_fase6_github_subir.py'))
gh = importlib.util.module_from_spec(spec); spec.loader.exec_module(gh)
GH = '/opt/hatch/bin/github'
DEST = 'memoria/barrido_autonomia_2026-12-09/fase6'
LOG = '/tmp/fase6_github_meta_log.jsonl'
METAS = ['persistencia_fase6_coord_payloads.json', 'persistencia_fase6_coord_generar.py',
         'persistencia_fase6_coord_aplicar.py', 'persistencia_fase6_coord_aplicar_2026-12-10.json',
         'persistencia_fase6_drive_subir.py', 'persistencia_fase6_github_subir.py',
         'persistencia_fase6_drive_log_2026-12-10.jsonl', 'persistencia_fase6_github_log_2026-12-10.jsonl',
         'persistencia_fase6_github_verif_2026-12-10.json', 'persistencia_fase6_ESTADO_2026-12-10.md',
         'persistencia_fase6_manifiesto_generar.py', 'persistencia_fase6_MANIFIESTO.md']

def upload(rel, content):
    args = {'owner': 'Jaime393', 'repo': 'MIU', 'path': f'{DEST}/{rel}',
            'content': content, 'message': f'fase6: {rel} (barrido autonomia 2026-12-09)',
            'branch': 'main'}
    try:
        r = subprocess.run([GH, 'call-tool', '--name', 'create_or_update_file',
                            '--arguments-json', json.dumps(args)],
                           capture_output=True, text=True, timeout=600)
        return r.returncode, r.stdout, r.stderr, None
    except subprocess.TimeoutExpired:
        return -1, '', 'TIMEOUT_600s', 'timeout'

def main():
    for rel in METAS:
        size, md5, blob = gh.blob_of(rel)
        with open(rel, 'r', encoding='utf-8', newline='') as f:
            content = f.read()
        rec = {'rel': rel, 'size': size, 'md5': md5, 'blob': blob}
        rb = gh.remote_blob(rel)
        if rb == blob:
            rec['estado'] = 'YA_EXISTE_BLOB_OK'
        else:
            rc, out, err, to = upload(rel, content)
            rb = gh.remote_blob(rel)
            if rb == blob:
                rec['estado'] = 'OK'
                rec['commit'] = gh.remote_commit(rel)
                rec['nota'] = 'timeout_sin_respuesta' if to else ''
            else:
                rec['primer_intento'] = {'rc': rc, 'out': (out or '')[-200:], 'err': (err or '')[-200:]}
                rc, out, err, to = upload(rel, content)
                rb = gh.remote_blob(rel)
                if rb == blob:
                    rec['estado'] = 'OK_REINTENTO'
                    rec['commit'] = gh.remote_commit(rel)
                else:
                    rec['estado'] = 'PENDIENTE_VERIFICAR'
                    rec['segundo_intento'] = {'rc': rc, 'out': (out or '')[-200:], 'err': (err or '')[-200:]}
                    rec['remote_blob'] = rb
        with open(LOG, 'a') as f:
            f.write(json.dumps(rec) + '\n')
        print(f"{rec['estado']:20} {rel} blob={blob[:12]} commit={rec.get('commit','')[:12]}", flush=True)
    print('DRIVER META TERMINADO', flush=True)

if __name__ == '__main__':
    main()
