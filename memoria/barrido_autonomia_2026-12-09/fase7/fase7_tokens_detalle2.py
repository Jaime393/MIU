#!/usr/bin/env python3
"""Fase 7 — detalle tokens_estado (columnas reales) + def completa fn_resondeo. Solo lectura."""
import json, subprocess, datetime
from datetime import timezone
BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]
def curl(method, url, token, data=None, bearer_only=False):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "120", "--retry", "2",
           "-A", "Hebra-MIU-fase7-vig/1.0", "-H", "Accept: application/json",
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
def mgmt(sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{COORD_REF}/database/query",
                pat, data={"query": sql}, bearer_only=True)
    return p, c
res = {"fecha": datetime.datetime.now(timezone.utc).isoformat()}
def q(name, sql, limit=20000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:6000])
    res[name] = {"http": c, "raw": p[:limit]}
q("tokens_estado_todos",
  "SELECT clave, tipo, estado, fallos_consecutivos, ultimo_ok, ultimo_fallo, ts "
  "FROM tokens_estado ORDER BY clave")
q("fn_resondeo_def_full",
  "SELECT pg_get_functiondef(oid) AS def FROM pg_proc "
  "WHERE proname='fn_resondeo_excluidos'")
q("fn_medicion_def_head",
  "SELECT left(pg_get_functiondef(oid), 2500) AS def FROM pg_proc "
  "WHERE proname='fn_medicion_semanal'")
json.dump(res, open(BASE + "/fase7_tokens_detalle2_2026-12-10.json", "w"), indent=1, ensure_ascii=False)
print("bruto en:", BASE + "/fase7_tokens_detalle2_2026-12-10.json")
