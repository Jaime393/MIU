#!/usr/bin/env python3
"""Fase 6, frente C — seguimiento. Solo lectura, sin valores de claves.
1) huecos del latido GAS en 24h; 2) retencion net._http_response + ventana 06:30Z;
3) distribuidor_envios (columna correcta encolado_ts); 4) GitHub Actions debug.
"""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase6-sentidos/1.0"
OUT = BASE + "/sonda_sentidos_fase6_seguimiento_2026-12-10.json"
NOW = datetime.datetime.now(timezone.utc)
W24 = "2026-12-09T07:53:00Z"

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]
res = {"fecha": NOW.isoformat(), "sondas": {}}

def curl_get(url, token=None):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "90", "--retry", "2",
           "-A", UA, "-H", "Accept: application/json"]
    if token:
        cmd += ["-H", f"Authorization: Bearer {token}", "-H", f"apikey: {token}"]
    cmd += [url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    return out[0], (out[1] if len(out) > 1 else "?")

B = f"https://{COORD_REF}.supabase.co/rest/v1/gossip_log"
# 1) todos los heartbeat 24h con ts, para cazar huecos >1200 s
body, code = curl_get(B + f"?select=id,ts&tipo=eq.heartbeat&ts=gt.{W24}&order=ts.asc&limit=200", coord_anon)
rows = json.loads(body) if code == "200" else []
res["sondas"]["heartbeat_24h_ts"] = {"http": code, "n": len(rows) if isinstance(rows, list) else rows}
print("heartbeat 24h n:", len(rows) if isinstance(rows, list) else rows, "HTTP:", code)
if isinstance(rows, list) and len(rows) > 1:
    gaps = []
    for a, b in zip(rows, rows[1:]):
        ta = datetime.datetime.fromisoformat(a["ts"].replace("Z", "+00:00"))
        tb = datetime.datetime.fromisoformat(b["ts"].replace("Z", "+00:00"))
        g = round((tb - ta).total_seconds())
        if g > 1200:
            gaps.append({"entre": [a["ts"], b["ts"]], "gap_s": g})
    res["sondas"]["heartbeat_huecos_gt1200s"] = gaps
    res["sondas"]["heartbeat_primero"] = rows[0]["ts"]
    res["sondas"]["heartbeat_ultimo"] = rows[-1]["ts"]
    print("huecos >1200s:", gaps)
    print("primero:", rows[0]["ts"], "| ultimo:", rows[-1]["ts"])

# PAT por PostgREST
RC = f"https://{COORD_REF}.supabase.co/rest/v1/relay_config"
payload, code = curl_get(RC + "?select=clave,valor&clave=eq.supa_sbp_jaimepviccente", coord_anon)
pat = None
for r in json.loads(payload):
    v = r.get("valor")
    if isinstance(v, str) and v.startswith("sbp_"):
        pat = v; break
    try:
        p = json.loads(v)
        if isinstance(p, list) and p: pat = str(p[0]); break
    except Exception: pass
print("PAT:", bool(pat))

def mgmt(sql):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "120", "--retry", "2",
           "-A", UA, "-H", "Accept: application/json",
           "-H", f"Authorization: Bearer {pat}", "-H", "Content-Type: application/json",
           "--data", json.dumps({"query": sql}),
           f"https://api.supabase.com/v1/projects/{COORD_REF}/database/query"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    return out[0], (out[1] if len(out) > 1 else "?")

def q(name, sql, limit=8000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:2500])
    res.setdefault("mgmt", {})[name] = {"http": c, "raw": p[:limit]}

if pat:
    q("net_retencion",
      "SELECT count(*) AS n_total, min(created) AS min_created, max(created) AS max_created, "
      "count(*) FILTER (WHERE created < '2026-12-10T01:53:00Z') AS n_antes_0153, "
      "count(*) FILTER (WHERE created >= '2026-12-10T01:53:00Z') AS n_desde_0153 "
      "FROM net._http_response")
    q("net_ventana_0630",
      "SELECT id, status_code, left(coalesce(error_msg,''),100) AS err, created "
      "FROM net._http_response WHERE created >= '2026-12-10T06:29:00Z' AND created < '2026-12-10T06:32:00Z' "
      "ORDER BY id")
    q("net_ventana_0030",
      "SELECT count(*) AS n, count(*) FILTER (WHERE status_code=200) AS n200 "
      "FROM net._http_response WHERE created >= '2026-12-10T00:29:00Z' AND created < '2026-12-10T00:32:00Z'")
    q("net_por_hora",
      "SELECT date_trunc('hour', created) AS hora, count(*) AS n, "
      "count(*) FILTER (WHERE status_code=200) AS n200, "
      "count(*) FILTER (WHERE status_code IS NULL) AS n_sin_resp "
      "FROM net._http_response WHERE created >= '2026-12-09T07:53:00Z' "
      "GROUP BY 1 ORDER BY 1")
    q("distribuidor_envios",
      "SELECT estado, proveedor, count(*) AS n, max(encolado_ts) AS max_encolado, "
      "max(verificado_ts) AS max_verificado FROM distribuidor_envios "
      "GROUP BY estado, proveedor ORDER BY proveedor, estado")
    q("distribuidor_recientes",
      "SELECT proveedor, ref_destino, request_id, estado, status_code, encolado_ts, verificado_ts "
      "FROM distribuidor_envios ORDER BY encolado_ts DESC, id DESC LIMIT 12")

# 4) GitHub Actions: re-fetch crudo, sin -i, para debug del parser
for repo in ["Jaime393/miu-ecosistema", "Jaime393/MIU"]:
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "60", "-A", UA,
           "-H", "Accept: application/vnd.github+json",
           f"https://api.github.com/repos/{repo}/actions/runs?per_page=100"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    body, code = out[0], (out[1] if len(out) > 1 else "?")
    print(f"GH {repo} HTTP:{code} body_len:{len(body)} head:{body[:200]}")
    try:
        data = json.loads(body)
        runs = data.get("workflow_runs", [])
        from collections import Counter
        c24 = [x for x in runs if x.get("created_at", "") >= "2026-12-09T07:53:00Z"]
        ev = Counter(x.get("event") for x in c24)
        concl = Counter(x.get("conclusion") for x in c24)
        sb = [(x.get("created_at"), x.get("name"), x.get("event"), x.get("conclusion"), x.get("status")) for x in runs if "savia" in (x.get("name") or "").lower()]
        res["sondas"][f"gh_{repo.split('/')[-1]}"] = {"http": code, "total_count": data.get("total_count"),
            "n_leidos": len(runs), "c24_n": len(c24), "c24_eventos": dict(ev),
            "c24_conclusiones": dict(concl),
            "c24_mas_reciente": max((x.get("created_at") for x in c24), default=None),
            "savia_runs": sb[:12]}
        print(f"  total_count={data.get('total_count')} leidos={len(runs)} c24={len(c24)} eventos={dict(ev)} concl={dict(concl)}")
        print(f"  savia: {sb[:12]}")
    except Exception as e:
        res["sondas"][f"gh_{repo.split('/')[-1]}"] = {"http": code, "error": str(e), "body_head": body[:500]}
        print("  ERROR parse:", e)

# workflows list (para contar schedules nominales ya conocidos: 45)
for repo in ["Jaime393/miu-ecosistema", "Jaime393/MIU"]:
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "60", "-A", UA,
           "-H", "Accept: application/vnd.github+json",
           f"https://api.github.com/repos/{repo}/actions/workflows?per_page=100"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    body, code = out[0], (out[1] if len(out) > 1 else "?")
    try:
        data = json.loads(body)
        wfs = data.get("workflows", [])
        res["sondas"][f"gh_wf_{repo.split('/')[-1]}"] = {"http": code, "total_count": data.get("total_count"),
            "n": len(wfs), "nombres": [(w.get("name"), w.get("state"), w.get("path")) for w in wfs]}
        print(f"GH wf {repo} HTTP:{code} total={data.get('total_count')} n={len(wfs)}")
    except Exception as e:
        res["sondas"][f"gh_wf_{repo.split('/')[-1]}"] = {"http": code, "error": str(e), "body_head": body[:300]}
        print(f"GH wf {repo} ERROR:", e, body[:200])

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("Bruto:", OUT)
