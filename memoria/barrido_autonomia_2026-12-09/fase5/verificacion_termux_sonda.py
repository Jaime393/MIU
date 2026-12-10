#!/usr/bin/env python3
"""Fase 5 — re-chequeo termux: solo lectura PostgREST en Coord.
Nunca imprime valores de claves/tokens/JWT: solo nombres, conteos, HTTP y ts.
Metodo V3 fase 2/3: anon Coord desde volcado local (relay_config.json, clave self_anon).
"""
import json, subprocess, datetime

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase5"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase5/1.0"
OUT = BASE + "/verificacion_termux_bruto_2026-12-10.json"

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]
print("coord_anon len:", len(coord_anon))

def get(url):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "90", "--retry", "2",
           "-A", UA, "-H", "Accept: application/json",
           "-H", f"Authorization: Bearer {coord_anon}",
           "-H", f"apikey: {coord_anon}", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    return out[0], (out[1] if len(out) > 1 else "?")

def get_count(url):
    """GET con Prefer: count=exact; devuelve (n, http, body)."""
    cmd = ["curl", "-s", "-i", "--max-time", "90", "--retry", "2",
           "-A", UA, "-H", "Accept: application/json",
           "-H", "Prefer: count=exact",
           "-H", f"Authorization: Bearer {coord_anon}",
           "-H", f"apikey: {coord_anon}", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    head, _, body = r.stdout.partition("\r\n\r\n")
    n = None
    for line in head.splitlines():
        if line.lower().startswith("content-range:"):
            # "content-range: 0-0/123"
            try:
                n = int(line.rsplit("/", 1)[1])
            except Exception:
                pass
    code = None
    for line in head.splitlines():
        if line.startswith("HTTP/"):
            code = line.split()[1]
    return n, code, body[:2000]

B = f"https://{COORD_REF}.supabase.co/rest/v1/gossip_log"
res = {"fecha": datetime.datetime.now(datetime.timezone.utc).isoformat(), "ref": COORD_REF, "sondas": {}}

# 1. termux_heartbeat en toda la historia
n, code, _ = get_count(B + "?select=id&tipo=eq.termux_heartbeat&limit=1")
res["sondas"]["termux_heartbeat_total"] = {"http": code, "n": n}
print("termux_heartbeat total:", n, "HTTP:", code)

# 2. termux_heartbeat ultimas 24h
n, code, _ = get_count(B + "?select=id&tipo=eq.termux_heartbeat&ts=gt.2026-12-09T01:30:00Z&limit=1")
res["sondas"]["termux_heartbeat_24h"] = {"http": code, "n": n}
print("termux_heartbeat 24h:", n, "HTTP:", code)

# 3. cualquier origen termux (ilike)
n, code, _ = get_count(B + "?select=id&origen=ilike.*termux*&limit=1")
res["sondas"]["origen_termux_total"] = {"http": code, "n": n}
print("origen *termux* total:", n, "HTTP:", code)

# 4. termux_silencio: total, 24h, ultimas filas con ts
n, code, _ = get_count(B + "?select=id&tipo=eq.termux_silencio&limit=1")
res["sondas"]["termux_silencio_total"] = {"http": code, "n": n}
print("termux_silencio total:", n, "HTTP:", code)
n, code, _ = get_count(B + "?select=id&tipo=eq.termux_silencio&ts=gt.2026-12-09T01:30:00Z&limit=1")
res["sondas"]["termux_silencio_24h"] = {"http": code, "n": n}
print("termux_silencio 24h:", n, "HTTP:", code)
body, code = get(B + "?select=id,ts,origen&tipo=eq.termux_silencio&order=ts.desc&limit=12")
try:
    rows = json.loads(body)
except Exception:
    rows = body[:500]
res["sondas"]["termux_silencio_ultimas12"] = {"http": code, "rows": rows}
print("termux_silencio ultimas 12 HTTP:", code, "| filas:", len(rows) if isinstance(rows, list) else rows)

# 5. total gossip + fila mas nueva
n, code, _ = get_count(B + "?select=id&limit=1")
res["sondas"]["gossip_total"] = {"http": code, "n": n}
print("gossip total:", n, "HTTP:", code)
body, code = get(B + "?select=id,ts,tipo,origen&order=ts.desc&limit=5")
try:
    rows = json.loads(body)
except Exception:
    rows = body[:500]
res["sondas"]["gossip_ultimas5"] = {"http": code, "rows": rows}
print("gossip ultimas 5 HTTP:", code)

# 6. tipos en ultimas 24h (agregado por cliente: pedir ultimas 500 filas y contar)
body, code = get(B + "?select=tipo,origen,ts&ts=gt.2026-12-09T01:30:00Z&order=ts.desc&limit=500")
try:
    rows = json.loads(body)
    from collections import Counter
    tipos = Counter(r.get("tipo") for r in rows)
    origenes = Counter(r.get("origen") for r in rows)
    res["sondas"]["ultimas24h"] = {"http": code, "n_leidas": len(rows),
        "tipos": dict(tipos), "origenes": dict(origenes),
        "ts_min": rows[-1]["ts"] if rows else None, "ts_max": rows[0]["ts"] if rows else None}
    print("24h leidas:", len(rows), "| tipos:", dict(tipos))
    print("24h origenes:", dict(origenes))
except Exception:
    res["sondas"]["ultimas24h"] = {"http": code, "error": body[:500]}
    print("24h error:", body[:300])

# 7. cualquier fila con origen ilike *phone* / *telefono* / *termux* en 24h ya cubierto por origenes; buscar tipo ilike *termux*
n, code, _ = get_count(B + "?select=id&tipo=ilike.*termux*&limit=1")
res["sondas"]["tipo_termux_total"] = {"http": code, "n": n}
print("tipo *termux* total:", n, "HTTP:", code)

json.dump(res, open(OUT, "w"), indent=2, ensure_ascii=False)
print("Bruto:", OUT)
