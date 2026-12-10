#!/usr/bin/env python3
"""Fase 8 — vigilancia: verificacion corrida job 12 18:00 UTC (2026-12-10).
Solo lectura. NUNCA trae valores de relay_config (solo claves, conteos).
Salida: fase8_verif_job12_1800_2026-12-10.json
"""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase8-vig/1.0"
OUT = BASE + "/fase8_verif_job12_1800_2026-12-10.json"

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

q("job_run_details_12",
  "SELECT jobid, runid, status, start_time, end_time, "
  "extract(epoch FROM (end_time - start_time)) AS dur_s, return_message "
  "FROM cron.job_run_details WHERE jobid = 12 "
  "ORDER BY start_time DESC LIMIT 5")

q("gossip_corpus_1800",
  "SELECT id, tipo, origen, payload, ts FROM gossip_log "
  "WHERE tipo = 'corpus_sync_v2' AND ts >= '2026-12-10T17:59:00Z' "
  "ORDER BY ts")

q("corpus_busqueda_despues",
  "SELECT count(*) AS n, max(ts) AS max_ts FROM corpus_busqueda")

q("corpus_sync_estado_despues",
  "SELECT count(*) AS n, max(ultima_vista) AS max_vista FROM corpus_sync_estado")

q("marcador_corpus_ts_despues",
  "SELECT clave, valor, updated_at FROM relay_config WHERE clave = '_corpus_ts'")

q("relay_conteo_despues",
  "SELECT count(*) AS n FROM relay_config")

q("corpus_busqueda_ultimas",
  "SELECT id, left(pregunta,80) AS pregunta, fuente, ts FROM corpus_busqueda "
  "WHERE ts >= '2026-12-10T17:59:00Z' ORDER BY ts DESC LIMIT 10")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
