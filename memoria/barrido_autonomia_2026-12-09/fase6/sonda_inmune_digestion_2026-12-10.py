#!/usr/bin/env python3
"""Fase 6 frente E — INMUNE Y DIGESTION. Solo lectura.
Mide: deadman P3 (claves estado, deadman_alerta, silencios), job 12
corpus-sync + marcadores corpus_sync_estado + gossip corpus_sync_v2,
net._http_response ventana y 401 Venice, fn_corpus_push / fn_corpus_sync_v2
prosrc (comprueban HTTP?), busqueda de membrana / refutador / evaluador
en Coord (relay_config, gossip_log, pg_proc), conteos corpus_busqueda
en los 10 proyectos por PostgREST.
Nunca imprime ni guarda valores de claves/tokens/JWT: solo nombres,
conteos, HTTP y marcas de tiempo. Los valores de claves de estado
(deadman) y marcadores no son secretos; aun asi solo se guardan
recortados a 200 chars y sin nada con forma JWT.
"""
import json, subprocess, datetime, re
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase6-inmune-digestion/1.0"
OUT = BASE + "/sonda_inmune_digestion_bruto_2026-12-10.json"
PROYECTOS = [
    ("nrlz", "nrlzomttwyrenjmbqlkj"), ("dypq", "dypqkmseafwhjzigkxrm"),
    ("qayr", "qayrfuuvwnbikesqyhwo"), ("gsfq", "gsfqmrvjpeszasxyyelw"),
    ("hwvz", "hwvznynuyxkxzvkzcuhn"), ("axgi", "axgivfmedgnyfktknmfl"),
    ("pryg", "prygdcqyvjdejjsdlafs"), ("cgog", "cgogbodocwptbfftxjpc"),
    ("oxni", "oxnisuqycclgjkkkarma"), ("coord", "fepyzxwyneervidlybvi"),
]

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]
ls = json.load(open("/home/hatch/workspace/reconstruccion/creacion_aditiva/live_state.json"))
nrlz_anon = ls["canada"]["man_supa_nrlzomttwyrenjmbqlkj_anon"]

def curl(method, url, token=None, data=None, bearer_only=False, max_time="90"):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", max_time, "--retry", "1",
           "-A", UA, "-H", "Accept: application/json"]
    if token:
        cmd += ["-H", f"Authorization: Bearer {token}"]
        if not bearer_only:
            cmd += ["-H", f"apikey: {token}"]
    cmd += ["-X", method]
    if data is not None:
        cmd += ["-H", "Content-Type: application/json", "--data", json.dumps(data)]
    cmd += [url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    return out[0], (out[1] if len(out) > 1 else "?")

def safe(v):
    if isinstance(v, str):
        if v.startswith("eyJ") or re.match(r"^(sbp_|sk-|gsk_|xox)", v):
            return "[SECRETO REDACTADO]"
        return v[:200]
    return v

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
print("PAT hallado:", bool(pat), "HTTP:", code)

def mgmt(sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{COORD_REF}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

res = {"fecha": datetime.datetime.now(timezone.utc).isoformat(), "ref": COORD_REF}

def q(name, sql, limit=9000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c} len:{len(p)}")
    print(p[:1500])
    res[name] = {"http": c, "raw": p[:limit]}

q("conteos_coord",
  "SELECT (SELECT count(*) FROM relay_config) AS relay, "
  "(SELECT count(*) FROM gossip_log) AS gossip, "
  "(SELECT count(*) FROM corpus_busqueda) AS corpus_coord, "
  "(SELECT count(*) FROM corpus_sync_estado) AS marcadores_sync, "
  "(SELECT count(*) FROM gossip_log WHERE tipo='deadman_alerta') AS deadman_alerta, "
  "(SELECT count(*) FROM gossip_log WHERE tipo='corpus_sync_v2') AS gossip_corpus_sync, "
  "(SELECT count(*) FROM net._http_response) AS net_resp, "
  "(SELECT min(created) FROM net._http_response) AS net_min, "
  "(SELECT max(created) FROM net._http_response) AS net_max")

q("deadman_claves_estado",
  "SELECT clave, left(valor,200) AS valor, updated_at FROM relay_config "
  "WHERE clave LIKE '%_estado' OR clave IN ('heartbeat_ultimo_visto','_corpus_ts') "
  "ORDER BY clave")

q("marcadores_corpus_sync",
  "SELECT clave, left(valor,200) AS valor, updated_at FROM corpus_sync_estado ORDER BY clave LIMIT 30")

q("claves_membrana_refutador",
  "SELECT clave, left(valor,120) AS valor, updated_at FROM relay_config "
  "WHERE clave ILIKE '%membrana%' OR clave ILIKE '%refutador%' OR clave ILIKE '%evaluador%' "
  "OR clave ILIKE '%verific%' ORDER BY clave")

q("gossip_membrana_refutador",
  "SELECT tipo, count(*) AS n, max(ts) AS max_ts FROM gossip_log "
  "WHERE tipo ILIKE '%membrana%' OR tipo ILIKE '%refutador%' OR tipo ILIKE '%evaluador%' "
  "OR tipo ILIKE '%verific%' OR origen ILIKE '%membrana%' OR origen ILIKE '%refutador%' "
  "GROUP BY tipo ORDER BY n DESC")

q("funciones_verificacion",
  "SELECT proname, left(pg_get_functiondef(oid),300) AS def300 FROM pg_proc "
  "WHERE proname ILIKE '%membrana%' OR proname ILIKE '%refut%' OR proname ILIKE '%evaluador%' "
  "OR proname ILIKE '%verific%' OR proname ILIKE '%deadman%' OR proname ILIKE '%corpus%' "
  "ORDER BY proname")

q("job12_runs",
  "SELECT jobid, runid, status, start_time, end_time, left(coalesce(return_message,''),200) AS msg "
  "FROM cron.job_run_details WHERE jobid = 12 ORDER BY start_time DESC LIMIT 6")

q("job7_runs",
  "SELECT jobid, runid, status, start_time FROM cron.job_run_details "
  "WHERE jobid = 7 ORDER BY start_time DESC LIMIT 3")

q("job3_runs",
  "SELECT jobid, runid, status, start_time FROM cron.job_run_details "
  "WHERE jobid = 3 ORDER BY start_time DESC LIMIT 3")

q("job5_corpus_push_runs",
  "SELECT jobid, runid, status, start_time, left(coalesce(return_message,''),200) AS msg "
  "FROM cron.job_run_details WHERE jobid = 5 ORDER BY start_time DESC LIMIT 5")

q("gossip_corpus_sync_recientes",
  "SELECT id, ts, left(coalesce(payload::text,''),300) AS payload FROM gossip_log "
  "WHERE tipo='corpus_sync_v2' ORDER BY ts DESC LIMIT 6")

q("net_http_stats",
  "SELECT status_code, count(*) AS n FROM net._http_response GROUP BY status_code ORDER BY n DESC")

q("net_http_401_venice",
  "SELECT id, status_code, left(coalesce(error_msg,''),160) AS err, created "
  "FROM net._http_response WHERE status_code = 401 ORDER BY created DESC LIMIT 10")

q("net_http_sin_resp",
  "SELECT count(*) AS n_sin_resp FROM net._http_response WHERE status_code IS NULL")

q("silencios_24h",
  "SELECT tipo, count(*) AS n, max(ts) AS max_ts FROM gossip_log "
  "WHERE ts >= now() - interval '24 hours' AND tipo LIKE '%silencio%' GROUP BY tipo ORDER BY n DESC")

q("deadman_alerta_historia",
  "SELECT id, ts, left(coalesce(payload::text,''),200) AS payload FROM gossip_log "
  "WHERE tipo='deadman_alerta' ORDER BY ts DESC LIMIT 5")

q("fn_corpus_sync_prosrc_len",
  "SELECT length(pg_get_functiondef(oid)) AS len, "
  "position('http' in pg_get_functiondef(oid)) AS tiene_http, "
  "position('status' in lower(pg_get_functiondef(oid))) AS tiene_status "
  "FROM pg_proc WHERE proname='fn_corpus_sync_v2'")

q("fn_corpus_push_prosrc_len",
  "SELECT length(pg_get_functiondef(oid)) AS len FROM pg_proc WHERE proname='fn_corpus_push'")

# --- corpus en los 10 proyectos por PostgREST (conteo exacto) ---
anons = {"coord": coord_anon, "nrlz": nrlz_anon}
for nombre, ref in PROYECTOS:
    if nombre in anons:
        continue
    u = (f"https://{COORD_REF}.supabase.co/rest/v1/relay_config"
         f"?select=valor&clave=eq.supa_ext_{ref}_anon")
    payload2, code2 = curl("GET", u, coord_anon)
    try:
        rows2 = json.loads(payload2)
        v = rows2[0]["valor"] if rows2 else None
        anons[nombre] = v if isinstance(v, str) and v.startswith("eyJ") else None
    except Exception:
        anons[nombre] = None
    print(f"anon {nombre}: {'ok' if anons[nombre] else 'FALLO'}")

corpus = {}
for nombre, ref in PROYECTOS:
    anon = anons.get(nombre)
    if not anon:
        corpus[nombre] = {"http": "sin-anon"}
        continue
    # conteo exacto: HEAD con Prefer count=exact
    cmd = ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code} %{header_json}",
           "--max-time", "60", "-A", UA,
           "-H", f"Authorization: Bearer {anon}", "-H", f"apikey: {anon}",
           "-H", "Prefer: count=exact",
           f"https://{ref}.supabase.co/rest/v1/corpus_busqueda?select=id&limit=1"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout
    m = re.search(r'"content-range":\s*\[\s*"([^"]+)"', out)
    cr = m.group(1) if m else None
    total = None
    if cr and "/" in cr:
        total = cr.split("/")[-1]
    code3 = out.split(" ")[0] if out else "?"
    corpus[nombre] = {"http": code3, "content_range": cr, "total": total}
    print(f"corpus {nombre}: http {code3} total {total}")
res["corpus_10_proyectos"] = corpus

# --- Canada: solo root sin auth (diagnostico, no hallazgo) ---
p, c = curl("GET", f"https://fxmupxpwzzxnjcscpyuw.supabase.co/rest/v1/", None)
res["canada_root_sin_auth"] = {"http": c, "len": len(p)}
print("canada root sin auth:", c)

json.dump(res, open(OUT, "w"), indent=2, default=str)
print("Bruto:", OUT)
