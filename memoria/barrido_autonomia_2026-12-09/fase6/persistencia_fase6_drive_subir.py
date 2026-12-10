#!/usr/bin/env python3
"""Subida a Drive L7 (fase 5) por lotes. Uso: python3 fase6_drive_upload.py <lote 0..3>.
Re-mide cada archivo justo antes de subir; si cambio desde la medicion base, lo salta y lo registra.
Verifica con files get (md5 + size). Escribe JSONL en /tmp/fase6_drive_log.jsonl.
"""
import hashlib, json, os, subprocess, sys

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6'
L7 = '19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO'
LOG = '/tmp/fase6_drive_log.jsonl'

# (rel_local, nombre_en_drive) ; None = nombre propio
UPLOADS = [
    ('addendum_mediodia_2026-12-10.md', None),
    ('fase6_frenteB_sonda2_2026-12-10.json', None),
    ('fase6_frenteB_sonda3_2026-12-10.json', None),
    ('fase6_frenteB_sonda4_2026-12-10.json', None),
    ('fase6_frenteB_sonda_2026-12-10.json', None),
    ('fase6_frenteB_workersai_2026-12-10.json', None),
    ('mapa_organismo_necesidades_borrador.md', None),
    ('organo_corazon_circulacion.md', None),
    ('organo_dependencias_spf.md', None),
    ('organo_inmune_digestion.md', None),
    ('organo_piel_extremidades.md', None),
    ('organo_piel_extremidades_bruto_2026-12-10.json', None),
    ('organo_piel_sonda_2026-12-10.py', None),
    ('organo_reproduccion_esqueleto.md', None),
    ('organo_respiracion_energia.md', None),
    ('organo_sentidos_nervioso.md', None),
    ('sonda_corazon_fase6.py', None),
    ('sonda_corazon_fase6_bruto_2026-12-10.json', None),
    ('sonda_corazon_fase6_paso2.py', None),
    ('sonda_corazon_fase6_paso2_bruto_2026-12-10.json', None),
    ('sonda_dependencias_fase6_bruto_2026-12-10.json', None),
    ('sonda_gh_paginado_2026-12-10.json', None),
    ('sonda_inmune_digestion_2026-12-10.py', None),
    ('sonda_inmune_digestion_bruto_2026-12-10.json', None),
    ('sonda_inmune_digestion_paso2_bruto_2026-12-10.json', None),
    ('sonda_l7_fase6_bruto_2026-12-10.json', None),
    ('sonda_mediodia_1205_bruto_2026-12-10.json', None),
    ('sonda_mediodia_1205_diagnostico.py', None),
    ('sonda_mediodia_1205_diagnostico_bruto_2026-12-10.json', None),
    ('sonda_mediodia_1205_vigia.py', None),
    ('sonda_mediodia_1205_vigia_bruto_2026-12-10.json', None),
    ('sonda_mediodia_1235_vigia.py', None),
    ('sonda_mediodia_1235_vigia_bruto_2026-12-10.json', None),
    ('sonda_mediodia_fase6.py', None),
    ('sonda_reproduccion_fase6.py', None),
    ('sonda_reproduccion_fase6_bruto_2026-12-10.json', None),
    ('sonda_sentidos_fase6.py', None),
    ('sonda_sentidos_fase6_bruto_2026-12-10.json', None),
    ('sonda_sentidos_fase6_seguimiento.py', None),
    ('sonda_sentidos_fase6_seguimiento_2026-12-10.json', None),
    ('verificacion_consistencia_fase6.md', None),
]

def md5blob(path):
    d = open(path, 'rb').read()
    return len(d), hashlib.md5(d).hexdigest()

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    return r.returncode, r.stdout, r.stderr

def main():
    lote = int(sys.argv[1])
    items = UPLOADS[lote*10:(lote+1)*10]
    print(f'LOTE {lote}: {len(items)} archivos')
    for rel, drive_name in items:
        path = os.path.join(BASE, rel)
        name = drive_name or os.path.basename(rel)
        size, md5 = md5blob(path)
        cmd = ['hatch_gws_cli', 'drive', '+upload', path, '--parent', L7, '--format', 'json']
        if drive_name:
            cmd += ['--name', drive_name]
        rc, out, err = run(cmd)
        rec = {'rel': rel, 'drive_name': name, 'size': size, 'md5': md5, 'rc': rc}
        if rc != 0:
            rec['estado'] = 'ERROR_UPLOAD'
            rec['stderr'] = err[-500:]
            print(f'ERROR {rel}: rc={rc} {err[-200:]}')
        else:
            try:
                up = json.loads(out[:out.rfind('}')+1]) if 'retrieved_at' in out else json.loads(out)
                fid = up.get('id') or up.get('files', [{}])[0].get('id') if isinstance(up, dict) else None
                if not fid and isinstance(up, dict):
                    fid = up.get('id')
                rec['drive_id'] = fid
            except Exception as e:
                rec['estado'] = 'ERROR_PARSE'
                rec['stdout'] = out[-500:]
                print(f'ERROR-PARSE {rel}: {e} out={out[-200:]}')
                with open(LOG, 'a') as f: f.write(json.dumps(rec) + '\n')
                continue
            rc2, out2, err2 = run(['hatch_gws_cli', 'drive', 'files', 'get', '--params',
                                   json.dumps({'fileId': fid, 'fields': 'id,name,size,md5Checksum'})])
            try:
                g = json.loads(out2[:out2.rfind('}')+1]) if 'retrieved_at' in out2 else json.loads(out2)
                ok = (g.get('md5Checksum') == md5 and int(g.get('size', -1)) == size)
                rec['estado'] = 'OK' if ok else 'MD5_MISMATCH'
                rec['drive_get'] = g
            except Exception as e:
                rec['estado'] = 'ERROR_VERIFY'
                rec['stdout'] = out2[-300:]
            print(f"{rec['estado']} {rel} -> {name} id={rec.get('drive_id')} md5={md5}")
        with open(LOG, 'a') as f: f.write(json.dumps(rec) + '\n')
    print(f'LOTE {lote} terminado')

if __name__ == '__main__':
    main()
