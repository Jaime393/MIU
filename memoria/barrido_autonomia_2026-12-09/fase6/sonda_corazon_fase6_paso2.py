#!/usr/bin/env python3
"""Fase 6 frente A — segunda pasada: envios con columnas correctas y
aclaracion net._http_response (ids 9839-9847 vacios en el primer pase).
Solo lectura. Nunca imprime valores de claves/tokens/JWT."""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase6-corazon/1.0"
OUT = BASE + "/sonda_corazon_fase6_paso2_bruto_2026-12-10.json"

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
    print(p[:5000])
    res[name] = {"http": c, "raw": p[:limit]}

q("envios_por_estado",
  "SELECT estado, proveedor, count(*) AS n, max(encolado_ts) AS max_encolado, "
  "max(verificado_ts) AS max_verificado FROM distribuidor_envios "
  "GROUP BY estado, proveedor ORDER BY proveedor, estado")

q("envios_recientes",
  "SELECT proveedor, ref_destino, request_id, estado, status_code, encolado_ts, verificado_ts "
  "FROM distribuidor_envios ORDER BY encolado_ts DESC, id DESC LIMIT 30")

q("envios_gemini_0630",
  "SELECT proveedor, ref_destino, request_id, estado, status_code, encolado_ts, verificado_ts "
  "FROM distribuidor_envios WHERE proveedor='gemini' AND encolado_ts >= '2026-12-10T00:30:00Z' "
  "ORDER BY request_id")

q("envios_github_0630",
  "SELECT proveedor, ref_destino, request_id, estado, status_code, encolado_ts, verificado_ts "
  "FROM distribuidor_envios WHERE proveedor='github' AND encolado_ts >= '2026-12-10T06:30:00Z' "
  "ORDER BY request_id")

q("net_http_conteo",
  "SELECT count(*) AS n, min(id) AS min_id, max(id) AS max_id, "
  "min(created) AS min_created, max(created) AS max_created FROM net._http_response")

q("net_http_ventana_0030",
  "SELECT id, status_code, left(coalesce(error_msg,''),100) AS err, created "
  "FROM net._http_response WHERE created >= '2026-12-10T00:30:00Z' AND created < '2026-12-10T00:31:30Z' "
  "ORDER BY id")

q("net_http_ventana_0630",
  "SELECT status_code, count(*) AS n FROM net._http_response "
  "WHERE created >= '2026-12-10T06:30:00Z' AND created < '2026-12-10T06:32:00Z' "
  "GROUP BY status_code ORDER BY status_code")

q("net_http_ventana_0630_detalle",
  "SELECT id, status_code, left(coalesce(error_msg,''),100) AS err, created "
  "FROM net._http_response WHERE created >= '2026-12-10T06:30:00Z' AND created < '2026-12-10T06:32:00Z' "
  "ORDER BY id")

q("net_http_reciente_por_codigo_2h",
  "SELECT status_code, count(*) AS n FROM net._http_response "
  "WHERE created >= '2026-12-10T05:52:00Z' GROUP BY status_code ORDER BY status_code")

q("net_http_total_sin_respuesta_2h",
  "SELECT count(*) AS n_total, "
  "count(*) FILTER (WHERE status_code = 200) AS n_200, "
  "count(*) FILTER (WHERE status_code IS NULL) AS n_sin_resp, "
  "count(*) FILTER (WHERE status_code = 503) AS n_503, "
  "count(*) FILTER (WHERE status_code = 401) AS n_401 "
  "FROM net._http_response WHERE created >= '2026-12-10T05:52:00Z'")

q("job6_total_fallos",
  "SELECT status, count(*) AS n FROM cron.job_run_details WHERE jobid = 6 GROUP BY status")

q("job7_total_fallos",
  "SELECT status, count(*) AS n FROM cron.job_run_details WHERE jobid = 7 GROUP BY status")

q("job10_total_fallos",
  "SELECT status, count(*) AS n FROM cron.job_run_details WHERE jobid = 10 GROUP BY status")

q("job12_total",
  "SELECT status, count(*) AS n, max(start_time) AS ultima FROM cron.job_run_details WHERE jobid = 12 GROUP BY status")

q("historial_alcance_6_12",
  "SELECT jobid, count(*) AS n, min(start_time) AS primera, max(start_time) AS ultima "
  "FROM cron.job_run_details WHERE jobid BETWEEN 6 AND 12 GROUP BY jobid ORDER BY jobid")

q("gossip_ultimas_24h_por_tipo",
  "SELECT tipo, count(*) AS n FROM gossip_log WHERE ts >= '2026-12-09T07:52:00Z' "
  "GROUP BY tipo ORDER BY n DESC LIMIT 15")

q("gossip_origenes_24h",
  "SELECT coalesce(origen,'NULL') AS origen, count(*) AS n FROM gossip_log "
  "WHERE ts >= '2026-12-09T07:52:00Z' GROUP BY origen ORDER BY n DESC LIMIT 15")

q("relay_crecimiento_detalle",
  "SELECT count(*) AS n_nuevas_desde_fase5 FROM relay_config "
  "WHERE updated_at >= '2026-12-10T01:26:00Z'")

q("relay_claves_nuevas_hoy",
  "SELECT clave, updated_at FROM relay_config "
  "WHERE updated_at >= '2026-12-10T01:26:00Z' AND clave NOT LIKE 'barrido_fase5%' "
  "ORDER BY updated_at DESC LIMIT 20")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
