#!/usr/bin/env python3
"""Fase 7 - verificacion del RETORNO de Canada (SOLO LECTURA).
Nada aplicado, nada neutralizado, nada reinsertado, nada reanudado.
Metodo fase 3/5/7: anon Coord desde volcado local (self_anon);
PAT Coord fila supa_sbp_jaimepviccente; PAT Canada fila supa_sbp_dereckcito;
Management API POST /v1/projects/<ref>/database/query; PostgREST directo a Canada
con canada_anon (fila de Coord). Nunca imprime valores de claves/tokens/JWT:
solo booleanos, formas (prefijos) y el ref/role decodificado del JWT.
Salida: verificacion_retorno_canada_bruto_2026-12-10.json
"""
import json, subprocess, datetime, hashlib, base64, re
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
CANADA_REF = "fxmupxpwzzxnjcscpyuw"
UA = "Hebra-MIU-fase7-retorno-canada/1.0"
OUT = BASE + "/verificacion_retorno_canada_bruto_2026-12-10.json"
FASE7_JSON = BASE + "/fase7_verificacion_borradores_2026-12-10.json"

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]

def curl(method, url, token, data=None, bearer_only=False, extra_headers=None,
         want_headers=False):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "90", "--retry", "2",
           "-A", UA, "-H", "Accept: application/json",
           "-H", f"Authorization: Bearer {token}", "-X", method]
    if not bearer_only:
        cmd += ["-H", f"apikey: {token}"]
    if extra_headers:
        cmd += extra_headers
    if data is not None:
        cmd += ["-H", "Content-Type: application/json", "--data", json.dumps(data)]
    hdr_file = None
    if want_headers:
        hdr_file = "/tmp/canada_hdr.txt"
        cmd += ["-D", hdr_file]
    cmd += [url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    body, code = out[0], (out[1] if len(out) > 1 else "?")
    headers = ""
    if hdr_file:
        try:
            headers = open(hdr_file).read()
        except Exception:
            headers = ""
    return body, code, headers

def jwt_claims(token):
    """Decodifica solo el payload (no secreto) para verificar ref/role."""
    try:
        parts = token.split(".")
        if len(parts) != 3:
            return {"forma": "no-jwt"}
        payload = parts[1] + "=" * (-len(parts[1]) % 4)
        d = json.loads(base64.urlsafe_b64decode(payload))
        return {"ref": d.get("ref"), "role": d.get("role"), "iss": d.get("iss")}
    except Exception as e:
        return {"error": str(e)}

def get_clave_coord(nombre):
    url = (f"https://{COORD_REF}.supabase.co/rest/v1/relay_config"
           f"?select=clave,valor&clave=eq.{nombre}")
    payload, code, _ = curl("GET", url, coord_anon)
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
code, rows = get_clave_coord("canada_anon")
canada_anon = first_str_value(rows, "eyJ")
print("canada_anon PostgREST HTTP:", code, "| forma eyJ:", bool(canada_anon))
res["canada_anon"] = {"http": code, "forma_eyJ": bool(canada_anon),
                      "claims": jwt_claims(canada_anon) if canada_anon else None}
code, rows = get_clave_coord("supa_sbp_jaimepviccente")
pat_coord = first_str_value(rows, "sbp_")
print("PAT Coord HTTP:", code, "| forma sbp_:", bool(pat_coord))
res["pat_coord"] = {"http": code, "forma_sbp": bool(pat_coord)}
code, rows = get_clave_coord("supa_sbp_dereckcito")
pat_canada = first_str_value(rows, "sbp_")
print("PAT Canada HTTP:", code, "| forma sbp_:", bool(pat_canada))
res["pat_canada"] = {"http": code, "forma_sbp": bool(pat_canada)}

def mgmt(ref, pat, sql):
    p, c, _ = curl("POST", f"https://api.supabase.com/v1/projects/{ref}/database/query",
                   pat, data={"query": sql}, bearer_only=True)
    return p, c

def mgmt_get(ref, pat, path):
    p, c, h = curl("GET", f"https://api.supabase.com/v1/projects/{ref}{path}",
                   pat, bearer_only=True)
    return p, c, h

# --- 1. COORD: estado del vigia, job 6, gossip del vigia, jobs ---
p, c = mgmt(COORD_REF, pat_coord,
            "SELECT clave, valor, updated_at FROM relay_config "
            "WHERE clave IN ('vigia_canada_estado','canada_estado_serie')")
print("Coord vigia_estado HTTP:", c)
res["coord_vigia_estado"] = {"http": c, "raw": p}
p, c = mgmt(COORD_REF, pat_coord,
            "SELECT jobid, jobname, schedule, active, command FROM cron.job WHERE jobid = 6")
print("Coord job6 HTTP:", c)
res["coord_job6"] = {"http": c, "raw": p}
p, c = mgmt(COORD_REF, pat_coord,
            "SELECT jobid, runid, status, return_message, start_time, end_time "
            "FROM cron.job_run_details WHERE jobid = 6 ORDER BY start_time DESC LIMIT 5")
print("Coord job6 corridas HTTP:", c)
res["coord_job6_corridas"] = {"http": c, "raw": p}
p, c = mgmt(COORD_REF, pat_coord,
            "SELECT count(*) AS n, count(*) FILTER (WHERE status='failed') AS fallos, "
            "max(start_time) AS ultima FROM cron.job_run_details WHERE jobid = 6")
print("Coord job6 conteo HTTP:", c)
res["coord_job6_conteo"] = {"http": c, "raw": p}
p, c = mgmt(COORD_REF, pat_coord,
            "SELECT jobid, jobname, schedule, active, command FROM cron.job ORDER BY jobid")
print("Coord jobs todos HTTP:", c)
res["coord_jobs_todos"] = {"http": c, "raw": p}
p, c = mgmt(COORD_REF, pat_coord,
            "SELECT id, origen, destino, tipo, ts FROM gossip_log WHERE id = 9833")
print("Coord gossip 9833 HTTP:", c)
res["coord_gossip_9833"] = {"http": c, "raw": p}
p, c = mgmt(COORD_REF, pat_coord,
            "SELECT id, origen, tipo, ts FROM gossip_log "
            "WHERE origen = 'vigia-retorno-canada' ORDER BY ts DESC LIMIT 8")
print("Coord gossip vigia HTTP:", c)
res["coord_gossip_vigia"] = {"http": c, "raw": p}
p, c = mgmt(COORD_REF, pat_coord,
            "SELECT count(*) AS n, max(id) AS max_id, max(ts) AS max_ts FROM gossip_log")
print("Coord gossip conteo HTTP:", c)
res["coord_gossip_conteo"] = {"http": c, "raw": p}
p, c = mgmt(COORD_REF, pat_coord,
            "SELECT id, origen, tipo, ts FROM gossip_log ORDER BY ts DESC LIMIT 5")
print("Coord gossip ultimas HTTP:", c)
res["coord_gossip_ultimas"] = {"http": c, "raw": p}
# job 12 de Coord (escritor segun el encargo) y su ultima corrida
p, c = mgmt(COORD_REF, pat_coord,
            "SELECT jobid, runid, status, return_message, start_time, end_time "
            "FROM cron.job_run_details WHERE jobid = 12 ORDER BY start_time DESC LIMIT 3")
print("Coord job12 corridas HTTP:", c)
res["coord_job12_corridas"] = {"http": c, "raw": p}

# --- 2. CANADA directo por PostgREST (canada_anon) ---
url = (f"https://{CANADA_REF}.supabase.co/rest/v1/relay_config"
       "?select=clave&limit=1")
payload, code, _ = curl("GET", url, canada_anon)
print("Canada PostgREST relay_config HTTP:", code)
res["canada_postgrest_relay"] = {"http": code, "raw": payload[:500]}
url = (f"https://{CANADA_REF}.supabase.co/rest/v1/gossip_log"
       "?select=id,ts,tipo,origen&order=ts.desc&limit=3")
payload, code, hdr = curl("GET", url, canada_anon, want_headers=True)
print("Canada PostgREST gossip_log HTTP:", code)
cr = [l for l in hdr.splitlines() if l.lower().startswith("content-range")]
res["canada_postgrest_gossip"] = {"http": code, "raw": payload[:800],
                                  "content_range": cr}

# --- 3. CANADA por Management API (PAT dereckcito) ---
p, c = mgmt(CANADA_REF, pat_canada,
            "SELECT p.proname AS nombre, p.prosrc AS cuerpo, "
            "pg_get_function_identity_arguments(p.oid) AS args, "
            "p.prosecdef AS security_definer, l.lanname AS lenguaje "
            "FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace "
            "JOIN pg_language l ON l.oid = p.prolang "
            "WHERE n.nspname = 'public' AND p.proname = 'fn_corpus_poda'")
print("Canada fn_corpus_poda HTTP:", c)
d = {"http": c, "raw": p}
if c == "201":
    try:
        rr = json.loads(p)
        if rr:
            cuerpo = rr[0]["cuerpo"]
            d["md5_prosrc"] = hashlib.md5(cuerpo.encode()).hexdigest()
            d["len_prosrc"] = len(cuerpo)
            d["tiene_NEUTRALIZADA_2026_12_08"] = "NEUTRALIZADA_2026-12-08" in cuerpo
            d["tiene_DELETE_FROM"] = "DELETE FROM" in cuerpo.upper()
            d["security_definer"] = rr[0].get("security_definer")
            d["args"] = rr[0].get("args")
            d["lenguaje"] = rr[0].get("lenguaje")
    except Exception as e:
        d["parse_error"] = str(e)
res["canada_fn_corpus_poda"] = d
p, c = mgmt(CANADA_REF, pat_canada,
            "SELECT pg_get_functiondef(oid) AS def FROM pg_proc "
            "WHERE proname = 'fn_corpus_poda' AND pronamespace = 'public'::regnamespace")
print("Canada fn_corpus_poda def HTTP:", c)
d2 = {"http": c, "raw": p}
if c == "201":
    try:
        rr = json.loads(p)
        if rr:
            d2["md5_def"] = hashlib.md5(rr[0]["def"].encode()).hexdigest()
            d2["len_def"] = len(rr[0]["def"])
    except Exception as e:
        d2["parse_error"] = str(e)
res["canada_fn_corpus_poda_def"] = d2

# md5 esperado del no-op: extraido del DDL que el vigia envio (fase7 json)
try:
    f7 = json.load(open(FASE7_JSON))
    vigia_raw = json.loads(f7["fn_vigia"]["raw"])[0]["cuerpo"]
    m = re.search(r"v_ddl := \$ddl\$\n(.*?)\n\$ddl\$;", vigia_raw, re.S)
    ddl = m.group(1)
    m2 = re.search(r"AS \$function\$\n(.*?)\n\$function\$;", ddl, re.S)
    noop_body = m2.group(1)
    res["noop_esperado"] = {
        "md5_prosrc_esperado": hashlib.md5(noop_body.encode()).hexdigest(),
        "len_prosrc_esperado": len(noop_body),
        "tiene_NEUTRALIZADA_2026_12_08": "NEUTRALIZADA_2026-12-08" in noop_body,
        "tiene_DELETE_FROM": "DELETE FROM" in noop_body.upper(),
        "fuente": "DDL del vigia en fase7_verificacion_borradores_2026-12-10.json (fn_vigia prosrc)",
    }
    print("no-op esperado md5:", res["noop_esperado"]["md5_prosrc_esperado"],
          "len:", res["noop_esperado"]["len_prosrc_esperado"])
except Exception as e:
    res["noop_esperado"] = {"error": str(e)}

# Esquema corpus_busqueda (para saber la columna de tiempo)
p, c = mgmt(CANADA_REF, pat_canada,
            "SELECT column_name, data_type FROM information_schema.columns "
            "WHERE table_schema='public' AND table_name='corpus_busqueda' ORDER BY ordinal_position")
print("Canada corpus columnas HTTP:", c)
res["canada_corpus_columnas"] = {"http": c, "raw": p}
# Conteos Canada
for key, sql in [
    ("canada_conteo_corpus", "SELECT count(*) AS n FROM corpus_busqueda"),
    ("canada_conteo_relay", "SELECT count(*) AS n FROM relay_config"),
    ("canada_conteo_gossip", "SELECT count(*) AS n FROM gossip_log"),
    ("canada_relay_max", "SELECT max(updated_at) AS max_updated_at FROM relay_config"),
    ("canada_gossip_max", "SELECT max(id) AS max_id, max(ts) AS max_ts FROM gossip_log"),
    ("canada_gossip_ultimas",
     "SELECT id, origen, tipo, ts FROM gossip_log ORDER BY ts DESC LIMIT 5"),
    ("canada_gossip_neutralizacion",
     "SELECT count(*) AS n, max(ts) AS max_ts FROM gossip_log "
     "WHERE tipo = 'fn_corpus_poda_deshabilitada'"),
    ("canada_db_size",
     "SELECT pg_database_size(current_database()) AS bytes, "
     "pg_size_pretty(pg_database_size(current_database())) AS pretty, "
     "current_database() AS db"),
    ("canada_tabla_sizes",
     "SELECT relname AS tabla, pg_total_relation_size(oid) AS bytes, "
     "pg_size_pretty(pg_total_relation_size(oid)) AS pretty "
     "FROM pg_class WHERE relname IN ('corpus_busqueda','gossip_log','relay_config') "
     "AND relkind = 'r' ORDER BY bytes DESC"),
]:
    p, c = mgmt(CANADA_REF, pat_canada, sql)
    print(key, "HTTP:", c)
    res[key] = {"http": c, "raw": p}

# corpus: max ts y escrituras tras la caida / tras el retorno
# columna de tiempo: se prueba 'ts' (la habitual en corpus_busqueda); si falla, queda registrado
for key, sql in [
    ("canada_corpus_max_ts",
     "SELECT count(*) AS n, max(ts) AS max_ts, min(ts) AS min_ts FROM corpus_busqueda"),
    ("canada_corpus_tras_caida",
     "SELECT count(*) AS n FROM corpus_busqueda WHERE ts > '2026-12-07 19:12:00+00'"),
    ("canada_corpus_tras_retorno",
     "SELECT count(*) AS n FROM corpus_busqueda WHERE ts > '2026-12-10 09:15:00+00'"),
    ("canada_corpus_ultimas",
     "SELECT * FROM corpus_busqueda ORDER BY ts DESC LIMIT 3"),
]:
    p, c = mgmt(CANADA_REF, pat_canada, sql)
    print(key, "HTTP:", c)
    res[key] = {"http": c, "raw": p}

# Jobs de Canada: lista completa + corridas de 264/231 + corridas recientes
p, c = mgmt(CANADA_REF, pat_canada,
            "SELECT jobid, jobname, schedule, active, command FROM cron.job ORDER BY jobid")
print("Canada jobs HTTP:", c)
res["canada_jobs"] = {"http": c, "raw": p}
for jid in (264, 231):
    p, c = mgmt(CANADA_REF, pat_canada,
                f"SELECT jobid, runid, status, return_message, start_time, end_time "
                f"FROM cron.job_run_details WHERE jobid = {jid} ORDER BY start_time DESC LIMIT 5")
    print(f"Canada job {jid} corridas HTTP:", c)
    res[f"canada_job{jid}_corridas"] = {"http": c, "raw": p}
    p, c = mgmt(CANADA_REF, pat_canada,
                f"SELECT count(*) AS n, count(*) FILTER (WHERE status='failed') AS fallos, "
                f"max(start_time) AS ultima FROM cron.job_run_details WHERE jobid = {jid}")
    print(f"Canada job {jid} conteo HTTP:", c)
    res[f"canada_job{jid}_conteo"] = {"http": c, "raw": p}
p, c = mgmt(CANADA_REF, pat_canada,
            "SELECT jobid, runid, status, start_time FROM cron.job_run_details "
            "WHERE start_time > '2026-12-10 09:15:00+00' ORDER BY start_time DESC LIMIT 10")
print("Canada corridas tras retorno HTTP:", c)
res["canada_corridas_tras_retorno"] = {"http": c, "raw": p}

# Management API: info del proyecto (disco/IO no se esperan aqui; se registra lo que devuelva)
p, c, _ = mgmt_get(CANADA_REF, pat_canada, "")
print("Canada mgmt project GET HTTP:", c)
try:
    j = json.loads(p)
    res["canada_mgmt_project"] = {"http": c,
                                  "keys": sorted(j.keys()) if isinstance(j, dict) else type(j).__name__,
                                  "raw_head": p[:600]}
except Exception:
    res["canada_mgmt_project"] = {"http": c, "raw_head": p[:600]}

# --- 4. Re-chequeo final: Canada sigue viva al cierre ---
url = (f"https://{CANADA_REF}.supabase.co/rest/v1/relay_config"
       "?select=clave&limit=1")
payload, code, _ = curl("GET", url, canada_anon)
print("Canada PostgREST cierre HTTP:", code)
res["canada_postgrest_cierre"] = {"http": code, "raw": payload[:200],
                                  "hora": datetime.datetime.now(timezone.utc).isoformat()}

res["fecha_fin"] = datetime.datetime.now(timezone.utc).isoformat()
json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
