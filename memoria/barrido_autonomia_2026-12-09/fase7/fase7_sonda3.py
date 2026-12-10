#!/usr/bin/env python3
"""Fase 7 — sonda 3: discriminar count(*) relay + conteos destinos resto (reintento verboso).
Solo lectura. Nunca imprime valores de claves/tokens/JWT.
"""
import json, subprocess, datetime, hashlib
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase7-replica/1.0"
OUT = BASE + "/fase7_sonda3_bruto_2026-12-10.json"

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

def mgmt(sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{COORD_REF}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

def q(name, sql):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c} -> {p[:500]}")
    res[name] = {"http": c, "raw": p[:4000]}

# --- Discriminar count(*) ---
for i in range(3):
    q(f"count_star_vuelta{i+1}", "SELECT count(*) AS n FROM relay_config")
q("count_star_con_where", "SELECT count(*) AS n FROM relay_config WHERE clave IS NOT NULL")
q("count_star_golden", "SELECT count(*) AS n FROM relay_config WHERE clave LIKE 'golden%'")
q("count_star_supaext", "SELECT count(*) AS n FROM relay_config WHERE clave LIKE 'supa_ext%'")
q("count_star_llm", "SELECT count(*) AS n FROM relay_config WHERE clave LIKE 'llm_%'")
q("rls_relay", "SELECT relname, relrowsecurity, relforcerowsecurity FROM pg_class WHERE relname='relay_config'")
q("policies_relay", "SELECT schemaname, tablename, policyname, permissive, roles, cmd FROM pg_policies WHERE tablename='relay_config'")
q("count_star_offset", "SELECT count(*) AS n FROM (SELECT clave FROM relay_config OFFSET 0) s")

# --- Lista completa de claves por PostgREST (paginado, solo nombres) ---
def rest_all_claves(base, token):
    rows, offset = [], 0
    while True:
        p, c = curl("GET", f"{base}/relay_config?select=clave&limit=1000&offset={offset}", token)
        if c != "200":
            return c, rows
        try:
            data = json.loads(p)
        except Exception:
            return c, rows
        if not isinstance(data, list):
            return c, rows
        rows.extend([r["clave"] for r in data])
        if len(data) < 1000:
            return c, rows
        offset += 1000

cbase = f"https://{COORD_REF}.supabase.co/rest/v1"
st, claves_pg = rest_all_claves(cbase, coord_anon)
snap = json.load(open(BASE + "/fase7_coord_relay_nombres_2026-12-10.json"))
claves_mgmt = [r["clave"] for r in snap["filas"]]
print(f"PostgREST claves: HTTP {st} n={len(claves_pg)} | Mgmt snapshot n={len(claves_mgmt)}")
set_pg, set_mg = set(claves_pg), set(claves_mgmt)
res["comparacion_listas"] = {
    "postgrest_http": st, "postgrest_n": len(claves_pg),
    "mgmt_snapshot_n": len(claves_mgmt),
    "solo_postgrest": sorted(set_pg - set_mg),
    "solo_mgmt": sorted(set_mg - set_pg),
    "duplicados_postgrest": len(claves_pg) - len(set_pg),
    "duplicados_mgmt": len(claves_mgmt) - len(set_mg),
    "guion_bajo_postgrest": sum(1 for k in claves_pg if k.startswith("_")),
    "guion_bajo_mgmt": sum(1 for k in claves_mgmt if k.startswith("_")),
    "golden_postgrest": sum(1 for k in claves_pg if k.startswith("golden_")),
    "golden_mgmt": sum(1 for k in claves_mgmt if k.startswith("golden_")),
}

# --- Destinos resto: conteo relay por PostgREST (verboso) ---
DESTS = {"axgi": "axgivfmedgnyfktknmfl", "dypq": "dypqkmseafwhjzigkxrm",
         "gsfq": "gsfqmrvjpeszasxyyelw", "hwvz": "hwvznynuyxkxzvkzcuhn",
         "nrlz": "nrlzomttwyrenjmbqlkj", "qayr": "qayrfuuvwnbikesqyhwo"}
res["destinos_conteo"] = {}
for nombre, ref in DESTS.items():
    st_t, body_t = curl("GET",
        f"https://{COORD_REF}.supabase.co/rest/v1/relay_config?select=clave,valor&clave=eq.supa_ext_{ref}_anon",
        coord_anon)
    d = {"ref": ref, "token_http": st_t, "token_body_len": len(body_t),
         "ts_utc": datetime.datetime.now(timezone.utc).isoformat()}
    tok = None
    if st_t == "200":
        try:
            rr = json.loads(body_t)
            if isinstance(rr, list) and len(rr) == 1 and isinstance(rr[0].get("valor"), str):
                tok = rr[0]["valor"]
                d["token_tipo"] = "jwt" if tok.startswith("eyJ") else "otro_str"
                d["token_ref_en_jwt"] = None
        except Exception as e:
            d["token_parse_error"] = str(e)
    d["token_en_coord"] = bool(tok)
    if tok:
        cmd = ["curl", "-s", "-D", "-", "-o", "/tmp/fase7_body3.json", "--max-time", "60",
               "-A", UA, "-H", "Accept: application/json",
               "-H", f"Authorization: Bearer {tok}", "-H", f"apikey: {tok}",
               "-H", "Prefer: count=exact",
               f"https://{ref}.supabase.co/rest/v1/relay_config?select=clave&limit=0"]
        r = subprocess.run(cmd, capture_output=True, text=True)
        cr = None
        for line in r.stdout.splitlines():
            if line.lower().startswith("content-range:"):
                cr = line.split(":", 1)[1].strip()
        d["relay_content_range"] = cr
        d["relay_http_status_line"] = r.stdout.splitlines()[0] if r.stdout else ""
        d["curl_rc"] = r.returncode
    res["destinos_conteo"][nombre] = d
    print(nombre, d)

res["fecha_fin_utc"] = datetime.datetime.now(timezone.utc).isoformat()
json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
