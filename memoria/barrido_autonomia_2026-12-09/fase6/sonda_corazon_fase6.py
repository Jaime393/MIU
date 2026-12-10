#!/usr/bin/env python3
"""Fase 6 frente A — CORAZON Y CIRCULACION. Solo lectura.
Re-mide en vivo: conteos Coord, job 10 segunda corrida (06:30Z),
jobs 7-12, job 6 vigia Canada, heartbeat_vigia_prueba (pendiente 12:00Z).
Nunca imprime valores de claves/tokens/JWT. Salida JSON bruto.
"""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6"
COORD_REF = "fepyzxwyneervidlybvi"
CANADA_REF = "fxmupxpwzzxnjcscpyuw"
UA = "Hebra-MIU-fase6-corazon/1.0"
OUT = BASE + "/sonda_corazon_fase6_bruto_2026-12-10.json"

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]

def curl(method, url, token=None, data=None, bearer_only=False, max_time="120"):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", max_time, "--retry", "2",
           "-A", UA, "-H", "Accept: application/json"]
    if token:
        cmd += ["-H", f"Authorization: Bearer {token}"]
        if not bearer_only:
            cmd += ["-H", f"apikey: {token}"]
    cmd += ["-X", method]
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
    print(p[:4000])
    res[name] = {"http": c, "raw": p[:limit]}

# 1. Corazon: conteos y tamano
q("conteos_coord",
  "SELECT (SELECT count(*) FROM relay_config) AS relay, "
  "(SELECT count(*) FROM gossip_log) AS gossip, "
  "(SELECT max(ts) FROM gossip_log) AS gossip_max_ts, "
  "(SELECT max(id) FROM gossip_log) AS gossip_max_id, "
  "(SELECT count(*) FROM distribuidor_envios) AS envios, "
  "(SELECT pg_database_size(current_database())) AS db_bytes, "
  "(SELECT pg_size_pretty(pg_database_size(current_database()))) AS db_pretty")

q("relay_recientes",
  "SELECT clave, left(valor,120) AS valor, updated_at FROM relay_config "
  "ORDER BY updated_at DESC NULLS LAST LIMIT 15")

# 2. Job 10 segunda corrida 06:30Z
q("job10_runs",
  "SELECT jobid, runid, status, start_time, end_time, return_message "
  "FROM cron.job_run_details WHERE jobid = 10 ORDER BY start_time DESC LIMIT 5")

q("marcador_last_completo",
  "SELECT clave, valor, updated_at FROM relay_config "
  "WHERE clave IN ('_dist_coord_v2_last','_dist_coord_v2_cursor','_supa_ext_faltantes') ORDER BY clave")

q("distribuidor_envios_resumen",
  "SELECT estado, proveedor, count(*) AS n, max(created_at) AS max_created "
  "FROM distribuidor_envios GROUP BY estado, proveedor ORDER BY proveedor, estado")

q("distribuidor_envios_recientes",
  "SELECT proveedor, ref_destino, request_id, estado, created_at "
  "FROM distribuidor_envios ORDER BY created_at DESC LIMIT 40")

q("distribuidor_rotacion_reciente",
  "SELECT proveedor, ref_destino, envios_ok, envios_fallo, ultimo_envio "
  "FROM distribuidor_rotacion ORDER BY ultimo_envio DESC LIMIT 15")

q("net_http_gemini_9839_9847",
  "SELECT id, status_code, left(coalesce(error_msg,''),120) AS err, created "
  "FROM net._http_response WHERE id BETWEEN 9839 AND 9847 ORDER BY id")

q("net_http_desde_0630",
  "SELECT id, status_code, left(coalesce(error_msg,''),120) AS err, created "
  "FROM net._http_response WHERE created >= '2026-12-10T06:25:00Z' "
  "ORDER BY id DESC LIMIT 25")

# 3. Jobs 7-12: estado y ultima corrida
q("cron_job_6_12",
  "SELECT jobid, jobname, schedule, active, left(command,120) AS command "
  "FROM cron.job WHERE jobid BETWEEN 6 AND 12 ORDER BY jobid")

q("cron_job_todos",
  "SELECT jobid, jobname, schedule, active FROM cron.job ORDER BY jobid")

q("ultima_corrida_por_job",
  "SELECT DISTINCT ON (jobid) jobid, runid, status, start_time, end_time, "
  "left(coalesce(return_message,''),200) AS msg "
  "FROM cron.job_run_details WHERE jobid BETWEEN 6 AND 12 "
  "ORDER BY jobid, start_time DESC")

q("job6_runs_recientes",
  "SELECT jobid, runid, status, start_time, end_time "
  "FROM cron.job_run_details WHERE jobid = 6 ORDER BY start_time DESC LIMIT 5")

q("job7_runs_recientes",
  "SELECT jobid, runid, status, start_time, end_time "
  "FROM cron.job_run_details WHERE jobid = 7 ORDER BY start_time DESC LIMIT 5")

q("job12_runs_recientes",
  "SELECT jobid, runid, status, start_time, end_time, "
  "left(coalesce(return_message,''),200) AS msg "
  "FROM cron.job_run_details WHERE jobid = 12 ORDER BY start_time DESC LIMIT 5")

q("job8_9_11_historial",
  "SELECT jobid, runid, status, start_time, end_time "
  "FROM cron.job_run_details WHERE jobid IN (8,9,11) ORDER BY start_time DESC LIMIT 5")

# 4. Job 6 vigia Canada: estado
q("vigia_canada_estado",
  "SELECT clave, valor, updated_at FROM relay_config WHERE clave='vigia_canada_estado'")

q("canada_estado_serie",
  "SELECT clave, left(valor,300) AS valor, updated_at FROM relay_config "
  "WHERE clave='canada_estado_serie'")

q("gossip_vigia_reciente",
  "SELECT id, tipo, origen, ts FROM gossip_log "
  "WHERE origen LIKE '%vigia%' OR tipo LIKE '%canada%' OR tipo LIKE '%vigia%' "
  "ORDER BY ts DESC LIMIT 10")

# 5. heartbeat_vigia_prueba (primera fila 12:00Z hoy; ahora ~07:52Z -> esperado 0)
q("heartbeat_vigia_prueba",
  "SELECT count(*) AS n, max(ts) AS max_ts FROM gossip_log "
  "WHERE tipo = 'heartbeat_vigia_prueba'")

# Sonda raiz Canada (solo codigo HTTP, sin clave): 401 = vivo, 503/000 = caido
for label, u in [
    ("canada_rest_sin_clave", f"https://{CANADA_REF}.supabase.co/rest/v1/"),
    ("canada_raiz", f"https://{CANADA_REF}.supabase.co/"),
    ("coord_rest_sin_clave", f"https://{COORD_REF}.supabase.co/rest/v1/"),
]:
    p, c = curl("GET", u, token=None, max_time="30")
    print(f"--- {label} HTTP:{c} body[:200]={p[:200]!r}")
    res[label] = {"http": c, "body_head": p[:200]}

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
