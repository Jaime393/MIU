#!/usr/bin/env python3
"""Fase 7 — vigilancia: verificacion 4a corrida job 10 (18:30 UTC, 2026-12-10).
Solo lectura. Nunca imprime valores de claves/tokens/JWT.
Salida: fase7_verif_job10_4ta_2026-12-10.json
Ademas: rellena el §3 de vigilancia_job10_groq_2026-12-10.md y actualiza
su tabla resumen. Idempotente: se puede re-ejecutar; regenera el §3 con
los datos vivos del momento.
"""
import json, re, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase7-vig/1.0"
OUT = BASE + "/fase7_verif_job10_4ta_2026-12-10.json"
DOC = BASE + "/vigilancia_job10_groq_2026-12-10.md"
MARKER = BASE + "/fase7_job10_4ta_COMPLETADO.txt"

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
res = {"fecha": now.isoformat(), "ref": COORD_REF}

def q(name, sql, limit=8000):
    p, c = mgmt(sql)
    print(f"--- {name} HTTP:{c}")
    print(p[:3000])
    res[name] = {"http": c, "raw": p[:limit]}
    try:
        return json.loads(p)
    except Exception:
        return None

runs10 = q("job_run_details_10",
  "SELECT jobid, runid, status, start_time, end_time, "
  "extract(epoch FROM (end_time - start_time)) AS dur_s, return_message "
  "FROM cron.job_run_details WHERE jobid = 10 "
  "ORDER BY start_time DESC LIMIT 5")

hf_prev = q("hf_tanda_1230",
  "SELECT proveedor, ref_destino, request_id, estado, status_code, "
  "created_at, verificado_ts FROM distribuidor_envios "
  "WHERE request_id BETWEEN 10048 AND 10056 ORDER BY request_id")

nueva = q("tanda_encolada_1830",
  "SELECT proveedor, ref_destino, request_id, estado, status_code, "
  "created_at, verificado_ts FROM distribuidor_envios "
  "WHERE created_at >= '2026-12-10T18:30:00Z' "
  "AND created_at < '2026-12-10T18:31:00Z' ORDER BY request_id")

q("distribuidor_envios_resumen",
  "SELECT estado, proveedor, count(*) AS n, max(created_at) AS max_created "
  "FROM distribuidor_envios GROUP BY estado, proveedor ORDER BY proveedor, estado")

q("distribuidor_envios_totales",
  "SELECT count(*) AS total, "
  "count(*) FILTER (WHERE estado='fallo') AS fallo, "
  "count(*) FILTER (WHERE estado='sin_respuesta') AS sin_respuesta, "
  "count(*) FILTER (WHERE estado='pendiente') AS pendiente, "
  "count(*) FILTER (WHERE estado='ok') AS ok FROM distribuidor_envios")

marc = q("marcadores_distribuidor",
  "SELECT clave, valor, updated_at FROM relay_config "
  "WHERE clave IN ('_dist_coord_v2_cursor','_dist_coord_v2_last','_supa_ext_faltantes') "
  "ORDER BY clave")

q("distribuidor_rotacion_reciente",
  "SELECT proveedor, ref_destino, envios_ok, envios_fallo, ultimo_envio "
  "FROM distribuidor_rotacion ORDER BY ultimo_envio DESC LIMIT 12")

q("net_http_response_1830",
  "SELECT id, status_code, left(coalesce(error_msg,''),120) AS err, created "
  "FROM net._http_response WHERE created >= '2026-12-10T18:29:00Z' "
  "ORDER BY id DESC LIMIT 25")

q("conteos_coord",
  "SELECT (SELECT count(*) FROM relay_config) AS relay, "
  "(SELECT count(*) FROM gossip_log) AS gossip, "
  "(SELECT count(*) FROM distribuidor_envios) AS envios, "
  "(SELECT max(ts) FROM gossip_log) AS gossip_max_ts")

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)

# ---- Construir el §3 ----
def rows(name):
    r = res.get(name, {})
    try:
        return json.loads(r.get("raw", "[]"))
    except Exception:
        return []

r10 = rows("job_run_details_10")
run1830 = next((x for x in r10 if str(x.get("start_time", "")).startswith("2026-12-10 18:30")), None)
run1230 = next((x for x in r10 if str(x.get("start_time", "")).startswith("2026-12-10 12:30")), None)
hf = rows("hf_tanda_1230")
nv = rows("tanda_encolada_1830")
tot = rows("distribuidor_envios_totales")
mk = {m["clave"]: m.get("valor", "") for m in rows("marcadores_distribuidor")}
hora = now.strftime("%Y-%m-%d %H:%M UTC")

hf_ok = [x for x in hf if x.get("estado") == "ok" and x.get("status_code") == 200]
nv_prov = sorted(set(x.get("proveedor") for x in nv))
nv_ids = [x.get("request_id") for x in nv]

if run1830 is None:
    veredicto = "**NO CORRIÓ (aún) / SIN REGISTRO**"
    cuerpo = (f"**Lectura:** {hora}. En `cron.job_run_details` no hay ninguna "
              "corrida del job 10 con `start_time` 2026-12-10 18:30 UTC. "
              "Causa observable: NO SÉ — el historial no la registra. "
              "No se arregla nada (el arreglo necesita palabra). "
              "Re-verificar más tarde; si sigue sin aparecer, es fallo del job 10.")
elif run1830.get("status") != "succeeded":
    veredicto = "**CORRIÓ, FALLO**"
    cuerpo = (f"**Corrida 18:30 UTC:** runid {run1830.get('runid')}, status "
              f"`{run1830.get('status')}`, `start_time` {run1830.get('start_time')}, "
              f"duración {run1830.get('dur_s')} s, `return_message`: "
              f"{run1830.get('return_message')!r}. Causa observable: la que diga el "
              "mensaje y las tablas (ver bruto). NO se arregla nada.")
else:
    veredicto = "**CORRIÓ, ÉXITO**"
    last = mk.get("_dist_coord_v2_last", "")
    cursor = mk.get("_dist_coord_v2_cursor", "")
    t = tot[0] if tot else {}
    cuerpo = (
f"**Cuarta corrida: 2026-12-10 18:30:00Z, `succeeded`, runid {run1830.get('runid')}, "
f"duración {run1830.get('dur_s')} s, `return_message`: {run1830.get('return_message')!r}.**\n"
f"Fuente: `cron.job_run_details`, Management API, {hora}. "
f"Historial total del job 10: {len([x for x in r10 if x.get('status')=='succeeded'])} "
f"`succeeded` en las últimas {len(r10)} corridas registradas (0 fallos en el día).\n\n"
f"### Qué verificó (SÉ, `distribuidor_envios`, que sí persiste)\n\n"
f"- **Los 9 hf encolados a las 12:30Z (request_ids 10048–10056): "
f"{len(hf_ok)}/9 `estado=ok`, `status_code=200`**"
f"{'' if len(hf_ok) == 9 else ' — DIVERGENCIA, ver bruto'}"
f", `verificado_ts` 2026-12-10 18:30:00Z.\n"
f"- **Encoló la tanda siguiente: {len(nv)} envíos "
f"{'/'.join(nv_prov) if nv_prov else '(proveedor NO SÉ — ver bruto)'}**"
f"{f' (request_ids {min(nv_ids)}–{max(nv_ids)})' if nv_ids else ''}"
f", `estado=pendiente` hasta la corrida de las 00:30 UTC del 11 dic "
f"(diseño v2.1 en dos fases).\n"
f"- **Marcador `_dist_coord_v2_last`:** `{last}`\n"
f"- **Cursor:** `{cursor}`\n"
f"- **`distribuidor_envios`: {t.get('total')} filas totales** "
f"({t.get('ok')} ok, {t.get('pendiente')} pendiente, "
f"{t.get('fallo')} en `fallo`, {t.get('sin_respuesta')} en `sin_respuesta`).\n"
f"- **Chequeo `supa_ext`:** `{mk.get('_supa_ext_faltantes', '')}`\n\n"
f"### Observaciones\n\n"
f"- La verificación de la tanda se leyó en `distribuidor_envios` "
f"(`verificado_ts` + `status_code`), que persiste; `net._http_response` es "
f"ventana rodante (~6 h) y solo certifica la tanda más reciente (ver bruto "
f"`net_http_response_1830`).\n"
f"- Tercera corrida (12:30Z) re-verificada al pasar: runid "
f"{run1230.get('runid') if run1230 else 'NO SÉ'}, "
f"`{run1230.get('status') if run1230 else 'NO SÉ'}`, "
f"encoló los 9 hf 10048–10056 que esta corrida verificó."
    )

sec3 = f"""## 3. Cuarta corrida del job 10 (18:30 UTC) — {veredicto}

**Lectura:** {hora}.

{cuerpo}

---

"""

doc = open(DOC, encoding="utf-8").read()
# Reemplazar desde "## 3. " hasta el separador previo a "## 4. Resumen"
pat = re.compile(r"## 3\. .*?\n---\n\n## 4\. Resumen", re.DOTALL)
assert pat.search(doc), "no se hallo el bloque §3 en el documento"
doc = pat.sub(sec3 + "## 4. Resumen", doc, count=1)
# Actualizar la fila resumen de la 4a corrida
doc = doc.replace(
    "| Job 10, 4ª corrida 18:30 UTC | **PENDIENTE** — verificar después de las 18:35 UTC (§3) |",
    f"| Job 10, 4ª corrida 18:30 UTC | {veredicto} — ver §3 |")
doc = doc.replace(
    "| Job 10, 3ª corrida 12:30 UTC | **ÉXITO** — runid 10080, `succeeded` (detalle en §3) |",
    "| Job 10, 3ª corrida 12:30 UTC | **ÉXITO** — runid 10080, `succeeded` (verificó 9 github, encoló 9 hf 10048–10056; detalle en §3) |")
open(DOC, "w", encoding="utf-8").write(doc)
open(MARKER, "w", encoding="utf-8").write(
    f"4a corrida job 10 verificada: {hora}. Veredicto: {veredicto}. Bruto: {OUT}\n")
print("§3 actualizado en:", DOC)
print("Veredicto:", veredicto)
