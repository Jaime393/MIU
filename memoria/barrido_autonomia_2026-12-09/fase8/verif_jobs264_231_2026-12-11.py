#!/usr/bin/env python3
"""Fase 8 frente 1 - VERIFICACION jobs 264/231 contra el no-op (SOLO LECTURA).
Preparada en fase 8 para correr el 2026-12-11 ~03:05Z (tras la corrida de
264, 03:00Z) y ~03:35Z (tras la de 231, 03:30Z), o una sola vez ~04:05Z
cubriendo ambas. NO dispara nada: solo lee.
Que esperar (SÉ, fase 7 + fase 8 sonda 1):
- job 264 corpus-poda-3am, `0 3 * * *`, active; ultima corrida 2026-12-07
  03:55:00Z runid 355530 succeeded (la E1); 31 corridas, 30 fallos.
- job 231 corpus-dedup-diario, `30 3 * * *`, active; ultima corrida
  2026-12-07 04:00:01Z runid 355561 succeeded; 31 corridas, 30 fallos.
- Ambos comandan hoy `SELECT fn_corpus_poda()`; fn_corpus_poda ES el no-op
  (prosrc md5 35fbc8caf743a7032562b226da972dfa, len 912, marcador
  NEUTRALIZADA_2026-12-08, 0 DELETE) verificado 2026-12-10 17:52Z.
- Esperado por corrida: EXACTAMENTE 1 fila nueva en gossip_log de Canada
  con tipo='fn_corpus_poda_deshabilitada', origen='neutralizacion-poda',
  destino='ecosistema', ts ~= hora de la corrida, payload con
  funcion='public.fn_corpus_poda', estado='deshabilitada', fid=
  'neutralizacion-poda-<epoch>'.
- El runid de cada corrida es el de cron.job_run_details de Canada
  (jobid 264 / 231, start_time 2026-12-11 03:00Z / 03:30Z); el gossip NO
  guarda runid: el cruce es por ts (la fila del no-op lleva ts ~= fin de
  la corrida) y por fid (epoch dentro del payload).
- Corpus NO debe cambiar por estas corridas: conteo antes/des pues (el
  no-op no borra; el goteo de job 229 a las 03:40Z suma 8 filas aparte,
  no confundir: las 03:40Z son panteon, no poda).
- Si una corrida marca failed o no aparece fila del no-op: REGISTRARLO
  tal cual (no re-disparar, no tocar nada) y avisar al coordinador.
HIGIENE: sanitize() redacta JWT y tokens Telegram en todo crudo guardado.
Las credenciales se extraen en memoria con curl_raw y nunca se guardan.
Uso: python3 verif_jobs264_231_2026-12-11.py [etiqueta]
Salida: verif_jobs264_231_2026-12-11_<etiqueta>.json
"""
import json, subprocess, datetime, hashlib, base64, re, sys
from datetime import timezone

ETIQ = sys.argv[1] if len(sys.argv) > 1 else "0405Z"
BASE = "/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8"
COORD_REF = "fepyzxwyneervidlybvi"
CANADA_REF = "fxmupxpwzzxnjcscpyuw"
UA = "Hebra-MIU-fase8-verif-264-231/1.0"
OUT = BASE + f"/verif_jobs264_231_2026-12-11_{ETIQ}.json"
MD5_ESPERADO = "35fbc8caf743a7032562b226da972dfa"

def sanitize(s):
    if not isinstance(s, str):
        return s
    s = re.sub(r"eyJ[A-Za-z0-9_\-]*", "[JWT-REDACTADO]", s)
    s = re.sub(r"\b\d{8,10}:[A-Za-z0-9_\-]{30,}\b", "[TELEGRAM-BOT-TOKEN-REDACTED]", s)
    s = re.sub(r"sbp_[A-Za-z0-9]+", "[PAT-REDACTADO]", s)
    return s

dump = json.load(open("/home/hatch/workspace/reconstruccion/supabase_coord/relay_config.json"))
coord_anon = {r["clave"]: r["valor"] for r in dump}["self_anon"]

def curl_raw(method, url, token, data=None, bearer_only=False):
    cmd = ["curl", "-s", "-w", "\n%{http_code}", "--max-time", "90", "--retry", "2",
           "-A", UA, "-H", "Accept: application/json",
           "-H", f"Authorization: Bearer {token}", "-X", method]
    if not bearer_only:
        cmd += ["-H", f"apikey: {token}"]
    if data is not None:
        cmd += ["-H", "Content-Type: application/json", "--data", json.dumps(data)]
    cmd += [url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = r.stdout.rsplit("\n", 1)
    return out[0], (out[1] if len(out) > 1 else "?")

def curl(method, url, token, data=None, bearer_only=False):
    body, code = curl_raw(method, url, token, data, bearer_only)
    return sanitize(body), code

def get_clave_coord(nombre):
    url = (f"https://{COORD_REF}.supabase.co/rest/v1/relay_config"
           f"?select=clave,valor&clave=eq.{nombre}")
    payload, code = curl_raw("GET", url, coord_anon)
    try:
        rows = json.loads(payload) if code == "200" else []
    except Exception:
        rows = []
    return code, rows

def first_str_value(rows, prefix=None):
    for r in rows:
        v = r.get("valor")
        if isinstance(v, str) and (prefix is None or v.startswith(prefix)):
            return v
        try:
            p = json.loads(v)
            if isinstance(p, list) and p:
                return str(p[0])
        except Exception:
            pass
    return None

res = {"etiqueta": ETIQ, "fecha_inicio": datetime.datetime.now(timezone.utc).isoformat(),
       "canada_ref": CANADA_REF, "md5_noop_esperado": MD5_ESPERADO}

code, rows = get_clave_coord("canada_anon")
canada_anon = first_str_value(rows, "eyJ")
print("canada_anon:", code, bool(canada_anon and canada_anon.startswith("eyJ")), flush=True)
code, rows = get_clave_coord("supa_sbp_dereckcito")
pat_canada = first_str_value(rows, "sbp_")
print("PAT Canada:", code, bool(pat_canada and pat_canada.startswith("sbp_")), flush=True)
res["credenciales_ok"] = {"canada_anon": bool(canada_anon), "pat_canada": bool(pat_canada)}

def mgmt(sql):
    p, c = curl("POST", f"https://api.supabase.com/v1/projects/{CANADA_REF}/database/query",
                pat_canada, data={"query": sql}, bearer_only=True)
    return p, c

def q(key, sql):
    p, c = mgmt(sql)
    print(key, "HTTP:", c, flush=True)
    res[key] = {"http": c, "raw": p}
    return p, c

# 0. Canada viva
payload, code = curl("GET", f"https://{CANADA_REF}.supabase.co/rest/v1/relay_config?select=clave&limit=1", canada_anon)
print("Canada PostgREST HTTP:", code, flush=True)
res["canada_postgrest"] = {"http": code}

# 1. Corridas 264/231 del 2026-12-11 (esperadas 03:00Z y 03:30Z)
for jid in (264, 231):
    q(f"job{jid}_corridas_20261211",
      f"SELECT runid, status, start_time, end_time FROM cron.job_run_details "
      f"WHERE jobid = {jid} AND start_time >= '2026-12-11 00:00:00+00' "
      f"ORDER BY start_time DESC LIMIT 3")
    q(f"job{jid}_conteo_total",
      f"SELECT count(*) AS n FROM cron.job_run_details WHERE jobid = {jid}")

# 2. Filas del no-op (esperadas: 1 por corrida, 2 en total tras las 03:30Z)
q("noop_filas_total",
  "SELECT count(*) AS n FROM gossip_log WHERE tipo = 'fn_corpus_poda_deshabilitada'")
q("noop_filas_20261211",
  "SELECT id, origen, destino, tipo, ts FROM gossip_log "
  "WHERE tipo = 'fn_corpus_poda_deshabilitada' AND ts >= '2026-12-11 00:00:00+00' "
  "ORDER BY ts")
# payload de cada fila nueva (fid + epoch; sin valores sensibles: el payload
# del no-op solo lleva funcion/estado/motivo/fid/fecha)
q("noop_payloads_20261211",
  "SELECT id, ts, payload FROM gossip_log "
  "WHERE tipo = 'fn_corpus_poda_deshabilitada' AND ts >= '2026-12-11 00:00:00+00' "
  "ORDER BY ts")

# 3. El no-op sigue intacto (re-lectura prosrc + md5)
p, c = mgmt("SELECT p.prosrc AS cuerpo FROM pg_proc p JOIN pg_namespace n "
            "ON n.oid = p.pronamespace WHERE n.nspname = 'public' "
            "AND p.proname = 'fn_corpus_poda'")
print("fn_corpus_poda HTTP:", c, flush=True)
d = {"http": c}
if c == "201":
    try:
        rr = json.loads(p)
        if rr:
            cuerpo = rr[0]["cuerpo"]
            d["md5_prosrc"] = hashlib.md5(cuerpo.encode()).hexdigest()
            d["len_prosrc"] = len(cuerpo)
            d["coincide_md5_esperado"] = d["md5_prosrc"] == MD5_ESPERADO
            d["tiene_marcador"] = "NEUTRALIZADA_2026-12-08" in cuerpo
            d["tiene_DELETE_FROM"] = "DELETE FROM" in cuerpo.upper()
    except Exception as e:
        d["parse_error"] = str(e)
res["fn_corpus_poda"] = d

# 4. Corpus no debe haber cambiado por la poda (conteo + max ts; el goteo
# de las 03:40Z suma 8 filas aparte: se registra el conteo por hora 03:00Z)
q("corpus_conteo", "SELECT count(*) AS n FROM corpus_busqueda")
q("corpus_hora_0300",
  "SELECT count(*) AS n FROM corpus_busqueda "
  "WHERE ts >= '2026-12-11 03:00:00+00' AND ts < '2026-12-11 04:00:00+00'")
q("corpus_hora_0300_detalle",
  "SELECT ts, count(*) AS n FROM corpus_busqueda "
  "WHERE ts >= '2026-12-11 03:00:00+00' AND ts < '2026-12-11 04:00:00+00' "
  "GROUP BY 1 ORDER BY 1")
q("gossip_conteo", "SELECT count(*) AS n FROM gossip_log")

res["fecha_fin"] = datetime.datetime.now(timezone.utc).isoformat()
json.dump(res, open(OUT, "w"), indent=1, ensure_ascii=False)
print("bruto en:", OUT)
print("VEREDICTO ESPERADO: 2 filas noop (una ~03:00Z, una ~03:30Z), "
      "ambos jobs succeeded, md5 coincide, corpus sin borrado.")
