#!/usr/bin/env python3
"""Lista hijos de Drive L7 (raiz MIU_PERSISTENCIA_L7) con paginacion.
Uso: python3 persistencia_fase8_drive_listar.py <salida.json>
Guarda dict nombre -> {id, md5, size} + claves _meta (conteo, fecha).
Solo lectura.
"""
import json
import subprocess
import sys
from datetime import datetime, timezone

L7 = '19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO'


def run(params):
    r = subprocess.run(['hatch_gws_cli', 'drive', 'files', 'list',
                        '--params', json.dumps(params)],
                       capture_output=True, text=True, timeout=180)
    if r.returncode != 0:
        raise SystemExit(f'files list rc={r.returncode}: {r.stderr[-500:]}')
    out = r.stdout
    return json.loads(out[:out.rfind('}') + 1]) if 'retrieved_at' in out else json.loads(out)


def main():
    salida = sys.argv[1]
    todo = {}
    token = None
    paginas = 0
    while True:
        params = {'pageSize': 1000,
                  'q': f"'{L7}' in parents and trashed = false",
                  'fields': 'files(id,name,size,md5Checksum),nextPageToken'}
        if token:
            params['pageToken'] = token
        d = run(params)
        paginas += 1
        for f in d.get('files', []):
            todo[f['name']] = {'id': f.get('id'), 'md5': f.get('md5Checksum'),
                               'size': f.get('size')}
        token = d.get('nextPageToken')
        if not token:
            break
    todo['_meta'] = {'hijos': len(todo),
                     'fecha_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
                     'paginas': paginas, 'carpeta': 'MIU_PERSISTENCIA_L7 raiz',
                     'carpeta_id': L7}
    with open(salida, 'w', encoding='utf-8') as fh:
        json.dump(todo, fh, ensure_ascii=False, indent=1)
    print(f"Hijos L7: {len(todo)} (paginas {paginas}) -> {salida}")


if __name__ == '__main__':
    main()
