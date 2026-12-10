#!/usr/bin/env python3
"""Fase 8 frente 2 - preparacion A-12 / C-5 / duplicados / D-2. SOLO LECTURA.
Re-mide en fresco (2026-12-10 ~18:00Z): disco Canada, ritmo de ingesta,
duplicados del corpus, 44 variantes D-2 por NOMBRE, estado del vigia (job 6)
y del job 2, funciones fn_corpus_poda / fn_reporte_canada / vigia.
Higiene: NUNCA se selecciona `valor` de relay_config en Canada salvo
conteos por patron de nombre; NUNCA se vuelca `command` de cron.job
(solo booleanos LIKE); NUNCA se vuelcan pregunta/respuesta del corpus
(solo conteos de grupos). Salida JSON con bruto sanitizable.
"""
import json, subprocess, datetime, hashlib
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8"
COORD_REF = "fepyzxwyneervidlybvi"
CANADA_REF = "fxmupxpwzzxnjcscpyuw"
UA = "Hebra-MIU-fase8-frente2/1.0"
OUT = BASE + "/fase8_sonda_canada_vigia_2026-12-10.json"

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

res = {"fecha_inicio": datetime.datetime.now(timezone.utc).isoformat(),
       "coord_ref": COORD_REF, "canada_ref": CANADA_REF}

# --- 0. Credenciales (solo forma, nunca valor) ---
code, rows = get_clave_coord("supa_sbp_dereckcito")
pat_canada = first_str_value(rows, "sbp_")
print("PAT Canada HTTP:", code, "| forma sbp_:", bool(pat_canada))
res["pat_canada"] = {"http": code, "forma_sbp": bool(pat_canada)}
code, rows = get_clave_coord("supa_sbp_jaimepviccente")
pat_coord = first_str_value(rows, "sbp_")
print("PAT Coord HTTP:", code, "| forma sbp_:", bool(pat_coord))
res["pat_coord"] = {"http": code, "forma_sbp": bool(pat_coord)}

def mgmt(ref, pat, sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{ref}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

def q(ref, pat, key, sql):
    p, c = mgmt(ref, pat, sql)
    print(key, "HTTP:", c)
    res[key] = {"http": c, "raw": p}
    return p, c

CAN = (CANADA_REF, pat_canada)
COO = (COORD_REF, pat_coord)

# --- 1. CANADA: disco ---
q(*CAN, "canada_db_size",
  "SELECT pg_database_size(current_database()) AS bytes")
q(*CAN, "canada_wal",
  "SELECT count(*) AS n_archivos, coalesce(sum(size),0) AS bytes FROM pg_ls_waldir()")
q(*CAN, "canada_tabla_sizes",
  "SELECT relname AS tabla, pg_total_relation_size(oid) AS bytes "
  "FROM pg_class WHERE relname IN ('corpus_busqueda','gossip_log','relay_config') "
  "AND relkind = 'r' ORDER BY bytes DESC")

# --- 2. CANADA: corpus, conteos y ritmo ---
q(*CAN, "canada_corpus_conteo",
  "SELECT count(*) AS n, max(ts) AS max_ts, min(ts) AS min_ts FROM corpus_busqueda")
q(*CAN, "canada_corpus_tras_retorno",
  "SELECT count(*) AS n FROM corpus_busqueda WHERE ts > '2026-12-10 09:15:00+00'")
q(*CAN, "canada_corpus_desde_fase7",
  "SELECT count(*) AS n FROM corpus_busqueda WHERE ts > '2026-12-10 15:37:00+00'")
q(*CAN, "canada_corpus_por_hora",
  "SELECT date_trunc('hour', ts) AS hora, count(*) AS n FROM corpus_busqueda "
  "WHERE ts > '2026-12-10 09:15:00+00' GROUP BY 1 ORDER BY 1")
q(*CAN, "canada_corpus_ultimas_ts",
  "SELECT ts FROM corpus_busqueda ORDER BY ts DESC LIMIT 5")

# --- 3. CANADA: duplicados (solo conteos; nunca pregunta/respuesta) ---
q(*CAN, "canada_dup_grupos",
  "SELECT count(*) AS grupos, coalesce(sum(c-1),0) AS exceso, "
  "coalesce(max(c),0) AS max_repeticiones, "
  "coalesce(sum(CASE WHEN c>=10 THEN 1 ELSE 0 END),0) AS grupos_ge10 "
  "FROM (SELECT pregunta, respuesta, count(*) AS c FROM corpus_busqueda "
  "GROUP BY pregunta, respuesta HAVING count(*)>1) s")
q(*CAN, "canada_dup_post_retorno",
  "SELECT count(*) AS grupos, coalesce(sum(c-1),0) AS exceso "
  "FROM (SELECT pregunta, respuesta, count(*) AS c FROM corpus_busqueda "
  "WHERE ts > '2026-12-10 09:15:00+00' GROUP BY pregunta, respuesta HAVING count(*)>1) s")
q(*CAN, "canada_dup_fase7_ventana",
  "SELECT count(*) AS grupos, coalesce(sum(c-1),0) AS exceso "
  "FROM (SELECT pregunta, respuesta, count(*) AS c FROM corpus_busqueda "
  "WHERE ts <= '2026-12-10 15:37:00+00' GROUP BY pregunta, respuesta HAVING count(*)>1) s")

# --- 4. CANADA: relay / gossip ---
q(*CAN, "canada_relay_conteo", "SELECT count(*) AS n FROM relay_config")
q(*CAN, "canada_gossip_conteo",
  "SELECT count(*) AS n, max(id) AS max_id, max(ts) AS max_ts FROM gossip_log")
q(*CAN, "canada_gossip_tras_retorno",
  "SELECT count(*) AS n FROM gossip_log WHERE ts > '2026-12-10 09:15:00+00'")
q(*CAN, "canada_gossip_heartbeat_post",
  "SELECT count(*) AS n FROM gossip_log WHERE tipo='heartbeat_sustrato' "
  "AND ts > '2026-12-10 09:15:00+00'")
q(*CAN, "canada_gossip_poda_deshab",
  "SELECT count(*) AS n FROM gossip_log WHERE tipo='fn_corpus_poda_deshabilitada'")
q(*CAN, "canada_hipotesis",
  "SELECT count(*) AS n, max(ts) AS max_ts FROM hipotesis_activa")
q(*CAN, "canada_hipotesis_post",
  "SELECT count(*) AS n FROM hipotesis_activa WHERE ts > '2026-12-10 09:15:00+00'")

# --- 5. CANADA: fn_corpus_poda sigue no-op ---
p, c = mgmt(CANADA_REF, pat_canada,
  "SELECT prosrc, prosecdef FROM pg_proc WHERE proname='fn_corpus_poda' "
  "AND pronamespace='public'::regnamespace")
print("canada_fn_corpus_poda HTTP:", c)
d = {"http": c}
if c == "201":
    try:
        rr = json.loads(p)
        if rr:
            cuerpo = rr[0]["prosrc"]
            d["md5_prosrc"] = hashlib.md5(cuerpo.encode()).hexdigest()
            d["len_prosrc"] = len(cuerpo)
            d["tiene_NEUTRALIZADA"] = "NEUTRALIZADA_2026-12-08" in cuerpo
            d["tiene_DELETE_FROM"] = "DELETE FROM" in cuerpo.upper()
            d["security_definer"] = rr[0].get("prosecdef")
    except Exception as e:
        d["parse_error"] = str(e)
res["canada_fn_corpus_poda"] = d

# --- 6. CANADA: jobs de ingesta/poda (sin volcar command: solo booleanos) ---
q(*CAN, "canada_jobs_conteo",
  "SELECT count(*) AS n, count(*) FILTER (WHERE active) AS activos FROM cron.job")
q(*CAN, "canada_jobs_ingesta",
  "SELECT jobid, jobname, schedule, active, "
  "command LIKE '%fn_corpus_poda%' AS llama_fn_poda, "
  "command LIKE '%corpus_busqueda%' AS menciona_corpus, "
  "command LIKE '%hipotesis_activa%' AS menciona_hipotesis, "
  "length(command) AS len_command "
  "FROM cron.job WHERE jobid IN (208,229,231,264) ORDER BY jobid")
for jid in (208, 229, 231, 264):
    q(*CAN, f"canada_job{jid}_corridas",
      f"SELECT jobid, runid, status, left(return_message,120) AS return_message, "
      f"start_time, end_time FROM cron.job_run_details WHERE jobid={jid} "
      f"ORDER BY start_time DESC LIMIT 3")
    q(*CAN, f"canada_job{jid}_conteo",
      f"SELECT count(*) AS n, count(*) FILTER (WHERE status='failed') AS fallos, "
      f"max(start_time) AS ultima FROM cron.job_run_details WHERE jobid={jid}")
q(*CAN, "canada_jobs_hipotesis",
  "SELECT jobid, jobname, schedule, active FROM cron.job "
  "WHERE command LIKE '%hipotesis_activa%' ORDER BY jobid")
q(*CAN, "canada_corridas_recientes",
  "SELECT jobid, runid, status, start_time FROM cron.job_run_details "
  "ORDER BY start_time DESC LIMIT 10")

# --- 7. CANADA: D-2 por NOMBRE (nunca valor) ---
for key, pat in [
    ("d2_tavily", "tavily_api_key\\_%"),
    ("d2_activepieces", "activepieces_api_key\\_%"),
    ("d2_ably", "ably_api_key\\_%"),
    ("d2_pusher_app", "pusher_app\\_%"),
    ("d2_pusher_key", "pusher_key\\_%"),
    ("d2_pusher_secret", "pusher_secret\\_%"),
]:
    q(*CAN, f"canada_{key}",
      f"SELECT clave, ts FROM relay_config WHERE clave LIKE '{pat}' ORDER BY clave")
    q(*CAN, f"canada_{key}_conteo",
      f"SELECT count(*) AS n FROM relay_config WHERE clave LIKE '{pat}'")
q(*CAN, "canada_d2_genericos",
  "SELECT clave FROM relay_config WHERE clave IN "
  "('tavily_api_key','activepieces_api_key','ably_api_key',"
  "'pusher_app_id','pusher_key','pusher_secret')")
q(*CAN, "canada_d2_total_patrones",
  "SELECT count(*) AS n FROM relay_config WHERE clave LIKE 'tavily_api_key\\_%' "
  "OR clave LIKE 'activepieces_api_key\\_%' OR clave LIKE 'ably_api_key\\_%' "
  "OR clave LIKE 'pusher_app\\_%'")

# --- 8. COORD: vigia (job 6), job 2, funciones ---
q(*COO, "coord_vigia_estado",
  "SELECT clave, valor, updated_at FROM relay_config "
  "WHERE clave IN ('vigia_canada_estado','canada_estado_serie')")
q(*COO, "coord_job6",
  "SELECT jobid, jobname, schedule, active, "
  "command LIKE '%vigia%' AS menciona_vigia, length(command) AS len_command "
  "FROM cron.job WHERE jobid=6")
q(*COO, "coord_job6_corridas",
  "SELECT jobid, runid, status, left(return_message,200) AS return_message, "
  "start_time, end_time FROM cron.job_run_details WHERE jobid=6 "
  "ORDER BY start_time DESC LIMIT 5")
q(*COO, "coord_job6_conteo",
  "SELECT count(*) AS n, count(*) FILTER (WHERE status='failed') AS fallos, "
  "max(start_time) AS ultima FROM cron.job_run_details WHERE jobid=6")
q(*COO, "coord_job2",
  "SELECT jobid, jobname, schedule, active, "
  "command LIKE '%fn_reporte_canada%' AS llama_fn_reporte, length(command) AS len_command "
  "FROM cron.job WHERE jobid=2")
q(*COO, "coord_job2_corridas",
  "SELECT jobid, runid, status, left(return_message,200) AS return_message, "
  "start_time, end_time FROM cron.job_run_details WHERE jobid=2 "
  "ORDER BY start_time DESC LIMIT 5")
q(*COO, "coord_job2_conteo",
  "SELECT count(*) AS n, count(*) FILTER (WHERE status='failed') AS fallos, "
  "max(start_time) AS ultima FROM cron.job_run_details WHERE jobid=2")
q(*COO, "coord_fn_reporte",
  "SELECT proname, length(prosrc) AS len_prosrc, "
  "md5(prosrc) AS md5_prosrc, "
  "prosrc LIKE '%_http_response%' AS menciona_http_response, "
  "prosrc LIKE '%status_code%' AS menciona_status_code, "
  "prosrc LIKE '%http_post%' AS menciona_http_post, "
  "prosrc LIKE '%http_get%' AS menciona_http_get "
  "FROM pg_proc WHERE proname='fn_reporte_canada' "
  "AND pronamespace='public'::regnamespace")
q(*COO, "coord_fn_vigia",
  "SELECT proname, length(prosrc) AS len_prosrc, md5(prosrc) AS md5_prosrc, "
  "prosrc LIKE '%neutralizada%' AS menciona_neutralizada, "
  "prosrc LIKE '%_http_response%' AS menciona_http_response "
  "FROM pg_proc WHERE proname LIKE '%vigia%' AND pronamespace='public'::regnamespace")
q(*COO, "coord_fn_canada_estado_registrar",
  "SELECT proname, length(prosrc) AS len_prosrc, md5(prosrc) AS md5_prosrc "
  "FROM pg_proc WHERE proname='fn_canada_estado_registrar' "
  "AND pronamespace='public'::regnamespace")
q(*COO, "coord_gossip_vigia",
  "SELECT id, origen, tipo, ts FROM gossip_log "
  "WHERE origen='vigia-retorno-canada' ORDER BY ts DESC LIMIT 5")
q(*COO, "coord_gossip_conteo",
  "SELECT count(*) AS n, max(id) AS max_id, max(ts) AS max_ts FROM gossip_log")
q(*COO, "coord_relay_conteo", "SELECT count(*) AS n FROM relay_config")

# --- 9. COORD: D-2 por NOMBRE (¿existe copia accesible en Coord?) ---
for key, pat in [
    ("coord_d2_tavily", "tavily_api_key\\_%"),
    ("coord_d2_activepieces", "activepieces_api_key\\_%"),
    ("coord_d2_ably", "ably_api_key\\_%"),
    ("coord_d2_pusher_app", "pusher_app\\_%"),
]:
    p, c = curl("GET",
      f"https://{COORD_REF}.supabase.co/rest/v1/relay_config?select=clave,ts&clave=like.{pat}&limit=50",
      coord_anon)
    print(f"coord_{key} HTTP:", c)
    try:
        rows = json.loads(p) if c == "200" else []
    except Exception:
        rows = []
    res[f"coord_{key}"] = {"http": c, "nombres": [r.get("clave") for r in rows],
                           "n": len(rows)}
p, c = curl("GET",
  f"https://{COORD_REF}.supabase.co/rest/v1/relay_config?select=clave&clave=in.(tavily_api_key,activepieces_api_key,ably_api_key,pusher_app_id,pusher_key,pusher_secret)",
  coord_anon)
print("coord_d2_genericos HTTP:", c)
res["coord_d2_genericos"] = {"http": c, "raw": p[:500]}

res["fecha_fin"] = datetime.datetime.now(timezone.utc).isoformat()
json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
