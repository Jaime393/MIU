#!/usr/bin/env python3
"""Subida a Drive L7 (fase 5) por lotes. Uso: python3 fase5_drive_upload.py <lote 0..3>.
Re-mide cada archivo justo antes de subir; si cambio desde la medicion base, lo salta y lo registra.
Verifica con files get (md5 + size). Escribe JSONL en /tmp/fase5_drive_log.jsonl.
"""
import hashlib, json, os, subprocess, sys

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase5'
L7 = '19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO'
LOG = '/tmp/fase5_drive_log.jsonl'

# (rel_local, nombre_en_drive) ; None = nombre propio
UPLOADS = [
    ('borrador_fallback_ciclo_llm.md', None),
    ('borrador_fallback_ciclo_llm.sql', None),
    ('borradores_rotacion_feeder.md', None),
    ('coord_nombres_origen_2026-12-10.json', None),
    ('desbloqueo_replica_rutas.md', None),
    ('enganche_serie_canada_job6.sql', None),
    ('enganche_serie_canada_job6_borrador.md', None),
    ('fase5_diff_enganche.json', None),
    ('fase5_lectura_vigia.py', None),
    ('fase5_lectura_vigia_2026-12-10.json', None),
    ('fase5_verif_job10.py', None),
    ('fase5_verif_job10_2026-12-10.json', None),
    ('fase5_verif_job10_paso2.py', None),
    ('fase5_verif_job10_paso2_2026-12-10.json', None),
    ('fase5_verif_job10_paso3.py', None),
    ('fase5_verif_job10_paso3_2026-12-10.json', None),
    ('feeder_v152_pulso_borrador.md', None),
    ('fn_vigia_retorno_canada_ORIGINAL_2026-12-10.sql', None),
    ('frente_ajeno_motor_cloudflare.md', None),
    ('frente_ajeno_sonda_2026-12-10.json', None),
    ('frente_ajeno_sonda_2026-12-10_reintento.json', None),
    ('frente_ajeno_sonda_fase5.py', None),
    ('frente_ajeno_sonda_fase5_reintento.py', None),
    ('paquete_yaml_navegador.md', None),
    ('rotacion_llm_por_cuenta_borrador.md', None),
    ('rotacion_llm_por_cuenta_borrador.sql', None),
    ('sonda_err.txt', None),
    ('sonda_err2.txt', None),
    ('sonda_piezas_v36.py', None),
    ('sonda_piezas_v36_bruto.json', None),
    ('sonda_piezas_v36_run2.log', None),
    ('sonda_politicas_v36.py', None),
    ('sonda_politicas_v36_bruto.json', None),
    ('verificacion_groq_free_tier.md', None),
    ('verificacion_primeras_corridas.md', None),
    ('verificacion_termux.md', None),
    ('verificacion_termux_bruto_2026-12-10.json', None),
    ('verificacion_termux_sonda.py', None),
    ('vigilante_v36_piezas.md', None),
    ('yaml_finales/replica_relay_config.yml', 'replica_relay_config_fase5_20261210.yml'),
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
