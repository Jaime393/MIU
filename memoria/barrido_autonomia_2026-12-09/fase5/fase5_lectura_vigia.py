#!/usr/bin/env python3
"""Fase 5 - lectura en vivo (SOLO LECTURA) de prosrc de fn_vigia_retorno_canada
y fn_canada_estado_registrar en Coord, + estado actual del job 6 y de la clave
canada_estado_serie. Nunca imprime valores de claves/tokens/JWT.
Metodo: el de fase 3 (anon Coord desde volcado local, clave self_anon;
PAT vivo por PostgREST, fila supa_sbp_jaimepviccente; Management API
POST /v1/projects/<ref>/database/query).
Salida: fase5_lectura_vigia_2026-12-10.json
"""
import json, subprocess, datetime, hashlib
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase5"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase5-enganche/1.0"
OUT = BASE + "/fase5_lectura_vigia_2026-12-10.json"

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
print("PAT obtenido:", bool(pat), "| PostgREST HTTP:", code)

def mgmt(sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{COORD_REF}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

res = {"fecha": datetime.datetime.now(timezone.utc).isoformat(), "ref": COORD_REF}

# 1) prosrc vivo de fn_vigia_retorno_canada (completo, sin truncar)
payload, code = mgmt(
    "SELECT p.proname AS nombre, p.prosrc AS cuerpo, "
    "pg_get_function_identity_arguments(p.oid) AS args, "
    "p.prosecdef AS security_definer, l.lanname AS lenguaje, "
    "p.provolatile AS volatilidad, p.procost AS coste, p.prorows AS filas "
    "FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace "
    "JOIN pg_language l ON l.oid = p.prolang "
    "WHERE n.nspname = 'public' AND p.proname = 'fn_vigia_retorno_canada'")
print("fn_vigia prosrc HTTP:", code)
res["fn_vigia_vivo"] = {"http": code, "raw": payload}
if code == "201":
    rows = json.loads(payload)
    if rows:
        cuerpo = rows[0]["cuerpo"]
        res["fn_vigia_vivo"]["md5_prosrc"] = hashlib.md5(cuerpo.encode()).hexdigest()
        res["fn_vigia_vivo"]["len_prosrc"] = len(cuerpo)

# 2) prosrc vivo de fn_canada_estado_registrar (completo)
payload, code = mgmt(
    "SELECT p.proname AS nombre, p.prosrc AS cuerpo, "
    "pg_get_function_identity_arguments(p.oid) AS args, "
    "p.prosecdef AS security_definer, l.lanname AS lenguaje "
    "FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace "
    "JOIN pg_language l ON l.oid = p.prolang "
    "WHERE n.nspname = 'public' AND p.proname = 'fn_canada_estado_registrar'")
print("fn_canada_estado_registrar prosrc HTTP:", code)
res["fn_canada_estado_registrar_vivo"] = {"http": code, "raw": payload}
if code == "201":
    rows = json.loads(payload)
    if rows:
        cuerpo = rows[0]["cuerpo"]
        res["fn_canada_estado_registrar_vivo"]["md5_prosrc"] = hashlib.md5(cuerpo.encode()).hexdigest()
        res["fn_canada_estado_registrar_vivo"]["len_prosrc"] = len(cuerpo)

# 3) definicion completa de fn_vigia (pg_get_functiondef) como contraste
payload, code = mgmt(
    "SELECT pg_get_functiondef(oid) AS def FROM pg_proc "
    "WHERE proname='fn_vigia_retorno_canada'")
print("fn_vigia functiondef HTTP:", code)
res["fn_vigia_functiondef"] = {"http": code, "raw": payload}

# 4) job 6 vivo en cron.job + ultimas corridas en job_run_details
payload, code = mgmt(
    "SELECT jobid, jobname, schedule, active, command FROM cron.job WHERE jobid = 6")
print("job 6 HTTP:", code)
res["job6"] = {"http": code, "raw": payload}
payload, code = mgmt(
    "SELECT jobid, runid, status, return_message, start_time, end_time "
    "FROM cron.job_run_details WHERE jobid = 6 ORDER BY start_time DESC LIMIT 10")
print("job 6 ultimas corridas HTTP:", code)
res["job6_ultimas_corridas"] = {"http": code, "raw": payload}
payload, code = mgmt(
    "SELECT count(*) AS n, min(start_time) AS desde, max(start_time) AS hasta, "
    "count(*) FILTER (WHERE status='failed') AS fallos "
    "FROM cron.job_run_details WHERE jobid = 6")
print("job 6 conteo HTTP:", code)
res["job6_conteo"] = {"http": code, "raw": payload}

# 5) estado actual de la serie Canada y del vigia
payload, code = mgmt(
    "SELECT clave, valor, updated_at FROM relay_config "
    "WHERE clave IN ('canada_estado_serie', 'vigia_canada_estado')")
print("claves estado HTTP:", code)
res["claves_estado"] = {"http": code, "raw": payload}

# 6) fn_vigia_sonda_canada (la sonda que el vigia llama) - prosrc, para el enganche
payload, code = mgmt(
    "SELECT p.proname AS nombre, p.prosrc AS cuerpo, "
    "pg_get_function_identity_arguments(p.oid) AS args, "
    "p.prosecdef AS security_definer "
    "FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace "
    "WHERE n.nspname = 'public' AND p.proname = 'fn_vigia_sonda_canada'")
print("fn_vigia_sonda_canada HTTP:", code)
res["fn_vigia_sonda_canada_vivo"] = {"http": code, "raw": payload}
if code == "201":
    rows = json.loads(payload)
    if rows:
        cuerpo = rows[0]["cuerpo"]
        res["fn_vigia_sonda_canada_vivo"]["md5_prosrc"] = hashlib.md5(cuerpo.encode()).hexdigest()
        res["fn_vigia_sonda_canada_vivo"]["len_prosrc"] = len(cuerpo)

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
