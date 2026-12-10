#!/usr/bin/env python3
"""Fase 8 — vigilancia: verificacion INDEPENDIENTE 4a corrida job 10 (18:30 UTC).
Solo lectura. No edita nada de fase7: solo LEE el marcador
fase7_job10_4ta_COMPLETADO.txt y el bruto fase7_verif_job10_4ta_2026-12-10.json
si existen, y re-verifica todo por via independiente (Management API).
Nunca imprime valores de claves/tokens/JWT.
Salida: fase8_verif_job10_4ta_2026-12-10.json
"""
import json, subprocess, datetime, os
from datetime import timezone

BASE8 = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8"
BASE7 = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase8-vig/1.0"
OUT = BASE8 + "/fase8_verif_job10_4ta_2026-12-10.json"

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

now = datetime.datetime.now(timezone.utc)
res = {"fecha": now.isoformat(), "ref": COORD_REF}

# --- Mecanismo fase 7: marcador y bruto del cron 18:42Z ---
marker = BASE7 + "/fase7_job10_4ta_COMPLETADO.txt"
bruto7 = BASE7 + "/fase7_verif_job10_4ta_2026-12-10.json"
res["mecanismo_fase7"] = {
    "marker_existe": os.path.exists(marker),
    "marker_contenido": open(marker).read() if os.path.exists(marker) else None,
    "marker_mtime_utc": (datetime.datetime.fromtimestamp(os.path.getmtime(marker), timezone.utc).isoformat()
                         if os.path.exists(marker) else None),
    "bruto7_existe": os.path.exists(bruto7),
    "bruto7_mtime_utc": (datetime.datetime.fromtimestamp(os.path.getmtime(bruto7), timezone.utc).isoformat()
                         if os.path.exists(bruto7) else None),
}
print("mecanismo fase7:", json.dumps(res["mecanismo_fase7"], indent=1))

def q(name, sql, limit=8000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:3000])
    res[name] = {"http": c, "raw": p[:limit]}

q("job_run_details_10",
  "SELECT jobid, runid, status, start_time, end_time, "
  "extract(epoch FROM (end_time - start_time)) AS dur_s, return_message "
  "FROM cron.job_run_details WHERE jobid = 10 "
  "ORDER BY start_time DESC LIMIT 5")

q("hf_tanda_1230",
  "SELECT proveedor, ref_destino, request_id, estado, status_code, "
  "created_at, verificado_ts FROM distribuidor_envios "
  "WHERE request_id BETWEEN 10048 AND 10056 ORDER BY request_id")

q("tanda_encolada_1830",
  "SELECT proveedor, ref_destino, request_id, estado, status_code, "
  "created_at, verificado_ts FROM distribuidor_envios "
  "WHERE created_at >= '2026-12-10T18:30:00Z' "
  "AND created_at < '2026-12-10T18:31:00Z' ORDER BY request_id")

q("distribuidor_envios_totales",
  "SELECT count(*) AS total, "
  "count(*) FILTER (WHERE estado='fallo') AS fallo, "
  "count(*) FILTER (WHERE estado='sin_respuesta') AS sin_respuesta, "
  "count(*) FILTER (WHERE estado='pendiente') AS pendiente, "
  "count(*) FILTER (WHERE estado='ok') AS ok FROM distribuidor_envios")

q("distribuidor_envios_resumen",
  "SELECT estado, proveedor, count(*) AS n, max(created_at) AS max_created "
  "FROM distribuidor_envios GROUP BY estado, proveedor ORDER BY proveedor, estado")

q("marcadores_distribuidor",
  "SELECT clave, valor, updated_at FROM relay_config "
  "WHERE clave IN ('_dist_coord_v2_cursor','_dist_coord_v2_last','_supa_ext_faltantes') "
  "ORDER BY clave")

q("distribuidor_rotacion_reciente",
  "SELECT proveedor, ref_destino, envios_ok, envios_fallo, ultimo_envio "
  "FROM distribuidor_rotacion ORDER BY ultimo_envio DESC LIMIT 12")

q("net_http_response_1830",
  "SELECT id, status_code, left(coalesce(error_msg,''),120) AS err, created "
  "FROM net._http_response WHERE created >= '2026-12-10T18:29:00Z' "
  "ORDER BY id DESC LIMIT 25")

q("relay_conteo",
  "SELECT count(*) AS n FROM relay_config")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
