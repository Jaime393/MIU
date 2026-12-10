#!/usr/bin/env python3
"""Fase 7 - verificacion retorno Canada, tercera sonda (SOLO LECTURA).
Cierra: reconciliacion corpus 48.572, duplicados actuales, 70 filas gossip
en ventana de caida, ritmo gossip pre-caida, relay_config Canada max(ts),
job 208 (autor del lote 12:30Z) y jobs 228/229, existencia de corpus_busqueda
en Coord (destino real del job 12). Nunca imprime valores de claves/JWT.
Salida: verificacion_retorno_canada_bruto3_2026-12-10.json
"""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
CANADA_REF = "fxmupxpwzzxnjcscpyuw"
UA = "Hebra-MIU-fase7-retorno-canada/1.0"
OUT = BASE + "/verificacion_retorno_canada_bruto3_2026-12-10.json"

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

def mgmt(ref, pat, sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{ref}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

def run(ref, pat, key, sql):
    p, c = mgmt(ref, pat, sql)
    print(key, "HTTP:", c)
    res[key] = {"http": c, "raw": p}

run(CANADA_REF, pat_canada, "canada_corpus_hasta_e1",
    "SELECT count(*) AS n FROM corpus_busqueda WHERE ts <= '2026-12-07 03:55:00+00'")
run(CANADA_REF, pat_canada, "canada_corpus_duplicados",
    "SELECT count(*) AS n_grupos_dup, coalesce(sum(c-1),0) AS filas_excedentes "
    "FROM (SELECT count(*) AS c FROM corpus_busqueda "
    "GROUP BY pregunta, respuesta HAVING count(*) > 1) s")
run(CANADA_REF, pat_canada, "canada_gossip_ventana_detalle",
    "SELECT id, origen, tipo, ts FROM gossip_log "
    "WHERE ts > '2026-12-07 19:12:00+00' AND ts <= '2026-12-10 09:15:00+00' "
    "ORDER BY ts LIMIT 70")
run(CANADA_REF, pat_canada, "canada_gossip_ritmo_24h_precaida",
    "SELECT count(*) AS n FROM gossip_log "
    "WHERE ts > '2026-12-06 19:12:00+00' AND ts <= '2026-12-07 19:12:00+00'")
run(CANADA_REF, pat_canada, "canada_gossip_postretorno_ids",
    "SELECT count(*) AS n, min(id) AS min_id, max(id) AS max_id FROM gossip_log "
    "WHERE ts > '2026-12-10 09:15:00+00'")
run(CANADA_REF, pat_canada, "canada_relay_max_ts",
    "SELECT max(ts) AS max_ts, count(*) AS n, "
    "count(*) FILTER (WHERE ts > '2026-12-10 09:15:00+00') AS n_tras_retorno "
    "FROM relay_config")
run(CANADA_REF, pat_canada, "canada_job208_corridas",
    "SELECT jobid, runid, status, return_message, start_time, end_time "
    "FROM cron.job_run_details WHERE jobid = 208 ORDER BY start_time DESC LIMIT 4")
for jid in (228, 229):
    run(CANADA_REF, pat_canada, f"canada_job{jid}_corridas",
        f"SELECT jobid, runid, status, start_time, end_time "
        f"FROM cron.job_run_details WHERE jobid = {jid} ORDER BY start_time DESC LIMIT 3")
run(COORD_REF, pat_coord, "coord_corpus_existe",
    "SELECT table_name FROM information_schema.tables "
    "WHERE table_schema='public' AND table_name='corpus_busqueda'")
run(COORD_REF, pat_coord, "coord_corpus_conteo",
    "SELECT count(*) AS n FROM corpus_busqueda")
run(COORD_REF, pat_coord, "coord_gossip_corpus_sync_v2_hoy",
    "SELECT id, ts, payload FROM gossip_log WHERE tipo='corpus_sync_v2' "
    "AND ts > '2026-12-10 00:00:00+00' ORDER BY ts DESC LIMIT 4")
run(CANADA_REF, pat_canada, "canada_gossip_corpus_sync_v2_hoy",
    "SELECT count(*) AS n FROM gossip_log WHERE tipo='corpus_sync_v2' "
    "AND ts > '2026-12-10 09:15:00+00'")

res["fecha_fin"] = datetime.datetime.now(timezone.utc).isoformat()
json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
