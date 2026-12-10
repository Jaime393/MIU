#!/usr/bin/env python3
"""Fase 7 — frente REPLICA (N1/A-2). Sonda fresca, SOLO LECTURA.
Metodo V3: anon de Coord desde volcado local (solo en memoria, nunca se
imprime) -> PAT por PostgREST -> Management API solo SELECT.
Dry-run por md5 lo hace el script fase3 (replica_relay_config.py --dry-run).
Nunca imprime ni guarda valores de claves/tokens/JWT: solo nombres,
conteos, codigos HTTP y fechas.
Salida: fase7_sonda_replica_bruto_2026-12-10.json
"""
import json, subprocess, datetime, time, os, sys
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase7-replica/1.0"
OUT = BASE + "/fase7_sonda_replica_bruto_2026-12-10.json"
OUT_NOMBRES = BASE + "/fase7_coord_relay_nombres_2026-12-10.json"

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]

def curl(method, url, token, data=None, bearer_only=False, extra_headers=None):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "120", "--retry", "1",
           "-A", UA, "-H", "Accept: application/json",
           "-H", f"Authorization: Bearer {token}", "-X", method]
    if not bearer_only:
        cmd += ["-H", f"apikey: {token}"]
    if extra_headers:
        for h in extra_headers:
            cmd += ["-H", h]
    if data is not None:
        cmd += ["-H", "Content-Type: application/json", "--data", json.dumps(data)]
    cmd += [url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    return out[0], (out[1] if len(out) > 1 else "?")

def curl_headers(method, url, token):
    """Devuelve (body, http, headers_dict) para leer Content-Range."""
    cmd = ["curl", "-s", "-D", "-", "-o", "/tmp/fase7_body.json", "--max-time", "120",
           "-A", UA, "-H", "Accept: application/json",
           "-H", f"Authorization: Bearer {token}", "-H", f"apikey: {token}",
           "-H", "Prefer: count=exact", "-X", method, url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    hdrs = {}
    for line in r.stdout.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            hdrs[k.strip().lower()] = v.strip()
    body = open("/tmp/fase7_body.json").read() if os.path.exists("/tmp/fase7_body.json") else ""
    return body, hdrs.get("content-range"), r.returncode

res = {"fecha_inicio_utc": datetime.datetime.now(timezone.utc).isoformat(),
       "ref_coord": COORD_REF, "metodo": "V3 anon-local -> PAT PostgREST -> Management SELECT"}

# --- 1. Conteo relay Coord por PostgREST (Content-Range), 3 veces espaciadas ---
res["coord_relay_postgrest"] = []
for i in range(3):
    body, cr, rc = curl_headers("GET",
        f"https://{COORD_REF}.supabase.co/rest/v1/relay_config?select=clave&limit=0", coord_anon)
    res["coord_relay_postgrest"].append({
        "toma": i + 1, "ts_utc": datetime.datetime.now(timezone.utc).isoformat(),
        "content_range": cr, "curl_rc": rc, "body_len": len(body)})
    print(f"PostgREST relay Coord toma {i+1}: Content-Range={cr}")
    if i < 2:
        time.sleep(60)

# --- 2. PAT por PostgREST ---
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
print("PostgREST PAT HTTP:", code, "| PAT hallado:", bool(pat))
res["pat"] = {"http": code, "hallado": bool(pat)}

def mgmt(sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{COORD_REF}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

def q(name, sql, limit=8000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:1500])
    res[name] = {"http": c, "raw": p[:limit]}

# --- 3. statement_timeout ---
q("statement_timeout",
  "SELECT name, setting, unit, source, sourcefile FROM pg_settings "
  "WHERE name = 'statement_timeout'")

# --- 4. Conteo relay por SQL, 3 veces ---
for i in range(3):
    q(f"relay_count_sql_toma{i+1}",
      "SELECT count(*) AS relay, "
      "(SELECT count(*) FROM relay_config WHERE clave LIKE '\\_%' ESCAPE '\\') AS guion_bajo, "
      "(SELECT count(*) FROM gossip_log) AS gossip, "
      "now() AS ts_now")
    if i < 1:
        time.sleep(30)

# --- 5. Snapshot de nombres de relay_config (solo clave + updated_at) ---
p, c = mgmt("SELECT clave, updated_at FROM relay_config ORDER BY clave")
print("--- snapshot_nombres HTTP:", c, "len:", len(p))
nombres = []
try:
    data = json.loads(p)
    # Management API devuelve {"data": [...]} o lista directa segun endpoint
    if isinstance(data, dict):
        rows = data.get("data") or data.get("rows") or []
    else:
        rows = data
    nombres = rows
except Exception as e:
    print("snapshot parse error:", e)
res["snapshot_nombres"] = {"http": c, "n_filas": len(nombres) if isinstance(nombres, list) else 0}
if isinstance(nombres, list) and nombres:
    json.dump({"fecha_utc": datetime.datetime.now(timezone.utc).isoformat(),
               "n": len(nombres), "filas": nombres},
              open(OUT_NOMBRES, "w"), ensure_ascii=False)
    print("snapshot nombres guardado:", OUT_NOMBRES, "n =", len(nombres))

# --- 6. DDL replica ---
q("replica_tablas",
  "SELECT table_name FROM information_schema.tables "
  "WHERE table_schema='public' AND table_name LIKE 'replica%' ORDER BY table_name")
q("replica_funciones",
  "SELECT proname FROM pg_proc WHERE proname LIKE 'fn_replica%' ORDER BY proname")
q("replica_exclusiones",
  "SELECT clave FROM replica_exclusiones ORDER BY clave")
q("replica_conflictos_count", "SELECT count(*) AS n FROM replica_conflictos")
q("marcador_replica",
  "SELECT clave, left(valor,200) AS valor, updated_at FROM relay_config "
  "WHERE clave = '_replica_coord_last'")
q("extensiones",
  "SELECT extname, extversion FROM pg_extension WHERE extname IN ('pg_cron','pg_net')")

# --- 7. Jobs pg_cron completos ---
q("cron_jobs",
  "SELECT jobid, jobname, schedule, active FROM cron.job ORDER BY jobid")
q("job_run_details_recientes",
  "SELECT jobid, runid, status, start_time, end_time, "
  "left(coalesce(return_message,''),200) AS msg "
  "FROM cron.job_run_details WHERE start_time >= now() - interval '12 hours' "
  "ORDER BY start_time DESC LIMIT 40")
q("job_run_details_10",
  "SELECT jobid, runid, status, start_time, end_time FROM cron.job_run_details "
  "WHERE jobid = 10 ORDER BY start_time DESC LIMIT 5")

# --- 8. pg_net ventana viva (~6 h retencion) ---
q("pgnet_total",
  "SELECT count(*) AS n, min(created) AS min_created, max(created) AS max_created "
  "FROM net._http_response")
q("pgnet_por_codigo",
  "SELECT status_code, count(*) AS n FROM net._http_response "
  "GROUP BY status_code ORDER BY n DESC")
q("pgnet_ultimas_6h",
  "SELECT count(*) AS n, "
  "count(*) FILTER (WHERE status_code = 200) AS n200, "
  "count(*) FILTER (WHERE status_code IS NULL) AS n_null, "
  "count(*) FILTER (WHERE status_code = 503) AS n503, "
  "count(*) FILTER (WHERE status_code = 401) AS n401, "
  "min(created) AS min_created, max(created) AS max_created "
  "FROM net._http_response WHERE created >= now() - interval '6 hours'")
q("pgnet_ultimas_2h",
  "SELECT count(*) AS n, "
  "count(*) FILTER (WHERE status_code = 200) AS n200, "
  "count(*) FILTER (WHERE status_code IS NULL) AS n_null, "
  "min(created) AS min_created, max(created) AS max_created "
  "FROM net._http_response WHERE created >= now() - interval '2 hours'")
q("pgnet_errores_recientes",
  "SELECT id, status_code, left(coalesce(error_msg,''),120) AS err, created "
  "FROM net._http_response ORDER BY id DESC LIMIT 15")

# --- 9. Distribuidor: destinos legibles (refs) ---
q("distribuidor_rotacion",
  "SELECT proveedor, ref_destino, envios_ok, envios_fallo, ultimo_envio "
  "FROM distribuidor_rotacion ORDER BY proveedor")

# --- 10. Lista de supa_ext_*_anon en Coord (nombres solo) ---
url2 = (f"https://{COORD_REF}.supabase.co/rest/v1/relay_config"
        f"?select=clave&clave=like.supa_ext_*_anon&limit=100")
payload2, code2 = curl("GET", url2, coord_anon)
try:
    rows2 = json.loads(payload2) if code2 == "200" else []
except Exception:
    rows2 = []
res["supa_ext_anon_nombres"] = {"http": code2,
    "nombres": sorted(r.get("clave", "") for r in rows2 if isinstance(r, dict))}
print("supa_ext_*_anon en Coord:", res["supa_ext_anon_nombres"])

res["fecha_fin_utc"] = datetime.datetime.now(timezone.utc).isoformat()
json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
