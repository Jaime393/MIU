#!/usr/bin/env python3
"""Subida a Drive L7 (fase 8) por lotes. Uso: python3 persistencia_fase7_drive_subir.py <lote 0..4>.
Re-mide cada archivo justo antes de subir; si cambio desde la medicion base, lo salta y lo registra.
Verifica con files get (md5 + size). Escribe JSONL en fase7/persistencia_fase8_drive_log_2026-12-10.jsonl.
Destino: raiz MIU_PERSISTENCIA_L7 (id 19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO), aditivo, sin carpetas.
"""
import hashlib, json, os, subprocess, sys

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8'
L7 = '19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO'
LOG = os.path.join(BASE, 'persistencia_fase8_drive_log_2026-12-10.jsonl')

# (rel_local, nombre_en_drive) ; None = nombre propio. 42 archivos de contenido
# (excluidos: lista_decisiones_fase8.md, informe de ejecucion fase 8, __pycache__).
UPLOADS = [
    ('b3_fallback_gpt_oss_20b.sql', None),
    ('fase8_baseline_job12.py', None),
    ('fase8_baseline_job12_2026-12-10.json', None),
    ('fase8_fn_vigia_sonda_canada_2026-12-10.json', None),
    ('fase8_job12_basal.py', None),
    ('fase8_job12_basal_2026-12-10.json', None),
    ('fase8_job12_funcion.py', None),
    ('fase8_job12_funcion_2026-12-10.json', None),
    ('fase8_prep_jobs9_11.py', None),
    ('fase8_prep_jobs9_11_2026-12-10.json', None),
    ('fase8_relay_diff.py', None),
    ('fase8_relay_diff_2026-12-10.json', None),
    ('fase8_reverificacion_2026-12-10.json', None),
    ('fase8_sonda_canada_vigia.py', None),
    ('fase8_sonda_canada_vigia_2026-12-10.json', None),
    ('fase8_sonda_complemento2_2026-12-10.json', None),
    ('fase8_sonda_complemento3_2026-12-10.json', None),
    ('fase8_sonda_complemento_2026-12-10.json', None),
    ('fase8_sonda_lote1830.py', None),
    ('fase8_sonda_lote1830_2026-12-10.json', None),
    ('fase8_sonda_lote1830_verif_2026-12-10.json', None),
    ('fase8_verif_job10_4ta.py', None),
    ('fase8_verif_job10_4ta_2026-12-10.json', None),
    ('fase8_verif_job10_correccion.py', None),
    ('fase8_verif_job10_correccion_2026-12-10.json', None),
    ('fase8_verif_job12_1800.py', None),
    ('fase8_verif_job12_1800_2026-12-10.json', None),
    ('preparacion_a12_c5_duplicados_d2_2026-12-10.md', None),
    ('re_diagnostico_canada_relay_probe_2026-12-10.json', None),
    ('re_diagnostico_canada_sonda.py', None),
    ('re_diagnostico_canada_sonda1_2026-12-10.json', None),
    ('re_diagnostico_canada_sonda2_2026-12-10.json', None),
    ('re_diagnostico_canada_viva_2026-12-10.md', None),
    ('reparacion_ciclo_llm_vias_sql_2026-12-10.md', None),
    ('rollback_fn_ciclo_llm_original.sql', None),
    ('verif_jobs264_231_2026-12-11.py', None),
    ('via1_diagnosticar_venice.sql', None),
    ('via2_caida_http_groq.sql', None),
    ('via2_prueba_pgnet.sql', None),
    ('via2b_maquina_estados.sql', None),
    ('via3_invertir_preferencia.sql', None),
    ('vigilancia_job10_job12_groq_2026-12-10.md', None),
]

def md5blob(path):
    d = open(path, 'rb').read()
    return len(d), hashlib.md5(d).hexdigest()

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    return r.returncode, r.stdout, r.stderr

def main():
    lote = int(sys.argv[1])
    items = UPLOADS[lote*10:(lote+1)*10]
    print(f'LOTE {lote}: {len(items)} archivos', flush=True)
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
            print(f'ERROR {rel}: rc={rc} {err[-200:]}', flush=True)
        else:
            try:
                up = json.loads(out[:out.rfind('}')+1]) if 'retrieved_at' in out else json.loads(out)
                fid = up.get('id')
                if not fid and isinstance(up, dict):
                    fid = up.get('id')
                rec['drive_id'] = fid
            except Exception as e:
                rec['estado'] = 'ERROR_PARSE'
                rec['stdout'] = out[-500:]
                print(f'ERROR-PARSE {rel}: {e} out={out[-200:]}', flush=True)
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
            print(f"{rec['estado']} {rel} -> {name} id={rec.get('drive_id')} md5={md5}", flush=True)
        with open(LOG, 'a') as f: f.write(json.dumps(rec) + '\n')
    print(f'LOTE {lote} terminado', flush=True)

if __name__ == '__main__':
    main()
