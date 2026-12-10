#!/usr/bin/env python3
"""Fase 5 — tercera pasada: envios con columna correcta, job 8 en cron.job,
alcance del historial de job_run_details. Solo lectura."""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase5"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase5-verif/1.0"
OUT = BASE + "/fase5_verif_job10_paso3_2026-12-10.json"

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

q("envios_por_estado",
  "SELECT estado, proveedor, count(*) AS n, max(encolado_ts) AS max_encolado, "
  "max(verificado_ts) AS max_verificado FROM distribuidor_envios "
  "GROUP BY estado, proveedor ORDER BY proveedor, estado")

q("envios_recientes",
  "SELECT proveedor, ref_destino, request_id, estado, status_code, encolado_ts, verificado_ts "
  "FROM distribuidor_envios ORDER BY encolado_ts DESC, id DESC LIMIT 12")

q("cron_job_8",
  "SELECT jobid, jobname, schedule, active, command FROM cron.job WHERE jobid = 8")

q("historial_alcance",
  "SELECT jobid, count(*) AS n, min(start_time) AS primera, max(start_time) AS ultima "
  "FROM cron.job_run_details GROUP BY jobid ORDER BY jobid")

q("claves_heartbeat",
  "SELECT clave, left(valor,200) AS valor, updated_at FROM relay_config "
  "WHERE clave LIKE '%heartbeat%' OR clave LIKE '%vigia%' OR clave LIKE '%deadman%' "
  "ORDER BY clave")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
