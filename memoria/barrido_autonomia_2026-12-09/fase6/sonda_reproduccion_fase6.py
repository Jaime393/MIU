#!/usr/bin/env python3
"""Fase 6 frente F — REPRODUCCION Y ESQUELETO. Solo lectura.
Re-mide: relay_config conteo y nombres (select=clave solamente, NUNCA valor),
gossip_log conteo + fila mas nueva, existencia por nombre de los 5 origenes D-1
y los 6 secretos D-2, punteros barrido_fase5_*, claves nuevas desde fase 5,
marcadores de replica/serie Canada. Nunca imprime valores de claves/tokens/JWT.
"""
import json, subprocess, datetime
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase6-reproduccion/1.0"
OUT = BASE + "/sonda_reproduccion_fase6_bruto_2026-12-10.json"

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]

def curl(url, max_time="60"):
    cmd = ["curl", "-s", "-D", "-", "-o", "/tmp/fase6_repro_body.json",
           "--max-time", max_time, "--retry", "2",
           "-A", UA, "-H", "Accept: application/json",
           "-H", f"Authorization: Bearer {coord_anon}",
           "-H", f"apikey: {coord_anon}",
           "-H", "Prefer: count=exact", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    headers = r.stdout
    code = None
    cr = None
    for line in headers.splitlines():
        if line.lower().startswith("http/"):
            code = line.split()[1]
        if line.lower().startswith("content-range:"):
            cr = line.split(":", 1)[1].strip()
    body = open("/tmp/fase6_repro_body.json").read()
    return code, cr, body

res = {"fecha_utc": datetime.datetime.now(timezone.utc).isoformat(), "ref": COORD_REF}
B = f"https://{COORD_REF}.supabase.co/rest/v1"

# 1. relay_config conteo exacto (solo clave, limit 0)
code, cr, _ = curl(B + "/relay_config?select=clave&limit=0")
res["relay_count"] = {"http": code, "content_range": cr}

# 2. todos los nombres de clave, paginado (select=clave solamente)
nombres = []
offset = 0
while True:
    code, cr, body = curl(B + f"/relay_config?select=clave&order=clave.asc&limit=1000&offset={offset}")
    if code not in ("200", "206"):
        res["relay_nombres_error"] = {"http": code, "offset": offset}
        break
    rows = json.loads(body) if body.strip() else []
    nombres.extend(r["clave"] for r in rows)
    if len(rows) < 1000:
        break
    offset += 1000
res["relay_nombres_total"] = len(nombres)
res["relay_nombres_http"] = code
res["relay_nombres"] = sorted(nombres)

# 3. claves con updated_at >= 2026-12-10T02:00Z (cierre fase 5) — solo clave+updated_at
code, cr, body = curl(B + "/relay_config?select=clave,updated_at&updated_at=gte.2026-12-10T02:00:00Z&order=updated_at.asc&limit=100")
res["claves_desde_cierre_fase5"] = {"http": code, "content_range": cr,
    "filas": json.loads(body) if code in ("200", "206") and body.strip() else []}

# 4. existencia por nombre: 5 origenes D-1 + 6 D-2 + marcadores
consultar = ["self_anon", "supa_sbp_jaimepviccente", "elevenlabs_api_key",
             "cf_token_yrwokzjb", "supa_sbp_dereckcito",
             "tavily_api_key", "activepieces_api_key", "ably_api_key",
             "pusher_app_id", "pusher_key", "pusher_secret",
             "_replica_coord_last", "canada_estado_serie",
             "vigilante_claves_cursor", "distribuidor_envios"]
exist = {}
for n in consultar:
    code, cr, body = curl(B + f"/relay_config?select=clave&clave=eq.{n}")
    rows = json.loads(body) if code in ("200", "206") and body.strip() else []
    exist[n] = {"http": code, "existe": len(rows) > 0}
res["existencia_por_nombre"] = exist

# 5. punteros barrido_fase5_* (nombres, solo clave)
code, cr, body = curl(B + "/relay_config?select=clave&clave=like.barrido_fase5_*&order=clave.asc&limit=100")
res["punteros_fase5"] = {"http": code, "content_range": cr,
    "nombres": [r["clave"] for r in (json.loads(body) if code in ("200", "206") and body.strip() else [])]}
code, cr, body = curl(B + "/relay_config?select=clave&clave=like.barrido_fase6_*&order=clave.asc&limit=100")
res["punteros_fase6"] = {"http": code, "content_range": cr,
    "nombres": [r["clave"] for r in (json.loads(body) if code in ("200", "206") and body.strip() else [])]}

# 6. gossip_log conteo + fila mas nueva (id,tipo,origen,ts)
code, cr, body = curl(B + "/gossip_log?select=id&limit=0")
res["gossip_count"] = {"http": code, "content_range": cr}
code, cr, body = curl(B + "/gossip_log?select=id,tipo,origen,ts&order=ts.desc&limit=3")
res["gossip_mas_nuevas"] = {"http": code,
    "filas": json.loads(body) if code in ("200", "206") and body.strip() else []}
# termux_heartbeat en toda la historia (tipo)
code, cr, body = curl(B + "/gossip_log?select=id&tipo=eq.termux_heartbeat&limit=0")
res["termux_heartbeat_count"] = {"http": code, "content_range": cr}

json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("OK", OUT, "relay:", res["relay_count"], "gossip:", res["gossip_count"])
