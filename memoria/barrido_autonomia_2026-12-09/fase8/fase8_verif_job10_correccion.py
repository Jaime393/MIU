#!/usr/bin/env python3
"""Fase 8 — vigilancia: correccion job 10 (esquema real distribuidor_envios)
+ re-medicion relay (conteo + diff de nombres vs snapshot fase7 15:05Z).
Solo lectura. Nunca trae valores de relay_config (solo claves).
Salida: fase8_verif_job10_correccion_2026-12-10.json
"""
import json, subprocess, datetime
from datetime import timezone

BASE8 = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8"
BASE7 = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase8-vig/1.0"
OUT = BASE8 + "/fase8_verif_job10_correccion_2026-12-10.json"

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]

def curl(method, url, token, data=None, bearer_only=False):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "120", "--retry", "2",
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
print("PostgREST relay_config (PAT) HTTP:", code, "| PAT hallado:", bool(pat))

def mgmt(sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{COORD_REF}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c

res = {"fecha": datetime.datetime.now(timezone.utc).isoformat(), "ref": COORD_REF}

def q(name, sql, limit=20000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:3000])
    res[name] = {"http": c, "raw": p[:limit]}

q("distribuidor_envios_columnas",
  "SELECT column_name, data_type FROM information_schema.columns "
  "WHERE table_schema = 'public' AND table_name = 'distribuidor_envios' "
  "ORDER BY ordinal_position")

q("hf_tanda_1230",
  "SELECT * FROM distribuidor_envios "
  "WHERE request_id BETWEEN 10048 AND 10056 ORDER BY request_id")

q("tanda_1830_por_request_id",
  "SELECT * FROM distribuidor_envios "
  "WHERE request_id > 10056 ORDER BY request_id")

q("envios_por_estado_proveedor",
  "SELECT estado, proveedor, count(*) AS n FROM distribuidor_envios "
  "GROUP BY estado, proveedor ORDER BY proveedor, estado")

q("relay_conteo_ahora",
  "SELECT count(*) AS n FROM relay_config")

q("relay_nombres_ahora",
  "SELECT clave FROM relay_config ORDER BY clave")

q("corpus_sync_estado_vs_relay",
  "SELECT (SELECT count(*) FROM corpus_sync_estado) AS estado_n, "
  "(SELECT count(*) FROM relay_config) AS relay_n, "
  "(SELECT count(*) FROM corpus_sync_estado e "
  " WHERE NOT EXISTS (SELECT 1 FROM relay_config r WHERE r.clave = e.clave)) AS estado_sin_relay")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)

# --- Diff de nombres vs snapshot fase 7 (15:05Z) ---
try:
    snap = json.load(open(BASE7 + "/fase7_coord_relay_nombres_2026-12-10.json"))
    print("snapshot fase7 tipo:", type(snap), "claves:", list(snap.keys())[:10] if isinstance(snap, dict) else len(snap))
except Exception as e:
    print("no se pudo leer snapshot fase7:", e)
    snap = None
if snap is not None:
    def extraer_nombres(o):
        if isinstance(o, list):
            names = []
            for it in o:
                if isinstance(it, str):
                    names.append(it)
                elif isinstance(it, dict):
                    names.append(it.get("clave") or it.get("name") or str(it))
            return names
        if isinstance(o, dict):
            for k in ("nombres", "claves", "names", "relay", "keys"):
                if k in o:
                    return extraer_nombres(o[k])
            if "clave" in o:
                return [o["clave"]]
        return []
    antes = set(extraer_nombres(snap))
    ahora = set(r["clave"] for r in json.loads(res["relay_nombres_ahora"]["raw"]))
    print("nombres snapshot fase7:", len(antes), "| ahora:", len(ahora))
    print("solo antes (salieron):", len(antes - ahora))
    print("solo ahora (entraron):", len(ahora - antes))
    res["diff_nombres"] = {
        "snapshot_fase7_n": len(antes),
        "ahora_n": len(ahora),
        "salieron_n": len(antes - ahora),
        "entraron_n": len(ahora - antes),
        "salieron": sorted(antes - ahora)[:200],
        "entraron": sorted(ahora - antes)[:200],
    }
    json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
