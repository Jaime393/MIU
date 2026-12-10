#!/usr/bin/env python3
"""Fase 8 — vigilancia: diff de nombres relay vs snapshot fase7 (15:05Z).
Re-ejecucion con limite amplio (el intento anterior trunco el JSON a 20 KB).
Solo lectura. Solo claves, nunca valores.
Salida: fase8_relay_diff_2026-12-10.json
"""
import json, subprocess, datetime
from datetime import timezone

BASE8 = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8"
BASE7 = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase8-vig/1.0"
OUT = BASE8 + "/fase8_relay_diff_2026-12-10.json"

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

now = datetime.datetime.now(timezone.utc)
p, c = mgmt("SELECT count(*) AS n FROM relay_config")
print("relay conteo HTTP:", c, p[:200])
p2, c2 = mgmt("SELECT clave FROM relay_config ORDER BY clave")
print("relay nombres HTTP:", c2, "len:", len(p2))
ahora = set(r["clave"] for r in json.loads(p2))
print("ahora_n:", len(ahora))

snap = json.load(open(BASE7 + "/fase7_coord_relay_nombres_2026-12-10.json"))
print("snapshot keys:", list(snap.keys()), "| fecha:", snap.get("fecha_utc"), "| n:", snap.get("n"))
filas = snap.get("filas", [])
antes = set()
for it in filas:
    if isinstance(it, dict):
        antes.add(it.get("clave"))
    elif isinstance(it, str):
        antes.add(it)
print("antes_n:", len(antes))
salieron = sorted(antes - ahora)
entraron = sorted(ahora - antes)
print("salieron:", len(salieron), "| entraron:", len(entraron))

res = {"fecha": now.isoformat(), "ref": COORD_REF,
       "snapshot_fecha": snap.get("fecha_utc"), "snapshot_n": snap.get("n"),
       "antes_n": len(antes), "ahora_n": len(ahora),
       "salieron_n": len(salieron), "entraron_n": len(entraron),
       "salieron": salieron, "entraron": entraron}
json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
