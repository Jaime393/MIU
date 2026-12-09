#!/usr/bin/env python3
"""Frente A, cambio 1: poner SUPABASE_SECRET_KEY = anon de Coord (self_anon)
en el Worker miu-gossip, por API de Cloudflare. Lee ambos valores desde el
volcado local en proceso; nunca imprime ni guarda valores de credenciales.
Motivo: el Worker usa esa clave como apikey/Bearer contra SUPABASE_URL; al
reapuntar la URL a Coord, la clave secreta de Canada (sb_secret_) ya no
autentica ahi. La anon de Coord SI puede insertar en gossip_log de Coord
(probado: POST 201, id 9228, 2026-12-08). NAVEGADOR_SECRET no se toca.
Reversion: cuando Canada vuelva, re-ejecutar poner_secretos_miu_gossip.py
(lee la secreta de Canada desde relay_config de Canada) y restaurar
wrangler.toml desde wrangler.toml.respaldo_20261208_canada + redesplegar."""
import json, urllib.request, urllib.error, sys

COORD = "/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"
ACCOUNT_ID = "5ea7cd88010b382b154d2fcff00b9ab3"
WORKER = "miu-gossip"

rows = json.load(open(COORD, encoding="utf-8"))
def get_valor(clave):
    for r in rows:
        if r.get("clave") == clave:
            return r.get("valor")
    return None

anon = get_valor("self_anon")
if not anon:
    print("ERROR: sin self_anon", file=sys.stderr); sys.exit(1)
print("self_anon leida, longitud:", len(anon))

cf_token = None
for r in rows:
    if r.get("clave") == "cf_tokens_pool":
        try:
            arr = json.loads(r.get("valor", "[]"))
            cf_token = arr[3]  # verificado 2026-12-08: unico del pool con lectura del worker en la cuenta 5ea7cd88
        except Exception:
            pass
        break
if not cf_token:
    print("ERROR: sin token CF utilizable (cf_tokens_pool[3])", file=sys.stderr); sys.exit(1)

api = f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/workers/scripts/{WORKER}/secrets"
payload = json.dumps({"name": "SUPABASE_SECRET_KEY", "text": anon, "type": "secret_text"}).encode()
req = urllib.request.Request(api, data=payload, method="PUT",
    headers={"Authorization": "Bearer " + cf_token, "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = json.loads(resp.read().decode())
        print(f"PUT SUPABASE_SECRET_KEY: HTTP {resp.status} success={body.get('success')}")
        if not body.get("success"):
            print("ERROR:", json.dumps(body)[:300], file=sys.stderr); sys.exit(1)
except urllib.error.HTTPError as e:
    print(f"PUT SUPABASE_SECRET_KEY: HTTP {e.code} {e.read().decode()[:200]}", file=sys.stderr)
    sys.exit(1)

req = urllib.request.Request(api, headers={"Authorization": "Bearer " + cf_token})
with urllib.request.urlopen(req, timeout=25) as resp:
    body = json.loads(resp.read().decode())
    names = sorted(s.get("name") for s in body.get("result", []))
    print("secretos del Worker:", names)
print("OK")
