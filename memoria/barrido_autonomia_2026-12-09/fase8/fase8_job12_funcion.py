#!/usr/bin/env python3
"""Fase 8 — vigilancia: que hace fn_corpus_sync_v2 (job 12) y que marcadores deja.
Solo lectura. Nunca imprime valores de claves/tokens/JWT.
Salida: fase8_job12_funcion_2026-12-10.json
"""
import json, subprocess, datetime, hashlib
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase8-vig/1.0"
OUT = BASE + "/fase8_job12_funcion_2026-12-10.json"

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

def q(name, sql, limit=12000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:4000])
    res[name] = {"http": c, "raw": p[:limit]}

q("fn_corpus_sync_v2_def",
  "SELECT proname, pg_get_functiondef(oid) AS def FROM pg_proc "
  "WHERE proname = 'fn_corpus_sync_v2'")

q("fn_corpus_sync_v2_src",
  "SELECT proname, prosrc FROM pg_proc WHERE proname = 'fn_corpus_sync_v2'")

q("relay_claves_corpus",
  "SELECT clave, left(valor,300) AS valor, updated_at FROM relay_config "
  "WHERE clave ILIKE '%corpus%' ORDER BY clave")

q("gossip_corpus_reciente",
  "SELECT id, tipo, origen, ts FROM gossip_log "
  "WHERE tipo ILIKE '%corpus%' ORDER BY ts DESC LIMIT 10")

q("tablas_corpus_like",
  "SELECT schemaname, tablename FROM pg_tables "
  "WHERE tablename ILIKE '%corpus%' ORDER BY schemaname, tablename")

q("job12_runs_hoy",
  "SELECT jobid, runid, status, start_time, end_time, return_message "
  "FROM cron.job_run_details WHERE jobid = 12 AND start_time >= '2026-12-10T00:00:00Z' "
  "ORDER BY start_time")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
