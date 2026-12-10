#!/usr/bin/env python3
"""Verificacion independiente Drive L7 fase 6 (solo lectura).
Lista todos los hijos de L7 y compara md5 de los 41 archivos fase6 + extras.
Guarda el bruto en el mismo directorio del script.
"""
import hashlib, json, os, subprocess, sys

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6'
L7 = '19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO'
FILES = ['addendum_mediodia_2026-12-10.md', 'fase6_frenteB_sonda2_2026-12-10.json', 'fase6_frenteB_sonda3_2026-12-10.json', 'fase6_frenteB_sonda4_2026-12-10.json', 'fase6_frenteB_sonda_2026-12-10.json', 'fase6_frenteB_workersai_2026-12-10.json', 'mapa_organismo_necesidades_borrador.md', 'organo_corazon_circulacion.md', 'organo_dependencias_spf.md', 'organo_inmune_digestion.md', 'organo_piel_extremidades.md', 'organo_piel_extremidades_bruto_2026-12-10.json', 'organo_piel_sonda_2026-12-10.py', 'organo_reproduccion_esqueleto.md', 'organo_respiracion_energia.md', 'organo_sentidos_nervioso.md', 'sonda_corazon_fase6.py', 'sonda_corazon_fase6_bruto_2026-12-10.json', 'sonda_corazon_fase6_paso2.py', 'sonda_corazon_fase6_paso2_bruto_2026-12-10.json', 'sonda_dependencias_fase6_bruto_2026-12-10.json', 'sonda_gh_paginado_2026-12-10.json', 'sonda_inmune_digestion_2026-12-10.py', 'sonda_inmune_digestion_bruto_2026-12-10.json', 'sonda_inmune_digestion_paso2_bruto_2026-12-10.json', 'sonda_l7_fase6_bruto_2026-12-10.json', 'sonda_mediodia_1205_bruto_2026-12-10.json', 'sonda_mediodia_1205_diagnostico.py', 'sonda_mediodia_1205_diagnostico_bruto_2026-12-10.json', 'sonda_mediodia_1205_vigia.py', 'sonda_mediodia_1205_vigia_bruto_2026-12-10.json', 'sonda_mediodia_1235_vigia.py', 'sonda_mediodia_1235_vigia_bruto_2026-12-10.json', 'sonda_mediodia_fase6.py', 'sonda_reproduccion_fase6.py', 'sonda_reproduccion_fase6_bruto_2026-12-10.json', 'sonda_sentidos_fase6.py', 'sonda_sentidos_fase6_bruto_2026-12-10.json', 'sonda_sentidos_fase6_seguimiento.py', 'sonda_sentidos_fase6_seguimiento_2026-12-10.json', 'verificacion_consistencia_fase6.md']
EXTRAS = ['informe_ejecucion_fase6_2026-12-10.md', 'lista_decisiones_fase6.md',
          'informe_ejecucion_fase6_2026-12-10_BORRADOR.md', 'persistencia_fase6_MANIFIESTO.md',
          'persistencia_fase6_coord_payloads.json', 'persistencia_fase6_coord_aplicar_2026-12-10.json',
          'persistencia_fase6_github_verif_2026-12-10.json']


def md5(p):
    return hashlib.md5(open(p, 'rb').read()).hexdigest()


def main():
    local = {f: md5(os.path.join(BASE, f)) for f in FILES}
    children = {}
    token = None
    while True:
        params = {'q': f"'{L7}' in parents", 'pageSize': 1000,
                  'fields': 'files(id,name,size,md5Checksum,modifiedTime,mimeType),nextPageToken'}
        if token:
            params['pageToken'] = token
        r = subprocess.run(['hatch_gws_cli', 'drive', 'files', 'list', '--params',
                            json.dumps(params)], capture_output=True, text=True, timeout=120)
        d = json.loads(r.stdout[:r.stdout.rfind('}') + 1]) if 'retrieved_at' in r.stdout else json.loads(r.stdout)
        for f in d.get('files', []):
            children[f['name']] = f
        token = d.get('nextPageToken')
        if not token:
            break
    print('hijos L7 totales:', len(children))
    ok = 0
    faltan, mismatch = [], []
    for f, m in local.items():
        c = children.get(f)
        if not c:
            faltan.append(f)
        elif c.get('md5Checksum') == m:
            ok += 1
        else:
            mismatch.append((f, c.get('md5Checksum'), m))
    print('fase6 en L7 con md5 OK:', ok, '/41')
    print('faltan:', faltan)
    print('md5 distinto:', mismatch)
    for e in EXTRAS:
        c = children.get(e)
        print(e, '->', 'PRESENTE md5=' + str(c.get('md5Checksum')) if c else 'ausente')
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'verif_drive_l7_fase6.json')
    json.dump({k: {'id': v.get('id'), 'md5': v.get('md5Checksum'), 'size': v.get('size'),
                   'modifiedTime': v.get('modifiedTime')} for k, v in children.items()},
              open(out, 'w'), indent=1)
    print('bruto:', out)


if __name__ == '__main__':
    main()
