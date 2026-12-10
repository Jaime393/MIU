#!/usr/bin/env python3
"""Verificacion independiente GitHub fase 6 (solo lectura).
Para cada uno de los 41 archivos del lote: blob local vs blob remoto
(get_file_contents) + commit. Guarda el bruto en el mismo directorio.
"""
import hashlib, json, os, re, subprocess, sys

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6'
GH = '/opt/hatch/bin/github'
DEST = 'memoria/barrido_autonomia_2026-12-09/fase6'
FILES = ['addendum_mediodia_2026-12-10.md', 'fase6_frenteB_sonda2_2026-12-10.json', 'fase6_frenteB_sonda3_2026-12-10.json', 'fase6_frenteB_sonda4_2026-12-10.json', 'fase6_frenteB_sonda_2026-12-10.json', 'fase6_frenteB_workersai_2026-12-10.json', 'mapa_organismo_necesidades_borrador.md', 'organo_corazon_circulacion.md', 'organo_dependencias_spf.md', 'organo_inmune_digestion.md', 'organo_piel_extremidades.md', 'organo_piel_extremidades_bruto_2026-12-10.json', 'organo_piel_sonda_2026-12-10.py', 'organo_reproduccion_esqueleto.md', 'organo_respiracion_energia.md', 'organo_sentidos_nervioso.md', 'sonda_corazon_fase6.py', 'sonda_corazon_fase6_bruto_2026-12-10.json', 'sonda_corazon_fase6_paso2.py', 'sonda_corazon_fase6_paso2_bruto_2026-12-10.json', 'sonda_dependencias_fase6_bruto_2026-12-10.json', 'sonda_gh_paginado_2026-12-10.json', 'sonda_inmune_digestion_2026-12-10.py', 'sonda_inmune_digestion_bruto_2026-12-10.json', 'sonda_inmune_digestion_paso2_bruto_2026-12-10.json', 'sonda_l7_fase6_bruto_2026-12-10.json', 'sonda_mediodia_1205_bruto_2026-12-10.json', 'sonda_mediodia_1205_diagnostico.py', 'sonda_mediodia_1205_diagnostico_bruto_2026-12-10.json', 'sonda_mediodia_1205_vigia.py', 'sonda_mediodia_1205_vigia_bruto_2026-12-10.json', 'sonda_mediodia_1235_vigia.py', 'sonda_mediodia_1235_vigia_bruto_2026-12-10.json', 'sonda_mediodia_fase6.py', 'sonda_reproduccion_fase6.py', 'sonda_reproduccion_fase6_bruto_2026-12-10.json', 'sonda_sentidos_fase6.py', 'sonda_sentidos_fase6_bruto_2026-12-10.json', 'sonda_sentidos_fase6_seguimiento.py', 'sonda_sentidos_fase6_seguimiento_2026-12-10.json', 'verificacion_consistencia_fase6.md']
EXTRAS = ['informe_ejecucion_fase6_2026-12-10.md', 'lista_decisiones_fase6.md',
          'persistencia_fase6_MANIFIESTO.md']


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
                        'verif_github_fase6.json')
    json.dump(out, open(dest, 'w'), indent=1)
    print('bruto:', dest)


if __name__ == '__main__':
    main()
