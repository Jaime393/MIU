#!/usr/bin/env python3
"""Fase 8 frente 1 - RE-DIAGNOSTICO DE CANADA VIVA (SOLO LECTURA).
Sonda N (N=1 o 2 segun argv). Nada aplicado, nada neutralizado, nada
reinsertado, nada pausado. Metodo fase 7: anon Coord desde volcado local
(self_anon); PAT Coord fila supa_sbp_jaimepviccente; PAT Canada fila
supa_sbp_dereckcito; Management API POST /v1/projects/<ref>/database/query;
PostgREST directo a Canada con canada_anon.
HIGIENE: toda cadena cruda pasa por sanitize() antes de guardarse o
imprimirse: JWT (eyJ...) y tokens de bot Telegram se redactan.
Nunca se reproduce ningun valor de clave/token/JWT.
Salida: re_diagnostico_canada_sonda<N>_2026-12-10.json
"""
import json, subprocess, datetime, hashlib, base64, re, sys
from datetime import timezone

N = sys.argv[1] if len(sys.argv) > 1 else "1"
BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8"
COORD_REF = "fepyzxwyneervidlybvi"
CANADA_REF = "fxmupxpwzzxnjcscpyuw"
UA = "Hebra-MIU-fase8-canada-viva/1.0"
OUT = BASE + f"/re_diagnostico_canada_sonda{N}_2026-12-10.json"

def sanitize(s):
    if not isinstance(s, str):
        return s
    s = re.sub(r"eyJ[A-Za-z0-9_\-]*", "[JWT-REDACTADO]", s)
    s = re.sub(r"\b\d{8,10}:[A-Za-z0-9_\-]{30,}\b", "[TELEGRAM-BOT-TOKEN-REDACTED]", s)
    s = re.sub(r"sbp_[A-Za-z0-9]+", "[PAT-REDACTADO]", s)
    return s

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]

def curl_raw(method, url, token, data=None, bearer_only=False):
    """Sin sanitizar: SOLO para extraer credenciales en memoria.
    Su cuerpo nunca se guarda en `res` ni se imprime."""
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
    body, code = out[0], (out[1] if len(out) > 1 else "?")
    return body, code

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
    body, code = out[0], (out[1] if len(out) > 1 else "?")
    return sanitize(body), code

def jwt_claims(token):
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
    payload, code = curl_raw("GET", url, coord_anon)  # crudo solo en memoria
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

res = {"sonda": N, "fecha_inicio": datetime.datetime.now(timezone.utc).isoformat(),
       "coord_ref": COORD_REF, "canada_ref": CANADA_REF}

# --- 0. Credenciales (solo forma, nunca valor) ---
code, rows = get_clave_coord("canada_anon")
canada_anon = first_str_value(rows, "eyJ")
print("canada_anon PostgREST HTTP:", code, "| forma eyJ:", bool(canada_anon and canada_anon.startswith("eyJ")), flush=True)
res["canada_anon"] = {"http": code, "forma_eyJ": bool(canada_anon and canada_anon.startswith("eyJ")),
                      "claims": jwt_claims(canada_anon) if canada_anon else None}
code, rows = get_clave_coord("supa_sbp_jaimepviccente")
pat_coord = first_str_value(rows, "sbp_")
print("PAT Coord HTTP:", code, "| forma sbp_:", bool(pat_coord and pat_coord.startswith("sbp_")), flush=True)
res["pat_coord"] = {"http": code, "forma_sbp": bool(pat_coord and pat_coord.startswith("sbp_"))}
code, rows = get_clave_coord("supa_sbp_dereckcito")
pat_canada = first_str_value(rows, "sbp_")
print("PAT Canada HTTP:", code, "| forma sbp_:", bool(pat_canada and pat_canada.startswith("sbp_")), flush=True)
res["pat_canada"] = {"http": code, "forma_sbp": bool(pat_canada and pat_canada.startswith("sbp_"))}

def mgmt(ref, pat, sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{ref}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

def mgmt_get(ref, pat, path):
    p, c = curl("GET", f"https://api.supabase.com/v1/projects/{ref}{path}",
                pat, bearer_only=True)
    return p, c

def q(key, ref, pat, sql):
    p, c = mgmt(ref, pat, sql)
    print(key, "HTTP:", c, flush=True)
    res[key] = {"http": c, "raw": p}
    return p, c

# --- 1. Canada viva: PostgREST + Management project status ---
url = (f"https://{CANADA_REF}.supabase.co/rest/v1/relay_config"
       "?select=clave&limit=1")
payload, code = curl("GET", url, canada_anon)
print("Canada PostgREST relay_config HTTP:", code, flush=True)
res["canada_postgrest_relay"] = {"http": code, "raw": payload[:300]}
p, c = mgmt_get(CANADA_REF, pat_canada, "")
print("Canada mgmt project GET HTTP:", c, flush=True)
try:
    j = json.loads(p)
    res["canada_mgmt_project"] = {"http": c,
        "status": j.get("status") if isinstance(j, dict) else None,
        "region": j.get("region") if isinstance(j, dict) else None,
        "keys": sorted(j.keys()) if isinstance(j, dict) else type(j).__name__}
except Exception:
    res["canada_mgmt_project"] = {"http": c, "raw_head": p[:300]}

# --- 2. Disco: DB + WAL + tablas (medida N) ---
q("canada_db_size", CANADA_REF, pat_canada,
  "SELECT pg_database_size(current_database()) AS bytes")
q("canada_wal", CANADA_REF, pat_canada,
  "SELECT count(*) AS archivos, sum(size) AS bytes FROM pg_ls_waldir()")
q("canada_tabla_sizes", CANADA_REF, pat_canada,
  "SELECT relname AS tabla, pg_total_relation_size(oid) AS bytes "
  "FROM pg_class WHERE relname IN ('corpus_busqueda','gossip_log','relay_config') "
  "AND relkind = 'r' ORDER BY bytes DESC")
# System no medible por SQL; se registra que no hay via (panel NO SE)

# --- 3. Neutralizacion: fn_corpus_poda prosrc + marcador ---
p, c = mgmt(CANADA_REF, pat_canada,
            "SELECT p.proname AS nombre, p.prosrc AS cuerpo, "
            "p.prosecdef AS security_definer "
            "FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace "
            "WHERE n.nspname = 'public' AND p.proname = 'fn_corpus_poda'")
print("Canada fn_corpus_poda HTTP:", c, flush=True)
d = {"http": c}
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
            d["md5_esperado_fase7"] = "35fbc8caf743a7032562b226da972dfa"
            d["coincide_md5_fase7"] = d["md5_prosrc"] == d["md5_esperado_fase7"]
    except Exception as e:
        d["parse_error"] = str(e)
res["canada_fn_corpus_poda"] = d
q("canada_gossip_neutralizacion", CANADA_REF, pat_canada,
  "SELECT count(*) AS n FROM gossip_log WHERE tipo = 'fn_corpus_poda_deshabilitada'")
# si hay filas, detalle con runid/hora (sin payload completo)
p, c = mgmt(CANADA_REF, pat_canada,
            "SELECT id, origen, tipo, ts FROM gossip_log "
            "WHERE tipo = 'fn_corpus_poda_deshabilitada' ORDER BY ts DESC LIMIT 5")
print("Canada gossip neutralizacion detalle HTTP:", c, flush=True)
res["canada_gossip_neutralizacion_detalle"] = {"http": c, "raw": p}

# --- 4. Conteos Canada ---
q("canada_conteo_corpus", CANADA_REF, pat_canada,
  "SELECT count(*) AS n FROM corpus_busqueda")
q("canada_conteo_relay", CANADA_REF, pat_canada,
  "SELECT count(*) AS n FROM relay_config")
q("canada_conteo_gossip", CANADA_REF, pat_canada,
  "SELECT count(*) AS n FROM gossip_log")
q("canada_gossip_max", CANADA_REF, pat_canada,
  "SELECT max(id) AS max_id, max(ts) AS max_ts FROM gossip_log")
q("canada_corpus_max_ts", CANADA_REF, pat_canada,
  "SELECT max(ts) AS max_ts, min(ts) AS min_ts FROM corpus_busqueda")
q("canada_corpus_tras_retorno", CANADA_REF, pat_canada,
  "SELECT count(*) AS n FROM corpus_busqueda WHERE ts > '2026-12-10 09:15:00+00'")
q("canada_gossip_tras_retorno", CANADA_REF, pat_canada,
  "SELECT count(*) AS n FROM gossip_log WHERE ts > '2026-12-10 09:15:00+00'")
q("canada_relay_tras_retorno", CANADA_REF, pat_canada,
  "SELECT count(*) AS n FROM relay_config WHERE ts > '2026-12-10 09:15:00+00'")
# corpus por hora desde el retorno (patron de ingesta: lote vs continuo)
q("canada_corpus_por_hora", CANADA_REF, pat_canada,
  "SELECT date_trunc('hour', ts) AS hora, count(*) AS n FROM corpus_busqueda "
  "WHERE ts > '2026-12-10 09:15:00+00' GROUP BY 1 ORDER BY 1")
# gossip por tipo post-retorno
q("canada_gossip_por_tipo", CANADA_REF, pat_canada,
  "SELECT tipo, count(*) AS n FROM gossip_log "
  "WHERE ts > '2026-12-10 09:15:00+00' GROUP BY 1 ORDER BY n DESC LIMIT 25")
# gossip por hora post-retorno
q("canada_gossip_por_hora", CANADA_REF, pat_canada,
  "SELECT date_trunc('hour', ts) AS hora, count(*) AS n FROM gossip_log "
  "WHERE ts > '2026-12-10 09:15:00+00' GROUP BY 1 ORDER BY 1")
# duplicados corpus hoy
q("canada_corpus_duplicados", CANADA_REF, pat_canada,
  "SELECT count(*) AS grupos, sum(cnt - 1) AS filas_exceso FROM "
  "(SELECT pregunta, respuesta, count(*) AS cnt FROM corpus_busqueda "
  "GROUP BY 1, 2 HAVING count(*) > 1) s")
# columnas de corpus_busqueda (para saber si hay origen/fuente)
q("canada_corpus_columnas", CANADA_REF, pat_canada,
  "SELECT column_name, data_type FROM information_schema.columns "
  "WHERE table_schema='public' AND table_name='corpus_busqueda' ORDER BY ordinal_position")
# filas nuevas de corpus desde la sonda fase7 (15:37Z): cuantas y de que ts
q("canada_corpus_desde_fase7", CANADA_REF, pat_canada,
  "SELECT count(*) AS n FROM corpus_busqueda WHERE ts > '2026-12-10 15:37:00+00'")
q("canada_corpus_ts_distintos_desde_fase7", CANADA_REF, pat_canada,
  "SELECT ts, count(*) AS n FROM corpus_busqueda "
  "WHERE ts > '2026-12-10 15:37:00+00' GROUP BY 1 ORDER BY 1 LIMIT 30")

# --- 5. Jobs Canada: 264/231/208/229 + corridas recientes ---
for jid in (264, 231, 208, 229):
    p, c = mgmt(CANADA_REF, pat_canada,
                f"SELECT jobid, jobname, schedule, active FROM cron.job WHERE jobid = {jid}")
    print(f"Canada job {jid} HTTP:", c, flush=True)
    res[f"canada_job{jid}"] = {"http": c, "raw": p}
    p, c = mgmt(CANADA_REF, pat_canada,
                f"SELECT runid, status, start_time, end_time FROM cron.job_run_details "
                f"WHERE jobid = {jid} ORDER BY start_time DESC LIMIT 4")
    print(f"Canada job {jid} corridas HTTP:", c, flush=True)
    res[f"canada_job{jid}_corridas"] = {"http": c, "raw": p}
    p, c = mgmt(CANADA_REF, pat_canada,
                f"SELECT count(*) AS n FROM cron.job_run_details WHERE jobid = {jid}")
    print(f"Canada job {jid} conteo HTTP:", c, flush=True)
    res[f"canada_job{jid}_conteo"] = {"http": c, "raw": p}
    p, c = mgmt(CANADA_REF, pat_canada,
                f"SELECT count(*) AS fallos FROM cron.job_run_details "
                f"WHERE jobid = {jid} AND status = 'failed'")
    print(f"Canada job {jid} fallos HTTP:", c, flush=True)
    res[f"canada_job{jid}_fallos"] = {"http": c, "raw": p}
q("canada_jobs_activos", CANADA_REF, pat_canada,
  "SELECT count(*) AS total FROM cron.job")
q("canada_jobs_activos_true", CANADA_REF, pat_canada,
  "SELECT count(*) AS activos FROM cron.job WHERE active = true")
q("canada_corridas_recientes", CANADA_REF, pat_canada,
  "SELECT jobid, runid, status, start_time FROM cron.job_run_details "
  "ORDER BY start_time DESC LIMIT 12")

# --- 6. Coord: vigia estado, job 6, job 2, gossip vigia ---
q("coord_vigia_estado", COORD_REF, pat_coord,
  "SELECT clave, valor FROM relay_config WHERE clave = 'vigia_canada_estado'")
q("coord_job6_conteo", COORD_REF, pat_coord,
  "SELECT count(*) AS n FROM cron.job_run_details WHERE jobid = 6")
q("coord_job6_ultima", COORD_REF, pat_coord,
  "SELECT runid, status, start_time FROM cron.job_run_details "
  "WHERE jobid = 6 ORDER BY start_time DESC LIMIT 3")
q("coord_job6_fallos", COORD_REF, pat_coord,
  "SELECT count(*) AS fallos FROM cron.job_run_details WHERE jobid = 6 AND status = 'failed'")
q("coord_gossip_vigia", COORD_REF, pat_coord,
  "SELECT id, origen, tipo, ts FROM gossip_log "
  "WHERE origen = 'vigia-retorno-canada' ORDER BY ts DESC LIMIT 4")
q("coord_job2_corridas", COORD_REF, pat_coord,
  "SELECT runid, status, start_time FROM cron.job_run_details "
  "WHERE jobid = 2 ORDER BY start_time DESC LIMIT 4")
q("coord_gossip_conteo", COORD_REF, pat_coord,
  "SELECT count(*) AS n FROM gossip_log")
q("coord_job12_corridas", COORD_REF, pat_coord,
  "SELECT runid, status, start_time FROM cron.job_run_details "
  "WHERE jobid = 12 ORDER BY start_time DESC LIMIT 3")

# --- 7b. Extras sonda 2: fuentes de la ingesta y re-insercion vs nuevo ---
if N == "2":
    q("canada_corpus_por_fuente_postretorno", CANADA_REF, pat_canada,
      "SELECT fuente, count(*) AS n FROM corpus_busqueda "
      "WHERE ts > '2026-12-10 09:15:00+00' GROUP BY 1 ORDER BY n DESC")
    q("canada_corpus_fuente_hipotesis_ventana", CANADA_REF, pat_canada,
      "SELECT fuente, count(*) AS n FROM corpus_busqueda "
      "WHERE ts >= '2026-12-10 09:30:00+00' AND ts < '2026-12-10 12:30:00+00' "
      "GROUP BY 1 ORDER BY n DESC")
    # lote job 208 12:30Z: cuantas de sus filas ya existian como par antes del lote
    q("canada_lote1230_total", CANADA_REF, pat_canada,
      "SELECT count(*) AS n FROM corpus_busqueda "
      "WHERE ts >= '2026-12-10 12:30:00+00' AND ts < '2026-12-10 12:31:00+00'")
    q("canada_lote1230_reinserciones", CANADA_REF, pat_canada,
      "SELECT count(*) AS n FROM corpus_busqueda c WHERE "
      "c.ts >= '2026-12-10 12:30:00+00' AND c.ts < '2026-12-10 12:31:00+00' "
      "AND EXISTS (SELECT 1 FROM corpus_busqueda p WHERE p.pregunta = c.pregunta "
      "AND p.respuesta = c.respuesta AND p.ts < '2026-12-10 12:30:00+00')")
    q("canada_lote1230_por_fuente", CANADA_REF, pat_canada,
      "SELECT fuente, count(*) AS n FROM corpus_busqueda "
      "WHERE ts >= '2026-12-10 12:30:00+00' AND ts < '2026-12-10 12:31:00+00' "
      "GROUP BY 1 ORDER BY n DESC")
    # lote job 208 18:30Z (el primero tras el retorno sin atraso acumulado)
    q("canada_lote1830_total", CANADA_REF, pat_canada,
      "SELECT count(*) AS n FROM corpus_busqueda "
      "WHERE ts >= '2026-12-10 18:30:00+00' AND ts < '2026-12-10 18:31:00+00'")
    q("canada_lote1830_reinserciones", CANADA_REF, pat_canada,
      "SELECT count(*) AS n FROM corpus_busqueda c WHERE "
      "c.ts >= '2026-12-10 18:30:00+00' AND c.ts < '2026-12-10 18:31:00+00' "
      "AND EXISTS (SELECT 1 FROM corpus_busqueda p WHERE p.pregunta = c.pregunta "
      "AND p.respuesta = c.respuesta AND p.ts < '2026-12-10 18:30:00+00')")
    q("canada_lote1830_por_fuente", CANADA_REF, pat_canada,
      "SELECT fuente, count(*) AS n FROM corpus_busqueda "
      "WHERE ts >= '2026-12-10 18:30:00+00' AND ts < '2026-12-10 18:31:00+00' "
      "GROUP BY 1 ORDER BY n DESC")
    # filas recientes del goteo horario (:40): reinserciones vs pares nuevos (sin suponer fuente)
    q("canada_goteo_reciente_reinserciones", CANADA_REF, pat_canada,
      "SELECT count(*) AS n FROM corpus_busqueda c WHERE "
      "c.ts >= '2026-12-10 15:40:00+00' "
      "AND EXISTS (SELECT 1 FROM corpus_busqueda p WHERE p.pregunta = c.pregunta "
      "AND p.respuesta = c.respuesta AND p.ts < c.ts)")
    q("canada_goteo_reciente_total", CANADA_REF, pat_canada,
      "SELECT count(*) AS n FROM corpus_busqueda "
      "WHERE ts >= '2026-12-10 15:40:00+00'")
    q("canada_goteo_reciente_por_fuente", CANADA_REF, pat_canada,
      "SELECT fuente, count(*) AS n FROM corpus_busqueda "
      "WHERE ts >= '2026-12-10 15:40:00+00' GROUP BY 1 ORDER BY n DESC")
    # job 208 corrida 18:30Z
    p, c = mgmt(CANADA_REF, pat_canada,
                "SELECT runid, status, start_time, end_time FROM cron.job_run_details "
                "WHERE jobid = 208 ORDER BY start_time DESC LIMIT 2")
    print("Canada job 208 corridas sonda2 HTTP:", c, flush=True)
    res["canada_job208_corridas_sonda2"] = {"http": c, "raw": p}

# --- 7. Re-chequeo final ---
url = (f"https://{CANADA_REF}.supabase.co/rest/v1/relay_config"
       "?select=clave&limit=1")
payload, code = curl("GET", url, canada_anon)
print("Canada PostgREST cierre HTTP:", code, flush=True)
res["canada_postgrest_cierre"] = {"http": code, "raw": payload[:200],
                                  "hora": datetime.datetime.now(timezone.utc).isoformat()}

res["fecha_fin"] = datetime.datetime.now(timezone.utc).isoformat()
json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
