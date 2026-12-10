#!/usr/bin/env python3
"""Fase 7 — dry-run fresco por md5 con curl (logica identica al script fase3).
Motivo del cambio de transporte: el script fase3 usa urllib y hoy falla
deterministicamente en la lectura de Coord con IncompleteRead (122.828
bytes leidos) — la respuesta completa (~1.157 filas) se trunca a mitad;
curl la trae entera. Misma logica: alcance = todo relay_config salvo
claves '_*' y las 7 exclusiones; comparacion por md5 en memoria.
Solo lectura. Nunca imprime ni guarda valores de claves/tokens/JWT.
"""
import json, subprocess, datetime, hashlib
from datetime import timezone

BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7"
COORD_REF = "fepyzxwyneervidlybvi"
UA = "Hebra-MIU-fase7-dryrun/1.0"
OUT = BASE + "/fase7_dryrun_2026-12-10.json"
EXCL = {"golden_keys_estado_oct24", "llm_keys_vivas_oct19", "llm_gemini_estado",
        "llm_vercel_key17_estado", "llm_pool_union_v1", "llm_pool_union_v2",
        "reemplazo_llm_vercel_key17"}
DESTS = {"pryg": "prygdcqyvjdejjsdlafs", "cgog": "cgogbodocwptbfftxjpc",
         "oxni": "oxnisuqycclgjkkkarma"}

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
by_clave = {r["clave"]: r["valor"] for r in dump}
coord_anon = by_clave["self_anon"]

def curl(method, url, token, data=None, bearer_only=False):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "120", "--retry", "1",
           "-A", UA, "-H", "Accept: application/json",
           "-H", f"Authorization: Bearer {token}", "-X", method]
    if not bearer_only:
        cmd += ["-H", f"apikey: {token}"]
    if data is not None:
        cmd += ["-H", "Content-Type: application/json", "--data", json.dumps(data)]
    cmd += [url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    body = out[0]
    code = out[1] if len(out) > 1 else "?"
    return body, code

def rest_all(base, token, select="clave,valor"):
    rows, offset = [], 0
    while True:
        body, code = curl("GET", f"{base}/relay_config?select={select}&limit=1000&offset={offset}", token)
        if code != "200":
            return code, rows
        try:
            data = json.loads(body)
        except Exception:
            return code, rows
        if not isinstance(data, list):
            return code, rows
        rows.extend(data)
        if len(data) < 1000:
            return code, rows
        offset += 1000

def md5(s):
    return hashlib.md5(str(s).encode()).hexdigest()

out = {"fecha_utc": datetime.datetime.now(timezone.utc).isoformat(),
       "modo": "dry-run", "transporte": "curl (urllib fase3 falla hoy: IncompleteRead 122828 B)",
       "destinos": {}}
cbase = f"https://{COORD_REF}.supabase.co/rest/v1"
st, rows = rest_all(cbase, coord_anon)
print("Coord lectura HTTP:", st, "filas:", len(rows))
if st != "200":
    out["error"] = "lectura_coord"
    out["http"] = st
    json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
    raise SystemExit(2)
coord = {r["clave"]: md5(r.get("valor", "")) for r in rows}
coord_val = {r["clave"]: r.get("valor", "") for r in rows}
alcance = {k: v for k, v in coord.items() if not k.startswith("_") and k not in EXCL}
out["coord_filas"] = len(rows)
out["coord_alcance"] = len(alcance)
out["coord_duplicados_nombre"] = len(rows) - len(coord)
out["coord_exclusiones_presentes"] = sorted(k for k in EXCL if k in coord)
out["coord_guion_bajo"] = sum(1 for k in coord if k.startswith("_"))
for proj, ref in DESTS.items():
    d = {"ref": ref}
    body_t, code_t = curl("GET",
        f"{cbase}/relay_config?select=clave,valor&clave=eq.supa_ext_{ref}_anon", coord_anon)
    tok = None
    if code_t == "200":
        try:
            rr = json.loads(body_t)
            if isinstance(rr, list) and len(rr) == 1:
                tok = rr[0]["valor"]
        except Exception:
            pass
    if not tok:
        d["salto"] = "sin_token_en_coord"
        out["destinos"][proj] = d
        print(proj, "sin token")
        continue
    base = f"https://{ref}.supabase.co/rest/v1"
    st_r, rows_r = rest_all(base, tok)
    d["relay_http"] = st_r
    print(proj, "lectura HTTP:", st_r, "filas:", len(rows_r))
    if st_r != "200":
        d["salto"] = "fallo_lectura_http"
        out["destinos"][proj] = d
        continue
    d["relay_filas"] = len(rows_r)
    dest_md5 = {r["clave"]: md5(r.get("valor", "")) for r in rows_r}
    d["duplicados_nombre"] = len(rows_r) - len(dest_md5)
    nuevos = sorted(k for k in alcance if k not in dest_md5)
    iguales = sorted(k for k in alcance if k in dest_md5 and alcance[k] == dest_md5[k])
    conflictos = sorted(k for k in alcance if k in dest_md5 and alcance[k] != dest_md5[k])
    d["dryrun"] = {"nuevos": len(nuevos), "iguales": len(iguales), "conflictos": len(conflictos)}
    d["conflictos_nombres"] = conflictos
    d["venice_en_destino"] = sum(1 for k in dest_md5 if k.startswith("llm_venice_"))
    out["destinos"][proj] = d

out["fecha_fin_utc"] = datetime.datetime.now(timezone.utc).isoformat()
json.dump(out, open(OUT, "w"), indent=1, ensure_ascii=False)
print("dry-run guardado:", OUT)
print(json.dumps({k: v.get("dryrun") if isinstance(v, dict) else v
                  for k, v in out["destinos"].items()}, indent=1))
print("coord_filas:", out["coord_filas"], "alcance:", out["coord_alcance"])
