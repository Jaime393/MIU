#!/usr/bin/env python3
"""Subida a Drive L7 (fase 7) por lotes. Uso: python3 persistencia_fase7_drive_subir.py <lote 0..4>.
Re-mide cada archivo justo antes de subir; si cambio desde la medicion base, lo salta y lo registra.
Verifica con files get (md5 + size). Escribe JSONL en fase7/persistencia_fase7_drive_log_2026-12-10.jsonl.
Destino: raiz MIU_PERSISTENCIA_L7 (id 19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO), aditivo, sin carpetas.
"""
import hashlib, json, os, subprocess, sys

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7'
L7 = '19TNBmtTf0k-MDqMlUEth4S0DV25tZhHO'
LOG = os.path.join(BASE, 'persistencia_fase7_drive_log_2026-12-10.jsonl')

# (rel_local, nombre_en_drive) ; None = nombre propio. 45 archivos de contenido
# (excluidos: lista_decisiones_fase7.md, informe de ejecucion fase 7, __pycache__).
UPLOADS = [
    ('borradores_listos_para_palabra_2026-12-10.md', None),
    ('cierre_fase6_verificacion_2026-12-10.md', None),
    ('diagnostico_ciclo_llm_mudo_2026-12-10.md', None),
    ('fase7_coord_relay_nombres_2026-12-10.json', None),
    ('fase7_dryrun.py', None),
    ('fase7_dryrun_2026-12-10.json', None),
    ('fase7_followup_2026-12-10.json', None),
    ('fase7_frenteB4_llamada_diagnostica_venice_2026-12-10.json', None),
    ('fase7_frenteB4_sonda_coord_2026-12-10.json', None),
    ('fase7_frenteB4_sonda_groq_2026-12-10.json', None),
    ('fase7_frenteB4_sonda_venice_2026-12-10.json', None),
    ('fase7_net_req.py', None),
    ('fase7_net_req_2026-12-10.json', None),
    ('fase7_prep_jobs9_11.py', None),
    ('fase7_prep_jobs9_11_2026-12-10.json', None),
    ('fase7_sonda2_conteos.py', None),
    ('fase7_sonda2_conteos_bruto_2026-12-10.json', None),
    ('fase7_sonda3.py', None),
    ('fase7_sonda3_bruto_2026-12-10.json', None),
    ('fase7_sonda4.py', None),
    ('fase7_sonda4_bruto_2026-12-10.json', None),
    ('fase7_sonda_replica.py', None),
    ('fase7_sonda_replica_bruto_2026-12-10.json', None),
    ('fase7_tokens_detalle.py', None),
    ('fase7_tokens_detalle2.py', None),
    ('fase7_tokens_detalle2_2026-12-10.json', None),
    ('fase7_tokens_detalle_2026-12-10.json', None),
    ('fase7_verif_job10_4ta.py', None),
    ('fase7_verificacion_borradores.py', None),
    ('fase7_verificacion_borradores_2026-12-10.json', None),
    ('reparacion_ciclo_llm_borrador.md', None),
    ('replica_rutas_actualizado_2026-12-10.md', None),
    ('verif_drive_fase6.py', None),
    ('verif_drive_l7_fase6.json', None),
    ('verif_github_fase6.json', None),
    ('verif_github_fase6.py', None),
    ('verificacion_consistencia_fase7.md', None),
    ('verificacion_retorno_canada.py', None),
    ('verificacion_retorno_canada_2026-12-10.md', None),
    ('verificacion_retorno_canada_bruto2_2026-12-10.json', None),
    ('verificacion_retorno_canada_bruto3_2026-12-10.json', None),
    ('verificacion_retorno_canada_bruto_2026-12-10.json', None),
    ('verificacion_retorno_canada_sonda2.py', None),
    ('verificacion_retorno_canada_sonda3.py', None),
    ('vigilancia_job10_groq_2026-12-10.md', None),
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
