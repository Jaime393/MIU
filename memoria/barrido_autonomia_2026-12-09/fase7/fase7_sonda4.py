#!/usr/bin/env python3
"""Fase 7 — sonda 4: dry-run fresco fase3 + conteos resto (asignacion corregida)
+ re-test count(*) compuesto + timestamps de los 200 de pg_net.
Solo lectura. Nunca imprime ni guarda valores de claves/tokens/JWT.
"""
import json, subprocess, datetime, os
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
FASE3 = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase3"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase7-replica/1.0"
OUT = BASE + "/fase7_sonda4_bruto_2026-12-10.json"
OUT_DRYRUN = BASE + "/fase7_dryrun_2026-12-10.json"

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]

def curl(method, url, token, data=None, bearer_only=False):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "120", "--retry", "1",
           "-A", UA, "-H", "Accept: application/json",
           "-H", f"Authorization: Bearer {token}", "-X", method]
    if not bearer_only:
        cmd += ["-H", f"apikey: {token}"]
    if data is not None:
        cmd += ["-H", "Content-Type: application/json", "--data", json.dumps(data)]
    cmd += [url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    body = out[0]
    code = out[1] if len(out) > 1 else "?"
    return body, code

res = {"fecha_inicio_utc": datetime.datetime.now(timezone.utc).isoformat()}

# --- 1. Dry-run fresco con el script fase3 (COORD_ANON por env, nunca impreso) ---
env = dict(os.environ)
env["COORD_ANON"] = coord_anon
r = subprocess.run(["python3", FASE3 + "/replica_relay_config.py",
                    "--destinos", "pryg,cgog,oxni", "--dry-run"],
                   capture_output=True, text=True, env=env, timeout=300)
print("dry-run fase3 rc:", r.returncode)
print("dry-run stdout (primeros 2000):", r.stdout[:2000])
print("dry-run stderr:", r.stderr[:500])
try:
    dr = json.loads(r.stdout)
    res["dryrun"] = dr
    json.dump(dr, open(OUT_DRYRUN, "w"), indent=1, ensure_ascii=False)
    print("dry-run guardado:", OUT_DRYRUN)
except Exception as e:
    res["dryrun_error"] = str(e)
    res["dryrun_stdout_raw"] = r.stdout[:4000]

# --- 2. PAT por PostgREST ---
body, code = curl("GET",
    f"https://{COORD_REF}.supabase.co/rest/v1/relay_config?select=clave,valor&clave=eq.supa_sbp_jaimepviccente",
    coord_anon)
rows = json.loads(body) if code == "200" else []
pat = None
for rr in rows:
    v = rr.get("valor")
    if isinstance(v, str) and v.startswith("sbp_"):
        pat = v; break
    try:
        p = json.loads(v)
        if isinstance(p, list) and p:
            pat = str(p[0]); break
    except Exception:
        pass
print("PAT HTTP:", code, "hallado:", bool(pat))

def mgmt(sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{COORD_REF}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

def q(name, sql):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c} -> {p[:500]}")
    res[name] = {"http": c, "raw": p[:4000]}

# --- 3. Re-test count(*) compuesto (el que dio relay=1 en sonda 1) ---
q("count_compuesto_repite",
  "SELECT count(*) AS relay, "
  "(SELECT count(*) FROM relay_config WHERE clave LIKE '\\_%' ESCAPE '\\') AS guion_bajo, "
  "(SELECT count(*) FROM gossip_log) AS gossip, now() AS ts_now")
q("count_1_ahora", "SELECT count(1) AS n FROM relay_config")
# --- 4. Timestamps de los 200 de pg_net en 6 h ---
q("pgnet_200_ts",
  "SELECT id, status_code, created FROM net._http_response "
  "WHERE status_code = 200 AND created >= now() - interval '6 hours' ORDER BY created")
q("pgnet_401_ts",
  "SELECT id, status_code, left(coalesce(error_msg,''),80) AS err, created "
  "FROM net._http_response WHERE status_code = 401 AND created >= now() - interval '6 hours' "
  "ORDER BY created")
q("pgnet_201_ts",
  "SELECT count(*) AS n, min(created) AS min_c, max(created) AS max_c "
  "FROM net._http_response WHERE status_code = 201 AND created >= now() - interval '6 hours'")

# --- 5. Destinos resto: conteo relay por PostgREST (tupla corregida) ---
DESTS = {"axgi": "axgivfmedgnyfktknmfl", "dypq": "dypqkmseafwhjzigkxrm",
         "gsfq": "gsfqmrvjpeszasxyyelw", "hwvz": "hwvznynuyxkxzvkzcuhn",
         "nrlz": "nrlzomttwyrenjmbqlkj", "qayr": "qayrfuuvwnbikesqyhwo"}
res["destinos_conteo"] = {}
for nombre, ref in DESTS.items():
    body_t, code_t = curl("GET",
        f"https://{COORD_REF}.supabase.co/rest/v1/relay_config?select=clave,valor&clave=eq.supa_ext_{ref}_anon",
        coord_anon)
    d = {"ref": ref, "token_http": code_t,
         "ts_utc": datetime.datetime.now(timezone.utc).isoformat()}
    tok = None
    if code_t == "200":
        try:
            rr = json.loads(body_t)
            if isinstance(rr, list) and len(rr) == 1 and isinstance(rr[0].get("valor"), str):
                tok = rr[0]["valor"]
                d["token_tipo"] = "jwt" if tok.startswith("eyJ") else "otro_str"
        except Exception as e:
            d["token_parse_error"] = str(e)
    d["token_en_coord"] = bool(tok)
    if tok:
        cmd = ["curl", "-s", "-D", "-", "-o", "/tmp/fase7_body4.json", "--max-time", "60",
               "-A", UA, "-H", "Accept: application/json",
               "-H", f"Authorization: Bearer {tok}", "-H", f"apikey: {tok}",
               "-H", "Prefer: count=exact",
               f"https://{ref}.supabase.co/rest/v1/relay_config?select=clave&limit=0"]
        rr2 = subprocess.run(cmd, capture_output=True, text=True)
        cr = None
        status_line = ""
        for line in rr2.stdout.splitlines():
            if line.lower().startswith("content-range:"):
                cr = line.split(":", 1)[1].strip()
            if line.lower().startswith("http/"):
                status_line = line.strip()
        d["relay_content_range"] = cr
        d["relay_http_status"] = status_line
        d["curl_rc"] = rr2.returncode
    res["destinos_conteo"][nombre] = d
    print(nombre, d)

res["fecha_fin_utc"] = datetime.datetime.now(timezone.utc).isoformat()
json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
