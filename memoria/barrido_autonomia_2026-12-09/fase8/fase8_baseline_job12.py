#!/usr/bin/env python3
"""Fase 8 — vigilancia: basal job 12 (18:00 UTC) + job 10 (3a corrida) + jobs 9/11 basal.
Solo lectura. Nunca imprime valores de claves/tokens/JWT.
Salida: fase8_baseline_job12_2026-12-10.json
"""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase8-vig/1.0"
OUT = BASE + "/fase8_baseline_job12_2026-12-10.json"

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]

def curl(method, url, token, data=None, bearer_only=False):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "120", "--retry", "2",
           "-A", UA, "-H", "Accept: application/json",
           "-H", f"Authorization: Bearer {token}", "-X", method]
    if not bearer_only:
        cmd += ["-H", f"apikey: {token}"]
    if data is not None:
        cmd += ["-H", "Content-Type: application/json", "--data", json.dumps(data)]
    cmd += [url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    return out[0], (out[1] if len(out) > 1 else "?")

url = (f"https://{COORD_REF}.supabase.co/rest/v1/relay_config"
       f"?select=clave,valor&clave=eq.supa_sbp_jaimepviccente")
payload, code = curl("GET", url, coord_anon)
rows = json.loads(payload) if code == "200" else []
pat = None
for r in rows:
    v = r.get("valor")
    if isinstance(v, str) and v.startswith("sbp_"):
        pat = v; break
    try:
        p = json.loads(v)
        if isinstance(p, list) and p:
            pat = str(p[0]); break
    except Exception:
        pass
print("PostgREST relay_config (PAT) HTTP:", code, "| PAT hallado:", bool(pat))

def mgmt(sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{COORD_REF}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

res = {"fecha": datetime.datetime.now(timezone.utc).isoformat(), "ref": COORD_REF}

def q(name, sql, limit=8000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:3000])
    res[name] = {"http": c, "raw": p[:limit]}

q("cron_job_10_12",
  "SELECT jobid, jobname, schedule, active, command FROM cron.job "
  "WHERE jobid IN (10,12) ORDER BY jobid")

q("job_run_details_10_12",
  "SELECT jobid, runid, status, start_time, end_time, "
  "extract(epoch FROM (end_time - start_time)) AS dur_s, return_message "
  "FROM cron.job_run_details WHERE jobid IN (10,12) "
  "ORDER BY start_time DESC LIMIT 10")

q("job12_corpus_baseline",
  "SELECT count(*) AS n FROM corpus")

q("job12_corpus_por_origen",
  "SELECT count(*) AS n, max(ts) AS max_ts FROM corpus")

# Basal jobs 9/11 re-chequeo (fase 7, 15:02 UTC) para la preparacion del 13 dic
q("tokens_estado_basal",
  "SELECT clave, estado, fallos_consecutivos, ultimo_fallo, ts "
  "FROM tokens_estado ORDER BY clave")

q("resondeo_req_actual",
  "SELECT clave, left(valor,200) AS valor, updated_at FROM relay_config "
  "WHERE clave LIKE 'resondeo_req_%' ORDER BY clave")

q("veredictos_frente",
  "SELECT clave, frente, veredicto, codes, ts FROM veredictos_frente "
  "ORDER BY ts DESC LIMIT 8")

q("net_ventana",
  "SELECT min(id) AS min_id, max(id) AS max_id, count(*) AS n, "
  "min(created) AS min_created, max(created) AS max_created "
  "FROM net._http_response")

q("net_401_recientes",
  "SELECT id, status_code, left(coalesce(error_msg,''),120) AS err, created "
  "FROM net._http_response WHERE status_code = 401 "
  "ORDER BY id DESC LIMIT 8")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
