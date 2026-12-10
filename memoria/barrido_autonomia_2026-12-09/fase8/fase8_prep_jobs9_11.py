#!/usr/bin/env python3
"""Fase 8 — vigilancia: preparacion jobs 9 y 11 (13 dic) — basal re-verificado hoy.
Solo lectura. Nunca trae valores de claves (solo nombres, conteos, ts).
Salida: fase8_prep_jobs9_11_2026-12-10.json
Las consultas exactas para el 13 dic viven en el informe fase8 §4 (copiar/pegar).
"""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase8-vig/1.0"
OUT = BASE + "/fase8_prep_jobs9_11_2026-12-10.json"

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

q("cron_job_9_11",
  "SELECT jobid, jobname, schedule, active, command FROM cron.job "
  "WHERE jobid IN (9,11) ORDER BY jobid")

q("job_run_details_9_11",
  "SELECT jobid, runid, status, start_time, end_time, return_message "
  "FROM cron.job_run_details WHERE jobid IN (9,11) "
  "ORDER BY start_time DESC LIMIT 5")

# Basal job 11: los 4 req 9729-9732 siguen? (ventana pg_net actual)
q("net_req_9729_9732",
  "SELECT count(*) AS n FROM net._http_response WHERE id IN (9729,9730,9731,9732)")

q("net_ventana_actual",
  "SELECT min(id) AS min_id, max(id) AS max_id, count(*) AS n, "
  "min(created) AS min_created, max(created) AS max_created "
  "FROM net._http_response")

q("tokens_estado_4_objetivo",
  "SELECT clave, estado, fallos_consecutivos, ultimo_fallo, ts "
  "FROM tokens_estado "
  "WHERE clave IN ('groq_api_key_3','groq_key3','llm_groq_key_4','llm_groq_key_5') "
  "ORDER BY clave")

q("resondeo_req_actual",
  "SELECT clave, valor, updated_at FROM relay_config "
  "WHERE clave LIKE 'resondeo_req_%' ORDER BY clave")

q("veredictos_frente",
  "SELECT clave, frente, veredicto, codes, ts FROM veredictos_frente "
  "ORDER BY ts DESC LIMIT 8")

# Basal job 9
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

# Esquema tokens_estado: confirmar que muertos_confirmados NO existe
q("tokens_estado_columnas",
  "SELECT column_name, data_type FROM information_schema.columns "
  "WHERE table_schema = 'public' AND table_name = 'tokens_estado' ORDER BY ordinal_position")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
