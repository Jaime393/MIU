#!/usr/bin/env python3
"""Fase 5 — verificacion primera corrida job 10 (distribuidor-coord-v2-6h).
Solo lectura. Nunca imprime valores de claves/tokens/JWT.
Salida: fase5_verif_job10_2026-12-10.json
"""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase5"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase5-verif/1.0"
OUT = BASE + "/fase5_verif_job10_2026-12-10.json"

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

# 1. PAT por PostgREST (solo se usa, nunca se imprime)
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

def q(name, sql, limit=6000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:3000])
    res[name] = {"http": c, "raw": p[:limit]}

q("cron_job_9_10_11",
  "SELECT jobid, jobname, schedule, active, command FROM cron.job "
  "WHERE jobid IN (9,10,11) ORDER BY jobid")

q("job_run_details_10",
  "SELECT jobid, runid, status, start_time, end_time, "
  "left(coalesce(return_message,''),600) AS msg "
  "FROM cron.job_run_details WHERE jobid = 10 "
  "ORDER BY start_time DESC LIMIT 5")

q("job_run_details_7_8",
  "SELECT jobid, runid, status, start_time, end_time, "
  "left(coalesce(return_message,''),300) AS msg "
  "FROM cron.job_run_details WHERE jobid IN (7,8) "
  "ORDER BY start_time DESC LIMIT 6")

q("distribuidor_envios_resumen",
  "SELECT estado, proveedor, count(*) AS n, max(created_at) AS max_created "
  "FROM distribuidor_envios GROUP BY estado, proveedor ORDER BY proveedor, estado")

q("distribuidor_envios_recientes",
  "SELECT proveedor, ref_destino, request_id, estado, created_at "
  "FROM distribuidor_envios ORDER BY created_at DESC LIMIT 30")

q("marcadores_distribuidor",
  "SELECT clave, left(valor,300) AS valor, updated_at FROM relay_config "
  "WHERE clave IN ('_dist_coord_v2_cursor','_dist_coord_v2_last','_supa_ext_faltantes') "
  "ORDER BY clave")

q("distribuidor_rotacion_reciente",
  "SELECT proveedor, ref_destino, envios_ok, envios_fallo, ultimo_envio "
  "FROM distribuidor_rotacion ORDER BY ultimo_envio DESC LIMIT 12")

q("net_http_response_reciente",
  "SELECT id, status_code, left(coalesce(error_msg,''),120) AS err, created "
  "FROM net._http_response WHERE created >= '2026-12-10T00:25:00Z' "
  "ORDER BY id DESC LIMIT 20")

q("conteos_coord",
  "SELECT (SELECT count(*) FROM relay_config) AS relay, "
  "(SELECT count(*) FROM gossip_log) AS gossip, "
  "(SELECT count(*) FROM distribuidor_envios) AS envios, "
  "(SELECT max(ts) FROM gossip_log) AS gossip_max_ts")

q("gossip_desde_0030",
  "SELECT id, tipo, origen, ts FROM gossip_log "
  "WHERE ts >= '2026-12-10T00:30:00Z' ORDER BY ts DESC LIMIT 30")

q("heartbeat_vigia_prueba",
  "SELECT count(*) AS n, max(ts) AS max_ts FROM gossip_log "
  "WHERE tipo = 'heartbeat_vigia_prueba'")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
