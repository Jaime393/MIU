#!/usr/bin/env python3
"""Sonda fase 5 — frente ajeno motor Cloudflare (otro chat). Solo lectura.
Coord relay_config + gossip_log por PostgREST con anon JWT.
Solo nombres, conteos y marcas de tiempo: NUNCA valores, NUNCA el JWT."""
import base64, json, os, re, urllib.request, urllib.error
from datetime import datetime, timezone

REF = "fepyzxwyneervidlybvi"
BASE = "https://%s.supabase.co/rest/v1" % REF
ROOT = os.path.expanduser("~/workspace/reconstruccion")
JWT_RE = re.compile(r"eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+")
# Cota inferior: fin de la sonda fase 4 (~23:05Z 9 dic). La orden fue 22:32Z 9 dic.
DESDE_FASE4 = "2026-12-09T23:05:00Z"
DESDE_ORDEN = "2026-12-09T22:32:00Z"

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
                    return m, p
    return None, None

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

def q(url, jwt):
    st, hd, body = get(url, jwt)
    rows = None
    if st in (200, 206):
        try:
            rows = json.loads(body)
        except Exception:
            rows = None
    total = None
    cr = hd.get("Content-Range") or hd.get("content-range") or ""
    if "/" in cr:
        try:
            total = int(cr.split("/")[-1])
        except Exception:
            pass
    return {"http": st, "total_header": total, "rows": rows,
            "error": None if st in (200, 206) else body[:200].decode("utf-8", "ignore")}

def main():
    out = {"fecha_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "ref": REF, "desde_fase4": DESDE_FASE4, "desde_orden": DESDE_ORDEN}
    jwt, src = find_jwt()
    out["jwt_encontrado"] = bool(jwt)
    out["jwt_fuente"] = src
    if not jwt:
        print(json.dumps(out, indent=2, ensure_ascii=False)); return

    # 1. Total relay_config
    r = q(BASE + "/relay_config?select=clave&limit=1", jwt)
    out["relay_total_http"] = r["http"]
    out["relay_total"] = r["total_header"]

    # 2. 60 claves mas recientes por updated_at
    r = q(BASE + "/relay_config?select=clave,updated_at&order=updated_at.desc&limit=60", jwt)
    out["recientes_http"] = r["http"]
    out["recientes"] = r["rows"]

    # 3. Claves con updated_at >= fin fase 4 (23:05Z)
    r = q(BASE + "/relay_config?select=clave,updated_at&updated_at=gte." + DESDE_FASE4 +
          "&order=updated_at.desc&limit=100", jwt)
    out["desde_fase4_http"] = r["http"]
    out["desde_fase4"] = r["rows"]

    # 4. Claves con updated_at >= orden (22:32Z) por si algo llego entre 22:32 y 23:05
    r = q(BASE + "/relay_config?select=clave,updated_at&updated_at=gte." + DESDE_ORDEN +
          "&order=updated_at.desc&limit=100", jwt)
    out["desde_orden_http"] = r["http"]
    out["desde_orden"] = r["rows"]

    # 5. Patrones de nombre (ilike, solo clave + updated_at)
    patrones = ["motor", "cloudflare", "engine", "frente_ajeno", "barrido_fase5",
                "barrido_fase4", "cf_motor", "motor_cloudflare", "security", "track",
                "email", "reapunt", "worker", "navegador"]
    out["patrones"] = {}
    for p in patrones:
        r = q(BASE + "/relay_config?select=clave,updated_at&clave=ilike.*%s*&order=updated_at.desc&limit=50" % p, jwt)
        nombres = [[row.get("clave"), row.get("updated_at")] for row in (r["rows"] or [])]
        out["patrones"][p] = {"http": r["http"], "n": len(nombres), "nombres": nombres}

    # 6. gossip_log reciente (40)
    r = q(BASE + "/gossip_log?select=id,ts,tipo,origen&order=ts.desc&limit=40", jwt)
    out["gossip_reciente_http"] = r["http"]
    out["gossip_reciente"] = r["rows"]

    # 7. gossip_log desde fin fase 4
    r = q(BASE + "/gossip_log?select=id,ts,tipo,origen&ts=gte." + DESDE_FASE4 +
          "&order=ts.desc&limit=100", jwt)
    out["gossip_desde_fase4_http"] = r["http"]
    out["gossip_desde_fase4"] = r["rows"]

    # 8. Todas las filas con origen navegador@cloudflare (sin filtro de tiempo)
    r = q(BASE + "/gossip_log?select=id,ts,tipo,origen&origen=eq.navegador@cloudflare&order=ts.desc&limit=50", jwt)
    out["gossip_cloudflare_http"] = r["http"]
    out["gossip_cloudflare"] = r["rows"]

    # 9. gossip tipo relacionado con motor/cloudflare (ilike)
    r = q(BASE + "/gossip_log?select=id,ts,tipo,origen&tipo=ilike.*cloudflare*&order=ts.desc&limit=50", jwt)
    out["gossip_tipo_cloudflare_http"] = r["http"]
    out["gossip_tipo_cloudflare"] = r["rows"]
    r = q(BASE + "/gossip_log?select=id,ts,tipo,origen&tipo=ilike.*motor*&order=ts.desc&limit=50", jwt)
    out["gossip_tipo_motor_http"] = r["http"]
    out["gossip_tipo_motor"] = r["rows"]

    print(json.dumps(out, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
