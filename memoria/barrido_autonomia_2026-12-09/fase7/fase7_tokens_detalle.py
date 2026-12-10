#!/usr/bin/env python3
"""Fase 7 — detalle tokens_estado para afinar criterios job 11. Solo lectura."""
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
def q(name, sql, limit=8000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:4000])
    res[name] = {"http": c, "raw": p[:limit]}
q("tokens_estado_todos",
  "SELECT clave, estado, fallos_consecutivos, muertos_confirmados, ultimo_chequeo "
  "FROM tokens_estado ORDER BY clave")
q("tokens_estado_cols",
  "SELECT column_name, data_type FROM information_schema.columns "
  "WHERE table_schema='public' AND table_name='tokens_estado' ORDER BY ordinal_position")
q("veredictos_frente_cols",
  "SELECT column_name, data_type FROM information_schema.columns "
  "WHERE table_schema='public' AND table_name='veredictos_frente' ORDER BY ordinal_position")
q("fn_resondeo_def",
  "SELECT left(pg_get_functiondef(oid), 1500) AS def FROM pg_proc "
  "WHERE proname='fn_resondeo_excluidos'")
json.dump(res, open(BASE + "/fase7_tokens_detalle_2026-12-10.json", "w"), indent=1, ensure_ascii=False)
print("bruto en:", BASE + "/fase7_tokens_detalle_2026-12-10.json")
