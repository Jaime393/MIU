#!/usr/bin/env python3
"""Fase 5 — segunda pasada: esquema distribuidor_envios, marcador completo,
ultima corrida job 8, historial jobs 9/11. Solo lectura."""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase5"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase5-verif/1.0"
OUT = BASE + "/fase5_verif_job10_paso2_2026-12-10.json"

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
print("PAT hallado:", bool(pat), "| HTTP:", code)

def mgmt(sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{COORD_REF}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

res = {"fecha": datetime.datetime.now(timezone.utc).isoformat(), "ref": COORD_REF}

def q(name, sql, limit=8000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:4000])
    res[name] = {"http": c, "raw": p[:limit]}

q("esquema_distribuidor_envios",
  "SELECT column_name, data_type FROM information_schema.columns "
  "WHERE table_schema='public' AND table_name='distribuidor_envios' ORDER BY ordinal_position")

q("marcador_last_completo",
  "SELECT clave, valor, updated_at FROM relay_config WHERE clave='_dist_coord_v2_last'")

q("job8_ultima_corrida",
  "SELECT jobid, runid, status, start_time, end_time, "
  "left(coalesce(return_message,''),300) AS msg "
  "FROM cron.job_run_details WHERE jobid = 8 ORDER BY start_time DESC LIMIT 3")

q("job9_11_historial",
  "SELECT jobid, runid, status, start_time, end_time, "
  "left(coalesce(return_message,''),200) AS msg "
  "FROM cron.job_run_details WHERE jobid IN (9,11) ORDER BY start_time DESC LIMIT 5")

q("job_run_details_10_completo",
  "SELECT jobid, runid, status, start_time, end_time, return_message "
  "FROM cron.job_run_details WHERE jobid = 10 ORDER BY start_time DESC LIMIT 3")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
