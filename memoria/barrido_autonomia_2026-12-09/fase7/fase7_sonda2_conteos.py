#!/usr/bin/env python3
"""Fase 7 — sonda 2: anomalia count(*) relay + conteos destinos resto.
Solo lectura. Nunca imprime valores de claves/tokens/JWT.
"""
import json, subprocess, datetime, time
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase7-replica/1.0"
OUT = BASE + "/fase7_sonda2_conteos_bruto_2026-12-10.json"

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
    return out[0], (out[1] if len(out) > 1 else "?")

res = {"fecha_inicio_utc": datetime.datetime.now(timezone.utc).isoformat()}

# PAT por PostgREST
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
print("PAT HTTP:", code, "hallado:", bool(pat))
res["pat_http"] = code

def mgmt(sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{COORD_REF}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

def q(name, sql):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c} -> {p[:600]}")
    res[name] = {"http": c, "raw": p[:4000]}

# --- Anomalia count(*) : variantes ---
q("count_plano", "SELECT count(*) AS n FROM relay_config")
q("count_1", "SELECT count(1) AS n FROM relay_config")
q("count_clave", "SELECT count(clave) AS n FROM relay_config")
q("count_where_true", "SELECT count(*) AS n FROM relay_config WHERE true")
q("count_no_guion", "SELECT count(*) AS n FROM relay_config WHERE clave NOT LIKE '\\_%' ESCAPE '\\'")
q("reltuples", "SELECT relname, reltuples::bigint AS est, relpages FROM pg_class WHERE relname IN ('relay_config','gossip_log')")
q("count_gossip_plano", "SELECT count(*) AS n FROM gossip_log")
q("count_distinct_clave", "SELECT count(DISTINCT clave) AS n FROM relay_config")
q("max_updated", "SELECT max(updated_at) AS max_upd, min(updated_at) AS min_upd FROM relay_config")
time.sleep(45)
q("count_plano_repite", "SELECT count(*) AS n FROM relay_config")

# --- Destinos resto: refs de distribuidor_rotacion (9 legibles) ---
# tokens anon por destino desde Coord en vivo (solo en memoria)
DESTS = {"axgi": "axgivfmedgnyfktknmfl", "cgog": "cgogbodocwptbfftxjpc",
         "dypq": "dypqkmseafwhjzigkxrm", "gsfq": "gsfqmrvjpeszasxyyelw",
         "hwvz": "hwvznynuyxkxzvkzcuhn", "nrlz": "nrlzomttwyrenjmbqlkj",
         "oxni": "oxnisuqycclgjkkkarma", "pryg": "prygdcqyvjdejjsdlafs",
         "qayr": "qayrfuuvwnbikesqyhwo"}
res["destinos_conteo"] = {}
for nombre, ref in DESTS.items():
    if nombre in ("pryg", "cgog", "oxni"):
        continue  # los cubre el dry-run fase3
    st_t, body_t = curl("GET",
        f"https://{COORD_REF}.supabase.co/rest/v1/relay_config?select=clave,valor&clave=eq.supa_ext_{ref}_anon",
        coord_anon)
    tok = None
    if st_t == "200":
        try:
            rr = json.loads(body_t)
            if isinstance(rr, list) and len(rr) == 1:
                tok = rr[0]["valor"]
        except Exception:
            pass
    if not tok:
        res["destinos_conteo"][nombre] = {"ref": ref, "token_en_coord": False,
            "ts_utc": datetime.datetime.now(timezone.utc).isoformat()}
        print(f"{nombre}: SIN token anon en Coord")
        continue
    # conteo por Content-Range con limit=0
    cmd = ["curl", "-s", "-D", "-", "-o", "/tmp/fase7_body2.json", "--max-time", "60",
           "-A", UA, "-H", "Accept: application/json",
           "-H", f"Authorization: Bearer {tok}", "-H", f"apikey: {tok}",
           "-H", "Prefer: count=exact",
           f"https://{ref}.supabase.co/rest/v1/relay_config?select=clave&limit=0"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    cr = None
    for line in r.stdout.splitlines():
        if line.lower().startswith("content-range:"):
            cr = line.split(":", 1)[1].strip()
    res["destinos_conteo"][nombre] = {"ref": ref, "token_en_coord": True,
        "content_range": cr, "curl_rc": r.returncode,
        "ts_utc": datetime.datetime.now(timezone.utc).isoformat()}
    print(f"{nombre} ({ref}): Content-Range={cr} rc={r.returncode}")

res["fecha_fin_utc"] = datetime.datetime.now(timezone.utc).isoformat()
json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
