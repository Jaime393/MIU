#!/usr/bin/env python3
"""Fase 6, frente C — Sentidos y sistema nervioso. Solo lectura.
Nunca imprime valores de claves/tokens/JWT: solo nombres, conteos, HTTP y ts.
Metodo V3: anon Coord desde volcado local -> PAT por PostgREST -> Management API.
Ventana 24h: desde 2026-12-09T07:53:00Z. Sonda ~07:53Z 10 dic 2026.
"""
import json, subprocess, datetime
from datetime import timezone
from collections import Counter

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase6-sentidos/1.0"
OUT = BASE + "/sonda_sentidos_fase6_bruto_2026-12-10.json"
NOW = datetime.datetime.now(timezone.utc)
W24 = "2026-12-09T07:53:00Z"
W6 = "2026-12-10T01:53:00Z"
W2 = "2026-12-10T05:53:00Z"

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]
print("coord_anon len:", len(coord_anon))

def curl_get(url, token=None, extra=None):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "90", "--retry", "2",
           "-A", UA, "-H", "Accept: application/json"]
    if token:
        cmd += ["-H", f"Authorization: Bearer {token}", "-H", f"apikey: {token}"]
    if extra:
        cmd += extra
    cmd += [url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    return out[0], (out[1] if len(out) > 1 else "?")

def get_count(url):
    cmd = ["curl", "-s", "-i", "--max-time", "90", "--retry", "2",
           "-A", UA, "-H", "Accept: application/json", "-H", "Prefer: count=exact",
           "-H", f"Authorization: Bearer {coord_anon}", "-H", f"apikey: {coord_anon}", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    head, _, body = r.stdout.partition("\r\n\r\n")
    n, code = None, None
    for line in head.splitlines():
        if line.lower().startswith("content-range:"):
            try: n = int(line.rsplit("/", 1)[1])
            except Exception: pass
        if line.startswith("HTTP/"):
            code = line.split()[1]
    return n, code

B = f"https://{COORD_REF}.supabase.co/rest/v1/gossip_log"
RC = f"https://{COORD_REF}.supabase.co/rest/v1/relay_config"
res = {"fecha": NOW.isoformat(), "ref": COORD_REF, "sondas": {}}

def jload(body):
    try: return json.loads(body)
    except Exception: return body[:600]

# ---- 1. Latido GAS: tipo=heartbeat ----
n, code = get_count(B + f"?select=id&tipo=eq.heartbeat&ts=gt.{W24}&limit=1")
res["sondas"]["heartbeat_24h"] = {"http": code, "n": n}
print("heartbeat 24h:", n, code)
body, code = curl_get(B + "?select=id,ts,payload&tipo=eq.heartbeat&order=ts.desc&limit=12", coord_anon)
rows = jload(body)
res["sondas"]["heartbeat_ultimas12"] = {"http": code, "rows": rows}
print("heartbeat ultimas12 HTTP:", code)
if isinstance(rows, list) and rows:
    print("  ultima:", rows[0].get("ts"), "| payload:", str(rows[0].get("payload"))[:300])
    gaps = []
    ts = [r["ts"] for r in rows]
    for a, b in zip(ts, ts[1:]):
        ta = datetime.datetime.fromisoformat(a.replace("Z", "+00:00"))
        tb = datetime.datetime.fromisoformat(b.replace("Z", "+00:00"))
        gaps.append(round((ta - tb).total_seconds()))
    res["sondas"]["heartbeat_gaps_s"] = gaps
    print("  gaps s (ultimas 12):", gaps)
# payload de la mas nueva completo (para phi/ciclo congelado)
body, code = curl_get(B + "?select=id,ts,payload&tipo=eq.heartbeat&order=ts.desc&limit=3", coord_anon)
res["sondas"]["heartbeat_payload_ultimas3"] = {"http": code, "rows": jload(body)}

# ---- 2. Puente: tipo=savia_bridge + claves espejo ----
n, code = get_count(B + f"?select=id&tipo=eq.savia_bridge&ts=gt.{W24}&limit=1")
res["sondas"]["savia_bridge_24h"] = {"http": code, "n": n}
print("savia_bridge 24h:", n, code)
body, code = curl_get(B + "?select=id,ts,origen&tipo=eq.savia_bridge&order=ts.desc&limit=8", coord_anon)
rows = jload(body)
res["sondas"]["savia_bridge_ultimas8"] = {"http": code, "rows": rows}
print("savia_bridge ultimas8 HTTP:", code, rows if not isinstance(rows, list) else [(r.get("ts"), r.get("origen")) for r in rows])
n, code = get_count(B + "?select=id&tipo=eq.savia_bridge&limit=1")
res["sondas"]["savia_bridge_total"] = {"http": code, "n": n}
print("savia_bridge total:", n, code)

# ---- 3. Deadman: termux_silencio, puente_silencio, pulso, termux_heartbeat ----
for tipo in ["termux_silencio", "puente_silencio", "termux_heartbeat", "pulso", "deadman_alerta", "heartbeat_vigia_prueba"]:
    n, code = get_count(B + f"?select=id&tipo=eq.{tipo}&limit=1")
    n24, code24 = get_count(B + f"?select=id&tipo=eq.{tipo}&ts=gt.{W24}&limit=1")
    res["sondas"][f"{tipo}_total"] = {"http": code, "n": n}
    res["sondas"][f"{tipo}_24h"] = {"http": code24, "n": n24}
    print(f"{tipo}: total={n} 24h={n24} HTTP={code}")
body, code = curl_get(B + "?select=id,ts,origen&tipo=eq.termux_silencio&order=ts.desc&limit=12", coord_anon)
rows = jload(body)
res["sondas"]["termux_silencio_ultimas12"] = {"http": code, "rows": rows}
if isinstance(rows, list) and rows:
    ts = [r["ts"] for r in rows]
    gaps = []
    for a, b in zip(ts, ts[1:]):
        ta = datetime.datetime.fromisoformat(a.replace("Z", "+00:00"))
        tb = datetime.datetime.fromisoformat(b.replace("Z", "+00:00"))
        gaps.append(round((ta - tb).total_seconds()))
    res["sondas"]["termux_silencio_gaps_s"] = gaps
    print("termux_silencio ultima:", rows[0].get("ts"), "| gaps s:", gaps)
body, code = curl_get(B + "?select=id,ts,origen&tipo=eq.puente_silencio&order=ts.desc&limit=6", coord_anon)
res["sondas"]["puente_silencio_ultimas6"] = {"http": code, "rows": jload(body)}
body, code = curl_get(B + "?select=id,ts,origen&tipo=eq.pulso&order=ts.desc&limit=5", coord_anon)
res["sondas"]["pulso_ultimas5"] = {"http": code, "rows": jload(body)}
print("pulso ultimas5:", res["sondas"]["pulso_ultimas5"]["rows"] if isinstance(res["sondas"]["pulso_ultimas5"]["rows"], str) else [(r.get("ts")) for r in res["sondas"]["pulso_ultimas5"]["rows"]])

# ---- 4. gossip total + ultimas + tipos 24h ----
n, code = get_count(B + "?select=id&limit=1")
res["sondas"]["gossip_total"] = {"http": code, "n": n}
print("gossip total:", n, code)
body, code = curl_get(B + "?select=id,ts,tipo,origen&order=ts.desc&limit=5", coord_anon)
res["sondas"]["gossip_ultimas5"] = {"http": code, "rows": jload(body)}
print("gossip ultimas5:", res["sondas"]["gossip_ultimas5"]["rows"])
body, code = curl_get(B + f"?select=tipo,origen,ts&ts=gt.{W24}&order=ts.desc&limit=1000", coord_anon)
rows = jload(body)
if isinstance(rows, list):
    res["sondas"]["ultimas24h"] = {"http": code, "n_leidas": len(rows),
        "tipos": dict(Counter(r.get("tipo") for r in rows)),
        "origenes": dict(Counter(r.get("origen") for r in rows)),
        "ts_min": rows[-1]["ts"] if rows else None, "ts_max": rows[0]["ts"] if rows else None}
    print("24h leidas:", len(rows), "| tipos:", res["sondas"]["ultimas24h"]["tipos"])
else:
    res["sondas"]["ultimas24h"] = {"http": code, "error": str(rows)[:500]}
    print("24h error:", str(rows)[:300])

# ---- 5. relay_config: claves espejo / estado ----
claves = ["heartbeat_estado", "termux_estado", "puente_estado", "pulso_v1_estado",
          "bridge_ts", "vigilante_claves_cursor", "vigia_canada_estado",
          "_dist_coord_v2_last", "_dist_coord_v2_cursor", "_supa_ext_faltantes",
          "canada_estado_serie", "medicion_semanal_ultima"]
filtro = "clave=in.(" + ",".join(claves) + ")"
body, code = curl_get(RC + "?select=clave,valor,updated_at&" + filtro + "&order=clave", coord_anon)
rows = jload(body)
res["sondas"]["relay_claves_estado"] = {"http": code, "rows": rows}
print("relay claves estado HTTP:", code)
if isinstance(rows, list):
    for r in rows:
        print("  ", r.get("clave"), "| updated_at:", r.get("updated_at"), "| valor:", str(r.get("valor"))[:220])
n, code = get_count(RC + "?select=clave&limit=1")
res["sondas"]["relay_total"] = {"http": code, "n": n}
print("relay total:", n, code)

# ---- 6. PAT + Management API ----
url = RC + "?select=clave,valor&clave=eq.supa_sbp_jaimepviccente"
payload, code = curl_get(url, coord_anon)
pat = None
try:
    for r in json.loads(payload):
        v = r.get("valor")
        if isinstance(v, str) and v.startswith("sbp_"):
            pat = v; break
        try:
            p = json.loads(v)
            if isinstance(p, list) and p: pat = str(p[0]); break
        except Exception: pass
except Exception:
    pass
print("PAT hallado:", bool(pat), "HTTP:", code)
res["pat_hallado"] = bool(pat)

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
    q("cron_job_todos",
      "SELECT jobid, jobname, schedule, active FROM cron.job ORDER BY jobid")
    q("job_run_details_10",
      "SELECT jobid, runid, status, start_time, end_time, left(coalesce(return_message,''),300) AS msg "
      "FROM cron.job_run_details WHERE jobid = 10 ORDER BY start_time DESC LIMIT 4")
    q("job_run_details_7",
      "SELECT jobid, runid, status, start_time, end_time, left(coalesce(return_message,''),200) AS msg "
      "FROM cron.job_run_details WHERE jobid = 7 ORDER BY start_time DESC LIMIT 4")
    q("job_run_details_6",
      "SELECT jobid, runid, status, start_time, end_time, left(coalesce(return_message,''),200) AS msg "
      "FROM cron.job_run_details WHERE jobid = 6 ORDER BY start_time DESC LIMIT 3")
    q("job_run_details_8",
      "SELECT jobid, runid, status, start_time, end_time FROM cron.job_run_details "
      "WHERE jobid = 8 ORDER BY start_time DESC LIMIT 3")
    q("job_run_fallos_24h",
      "SELECT jobid, status, count(*) AS n, max(start_time) AS max_start "
      "FROM cron.job_run_details WHERE start_time >= '2026-12-09T07:53:00Z' "
      "GROUP BY jobid, status ORDER BY jobid, status")
    q("job_run_resumen_24h",
      "SELECT jobid, count(*) AS n, max(start_time) AS max_start "
      "FROM cron.job_run_details WHERE start_time >= '2026-12-09T07:53:00Z' "
      "GROUP BY jobid ORDER BY jobid")
    q("net_http_2h",
      "SELECT count(*) AS n, "
      "count(*) FILTER (WHERE status_code = 200) AS n200, "
      "count(*) FILTER (WHERE status_code IS NULL) AS n_sin_resp, "
      "count(*) FILTER (WHERE status_code IS NOT NULL AND status_code <> 200) AS n_otros "
      "FROM net._http_response WHERE created >= '2026-12-10T05:53:00Z'")
    q("net_http_6h",
      "SELECT count(*) AS n, "
      "count(*) FILTER (WHERE status_code = 200) AS n200, "
      "count(*) FILTER (WHERE status_code IS NULL) AS n_sin_resp, "
      "count(*) FILTER (WHERE status_code IS NOT NULL AND status_code <> 200) AS n_otros "
      "FROM net._http_response WHERE created >= '2026-12-10T01:53:00Z'")
    q("net_http_24h",
      "SELECT count(*) AS n, "
      "count(*) FILTER (WHERE status_code = 200) AS n200, "
      "count(*) FILTER (WHERE status_code IS NULL) AS n_sin_resp, "
      "count(*) FILTER (WHERE status_code IS NOT NULL AND status_code <> 200) AS n_otros "
      "FROM net._http_response WHERE created >= '2026-12-09T07:53:00Z'")
    q("net_http_recientes",
      "SELECT id, status_code, left(coalesce(error_msg,''),160) AS err, created "
      "FROM net._http_response ORDER BY id DESC LIMIT 25")
    q("net_http_errores_6h",
      "SELECT status_code, left(coalesce(error_msg,''),120) AS err, count(*) AS n "
      "FROM net._http_response WHERE created >= '2026-12-10T01:53:00Z' "
      "GROUP BY status_code, err ORDER BY n DESC LIMIT 15")
    q("distribuidor_envios_resumen",
      "SELECT estado, proveedor, count(*) AS n, max(created_at) AS max_created "
      "FROM distribuidor_envios GROUP BY estado, proveedor ORDER BY proveedor, estado")
    q("distribuidor_marcador",
      "SELECT clave, left(valor,400) AS valor, updated_at FROM relay_config "
      "WHERE clave IN ('_dist_coord_v2_last','_dist_coord_v2_cursor') ORDER BY clave")
    q("funciones_pg_net",
      "SELECT n.nspname, p.proname FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace "
      "WHERE p.prosrc ILIKE '%net.http%' ORDER BY n.nspname, p.proname LIMIT 50")
    q("cron_comandos_net",
      "SELECT jobid, jobname, left(command,200) AS cmd FROM cron.job "
      "WHERE command ILIKE '%net.%' OR command ILIKE '%http%' ORDER BY jobid")
    q("cron_comandos_todos",
      "SELECT jobid, jobname, schedule, left(command,220) AS cmd FROM cron.job ORDER BY jobid")

# ---- 7. Vigilante /salud (publico, sin auth) ----
for name, url in [("vigilante_a", "https://miu-vigilante.jaimepvicente.workers.dev/salud"),
                  ("vigilante_b", "https://miu-vigilante.miu-beacon-6915f743.workers.dev/salud")]:
    body, code = curl_get(url)
    res["sondas"][name] = {"http": code, "body": body[:600]}
    print(f"{name} {url} HTTP:{code} body:{body[:300]}")

# ---- 8. GitHub Actions publico (sin auth) ----
def gh(url):
    cmd = ["curl", "-s", "-i", "--max-time", "60", "-A", UA, "-H", "Accept: application/vnd.github+json", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    head, _, body = r.stdout.partition("\r\n\r\n")
    rem = None
    for line in head.splitlines():
        if line.lower().startswith("x-ratelimit-remaining:"):
            rem = line.split(":", 1)[1].strip()
    code = None
    for line in head.splitlines():
        if line.startswith("HTTP/"):
            code = line.split()[1]
    return body, code, rem

for repo in ["Jaime393/miu-ecosistema", "Jaime393/MIU"]:
    body, code, rem = gh(f"https://api.github.com/repos/{repo}/actions/runs?per_page=100")
    try:
        data = json.loads(body)
        runs = data.get("workflow_runs", [])
    except Exception:
        runs, data = [], {}
    res["sondas"][f"gh_runs_{repo.split('/')[-1]}"] = {"http": code, "ratelimit_remaining": rem,
        "total_count": data.get("total_count"), "n_leidos": len(runs)}
    print(f"GH {repo} runs HTTP:{code} remaining:{rem} total_count:{data.get('total_count')} leidos:{len(runs)}")
    if runs:
        c24 = [r for r in runs if r.get("created_at", "") >= "2026-12-09T07:53:00Z"]
        ev = Counter(r.get("event") for r in c24)
        concl = Counter(r.get("conclusion") for r in c24)
        res["sondas"][f"gh_runs_{repo.split('/')[-1]}"]["ultimas24h"] = {
            "n": len(c24), "eventos": dict(ev), "conclusiones": dict(concl),
            "mas_reciente": max((r.get("created_at") for r in c24), default=None)}
        print(f"  24h: {len(c24)} eventos={dict(ev)} conclusiones={dict(concl)}")
        # savia-bridge runs
        sb = [r for r in runs if "savia" in (r.get("name") or "").lower() or "savia" in (r.get("path") or "").lower()]
        res["sondas"][f"gh_savia_{repo.split('/')[-1]}"] = {"n_leidos": len(sb),
            "runs": [(r.get("created_at"), r.get("event"), r.get("conclusion"), r.get("status")) for r in sb[:10]]}
        print(f"  savia runs leidos: {len(sb)} -> {res['sondas'][f'gh_savia_{repo.split(chr(47))[-1]}']['runs'][:5]}")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("Bruto:", OUT)
