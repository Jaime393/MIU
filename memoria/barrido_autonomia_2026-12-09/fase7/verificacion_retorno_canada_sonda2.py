#!/usr/bin/env python3
"""Fase 7 - verificacion retorno Canada, segunda sonda (SOLO LECTURA).
Complementa verificacion_retorno_canada.py: definiciones jobs 264/231,
WAL, relay_config Canada (columnas + 6 secretos D-2 por NOMBRE),
histograma corpus post-retorno, hueco gossip en la ventana de caida,
fn_corpus_sync_v2 en Coord (¿escribe a Canada?), job 5 y job 2 de Coord.
Nunca imprime valores de claves/tokens/JWT.
Salida: verificacion_retorno_canada_bruto2_2026-12-10.json
"""
import json, subprocess, datetime, hashlib
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
CANADA_REF = "fxmupxpwzzxnjcscpyuw"
UA = "Hebra-MIU-fase7-retorno-canada/1.0"
OUT = BASE + "/verificacion_retorno_canada_bruto2_2026-12-10.json"

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]

def curl(method, url, token, data=None, bearer_only=False):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "90", "--retry", "2",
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

def get_clave_coord(nombre):
    url = (f"https://{COORD_REF}.supabase.co/rest/v1/relay_config"
           f"?select=clave,valor&clave=eq.{nombre}")
    payload, code = curl("GET", url, coord_anon)
    try:
        rows = json.loads(payload) if code == "200" else []
    except Exception:
        rows = []
    return code, rows

def first_str_value(rows, prefix=None):
    for r in rows:
        v = r.get("valor")
        if isinstance(v, str) and (prefix is None or v.startswith(prefix)):
            return v
        try:
            p = json.loads(v)
            if isinstance(p, list) and p:
                return str(p[0])
        except Exception:
            pass
    return None

res = {"fecha_inicio": datetime.datetime.now(timezone.utc).isoformat()}
_, rows = get_clave_coord("supa_sbp_jaimepviccente")
pat_coord = first_str_value(rows, "sbp_")
_, rows = get_clave_coord("supa_sbp_dereckcito")
pat_canada = first_str_value(rows, "sbp_")
print("PATs:", bool(pat_coord), bool(pat_canada))

def mgmt(ref, pat, sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{ref}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

def run(ref, pat, key, sql):
    p, c = mgmt(ref, pat, sql)
    print(key, "HTTP:", c)
    res[key] = {"http": c, "raw": p}

# --- Canada: jobs 264/231 definiciones + censo de jobs ---
run(CANADA_REF, pat_canada, "canada_jobs_264_231_def",
    "SELECT jobid, jobname, schedule, active, command FROM cron.job "
    "WHERE jobid IN (264, 231)")
run(CANADA_REF, pat_canada, "canada_jobs_censo",
    "SELECT count(*) AS n, count(*) FILTER (WHERE active) AS activos FROM cron.job")
run(CANADA_REF, pat_canada, "canada_jobs_lista_nombres",
    "SELECT jobid, jobname, schedule, active FROM cron.job ORDER BY jobid")
# --- Canada: WAL (intento; puede fallar por permiso) ---
run(CANADA_REF, pat_canada, "canada_wal",
    "SELECT count(*) AS n_archivos, sum(size) AS bytes_wal FROM pg_ls_waldir()")
# --- Canada: relay_config columnas + max marca temporal + 6 secretos D-2 (solo NOMBRE) ---
run(CANADA_REF, pat_canada, "canada_relay_columnas",
    "SELECT column_name, data_type FROM information_schema.columns "
    "WHERE table_schema='public' AND table_name='relay_config' ORDER BY ordinal_position")
run(CANADA_REF, pat_canada, "canada_relay_max_ts",
    "SELECT max(ts) AS max_ts, max(updated_at) AS max_updated_at FROM relay_config")
run(CANADA_REF, pat_canada, "canada_secretos_d2_nombres",
    "SELECT clave FROM relay_config WHERE clave IN "
    "('tavily_api_key','activepieces_api_key','ably_api_key',"
    "'pusher_app_id','pusher_key','pusher_secret') ORDER BY clave")
# variantes de nombre por si viven con otro nombre (solo conteo por patron, sin valores)
run(CANADA_REF, pat_canada, "canada_secretos_d2_patrones",
    "SELECT clave FROM relay_config WHERE clave ILIKE '%tavily%' OR clave ILIKE '%activepieces%' "
    "OR clave ILIKE '%ably%' OR clave ILIKE '%pusher%' ORDER BY clave")
# --- Canada: corpus post-retorno por fuente y por hora ---
run(CANADA_REF, pat_canada, "canada_corpus_postretorno_fuente",
    "SELECT fuente, count(*) AS n, min(ts) AS min_ts, max(ts) AS max_ts "
    "FROM corpus_busqueda WHERE ts > '2026-12-10 09:15:00+00' GROUP BY fuente ORDER BY n DESC")
run(CANADA_REF, pat_canada, "canada_corpus_postretorno_hora",
    "SELECT date_trunc('hour', ts) AS hora, count(*) AS n "
    "FROM corpus_busqueda WHERE ts > '2026-12-10 09:15:00+00' "
    "GROUP BY hora ORDER BY hora")
run(CANADA_REF, pat_canada, "canada_corpus_entre_e1_y_caida",
    "SELECT count(*) AS n, min(ts) AS min_ts, max(ts) AS max_ts FROM corpus_busqueda "
    "WHERE ts > '2026-12-07 03:55:00+00' AND ts <= '2026-12-07 19:12:00+00'")
# --- Canada: gossip en la ventana de caida (deberia ser 0) y tras el retorno ---
run(CANADA_REF, pat_canada, "canada_gossip_ventana_caida",
    "SELECT count(*) AS n FROM gossip_log "
    "WHERE ts > '2026-12-07 19:12:00+00' AND ts <= '2026-12-10 09:15:00+00'")
run(CANADA_REF, pat_canada, "canada_gossip_tras_retorno",
    "SELECT count(*) AS n, min(ts) AS min_ts, max(ts) AS max_ts FROM gossip_log "
    "WHERE ts > '2026-12-10 09:15:00+00'")
run(CANADA_REF, pat_canada, "canada_gossip_antes_caida",
    "SELECT count(*) AS n, max(id) AS max_id, max(ts) AS max_ts FROM gossip_log "
    "WHERE ts <= '2026-12-07 19:12:00+00'")
run(CANADA_REF, pat_canada, "canada_gossip_tipos_tras_retorno",
    "SELECT tipo, count(*) AS n FROM gossip_log "
    "WHERE ts > '2026-12-10 09:15:00+00' GROUP BY tipo ORDER BY n DESC LIMIT 12")
# --- Coord: fn_corpus_sync_v2 (job 12) y fn_corpus_push (job 5): ¿tocan Canada? ---
for fn, key in [("fn_corpus_sync_v2", "coord_fn_corpus_sync_v2"),
                ("fn_corpus_push", "coord_fn_corpus_push"),
                ("fn_reporte_canada", "coord_fn_reporte_canada")]:
    p, c = mgmt(COORD_REF, pat_coord,
                "SELECT p.proname AS nombre, p.prosrc AS cuerpo "
                "FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace "
                f"WHERE n.nspname = 'public' AND p.proname = '{fn}'")
    print(key, "HTTP:", c)
    d = {"http": c, "raw": p}
    if c == "201":
        try:
            rr = json.loads(p)
            if rr:
                cuerpo = rr[0]["cuerpo"]
                d["md5_prosrc"] = hashlib.md5(cuerpo.encode()).hexdigest()
                d["len_prosrc"] = len(cuerpo)
                d["menciona_canada_ref"] = CANADA_REF in cuerpo
                d["menciona_fxmupxpwzzxnjcscpyuw"] = "fxmupxpwzzxnjcscpyuw" in cuerpo
                d["menciona_corpus_busqueda"] = "corpus_busqueda" in cuerpo
                d["menciona_panteon_sync"] = "panteon_sync" in cuerpo
        except Exception as e:
            d["parse_error"] = str(e)
    res[key] = d
# jobs 5 y 2 de Coord: ultimas corridas
for jid, key in [(5, "coord_job5_corridas"), (2, "coord_job2_corridas")]:
    run(COORD_REF, pat_coord, key,
        f"SELECT jobid, runid, status, return_message, start_time, end_time "
        f"FROM cron.job_run_details WHERE jobid = {jid} ORDER BY start_time DESC LIMIT 3")

res["fecha_fin"] = datetime.datetime.now(timezone.utc).isoformat()
json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
