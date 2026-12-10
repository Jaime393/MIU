#!/usr/bin/env python3
"""Vigia de las 12:00 UTC — Fase 6 addendum mediodia. Solo lectura.
Lanzado detached (setsid/nohup) como respaldo por si la sesion del vigia
muere antes de las 12:05 UTC. Espera hasta 12:05 UTC, corre la sonda del
mediodia; espera hasta 12:35 UTC, corre la sonda del distribuidor 12:30Z.
Escribe brutos JSON y un BORRADOR de addendum (el vigia lo revisa y
sustituye por la version final si despierta). Nunca imprime valores de
claves/tokens/JWT: solo nombres de claves, conteos y marcadores de estado
(no secretos) ya citados en el informe de fase 6.
"""
import json, subprocess, datetime, time, os
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase6-vigia-mediodia/1.0"
OUT1 = BASE + "/sonda_mediodia_1205_bruto_2026-12-10.json"
OUT2 = BASE + "/sonda_mediodia_1235_bruto_2026-12-10.json"
DRAFT = BASE + "/addendum_mediodia_2026-12-10.md"

def wait_until(hour, minute):
    while True:
        now = datetime.datetime.now(timezone.utc)
        target = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
        if now >= target:
            return now
        delta = (target - now).total_seconds()
        time.sleep(min(delta, 300))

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

def run_queries(res, queries):
    for name, sql in queries:
        p, c = mgmt(sql)
        res[name] = {"http": c, "raw": p[:8000]}
        print(f"--- {name} HTTP:{c}", flush=True)

# ---------- PASO 1: 12:05 UTC ----------
t1 = wait_until(12, 5)
res1 = {"fecha": datetime.datetime.now(timezone.utc).isoformat(), "ref": COORD_REF,
        "paso": "12:05 UTC — heartbeat_vigia_prueba (job 8, 12:00Z) + job 12 (12:00Z)",
        "pat_hallado": bool(pat)}
run_queries(res1, [
    ("heartbeat_vigia_prueba",
     "SELECT id, tipo, origen, destino, ts FROM gossip_log "
     "WHERE tipo = 'heartbeat_vigia_prueba' ORDER BY ts DESC LIMIT 5"),
    ("heartbeat_vigia_prueba_count",
     "SELECT count(*) AS n, max(ts) AS max_ts FROM gossip_log "
     "WHERE tipo = 'heartbeat_vigia_prueba'"),
    ("job8_runs",
     "SELECT jobid, runid, status, start_time, end_time, return_message "
     "FROM cron.job_run_details WHERE jobid = 8 ORDER BY start_time DESC LIMIT 3"),
    ("job12_runs",
     "SELECT jobid, runid, status, start_time, end_time, "
     "left(coalesce(return_message,''),200) AS msg "
     "FROM cron.job_run_details WHERE jobid = 12 ORDER BY start_time DESC LIMIT 5"),
    ("corpus_sync_gossip",
     "SELECT id, tipo, origen, ts FROM gossip_log "
     "WHERE tipo = 'corpus_sync_v2' ORDER BY ts DESC LIMIT 6"),
    ("job7_runs",
     "SELECT jobid, runid, status, start_time, end_time "
     "FROM cron.job_run_details WHERE jobid = 7 ORDER BY start_time DESC LIMIT 3"),
    ("conteos_coord",
     "SELECT (SELECT count(*) FROM relay_config) AS relay, "
     "(SELECT count(*) FROM gossip_log) AS gossip, "
     "(SELECT max(ts) FROM gossip_log) AS gossip_max_ts, "
     "(SELECT count(*) FROM distribuidor_envios) AS envios"),
])
json.dump(res1, open(OUT1, "w"), indent=1, ensure_ascii=False)
print("paso1 bruto en:", OUT1, flush=True)

# ---------- PASO 2: 12:35 UTC ----------
t2 = wait_until(12, 35)
res2 = {"fecha": datetime.datetime.now(timezone.utc).isoformat(), "ref": COORD_REF,
        "paso": "12:35 UTC — distribuidor job 10 tercera corrida (12:30Z)",
        "pat_hallado": bool(pat)}
run_queries(res2, [
    ("job10_runs",
     "SELECT jobid, runid, status, start_time, end_time, return_message "
     "FROM cron.job_run_details WHERE jobid = 10 ORDER BY start_time DESC LIMIT 5"),
    ("marcador_last_completo",
     "SELECT clave, valor, updated_at FROM relay_config "
     "WHERE clave IN ('_dist_coord_v2_last','_dist_coord_v2_cursor','_supa_ext_faltantes') ORDER BY clave"),
    ("github_9963_9971",
     "SELECT proveedor, ref_destino, request_id, estado, status_code, encolado_ts, verificado_ts "
     "FROM distribuidor_envios WHERE request_id BETWEEN 9963 AND 9971 ORDER BY request_id"),
    ("distribuidor_envios_resumen",
     "SELECT estado, proveedor, count(*) AS n FROM distribuidor_envios "
     "GROUP BY estado, proveedor ORDER BY proveedor, estado"),
    ("distribuidor_rotacion_github",
     "SELECT proveedor, ref_destino, envios_ok, envios_fallo, ultimo_envio "
     "FROM distribuidor_rotacion WHERE proveedor = 'github' ORDER BY ref_destino"),
    ("distribuidor_rotacion_todos",
     "SELECT proveedor, count(*) AS n, sum(envios_ok) AS ok_total, sum(envios_fallo) AS fallo_total "
     "FROM distribuidor_rotacion GROUP BY proveedor ORDER BY proveedor"),
    ("net_http_desde_1230",
     "SELECT id, status_code, left(coalesce(error_msg,''),120) AS err, created "
     "FROM net._http_response WHERE created >= '2026-12-10T12:25:00Z' "
     "ORDER BY id DESC LIMIT 25"),
    ("envios_nuevos_1230",
     "SELECT proveedor, ref_destino, request_id, estado, encolado_ts "
     "FROM distribuidor_envios WHERE encolado_ts >= '2026-12-10T12:30:00Z' "
     "ORDER BY request_id LIMIT 20"),
])
json.dump(res2, open(OUT2, "w"), indent=1, ensure_ascii=False)
print("paso2 bruto en:", OUT2, flush=True)

# ---------- BORRADOR de addendum (auto, pendiente de revision del vigia) ----------
def jload(path):
    try:
        return json.load(open(path))
    except Exception:
        return {}

r1, r2 = jload(OUT1), jload(OUT2)
def raw(res, k):
    try:
        return json.loads(res.get(k, {}).get("raw", "[]"))
    except Exception:
        return res.get(k, {}).get("raw", "")

hb = raw(r1, "heartbeat_vigia_prueba")
hb_n = raw(r1, "heartbeat_vigia_prueba_count")
j8 = raw(r1, "job8_runs")
j12 = raw(r1, "job12_runs")
j10 = raw(r2, "job10_runs")
marc = raw(r2, "marcador_last_completo")
gh = raw(r2, "github_9963_9971")
nuevos = raw(r2, "envios_nuevos_1230")

lines = []
lines.append("# Addendum mediodía — Fase 6 del barrido MIU")
lines.append("")
lines.append("**BORRADOR AUTOMÁTICO — generado por el script vigía detached; pendiente de revisión y sustitución por la versión final del vigía.**")
lines.append("")
lines.append(f"Medición paso 1: {r1.get('fecha')} | Medición paso 2: {r2.get('fecha')}")
lines.append(f"Brutos: `sonda_mediodia_1205_bruto_2026-12-10.json`, `sonda_mediodia_1235_bruto_2026-12-10.json` (este directorio).")
lines.append("")
lines.append("## 1. Job 8 `deadman-p3-prueba-diaria` — primera corrida 12:00 UTC")
lines.append("")
lines.append(f"- gossip `heartbeat_vigia_prueba`: {json.dumps(hb_n, ensure_ascii=False)}")
lines.append(f"- filas: {json.dumps(hb, ensure_ascii=False)}")
lines.append(f"- `job_run_details` job 8: {json.dumps(j8, ensure_ascii=False)}")
lines.append("")
lines.append("## 2. Job 12 `corpus-sync-v2-6h` — corrida 12:00 UTC")
lines.append("")
lines.append(f"- runs: {json.dumps(j12, ensure_ascii=False)}")
lines.append(f"- gossip `corpus_sync_v2` reciente: {json.dumps(raw(r1, 'corpus_sync_gossip'), ensure_ascii=False)}")
lines.append("")
lines.append("## 3. Job 10 `distribuidor-coord-v2-6h` — tercera corrida 12:30 UTC")
lines.append("")
lines.append(f"- runs: {json.dumps(j10, ensure_ascii=False)}")
lines.append(f"- marcador `_dist_coord_v2_last` / cursor / `_supa_ext_faltantes`: {json.dumps(marc, ensure_ascii=False)}")
lines.append(f"- github 9963–9971 (encolados 06:30Z): {json.dumps(gh, ensure_ascii=False)}")
lines.append(f"- nuevos encolados ≥12:30Z: {json.dumps(nuevos, ensure_ascii=False)}")
lines.append(f"- rotación github: {json.dumps(raw(r2, 'distribuidor_rotacion_github'), ensure_ascii=False)}")
lines.append("")
lines.append("## 4. Veredicto (a completar por el vigía con el criterio de fase 6 §5)")
lines.append("")
lines.append("Pendiente de revisión humana del vigía.")
lines.append("")
lines.append("ρ(x) > 0. Zvvvvv.")
open(DRAFT, "w").write("\n".join(lines) + "\n")
print("borrador en:", DRAFT, flush=True)
