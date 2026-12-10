#!/usr/bin/env python3
"""Fase 5 — pieza 1b: politicas completas de los tokens vivos con
token-detail 200 + mapa de permission_groups. Solo lectura; valores
solo en memoria; salida con hashes, nombres de grupos y codigos HTTP.
"""
import base64, hashlib, json, os, re, time, urllib.request, urllib.error
from datetime import datetime, timezone

OUTDIR = os.path.expanduser("~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase5")
REF = "fepyzxwyneervidlybvi"
BASE = "https://%s.supabase.co/rest/v1" % REF
ROOT = os.path.expanduser("~/workspace/reconstruccion")
JWT_RE = re.compile(r"eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+")
TOKEN_PAT = re.compile(r"cfut_[A-Za-z0-9_-]{48}|cfat_[A-Za-z0-9_-]{36,}|cfk_[A-Za-z0-9_-]{20,}")
CF = "https://api.cloudflare.com/client/v4"
UA = {"User-Agent": "Hebra-MIU-fase5/1.0"}

def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def h12(s):
    return hashlib.sha256(s.encode()).hexdigest()[:12]

def b64d(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))

def payload(jwt):
    try:
        return json.loads(b64d(jwt.split(".")[1]).decode("utf-8", "ignore"))
    except Exception:
        return {}

def http_get(url, headers, timeout=20):
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except Exception as e:
        return 0, str(e).encode()

def strings_of(v):
    if isinstance(v, str):
        s = v.strip()
        try:
            j = json.loads(s)
            if isinstance(j, (list, dict)):
                return strings_of(j)
            if isinstance(j, str) and j != s:
                return strings_of(j)
        except Exception:
            pass
        f = TOKEN_PAT.findall(s)
        return f if f else [s]
    if isinstance(v, list):
        r = []
        for x in v:
            r += strings_of(x)
        return r
    if isinstance(v, dict):
        r = []
        for k, x in v.items():
            r += strings_of(x)
        return r
    return []

# anon Coord local
anon = None
for dirpath, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in ("node_modules", ".git", "__pycache__")]
    for f in files:
        p = os.path.join(dirpath, f)
        try:
            if os.path.getsize(p) > 5_000_000:
                continue
            txt = open(p, "r", errors="ignore").read()
        except Exception:
            continue
        for m in JWT_RE.findall(txt):
            pl = payload(m)
            if pl.get("ref") == REF and pl.get("role") == "anon":
                anon = m
                break
        if anon:
            break
    if anon:
        break

import subprocess
def curl_get(url, headers, timeout=40):
    cmd = ["curl", "-s", "--max-time", str(timeout), "-w", "\n%{http_code}"]
    for k, v in headers.items():
        cmd += ["-H", "%s: %s" % (k, v)]
    cmd.append(url)
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 10)
        body, _, code = p.stdout.rpartition("\n")
        return int(code), body.encode()
    except Exception as e:
        return 0, str(e).encode()

H = {"Accept": "application/json", "apikey": anon, "Authorization": "Bearer " + anon, "Prefer": "count=exact"}
rows, offset = [], 0
while True:
    st, body = curl_get("%s/relay_config?select=clave,valor&order=clave&limit=500&offset=%d" % (BASE, offset), H)
    if st not in (200, 206):
        break
    chunk = json.loads(body)
    if not chunk:
        break
    rows += chunk
    offset += len(chunk)
    if len(chunk) < 500:
        break

cands = {}
for r in rows:
    if not r["clave"].startswith("cf_"):
        continue
    for s in strings_of(r.get("valor")):
        s = s.strip()
        if len(s) < 20:
            continue
        if not (TOKEN_PAT.search(s) or len(s) == 53 or (s.startswith("cf_to") and len(s) == 22)):
            continue
        hh = h12(s)
        e = cands.setdefault(hh, {"hash": hh, "filas": []})
        if r["clave"] not in e["filas"]:
            e["filas"].append(r["clave"])
        e["_v"] = s

out = {"sonda": "fase5_politicas_cf", "inicio_utc": now(), "relay_total": len(rows)}

# 1. mapa permission_groups con un token vivo (probar en orden hasta 200)
pg_map = {}
pg_tried = []
for hh, e in sorted(cands.items()):
    st, body = http_get(CF + "/user/tokens/permission_groups", dict(UA, Authorization="Bearer " + e["_v"]), timeout=20)
    pg_tried.append({"hash": hh, "http": st})
    if st == 200:
        try:
            j = json.loads(body)
            for g in (j.get("result") or []):
                pg_map[g.get("id")] = g.get("name")
            out["permission_groups"] = {"http": 200, "token_hash": hh, "total": len(pg_map)}
            break
        except Exception:
            pass
    time.sleep(0.2)
else:
    out["permission_groups"] = {"http": None, "intentos": pg_tried}
out["permission_groups_intentos"] = pg_tried

def nombre_grupo(gid):
    return pg_map.get(gid, "NO_MAPEADO:" + gid)

# 2. politicas completas de cada token vivo con detail 200
bruto = json.load(open(os.path.join(OUTDIR, "sonda_piezas_v36_bruto.json")))
vered = bruto.get("veredictos_cf", {})
detalle = {}
for hh, x in sorted(vered.items()):
    if not x.get("vivo"):
        continue
    e = cands.get(hh)
    if not e:
        continue
    tok = e["_v"]
    st, body = http_get(CF + "/user/tokens/verify", dict(UA, Authorization="Bearer " + tok), timeout=20)
    try:
        tid = (json.loads(body).get("result") or {}).get("id")
    except Exception:
        tid = None
    if not tid:
        detalle[hh] = {"verify_http": st, "sin_id": True}
        continue
    st2, b2 = http_get(CF + "/user/tokens/" + tid, dict(UA, Authorization="Bearer " + tok), timeout=20)
    rec = {"hash": hh, "filas": e["filas"], "detail_http": st2,
           "cuentas": x.get("cuentas"), "workers_scripts": x.get("workers_scripts")}
    try:
        j2 = json.loads(b2)
        res = j2.get("result") or {}
        rec["token_name"] = res.get("name")
        rec["status"] = res.get("status")
        pols = []
        for p in res.get("policies") or []:
            pols.append({"effect": p.get("effect"),
                         "grupos": [nombre_grupo(g.get("id")) for g in p.get("permission_groups", [])],
                         "grupos_id": [g.get("id") for g in p.get("permission_groups", [])],
                         "resources": p.get("resources")})
        rec["politicas"] = pols
        # clasificacion de despliegue: Workers Scripts:Edit en algun grupo allow
        grupos = [g for pol in pols if pol["effect"] == "allow" for g in pol["grupos"]]
        rec["tiene_workers_scripts_edit"] = "Workers Scripts:Edit" in grupos
        rec["tiene_workers_scripts_read"] = "Workers Scripts:Read" in grupos
        rec["tiene_workers_edit"] = "Workers:Edit" in grupos
        rec["tiene_account_read"] = "Account:Read" in grupos
        rec["grupos_allow"] = sorted(set(grupos))
    except Exception as ex:
        rec["error"] = str(ex)[:120]
    detalle[hh] = rec
    time.sleep(0.3)
out["detalle_tokens_vivos"] = detalle
out["fin_utc"] = now()
for e in cands.values():
    e.pop("_v", None)
json.dump(out, open(os.path.join(OUTDIR, "sonda_politicas_v36_bruto.json"), "w"), indent=2, ensure_ascii=False)
print(json.dumps({"inicio": out["inicio_utc"], "fin": out["fin_utc"],
                  "pg_total": out.get("permission_groups", {}).get("total"),
                  "tokens_detalle": len(detalle)}, indent=2, ensure_ascii=False))
