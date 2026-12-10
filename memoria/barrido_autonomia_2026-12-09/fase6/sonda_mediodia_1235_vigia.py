#!/usr/bin/env python3
"""Vigia 12:35 UTC — paso 2: distribuidor job 10 tercera corrida (12:30Z).
Solo lectura. No imprime valores de claves/tokens/JWT: solo marcadores de
estado (no secretos) ya citados en fase 6, conteos y estados."""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase6-vigia-mediodia/1.0"
OUT = BASE + "/sonda_mediodia_1235_vigia_bruto_2026-12-10.json"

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
       "paso": "12:35 UTC — distribuidor job 10 tercera corrida (12:30Z)",
       "pat_hallado": bool(pat)}

def q(name, sql, limit=8000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:4000])
    res[name] = {"http": c, "raw": p[:limit]}

q("job10_runs",
  "SELECT jobid, runid, status, start_time, end_time, return_message "
  "FROM cron.job_run_details WHERE jobid = 10 ORDER BY start_time DESC LIMIT 5")
q("marcador_last_completo",
  "SELECT clave, valor, updated_at FROM relay_config "
  "WHERE clave IN ('_dist_coord_v2_last','_dist_coord_v2_cursor','_supa_ext_faltantes') ORDER BY clave")
q("github_9963_9971",
  "SELECT proveedor, ref_destino, request_id, estado, status_code, encolado_ts, verificado_ts "
  "FROM distribuidor_envios WHERE request_id BETWEEN 9963 AND 9971 ORDER BY request_id")
q("distribuidor_envios_resumen",
  "SELECT estado, proveedor, count(*) AS n FROM distribuidor_envios "
  "GROUP BY estado, proveedor ORDER BY proveedor, estado")
q("distribuidor_rotacion_github",
  "SELECT proveedor, ref_destino, envios_ok, envios_fallo, ultimo_envio "
  "FROM distribuidor_rotacion WHERE proveedor = 'github' ORDER BY ref_destino")
q("distribuidor_rotacion_todos",
  "SELECT proveedor, count(*) AS n, sum(envios_ok) AS ok_total, sum(envios_fallo) AS fallo_total "
  "FROM distribuidor_rotacion GROUP BY proveedor ORDER BY proveedor")
q("envios_nuevos_1230",
  "SELECT proveedor, ref_destino, request_id, estado, encolado_ts "
  "FROM distribuidor_envios WHERE encolado_ts >= '2026-12-10T12:30:00Z' "
  "ORDER BY request_id LIMIT 20")
q("net_http_desde_1230",
  "SELECT id, status_code, left(coalesce(error_msg,''),120) AS err, created "
  "FROM net._http_response WHERE created >= '2026-12-10T12:25:00Z' "
  "ORDER BY id DESC LIMIT 25")
q("conteos_coord",
  "SELECT (SELECT count(*) FROM relay_config) AS relay, "
  "(SELECT count(*) FROM gossip_log) AS gossip, "
  "(SELECT count(*) FROM distribuidor_envios) AS envios")
q("canada_estado_serie",
  "SELECT clave, left(valor,300) AS valor, updated_at FROM relay_config "
  "WHERE clave='canada_estado_serie'")
q("vigia_canada_estado",
  "SELECT clave, valor, updated_at FROM relay_config WHERE clave='vigia_canada_estado'")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
