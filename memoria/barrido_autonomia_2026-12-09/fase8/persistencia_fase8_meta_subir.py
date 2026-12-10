#!/usr/bin/env python3
"""Subida de los meta-archivos de persistencia fase 8 a Drive L7 y a GitHub.
Uso:
  python3 persistencia_fase7_meta_subir.py --drive    # Drive L7 (raiz, aditivo)
  python3 persistencia_fase7_meta_subir.py --github   # GitHub fase7/ (create_or_update_file)
  python3 persistencia_fase7_meta_subir.py --meta-log # sube el propio meta-log al final (Drive + GitHub)
Log JSONL: fase7/persistencia_fase8_meta_log_2026-12-10.jsonl (un registro por
archivo y destino; el registro de la subida del propio meta-log NO va en si
mismo: va en el informe al coordinador).
La lista METAS excluye el manifiesto? No: el manifiesto SI va (medido tras el
cierre). El meta-log va aparte con --meta-log, al final de todo.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8'
L7 = '19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO'
GH = '/opt/hatch/bin/github'
DEST = 'memoria/barrido_autonomia_2026-12-09/fase8'
LOG = os.path.join(BASE, 'persistencia_fase8_meta_log_2026-12-10.jsonl')

METAS = [
 'persistencia_fase8_higiene.py',
 'persistencia_fase8_higiene_2026-12-10.json',
 'persistencia_fase8_drive_listar.py',
 'persistencia_fase8_drive_subir.py',
 'persistencia_fase8_drive_log_2026-12-10.jsonl',
 'persistencia_fase8_drive_antes_2026-12-10.json',
 'persistencia_fase8_drive_despues_2026-12-10.json',
 'persistencia_fase8_github_subir.py',
 'persistencia_fase8_github_log_2026-12-10.jsonl',
 'persistencia_fase8_github_verif.py',
 'persistencia_fase8_github_verif_2026-12-10.json',
 'persistencia_fase8_coord_generar.py',
 'persistencia_fase8_coord_payloads.json',
 'persistencia_fase8_coord_aplicar.py',
 'persistencia_fase8_coord_aplicar_2026-12-10.json',
 'persistencia_fase8_coord_verif.py',
 'persistencia_fase8_coord_verif_2026-12-10.json',
 'persistencia_fase8_manifiesto_generar.py',
 'persistencia_fase8_meta_subir.py',
 'persistencia_fase8_MANIFIESTO.md',
]
META_LOG = 'persistencia_fase8_meta_log_2026-12-10.jsonl'


def medidas(path):
    d = open(path, 'rb').read()
    return len(d), hashlib.md5(d).hexdigest(), hashlib.sha1(
        b'blob ' + str(len(d)).encode() + b'\x00' + d).hexdigest()


def run(cmd, timeout=180):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return r.returncode, r.stdout, r.stderr


def log(rec):
    with open(LOG, 'a') as f:
        f.write(json.dumps(rec) + '\n')
    print(f"{rec['destino']:6} {rec['estado']:20} {rec['rel']} "
          f"drive={rec.get('drive_id', '')[:12]} commit={rec.get('commit', '')[:12]}", flush=True)


def subir_drive(rel):
    path = os.path.join(BASE, rel)
    size, md5, blob = medidas(path)
    rec = {'destino': 'drive', 'rel': rel, 'size': size, 'md5': md5, 'blob': blob}
    rc, out, err = run(['hatch_gws_cli', 'drive', '+upload', path, '--parent', L7, '--format', 'json'])
    if rc != 0:
        rec['estado'] = 'ERROR_UPLOAD'
        rec['stderr'] = err[-300:]
        log(rec)
        return
    try:
        up = json.loads(out[:out.rfind('}') + 1]) if 'retrieved_at' in out else json.loads(out)
        fid = up.get('id')
        rec['drive_id'] = fid
    except Exception as e:
        rec['estado'] = 'ERROR_PARSE'
        rec['stdout'] = out[-300:]
        log(rec)
        return
    rc2, out2, err2 = run(['hatch_gws_cli', 'drive', 'files', 'get', '--params',
                           json.dumps({'fileId': fid, 'fields': 'id,name,size,md5Checksum'})])
    try:
        g = json.loads(out2[:out2.rfind('}') + 1]) if 'retrieved_at' in out2 else json.loads(out2)
        ok = (g.get('md5Checksum') == md5 and int(g.get('size', -1)) == size)
        rec['estado'] = 'OK' if ok else 'MD5_MISMATCH'
        rec['drive_get'] = g
    except Exception:
        rec['estado'] = 'ERROR_VERIFY'
        rec['stdout'] = out2[-300:]
    log(rec)


def remote_blob(rel):
    try:
        r = subprocess.run([GH, 'call-read-tool', '--name', 'get_file_contents',
                            '--arguments-json', json.dumps({'owner': 'Jaime393', 'repo': 'MIU',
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
                            '--arguments-json', json.dumps({'owner': 'Jaime393', 'repo': 'MIU',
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


def subir_github(rel):
    path = os.path.join(BASE, rel)
    size, md5, blob = medidas(path)
    with open(path, 'r', encoding='utf-8', newline='') as f:
        content = f.read()
    rec = {'destino': 'github', 'rel': rel, 'size': size, 'md5': md5, 'blob': blob}
    rb = remote_blob(rel)
    if rb == blob:
        rec['estado'] = 'YA_EXISTE_BLOB_OK'
        log(rec)
        return
    args = {'owner': 'Jaime393', 'repo': 'MIU', 'path': f'{DEST}/{rel}',
            'content': content, 'message': f'fase8: {rel} (barrido autonomia 2026-12-09)',
            'branch': 'main'}
    try:
        r = subprocess.run([GH, 'call-tool', '--name', 'create_or_update_file',
                            '--arguments-json', json.dumps(args)],
                           capture_output=True, text=True, timeout=600)
        rc, out, err, to = r.returncode, r.stdout, r.stderr, None
    except subprocess.TimeoutExpired:
        rc, out, err, to = -1, '', 'TIMEOUT_600s', 'timeout'
    rb = remote_blob(rel)
    if rb == blob:
        rec['estado'] = 'OK'
        rec['commit'] = remote_commit(rel)
        rec['nota'] = 'timeout_sin_respuesta' if to else ''
        log(rec)
        return
    rec['primer_intento'] = {'rc': rc, 'out': (out or '')[-300:], 'err': (err or '')[-200:]}
    try:
        r = subprocess.run([GH, 'call-tool', '--name', 'create_or_update_file',
                            '--arguments-json', json.dumps(args)],
                           capture_output=True, text=True, timeout=600)
        rc, out, err, to = r.returncode, r.stdout, r.stderr, None
    except subprocess.TimeoutExpired:
        rc, out, err, to = -1, '', 'TIMEOUT_600s', 'timeout'
    rb = remote_blob(rel)
    if rb == blob:
        rec['estado'] = 'OK_REINTENTO'
        rec['commit'] = remote_commit(rel)
        log(rec)
        return
    rec['estado'] = 'PENDIENTE_VERIFICAR'
    rec['segundo_intento'] = {'rc': rc, 'out': (out or '')[-300:], 'err': (err or '')[-200:]}
    rec['remote_blob'] = rb
    log(rec)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--drive', action='store_true')
    ap.add_argument('--github', action='store_true')
    ap.add_argument('--meta-log', action='store_true',
                    help='sube el propio meta-log al final (Drive + GitHub)')
    args = ap.parse_args()
    if args.meta_log:
        subir_drive(META_LOG)
        subir_github(META_LOG)
        print('META-LOG SUBIDO (su registro va en el informe al coordinador)', flush=True)
        return
    if args.drive:
        for rel in METAS:
            subir_drive(rel)
        print('METAS DRIVE TERMINADO', flush=True)
    if args.github:
        for rel in METAS:
            subir_github(rel)
        print('METAS GITHUB TERMINADO', flush=True)


if __name__ == '__main__':
    main()
