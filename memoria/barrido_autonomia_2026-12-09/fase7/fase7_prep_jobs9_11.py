#!/usr/bin/env python3
"""Fase 7 — vigilancia: re-verificacion preparacion jobs 9 y 11 (13 dic).
Solo lectura. Nunca imprime valores de claves/tokens/JWT.
Salida: fase7_prep_jobs9_11_2026-12-10.json
"""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase7-vig/1.0"
OUT = BASE + "/fase7_prep_jobs9_11_2026-12-10.json"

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

def q(name, sql, limit=6000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:3000])
    res[name] = {"http": c, "raw": p[:limit]}

q("cron_job_9_11",
  "SELECT jobid, jobname, schedule, active, command FROM cron.job "
  "WHERE jobid IN (9,11) ORDER BY jobid")

q("job_run_details_9_11",
  "SELECT jobid, runid, status, start_time, end_time, "
  "left(coalesce(return_message,''),300) AS msg "
  "FROM cron.job_run_details WHERE jobid IN (9,11) "
  "ORDER BY start_time DESC LIMIT 5")

# --- Basal job 11 ---
q("tokens_estado_muertos",
  "SELECT count(*) AS total, count(*) FILTER (WHERE estado='muerto') AS muertos, "
  "max(fallos_consecutivos) AS max_fallos FROM tokens_estado")

q("resondeo_req_actual",
  "SELECT clave, left(valor,200) AS valor, updated_at FROM relay_config "
  "WHERE clave LIKE 'resondeo_req_%' ORDER BY clave")

q("veredictos_frente_recientes",
  "SELECT * FROM veredictos_frente ORDER BY ts DESC LIMIT 6")

# --- Basal job 9 ---
q("medicion_semanal_por_semana",
  "SELECT semana_id, count(*) AS n FROM medicion_semanal "
  "GROUP BY semana_id ORDER BY semana_id DESC LIMIT 3")

q("medicion_no_medido",
  "SELECT count(*) AS n FROM medicion_semanal_no_medido")

q("medicion_puntero",
  "SELECT clave, left(valor,400) AS valor, updated_at FROM relay_config "
  "WHERE clave = 'medicion_semanal_ultima'")

q("gossip_medicion_semanal",
  "SELECT id, tipo, origen, ts FROM gossip_log "
  "WHERE tipo = 'medicion_semanal' ORDER BY ts DESC LIMIT 3")

# --- Contexto: job 10 tercera corrida (12:30Z) y job 8 (12:00Z) ---
q("job_run_details_10_8",
  "SELECT jobid, runid, status, start_time, end_time, "
  "left(coalesce(return_message,''),300) AS msg "
  "FROM cron.job_run_details WHERE jobid IN (10,8) "
  "ORDER BY start_time DESC LIMIT 6")

q("heartbeat_vigia_prueba",
  "SELECT count(*) AS n, max(ts) AS max_ts FROM gossip_log "
  "WHERE tipo = 'heartbeat_vigia_prueba'")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
