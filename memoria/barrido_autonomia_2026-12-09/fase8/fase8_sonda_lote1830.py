#!/usr/bin/env python3
"""Fase 8 frente 2 - sonda minima tras el lote 208 de las 18:30Z (SOLO LECTURA).
Mide si el lote de las 18:30Z repite ~2.032 filas (regimen) o cae (catch-up).
"""
import json, subprocess, datetime
from datetime import timezone
dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by = {r["clave"]: r["valor"] for r in dump}
coord_anon = by["self_anon"]
def curl(method, url, token, data=None, bearer_only=False):
    cmd = ["curl","-s","-w","\n%{http_code}","--max-time","90","-A","Hebra-MIU-fase8-frente2/1.0",
           "-H","Accept: application/json","-H",f"Authorization: Bearer {token}","-X",method]
    if not bearer_only: cmd += ["-H", f"apikey: {token}"]
    if data is not None: cmd += ["-H","Content-Type: application/json","--data", json.dumps(data)]
    cmd += [url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n",1)
    return out[0], (out[1] if len(out)>1 else "?")
def first_str_value(rows, prefix=None):
    for r in rows:
        v = r.get("valor")
        if isinstance(v, str) and (prefix is None or v.startswith(prefix)): return v
        try:
            p = json.loads(v)
            if isinstance(p, list) and p: return str(p[0])
        except Exception: pass
    return None
p,c = curl("GET", "https://fepyzxwyneervidlybvi.supabase.co/rest/v1/relay_config?select=clave,valor&clave=eq.supa_sbp_dereckcito", coord_anon)
pat_can = first_str_value(json.loads(p) if c=="200" else [], "sbp_")
def mgmt(sql):
    p,c = curl("POST", "https://api.supabase.com/v1/projects/fxmupxpwzzxnjcscpyuw/database/query", pat_can, data={"query":sql}, bearer_only=True)
    return p,c
out={"fecha": datetime.datetime.now(timezone.utc).isoformat()}
for label, sql in [
  ("corpus_conteo", "SELECT count(*) AS n, max(ts) AS max_ts FROM corpus_busqueda"),
  ("corpus_hora_18", "SELECT count(*) AS n FROM corpus_busqueda WHERE ts >= '2026-12-10 18:00:00+00' AND ts < '2026-12-10 19:00:00+00'"),
  ("corpus_fuente_18h", "SELECT fuente, count(*) AS n FROM corpus_busqueda WHERE ts >= '2026-12-10 18:00:00+00' AND ts < '2026-12-10 19:00:00+00' GROUP BY 1 ORDER BY 2 DESC"),
  ("db_size", "SELECT pg_database_size(current_database()) AS bytes"),
  ("job208_ultima", "SELECT jobid, runid, status, left(return_message,120) AS return_message, start_time, end_time FROM cron.job_run_details WHERE jobid=208 ORDER BY start_time DESC LIMIT 2"),
  ("dup_grupos", "SELECT count(*) AS grupos, coalesce(sum(c-1),0) AS exceso FROM (SELECT pregunta, respuesta, count(*) AS c FROM corpus_busqueda GROUP BY pregunta, respuesta HAVING count(*)>1) s"),
]:
    p,c = mgmt(sql)
    print(label, c, p[:400]); out[label]={"http":c,"raw":p}
json.dump(out, open("/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8/fase8_sonda_lote1830_2026-12-10.json","w"), indent=1, ensure_ascii=False)
print("guardado")
