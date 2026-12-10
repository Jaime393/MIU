#!/usr/bin/env python3
"""Reintento de las consultas que fallaron con http 0 en la sonda fase 5.
Solo lectura; solo nombres, conteos y marcas de tiempo."""
import base64, json, os, re, time, urllib.request, urllib.error
from datetime import datetime, timezone

REF = "fepyzxwyneervidlybvi"
BASE = "https://%s.supabase.co/rest/v1" % REF
ROOT = os.path.expanduser("~/workspace/reconstruccion")
JWT_RE = re.compile(r"eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+")
DESDE_FASE4 = "2026-12-09T23:05:00Z"

def b64d(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))

def payload(jwt):
    try:
        return json.loads(b64d(jwt.split(".")[1]).decode("utf-8", "ignore"))
    except Exception:
        return {}

def find_jwt():
    for dirpath, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in ("node_modules", ".git", "__pycache__")]
        for f in files:
            p = os.path.join(dirpath, f)
            try:
                if os.path.getsize(p) > 5_000_000:
                    continue
                with open(p, "r", errors="ignore") as fh:
                    txt = fh.read()
            except Exception:
                continue
            for m in JWT_RE.findall(txt):
                pl = payload(m)
                if pl.get("ref") == REF and pl.get("role") == "anon":
                    return m
    return None

def get(url, jwt):
    h = {"Accept": "application/json", "apikey": jwt, "Authorization": "Bearer " + jwt,
         "Prefer": "count=exact"}
    req = urllib.request.Request(url, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read()
    except Exception as e:
        return 0, {}, str(e).encode()

def q(url, jwt, intentos=4):
    last = None
    for i in range(intentos):
        st, hd, body = get(url, jwt)
        if st in (200, 206):
            total = None
            cr = hd.get("Content-Range") or hd.get("content-range") or ""
            if "/" in cr:
                try:
                    total = int(cr.split("/")[-1])
                except Exception:
                    pass
            return {"http": st, "intentos": i + 1, "total_header": total,
                    "rows": json.loads(body), "error": None}
        last = (st, body[:200].decode("utf-8", "ignore"))
        time.sleep(5)
    return {"http": last[0], "intentos": intentos, "total_header": None,
            "rows": None, "error": last[1]}

def main():
    out = {"fecha_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "ref": REF, "reintento_de": "frente_ajeno_sonda_2026-12-10.json"}
    jwt = find_jwt()
    out["jwt_encontrado"] = bool(jwt)
    if not jwt:
        print(json.dumps(out, indent=2, ensure_ascii=False)); return
    r = q(BASE + "/relay_config?select=clave&limit=1", jwt)
    out["relay_total_http"] = r["http"]; out["relay_total"] = r["total_header"]
    out["relay_total_intentos"] = r["intentos"]; out["relay_total_error"] = r["error"]
    r = q(BASE + "/relay_config?select=clave,updated_at&order=updated_at.desc&limit=60", jwt)
    out["recientes_http"] = r["http"]; out["recientes"] = r["rows"]
    r = q(BASE + "/relay_config?select=clave,updated_at&updated_at=gte." + DESDE_FASE4 +
          "&order=updated_at.desc&limit=100", jwt)
    out["desde_fase4_http"] = r["http"]; out["desde_fase4"] = r["rows"]
    out["patrones"] = {}
    for p in ["cloudflare", "barrido_fase5", "cf_motor", "security", "email"]:
        r = q(BASE + "/relay_config?select=clave,updated_at&clave=ilike.*%s*&order=updated_at.desc&limit=50" % p, jwt)
        nombres = [[row.get("clave"), row.get("updated_at")] for row in (r["rows"] or [])]
        out["patrones"][p] = {"http": r["http"], "intentos": r["intentos"],
                              "n": len(nombres), "nombres": nombres, "error": r["error"]}
    r = q(BASE + "/gossip_log?select=id,ts,tipo,origen&order=ts.desc&limit=40", jwt)
    out["gossip_reciente_http"] = r["http"]; out["gossip_reciente"] = r["rows"]
    r = q(BASE + "/gossip_log?select=id,ts,tipo,origen&ts=gte." + DESDE_FASE4 +
          "&order=ts.desc&limit=100", jwt)
    out["gossip_desde_fase4_http"] = r["http"]; out["gossip_desde_fase4"] = r["rows"]
    print(json.dumps(out, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
