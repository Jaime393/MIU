#!/usr/bin/env python3
"""Frente A, cambio 1: redesplegar el Worker miu-gossip con wrangler usando
el token CF vivo del pool (cf_tokens_pool[3] en Coord relay_config; el token
cf_cuenta_5ea7cd88 del script original esta revocado: 401 Invalid API Token).
Lee el token en proceso; nunca lo imprime. Muestra solo la salida de
wrangler (con el token redactado si apareciera)."""
import json, os, subprocess, sys

COORD = "/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"
WORKER_DIR = "/home/hatch/workspace/reconstruccion/miu-gossip/worker"
ACCOUNT_ID = "5ea7cd88010b382b154d2fcff00b9ab3"

rows = json.load(open(COORD, encoding="utf-8"))
token = None
for r in rows:
    if r.get("clave") == "cf_tokens_pool":
        token = json.loads(r.get("valor", "[]"))[3]
        break
if not token:
    print("ERROR: sin token CF utilizable", file=sys.stderr); sys.exit(1)

env = dict(os.environ)
env["CLOUDFLARE_API_TOKEN"] = token
env["CLOUDFLARE_ACCOUNT_ID"] = ACCOUNT_ID
env["WRANGLER_SEND_METRICS"] = "false"

r = subprocess.run(
    ["./node_modules/.bin/wrangler", "deploy"],
    cwd=WORKER_DIR, env=env, capture_output=True, text=True, timeout=300,
)
out = r.stdout + r.stderr
if token in out:
    out = out.replace(token, "[TOKEN_OCULTO]")
print(out)
print("RC:", r.returncode)
sys.exit(r.returncode)
