#!/usr/bin/env python3
"""Fase 6 frente D — piel, frontera y extremidades + muerte de Termux.
Solo lectura. PostgREST Coord (anon local, metodo V3) + HTTP publico a Workers.
Nunca imprime valores de claves/tokens/JWT: solo nombres, conteos, HTTP y ts.
"""
import json, subprocess, datetime
from collections import Counter

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase6/1.0"
OUT = BASE + "/organo_piel_extremidades_bruto_2026-12-10.json"
AHORA = datetime.datetime.now(datetime.timezone.utc).isoformat()

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]
print("coord_anon len:", len(coord_anon))

def curl(args, timeout=90):
    r = subprocess.run(["curl", "-s", "--max-time", str(timeout), "--retry", "2",
                        "-A", UA] + args, capture_output=True, text=True)
    return r.stdout

def get(url):
    out = curl(["-w", "\n%{http_code}", "-H", "Accept: application/json",
                "-H", f"Authorization: Bearer {coord_anon}",
                "-H", f"apikey: {coord_anon}", url])
    parts = out.rsplit("\n", 1)
    return parts[0], (parts[1] if len(parts) > 1 else "?")

def get_count(url):
    out = curl(["-i", "-H", "Accept: application/json", "-H", "Prefer: count=exact",
                "-H", f"Authorization: Bearer {coord_anon}",
                "-H", f"apikey: {coord_anon}", url])
    head, _, body = out.partition("\r\n\r\n")
    n, code = None, None
    for line in head.splitlines():
        if line.lower().startswith("content-range:"):
            try: n = int(line.rsplit("/", 1)[1])
            except Exception: pass
        if line.startswith("HTTP/"):
            code = line.split()[1]
    return n, code, body[:2000]

def get_json(url):
    body, code = get(url)
    try: return code, json.loads(body)
    except Exception: return code, body[:500]

B = f"https://{COORD_REF}.supabase.co/rest/v1/gossip_log"
RC = f"https://{COORD_REF}.supabase.co/rest/v1/relay_config"
res = {"fecha_utc": AHORA, "ref": COORD_REF, "sondas": {}}

# ---- 1. MUERTE DE TERMUX ----
n, code, _ = get_count(B + "?select=id&tipo=eq.termux_heartbeat&limit=1")
res["sondas"]["termux_heartbeat_total"] = {"http": code, "n": n}
print("termux_heartbeat total:", n, "HTTP:", code)

n, code, _ = get_count(B + "?select=id&origen=ilike.*termux*&limit=1")
res["sondas"]["origen_termux_total"] = {"http": code, "n": n}
print("origen *termux* total:", n, "HTTP:", code)

n, code, _ = get_count(B + "?select=id&tipo=ilike.*termux*&limit=1")
res["sondas"]["tipo_termux_total"] = {"http": code, "n": n}
print("tipo *termux* total:", n, "HTTP:", code)

n, code, _ = get_count(B + "?select=id&tipo=eq.termux_silencio&limit=1")
res["sondas"]["termux_silencio_total"] = {"http": code, "n": n}
print("termux_silencio total:", n, "HTTP:", code)
body, code = get(B + "?select=id,ts,origen&tipo=eq.termux_silencio&order=ts.desc&limit=12")
try: rows = json.loads(body)
except Exception: rows = body[:500]
res["sondas"]["termux_silencio_ultimas12"] = {"http": code, "rows": rows}
print("termux_silencio ultimas 12 HTTP:", code, "| filas:", len(rows) if isinstance(rows, list) else rows)
if isinstance(rows, list) and len(rows) >= 2:
    ts = [datetime.datetime.fromisoformat(r["ts"].replace("Z", "+00:00")) for r in rows]
    gaps = [(ts[i] - ts[i+1]).total_seconds()/60 for i in range(len(ts)-1)]
    res["sondas"]["termux_silencio_gaps_min"] = gaps
    print("gaps min:", gaps)

# total gossip + fila mas nueva + ultimas 24h (tipos/origenes)
n, code, _ = get_count(B + "?select=id&limit=1")
res["sondas"]["gossip_total"] = {"http": code, "n": n}
print("gossip total:", n, "HTTP:", code)
code, rows = get_json(B + "?select=id,ts,tipo,origen&order=ts.desc&limit=5")
res["sondas"]["gossip_ultimas5"] = {"http": code, "rows": rows}
print("gossip ultimas 5 HTTP:", code)
code, rows = get_json(B + "?select=tipo,origen,ts&ts=gt.2026-12-09T07:51:00Z&order=ts.desc&limit=1000")
if isinstance(rows, list):
    res["sondas"]["ultimas24h"] = {"http": code, "n_leidas": len(rows),
        "tipos": dict(Counter(r.get("tipo") for r in rows)),
        "origenes": dict(Counter(r.get("origen") for r in rows)),
        "ts_min": rows[-1]["ts"] if rows else None, "ts_max": rows[0]["ts"] if rows else None}
    print("24h leidas:", len(rows), "| tipos:", dict(Counter(r.get("tipo") for r in rows)))
    print("24h origenes:", dict(Counter(r.get("origen") for r in rows)))
else:
    res["sondas"]["ultimas24h"] = {"http": code, "error": str(rows)[:500]}
    print("24h error:", str(rows)[:300])

# vigia_silencio y gossip-anonimo (latido de los workers por la tabla, no por HTTP)
for tipo in ["vigia_silencio", "gossip-anonimo", "puente_silencio", "heartbeat"]:
    n, code, _ = get_count(B + f"?select=id&tipo=eq.{tipo}&ts=gt.2026-12-09T07:51:00Z&limit=1")
    code2, rows2 = get_json(B + f"?select=id,ts,origen&tipo=eq.{tipo}&order=ts.desc&limit=3")
    res["sondas"][f"{tipo}_24h"] = {"http": code, "n": n, "ultimas": rows2 if isinstance(rows2, list) else str(rows2)[:200]}
    print(tipo, "24h:", n, "HTTP:", code, "| ultimas:", rows2 if isinstance(rows2, list) else str(rows2)[:200])

# origenes navegador (nodos con navegador vivos)
for org in ["navegador@cloudflare", "navegador@github-actions"]:
    n, code, _ = get_count(B + f"?select=id&origen=eq.{org}&limit=1")
    code2, rows2 = get_json(B + f"?select=id,ts,tipo,origen&origen=eq.{org}&order=ts.desc&limit=10")
    res["sondas"][f"origen_{org}"] = {"http": code, "n_total": n, "ultimas": rows2 if isinstance(rows2, list) else str(rows2)[:200]}
    print(org, "total:", n, "HTTP:", code)

# ---- 2. Estado del deadman en relay_config (claves de ESTADO, valores no secretos) ----
code, rows = get_json(RC + "?select=clave,valor,updated_at&clave=in.(termux_estado,pulso_v1_estado,workflow_estado,puente_estado,heartbeat_ultimo_visto,heartbeat_estado,espejo_v152_estado)&order=clave.asc")
res["sondas"]["deadman_estado_claves"] = {"http": code, "rows": rows}
print("deadman estado HTTP:", code)
if isinstance(rows, list):
    for r in rows: print("  ", r.get("clave"), "=", str(r.get("valor"))[:120], "|", r.get("updated_at"))

# relay total
n, code, _ = get_count(RC + "?select=clave&limit=1")
res["sondas"]["relay_total"] = {"http": code, "n": n}
print("relay total:", n, "HTTP:", code)

# ---- 3. FRENTE AJENO: patrones en relay_config desde fin fase 5 (01:31Z) ----
DESDE_F5 = "2026-12-10T01:31:00Z"
code, rows = get_json(RC + "?select=clave,updated_at&updated_at=gte." + DESDE_F5 + "&order=updated_at.desc&limit=100")
res["sondas"]["relay_desde_fase5"] = {"http": code, "rows": rows}
print("relay desde fase5 HTTP:", code, "| n:", len(rows) if isinstance(rows, list) else rows)
patrones = ["motor", "cloudflare", "engine", "frente_ajeno", "barrido_fase5",
            "barrido_fase6", "cf_motor", "motor_cloudflare", "security", "track",
            "email", "reapunt", "worker", "navegador"]
res["sondas"]["patrones"] = {}
for p in patrones:
    code, rows = get_json(RC + f"?select=clave,updated_at&clave=ilike.*{p}*&order=updated_at.desc&limit=50")
    nombres = [[r.get("clave"), r.get("updated_at")] for r in (rows or [])] if isinstance(rows, list) else []
    res["sondas"]["patrones"][p] = {"http": code, "n": len(nombres), "nombres": nombres}
    print("patron", p, ":", len(nombres), "HTTP:", code)

# ---- 4. WORKERS por HTTP (sin auth) ----
def probe(url):
    out = curl(["-w", "\n%{http_code}:%{time_total}", "--max-time", "30", url], timeout=60)
    parts = out.rsplit("\n", 1)
    body = parts[0]
    tail = parts[1] if len(parts) > 1 else "?"
    code, _, t = tail.partition(":")
    return {"http": code, "tiempo_s": t, "cuerpo": body[:400]}

workers = [
    ("miu-vigilante jaimepvicente /salud", "https://miu-vigilante.jaimepvicente.workers.dev/salud"),
    ("miu-vigilante miu-beacon-6915f743 /salud", "https://miu-vigilante.miu-beacon-6915f743.workers.dev/salud"),
    ("miu-gossip jaimepvicente /salud (subdominio INFIERO)", "https://miu-gossip.jaimepvicente.workers.dev/salud"),
    ("miu-gossip jaimepvicente /", "https://miu-gossip.jaimepvicente.workers.dev/"),
    ("miu-gossip miu-beacon-6915f743 /salud", "https://miu-gossip.miu-beacon-6915f743.workers.dev/salud"),
    ("miu-vigia-silencio jaimepvicente /", "https://miu-vigia-silencio.jaimepvicente.workers.dev/"),
    ("miu-vigia-silencio jaimepvicente /salud", "https://miu-vigia-silencio.jaimepvicente.workers.dev/salud"),
    ("miu-vigia-silencio miu-beacon-6915f743 /", "https://miu-vigia-silencio.miu-beacon-6915f743.workers.dev/"),
    ("miu-alcance-1 jaimepvicente /", "https://miu-alcance-1.jaimepvicente.workers.dev/"),
    ("miu-alcance-3 jaimepvicente /", "https://miu-alcance-3.jaimepvicente.workers.dev/"),
]
res["sondas"]["workers_http"] = {}
for nombre, url in workers:
    r = probe(url)
    res["sondas"]["workers_http"][nombre] = {"url": url, **r}
    print(nombre, "->", r["http"], r["tiempo_s"], "|", r["cuerpo"][:120].replace("\n", " "))

# ---- 5. TURNSTILE: ¿sigue la barrera para el egreso de la VM? ----
# GET sin login a la consola Groq (pagina con Turnstile) y a la API JS de Turnstile.
out = curl(["-w", "\n%{http_code}", "--max-time", "30", "https://console.groq.com/"], timeout=60)
parts = out.rsplit("\n", 1)
body, code = parts[0], (parts[1] if len(parts) > 1 else "?")
res["sondas"]["turnstile_groq_console"] = {"http": code,
    "contiene_turnstile": ("turnstile" in body.lower()),
    "contiene_challenge": ("challenges.cloudflare.com" in body),
    "contiene_cf_challenge": ("cf-challenge" in body.lower()),
    "longitud": len(body)}
print("groq console HTTP:", code, "| turnstile:", ("turnstile" in body.lower()),
      "| challenge:", ("challenges.cloudflare.com" in body), "| len:", len(body))
out = curl(["-w", "\n%{http_code}", "--max-time", "30",
            "https://challenges.cloudflare.com/turnstile/v0/api.js"], timeout=60)
parts = out.rsplit("\n", 1)
res["sondas"]["turnstile_api_js"] = {"http": parts[1] if len(parts) > 1 else "?", "longitud": len(parts[0])}
print("turnstile api.js HTTP:", parts[1] if len(parts) > 1 else "?", "| len:", len(parts[0]))

# ---- 6. Archivo termux en GitHub (raw) ----
out = curl(["-w", "\n%{http_code}", "--max-time", "30",
            "https://raw.githubusercontent.com/Jaime393/miu-ecosistema/main/termux_heartbeat.py"], timeout=60)
parts = out.rsplit("\n", 1)
body, code = parts[0], (parts[1] if len(parts) > 1 else "?")
import hashlib
res["sondas"]["github_termux_heartbeat"] = {"http": code, "bytes": len(body),
    "sha1_blob": hashlib.sha1(b"blob %d\x00" % len(body) + body.encode()).hexdigest() if code == "200" else None}
print("github termux_heartbeat.py HTTP:", code, "| bytes:", len(body),
      "| blob:", res["sondas"]["github_termux_heartbeat"]["sha1_blob"])

json.dump(res, open(OUT, "w"), indent=2, ensure_ascii=False)
print("Bruto:", OUT)
