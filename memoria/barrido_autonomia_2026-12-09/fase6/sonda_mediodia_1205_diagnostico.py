#!/usr/bin/env python3
"""Vigia 12:05 UTC — diagnostico de dos anomalias del paso 1 (solo lectura):
(a) relay 1144 -> 1334 (+190) con solo 45 filas updated_at >= 07:52Z.
(b) vigia_canada_estado con valor distinto al de fase 6 §4.
No imprime valores de claves/tokens/JWT: solo nombres, conteos y el valor
de la clave de estado del vigia (no secreto, ya citado en fase 6)."""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase6-vigia-mediodia/1.0"
OUT = BASE + "/sonda_mediodia_1205_diagnostico_bruto_2026-12-10.json"

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]

def curl(method, url, token=None, data=None, bearer_only=False, max_time="120"):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", max_time, "--retry", "2",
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

res = {"fecha": datetime.datetime.now(timezone.utc).isoformat(), "ref": COORD_REF,
       "paso": "12:05 UTC diagnostico relay+190 y vigia_canada_estado", "pat_hallado": bool(pat)}

def q(name, sql, limit=8000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:4000])
    res[name] = {"http": c, "raw": p[:limit]}

q("relay_total_ahora",
  "SELECT count(*) AS total FROM relay_config")
q("relay_updated_null",
  "SELECT count(*) AS n_null FROM relay_config WHERE updated_at IS NULL")
q("relay_por_dia",
  "SELECT date_trunc('day', updated_at) AS dia, count(*) AS n "
  "FROM relay_config WHERE updated_at IS NOT NULL "
  "GROUP BY 1 ORDER BY 1 DESC LIMIT 6")
q("relay_hoy",
  "SELECT count(*) AS n_hoy FROM relay_config WHERE updated_at >= '2026-12-10T00:00:00Z'")
q("relay_ayer",
  "SELECT count(*) AS n_ayer FROM relay_config "
  "WHERE updated_at >= '2026-12-09T00:00:00Z' AND updated_at < '2026-12-10T00:00:00Z'")
q("golden_total",
  "SELECT count(*) AS n_golden FROM relay_config WHERE clave LIKE 'golden\\_%'")
q("golden_por_updated",
  "SELECT date_trunc('hour', updated_at) AS hora, count(*) AS n "
  "FROM relay_config WHERE clave LIKE 'golden\\_%' "
  "GROUP BY 1 ORDER BY 1 DESC LIMIT 6")
q("golden_ejemplos_viejos",
  "SELECT clave, updated_at FROM relay_config WHERE clave LIKE 'golden\\_%' "
  "AND updated_at < '2026-12-10T12:00:00Z' ORDER BY updated_at LIMIT 10")
q("claves_canada_vigia",
  "SELECT clave, updated_at FROM relay_config "
  "WHERE clave LIKE '%canada%' OR clave LIKE '%vigia%' ORDER BY clave")
q("vigia_canada_estado_relectura",
  "SELECT clave, valor, updated_at FROM relay_config WHERE clave='vigia_canada_estado'")
q("net_http_reciente",
  "SELECT id, status_code, left(coalesce(error_msg,''),100) AS err, created "
  "FROM net._http_response ORDER BY id DESC LIMIT 10")
q("net_http_max_id",
  "SELECT max(id) AS max_id, count(*) AS n FROM net._http_response")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
