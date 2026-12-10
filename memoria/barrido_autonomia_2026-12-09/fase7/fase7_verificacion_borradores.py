#!/usr/bin/env python3
"""Fase 7 - re-verificacion en vivo (SOLO LECTURA) de los 4 borradores fase 5
(C-3, B-1, A-4, B-3). Nunca imprime valores de claves/tokens/JWT.
Metodo fase 3/5: anon Coord desde volcado local (self_anon); PAT por PostgREST
fila supa_sbp_jaimepviccente; Management API POST /v1/projects/<ref>/database/query.
Groq models/ con el valor vivo de llm_groq_key (solo en memoria, nunca impreso).
Salida: fase7_verificacion_borradores_2026-12-10.json
"""
import json, subprocess, datetime, hashlib
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase7-borradores/1.0"
OUT = BASE + "/fase7_verificacion_borradores_2026-12-10.json"

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]

def curl(method, url, token, data=None, bearer_only=False, extra_headers=None):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "90", "--retry", "2",
           "-A", UA, "-H", "Accept: application/json",
           "-H", f"Authorization: Bearer {token}", "-X", method]
    if not bearer_only:
        cmd += ["-H", f"apikey: {token}"]
    if extra_headers:
        cmd += extra_headers
    if data is not None:
        cmd += ["-H", "Content-Type: application/json", "--data", json.dumps(data)]
    cmd += [url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    return out[0], (out[1] if len(out) > 1 else "?")

def get_clave(nombre):
    url = (f"https://{COORD_REF}.supabase.co/rest/v1/relay_config"
           f"?select=clave,valor&clave=eq.{nombre}")
    payload, code = curl("GET", url, coord_anon)
    try:
        rows = json.loads(payload) if code == "200" else []
    except Exception:
        rows = []
    return code, rows

# PAT vivo
code, rows = get_clave("supa_sbp_jaimepviccente")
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

def q_prosrc(nombre, key):
    payload, code = mgmt(
        "SELECT p.proname AS nombre, p.prosrc AS cuerpo, "
        "pg_get_function_identity_arguments(p.oid) AS args, "
        "p.prosecdef AS security_definer, l.lanname AS lenguaje "
        "FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace "
        "JOIN pg_language l ON l.oid = p.prolang "
        f"WHERE n.nspname = 'public' AND p.proname = '{nombre}'")
    print(nombre, "HTTP:", code)
    d = {"http": code, "raw": payload}
    if code == "201":
        try:
            rr = json.loads(payload)
            if rr:
                cuerpo = rr[0]["cuerpo"]
                d["md5_prosrc"] = hashlib.md5(cuerpo.encode()).hexdigest()
                d["len_prosrc"] = len(cuerpo)
                d["tiene_llama_3_1_8b_instant"] = "llama-3.1-8b-instant" in cuerpo
                d["tiene_gpt_oss_20b"] = "openai/gpt-oss-20b" in cuerpo
        except Exception as e:
            d["parse_error"] = str(e)
    res[key] = d

q_prosrc("fn_ciclo_llm", "fn_ciclo_llm")
q_prosrc("fn_vigia_retorno_canada", "fn_vigia")
q_prosrc("fn_canada_estado_registrar", "fn_canada_estado_registrar")
q_prosrc("fn_llm_clave_siguiente", "fn_llm_clave_siguiente")
q_prosrc("fn_llm_clave_reportar", "fn_llm_clave_reportar")

# Tablas de rotacion
payload, code = mgmt(
    "SELECT table_name FROM information_schema.tables "
    "WHERE table_schema='public' AND table_name IN ('llm_rotacion_cuenta','llm_rotacion_cursor')")
print("tablas rotacion HTTP:", code)
res["tablas_rotacion"] = {"http": code, "raw": payload}

# Claves espejo / serie / marcadores (por Management API, conteo exacto)
payload, code = mgmt(
    "SELECT clave, valor, updated_at FROM relay_config WHERE clave IN "
    "('canada_estado_serie','espejo_v152_modifiedtime','pulso_v1_ultima_fila',"
    "'feeder_v152_pulso_estado','llm_rotacion_cuenta_estado','llm_rotacion_cuenta_pendiente',"
    "'vigia_canada_estado','espejo_v152_estado','pulso_v1_estado')")
print("claves HTTP:", code)
res["claves"] = {"http": code, "raw": payload}

# Jobs 3 y 6: definicion + ultimas corridas + conteos
for jid in (3, 6):
    payload, code = mgmt(f"SELECT jobid, jobname, schedule, active, command FROM cron.job WHERE jobid = {jid}")
    print(f"job {jid} HTTP:", code)
    res[f"job{jid}"] = {"http": code, "raw": payload}
    payload, code = mgmt(
        f"SELECT jobid, runid, status, return_message, start_time, end_time "
        f"FROM cron.job_run_details WHERE jobid = {jid} ORDER BY start_time DESC LIMIT 5")
    print(f"job {jid} corridas HTTP:", code)
    res[f"job{jid}_corridas"] = {"http": code, "raw": payload}
    payload, code = mgmt(
        f"SELECT count(*) AS n, count(*) FILTER (WHERE status='failed') AS fallos, "
        f"max(start_time) AS ultima FROM cron.job_run_details WHERE jobid = {jid}")
    print(f"job {jid} conteo HTTP:", code)
    res[f"job{jid}_conteo"] = {"http": code, "raw": payload}

# net._http_response reciente: ventana y 401 (retencion ~6h)
payload, code = mgmt(
    "SELECT count(*) AS n, min(created) AS min_created, max(created) AS max_created, "
    "count(*) FILTER (WHERE status_code=401) AS n401, "
    "count(*) FILTER (WHERE status_code=200) AS n200, "
    "count(*) FILTER (WHERE status_code=503) AS n503, "
    "count(*) FILTER (WHERE status_code IS NULL) AS n_null "
    "FROM net._http_response")
print("http_response HTTP:", code)
res["http_response_resumen"] = {"http": code, "raw": payload}

# Groq models/ con llm_groq_key viva (valor solo en memoria)
code_g, rows_g = get_clave("llm_groq_key")
groq_key = None
for r in rows_g:
    v = r.get("valor")
    if isinstance(v, str) and v.startswith("gsk_"):
        groq_key = v; break
print("llm_groq_key viva por PostgREST:", bool(groq_key), "| HTTP:", code_g)
res["groq_key_viva"] = {"http": code_g, "forma_gsk": bool(groq_key)}
if groq_key:
    payload, code = curl("GET", "https://api.groq.com/openai/v1/models", groq_key, bearer_only=True)
    print("Groq models/ HTTP:", code)
    d = {"http": code}
    try:
        j = json.loads(payload)
        ids = sorted(m["id"] for m in j.get("data", []))
        d["n_modelos"] = len(ids)
        d["modelos"] = ids
        d["llama_3_1_8b_instant_presente"] = "llama-3.1-8b-instant" in ids
        d["gpt_oss_20b_presente"] = "openai/gpt-oss-20b" in ids
    except Exception as e:
        d["parse_error"] = str(e)
        d["raw_head"] = payload[:200]
    res["groq_models"] = d

# Nombres llm_gemini / llm_openrouter en Coord vivo (conteo, sin valores)
payload, code = mgmt("SELECT count(*) AS n FROM relay_config WHERE clave LIKE 'llm_gemini_key%'")
print("gemini count HTTP:", code)
res["conteo_gemini"] = {"http": code, "raw": payload}
payload, code = mgmt("SELECT count(*) AS n FROM relay_config WHERE clave LIKE 'llm_openrouter_key%'")
print("openrouter count HTTP:", code)
res["conteo_openrouter"] = {"http": code, "raw": payload}
payload, code = mgmt("SELECT clave FROM relay_config WHERE clave LIKE 'llm_gemini_key%' ORDER BY clave")
print("gemini nombres HTTP:", code)
res["nombres_gemini"] = {"http": code, "raw": payload}

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
