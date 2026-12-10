#!/usr/bin/env python3
"""Fase 5 — piezas del vigilante v3.6: sonda solo-lectura.
- Lee Coord relay_config en vivo (anon local, solo nombres en salida).
- Extrae candidatos CF (cf_cuenta_* + pools) EN MEMORIA; verifica cada
  valor distinto por tokens/verify; para los vivos: GET /accounts,
  GET /user/tokens/{id} (politicas, si el token lo permite) y
  GET /accounts/{id}/workers/scripts (Workers:Read).
- Busca JWT service_role de Coord en Coord (nombres) y en volcados
  locales (claims ref/role, nunca valores).
- Sondea /salud de los dos despliegues vivos de miu-vigilante.
SALIDA: solo nombres, longitudes, hashes sha256[:12], codigos HTTP,
fechas. NINGUN valor de clave/token/JWT en ningun archivo.
"""
import base64, hashlib, json, os, re, time, urllib.request, urllib.error
from datetime import datetime, timezone

OUTDIR = os.path.expanduser("~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase5")
os.makedirs(OUTDIR, exist_ok=True)
REF = "fepyzxwyneervidlybvi"
BASE = "https://%s.supabase.co/rest/v1" % REF
ROOT = os.path.expanduser("~/workspace/reconstruccion")
JWT_RE = re.compile(r"eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+")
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

def curl_get(url, headers, timeout=40):
    import subprocess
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

def http_get_retry(url, headers, timeout=20):
    st, body = http_get(url, headers, timeout)
    if st == 0:
        time.sleep(2)
        st, body = http_get(url, headers, timeout)
    return st, body

def pg_get_retry(url, headers, timeout=40):
    # PostgREST via curl: urllib rompe con IncompleteRead en respuestas grandes (fase 4)
    st, body = curl_get(url, headers, timeout)
    if st == 0:
        time.sleep(2)
        st, body = curl_get(url, headers, timeout)
    return st, body

out = {"sonda": "fase5_vigilante_v36_piezas", "inicio_utc": now(), "ref_coord": REF}

# --- 1. anon Coord local (solo en memoria) ---
anon = None
anon_src = None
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
                anon, anon_src = m, p
                break
        if anon:
            break
    if anon:
        break
out["coord_anon"] = {"hallado": bool(anon), "fuente": anon_src}
if not anon:
    out["fin_utc"] = now()
    json.dump(out, open(os.path.join(OUTDIR, "sonda_piezas_v36_bruto.json"), "w"), indent=2, ensure_ascii=False)
    print(json.dumps(out, indent=2, ensure_ascii=False))
    raise SystemExit(0)

H = {"Accept": "application/json", "apikey": anon, "Authorization": "Bearer " + anon, "Prefer": "count=exact"}

# --- 2. relay_config vivo: nombres + valores en memoria ---
rows = []
offset = 0
while True:
    url = "%s/relay_config?select=clave,valor&order=clave&limit=500&offset=%d" % (BASE, offset)
    st, body = pg_get_retry(url, H, timeout=40)
    if st not in (200, 206):
        out["relay_config_error"] = {"http": st, "body": body[:200].decode("utf-8", "ignore")}
        break
    chunk = json.loads(body)
    if not chunk:
        break
    rows += chunk
    offset += len(chunk)
    if len(chunk) < 500:
        break
out["relay_config"] = {"total_filas": len(rows), "leido_utc": now()}
nombres = sorted(r["clave"] for r in rows)
out["nombres_cf"] = [n for n in nombres if n.startswith("cf_")]
out["nombres_service_role"] = [n for n in nombres if "service_role" in n.lower() or "service-role" in n.lower()]
out["nombres_coord_secret"] = [n for n in nombres if "coord_secret" in n.lower() or n.lower() in ("coord_secret",)]
out["nombres_supa_sbp"] = [n for n in nombres if n.startswith("supa_sbp_")]
out["nombres_supabase_coord"] = [n for n in nombres if "coord" in n.lower() and ("supabase" in n.lower() or "anon" in n.lower() or "jwt" in n.lower() or "secret" in n.lower())]

TOKEN_PAT = re.compile(r"cfut_[A-Za-z0-9_-]{48}|cfat_[A-Za-z0-9_-]{36,}|cfk_[A-Za-z0-9_-]{20,}")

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
        found = TOKEN_PAT.findall(s)
        if found:
            return found
        return [s]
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

# candidatos CF: filas cf_* + pools
candidatos = {}  # hash -> {filas:[], len, prefijo, clase}
for r in rows:
    clave = r["clave"]
    if not (clave.startswith("cf_")):
        continue
    for s in strings_of(r.get("valor")):
        s = s.strip()
        if len(s) < 20:
            continue
        if not (TOKEN_PAT.search(s) or re.fullmatch(r"[0-9a-f]{37}", s)
                or len(s) == 53 or (s.startswith("cf_to") and len(s) == 22)):
            continue  # nombre de worker, id de cuenta, prosa: no es un token
        hh = h12(s)
        if s.startswith("cfut_"):
            clase = "cfut_"
        elif s.startswith("cfat_"):
            clase = "cfat_"
        elif re.fullmatch(r"[0-9a-f]{37}", s):
            clase = "global_key_37hex"
        elif s.startswith("cf_to"):
            clase = "cf_to_corto"
        elif re.fullmatch(r"[0-9a-f]{40}", s):
            clase = "hex40"
        else:
            clase = "otro_len_%d" % len(s)
        e = candidatos.setdefault(hh, {"hash": hh, "len": len(s), "prefijo": s[:5], "clase": clase, "filas": []})
        if clave not in e["filas"]:
            e["filas"].append(clave)
        e["_v"] = s  # solo memoria; se borra antes de escribir

out["candidatos_cf"] = {"distintos": len(candidatos),
                        "por_clase": {}}
for e in candidatos.values():
    out["candidatos_cf"]["por_clase"][e["clase"]] = out["candidatos_cf"]["por_clase"].get(e["clase"], 0) + 1

# --- 3. tokens/verify + cuentas + politicas + workers/scripts ---
veredictos = {}
for hh, e in sorted(candidatos.items()):
    tok = e["_v"]
    st, body = http_get_retry(CF + "/user/tokens/verify",
                              dict(UA, Authorization="Bearer " + tok), timeout=20)
    v = {"hash": hh, "filas": e["filas"], "len": e["len"], "prefijo": e["prefijo"],
         "clase": e["clase"], "verify_http": st}
    try:
        j = json.loads(body)
    except Exception:
        j = {}
    if st == 200 and j.get("success"):
        res = j.get("result") or {}
        v["vivo"] = True
        v["status"] = res.get("status")
        v["token_id"] = res.get("id")
        # cuentas que ve
        st2, b2 = http_get_retry(CF + "/accounts", dict(UA, Authorization="Bearer " + tok), timeout=20)
        v["accounts_http"] = st2
        cuentas = []
        try:
            j2 = json.loads(b2)
            for a in (j2.get("result") or []):
                cuentas.append({"id8": a.get("id", "")[:8], "name": a.get("name")})
        except Exception:
            pass
        v["cuentas"] = cuentas
        # politicas del token (si el token puede leerse a si mismo)
        tid = res.get("id")
        if tid:
            st3, b3 = http_get_retry(CF + "/user/tokens/" + tid, dict(UA, Authorization="Bearer " + tok), timeout=20)
            v["token_detail_http"] = st3
            try:
                j3 = json.loads(b3)
                pols = (j3.get("result") or {}).get("policies") or []
                v["politicas"] = [{"effect": p.get("effect"),
                                   "permission_groups": [g.get("id") for g in p.get("permission_groups", [])],
                                   "resources": p.get("resources")} for p in pols]
                v["token_name"] = (j3.get("result") or {}).get("name")
            except Exception:
                v["politicas"] = None
        # workers/scripts por cuenta vista (Workers:Read)
        ws = {}
        for c in cuentas:
            aid = None
            # id completo: re-derivar de /accounts (ya tenemos solo id8); pedir de nuevo con id completo
            st4, b4 = http_get_retry(CF + "/accounts", dict(UA, Authorization="Bearer " + tok), timeout=20)
            try:
                j4 = json.loads(b4)
                for a in (j4.get("result") or []):
                    if a.get("id", "").startswith(c["id8"]):
                        aid = a.get("id")
            except Exception:
                pass
            if not aid:
                ws[c["id8"]] = {"error": "sin_id_completo"}
                continue
            st5, b5 = http_get_retry(CF + "/accounts/%s/workers/scripts" % aid,
                                     dict(UA, Authorization="Bearer " + tok), timeout=20)
            try:
                j5 = json.loads(b5)
                scripts = [s.get("id") for s in (j5.get("result") or [])]
                ws[c["id8"]] = {"http": st5, "n_scripts": len(scripts),
                                "miu_vigilante": "miu-vigilante" in scripts,
                                "success": j5.get("success")}
            except Exception:
                ws[c["id8"]] = {"http": st5, "error": "parse"}
        v["workers_scripts"] = ws
    else:
        v["vivo"] = False
        errs = (j.get("errors") or [])
        v["error_code"] = errs[0].get("code") if errs else None
        v["error_msg"] = errs[0].get("message") if errs else body[:120].decode("utf-8", "ignore")
    veredictos[hh] = v
    time.sleep(0.3)
out["veredictos_cf"] = veredictos
out["resumen_cf"] = {
    "vivos": sum(1 for v in veredictos.values() if v.get("vivo")),
    "muertos_401": sum(1 for v in veredictos.values() if v.get("verify_http") == 401),
    "formato_400": sum(1 for v in veredictos.values() if v.get("verify_http") == 400),
    "otros": sum(1 for v in veredictos.values() if v.get("verify_http") not in (200, 401, 400)),
}

# --- 4. global keys (37 hex): probar con X-Auth-Email de las cuentas conocidas ---
emails = ["Jaimepvicente@gmail.com", "Tabletonephantom@gmail.com", "Dieguito.vg16@gmail.com",
          "Franchescopalacios9@gmail.com", "Franrussell81@gmail.com", "Dereckcito.vg16@gmail.com",
          "Jaime.p.viccente@gmail.com", "Jaimedanielmartinez75@gmail.com", "Cipher19051997@gmail.com"]
gk = [e for e in candidatos.values() if e["clase"] == "global_key_37hex"]
gk_out = []
for e in gk:
    tok = e["_v"]
    r = {"hash": e["hash"], "filas": e["filas"], "len": e["len"], "intentos": []}
    for em in emails:
        st, body = http_get_retry(CF + "/user",
                                  dict(UA, **{"X-Auth-Email": em, "X-Auth-Key": tok}), timeout=20)
        ok = False
        try:
            ok = json.loads(body).get("success") is True
        except Exception:
            pass
        r["intentos"].append({"email": em, "http": st, "success": ok})
        if ok:
            r["email_match"] = em
            break
        time.sleep(0.2)
    gk_out.append(r)
out["global_keys"] = gk_out

# --- 5. service_role de Coord en local (claims, nunca valores) ---
sr = {"archivos_con_service_role_coord": [], "archivos_con_service_role_otro_ref": []}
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
            if pl.get("role") == "service_role":
                rec = {"archivo": p, "ref": pl.get("ref"), "role": "service_role",
                       "iss": pl.get("iss"), "iat": pl.get("iat"), "exp": pl.get("exp")}
                if pl.get("ref") == REF:
                    sr["archivos_con_service_role_coord"].append(rec)
                else:
                    sr["archivos_con_service_role_otro_ref"].append(rec)
                break
out["service_role_local"] = sr

# --- 6. /salud de los dos despliegues vivos ---
salud = {}
for nombre, url in [("jaimepvicente", "https://miu-vigilante.jaimepvicente.workers.dev/salud"),
                    ("dereckcito-vg16", "https://miu-vigilante.miu-beacon-6915f743.workers.dev/salud")]:
    st, body = http_get_retry(url, dict(UA), timeout=20)
    try:
        j = json.loads(body)
        salud[nombre] = {"http": st, "version": j.get("version"), "ultima_vuelta": j.get("ultima_vuelta"),
                         "ok": j.get("ok"), "nodo": j.get("nodo")}
    except Exception:
        salud[nombre] = {"http": st, "body": body[:160].decode("utf-8", "ignore")}
out["salud_worker_vivo"] = salud

# --- 7. nombres service_role en el volcado local de Coord (si existe) ---
dump = os.path.expanduser("~/workspace/reconstruccion/supabase_coord/relay_config.json")
if os.path.exists(dump):
    try:
        d = json.load(open(dump))
        out["volcado_local_coord"] = {"archivo": dump, "filas": len(d),
                                      "nombres_service_role": [r.get("clave") for r in d if "service_role" in str(r.get("clave", "")).lower()],
                                      "nombres_coord_secret": [r.get("clave") for r in d if "coord_secret" in str(r.get("clave", "")).lower()],
                                      "mtime_utc": datetime.fromtimestamp(os.path.getmtime(dump), timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}
    except Exception as ex:
        out["volcado_local_coord"] = {"error": str(ex)[:120]}
else:
    out["volcado_local_coord"] = {"existe": False}

out["fin_utc"] = now()
for e in candidatos.values():
    e.pop("_v", None)
json.dump(out, open(os.path.join(OUTDIR, "sonda_piezas_v36_bruto.json"), "w"), indent=2, ensure_ascii=False)
print(json.dumps({"inicio": out["inicio_utc"], "fin": out["fin_utc"],
                  "relay_total": out["relay_config"].get("total_filas"),
                  "candidatos": out["candidatos_cf"],
                  "resumen_cf": out["resumen_cf"]}, indent=2, ensure_ascii=False))
