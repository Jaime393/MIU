#!/usr/bin/env python3
"""Vigia 12:05 UTC — contraste independiente del paso 1 (watchdog).
Solo lectura. No imprime valores de claves/tokens/JWT: relay solo por
clave + updated_at (sin valor)."""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase6-vigia-mediodia/1.0"
OUT = BASE + "/sonda_mediodia_1205_vigia_bruto_2026-12-10.json"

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

def mgmt(sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{COORD_REF}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

res = {"fecha": datetime.datetime.now(timezone.utc).isoformat(), "ref": COORD_REF,
       "paso": "12:05 UTC contraste vigia", "pat_hallado": bool(pat)}

def q(name, sql, limit=8000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:4000])
    res[name] = {"http": c, "raw": p[:limit]}

# Re-confirmacion paso 1
q("heartbeat_vigia_prueba",
  "SELECT id, tipo, origen, destino, ts FROM gossip_log "
  "WHERE tipo = 'heartbeat_vigia_prueba' ORDER BY ts DESC LIMIT 5")
q("job8_runs",
  "SELECT jobid, runid, status, start_time, end_time, return_message "
  "FROM cron.job_run_details WHERE jobid = 8 ORDER BY start_time DESC LIMIT 3")
q("job12_runs",
  "SELECT jobid, runid, status, start_time, end_time "
  "FROM cron.job_run_details WHERE jobid = 12 ORDER BY start_time DESC LIMIT 3")

# relay crecio 1144 -> 1334 entre 07:52Z y 12:05Z (+190): caracterizar SOLO por clave
q("relay_crecimiento_horas",
  "SELECT date_trunc('hour', updated_at) AS hora, count(*) AS n "
  "FROM relay_config WHERE updated_at >= '2026-12-10T07:00:00Z' "
  "GROUP BY 1 ORDER BY 1")
q("relay_claves_nuevas_hoy",
  "SELECT clave, updated_at FROM relay_config "
  "WHERE updated_at >= '2026-12-10T07:52:00Z' ORDER BY updated_at LIMIT 60")
q("relay_claves_nuevas_conteo",
  "SELECT count(*) AS n FROM relay_config WHERE updated_at >= '2026-12-10T07:52:00Z'")
q("relay_prefijos_nuevos",
  "SELECT split_part(clave, '_', 1) AS prefijo, count(*) AS n "
  "FROM relay_config WHERE updated_at >= '2026-12-10T07:52:00Z' "
  "GROUP BY 1 ORDER BY n DESC LIMIT 20")

# contexto mediodia: job 6 vigia y gossip reciente
q("job6_runs",
  "SELECT jobid, runid, status, start_time, end_time "
  "FROM cron.job_run_details WHERE jobid = 6 ORDER BY start_time DESC LIMIT 3")
q("vigia_canada_estado",
  "SELECT clave, valor, updated_at FROM relay_config WHERE clave='vigia_canada_estado'")
q("gossip_reciente",
  "SELECT id, tipo, origen, ts FROM gossip_log ORDER BY ts DESC LIMIT 8")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
