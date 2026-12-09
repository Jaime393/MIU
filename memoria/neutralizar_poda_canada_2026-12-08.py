#!/usr/bin/env python3
"""Frente B — Neutralizar fn_corpus_poda en Canada ANTES de que vuelvan los jobs 264/231.

Contexto (plan_reparacion_e1_2026-12-08.md §5 paso 1):
- Canada (Supabase ref fxmupxpwzzxnjcscpyuw) cayo 2026-12-07 19:12 UTC
  (PostgREST 503, disco 100%).
- E1 creo public.fn_corpus_poda(), que borro 193.359 filas de
  corpus_busqueda el 2026-12-07. Los jobs 264 (corpus-poda-3am, 03:00 UTC)
  y 231 (corpus-dedup-diario, 03:30 UTC) la llaman. Cuando Canada vuelva,
  la proxima corrida volveria a borrar.
- Este script reemplaza la funcion por un no-op con la MISMA firma que
  solo escribe una nota en gossip_log. Reversible: el cuerpo original
  queda guardado en e1_aplicar_corpus_20261206.py (FN_PODA).

Que hace, paso a paso:
  1. Sonda Canada (maximo 3 intentos, con pausas de 10 s):
     a. PostgREST root (GET sin auth).
     b. Lectura minima de relay_config (1 fila, solo clave) con la anon
        de Canada leida del volcado local de Coord.
     c. Management API (GET /v1/projects/<ref>) con el PAT.
     Si Canada sigue caida (503 / 000 / no-200 en la raiz), sale con
     codigo 0 SIN TOCAR NADA. No hay reintentos en bucle infinito.
  2. Lee el PAT de Canada del volcado local
     supabase_canada/relay_config.json, clave `supa_sbp_dereckcito`
     (valor = lista JSON; el PAT es el primer elemento, patron de
     f26_aplicar_sql_20261202.py). Fallback, solo si Canada esta viva:
     lectura en vivo por PostgREST con canada_anon de la clave
     `supa_sbp_dereckcito_vg16_b` (patron de e1_aplicar_corpus_20261206.py).
  3. Idempotencia: lee la definicion actual de public.fn_corpus_poda
     (pg_proc.prosrc por Management API). Si ya contiene el marcador
     del no-op, no hace nada y sale con codigo 0.
  4. Reemplaza la funcion por el no-op (CREATE OR REPLACE FUNCTION,
     misma firma p_lote int DEFAULT 5000, p_max_lotes int DEFAULT 60,
     SECURITY DEFINER). El no-op NO borra nada: solo inserta una fila
     en gossip_log (origen neutralizacion-poda, tipo
     fn_corpus_poda_deshabilitada, destino incluido) y devuelve texto.
  5. Verificacion: relee prosrc y confirma que es el no-op (marcador
     presente, sin DELETE). Lee (solo lectura) los jobs 264/231 para
     dejar constancia de a que apuntan.
  6. NO cambia horarios de jobs, NO borra nada, NO toca ninguna tabla
     salvo el INSERT que el propio no-op hara cuando un job lo llame.

Seguridad: NUNCA imprime el valor del PAT ni de ninguna clave/token/JWT.
Solo nombres de claves, longitudes, prefijos y codigos HTTP.

Uso: python3 neutralizar_poda_canada_2026-12-08.py
Salida 0 = Canada caida (nada hecho) | ya neutralizada (nada hecho) |
         neutralizada ahora (verificada). Salida 1 = error real.
"""
import json
import os
import subprocess
import sys
import time

CANADA_REF = "fxmupxpwzzxnjcscpyuw"
CANADA_REST = f"https://{CANADA_REF}.supabase.co/rest/v1"
MGMT = f"https://api.supabase.com/v1/projects/{CANADA_REF}"
UA = "Hebra-MIU/1.0"

BASE = os.path.expanduser("~/workspace/reconstruccion")
DUMP_CANADA = os.path.join(BASE, "supabase_canada", "relay_config.json")
DUMP_COORD = os.path.join(BASE, "supabase_coord", "relay_config.json")

PAT_KEY_LOCAL = "supa_sbp_dereckcito"          # valor: lista JSON, PAT = [0]
PAT_KEY_LIVE = "supa_sbp_dereckcito_vg16_b"    # fallback en vivo (patron E1)
ANON_KEY = "canada_anon"

MAX_SONDAS = 3
PAUSA_SONDA_S = 10

MARCADOR = "NEUTRALIZADA_2026-12-08"

FN_NOOP = f"""
CREATE OR REPLACE FUNCTION public.fn_corpus_poda(p_lote int DEFAULT 5000, p_max_lotes int DEFAULT 60)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
AS $function$
DECLARE
  fid TEXT;
BEGIN
  -- {MARCADOR}: no-op. La poda E1 borro 193359 filas de corpus_busqueda
  -- el 2026-12-07; los jobs 264 (03:00 UTC) y 231 (03:30 UTC) llaman a
  -- esta funcion. Mientras este no-op, esas corridas no borran nada.
  -- Cuerpo original guardado en e1_aplicar_corpus_20261206.py (FN_PODA).
  fid := 'neutralizacion-poda-'||extract(epoch from now())::bigint::text;
  INSERT INTO public.gossip_log(origen, destino, tipo, payload, confianza, flow_id, ts)
  VALUES('neutralizacion-poda', 'ecosistema', 'fn_corpus_poda_deshabilitada',
    jsonb_build_object('funcion', 'public.fn_corpus_poda',
      'estado', 'deshabilitada',
      'motivo', 'E1 borro 193359 filas de corpus_busqueda el 2026-12-07; jobs 264/231 neutralizados',
      'fid', fid,
      'fecha', '2026-12-08'), 0.92, fid, NOW());
  RETURN 'fn_corpus_poda deshabilitada (no-op 2026-12-08): 0 filas tocadas';
END;
$function$;
"""

SQL_LEER_FIRMA = (
    "SELECT p.proname AS nombre, pg_get_function_identity_arguments(p.oid) AS args, "
    "p.prosrc AS cuerpo FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace "
    "WHERE n.nspname = 'public' AND p.proname = 'fn_corpus_poda'"
)
SQL_JOBS = (
    "SELECT jobid, jobname, schedule, command, active FROM cron.job "
    "WHERE jobid IN (231, 264) ORDER BY jobid"
)


def curl_json(method, url, headers, body=None, timeout=30):
    """curl con codigo HTTP. Devuelve (status, datos). status 0 = sin conexion.
    Nunca incluye valores de secretos en lo que devuelve para imprimir."""
    cmd = ["curl", "-sS", "-m", str(timeout), "-w", "\n%{http_code}",
           "-X", method, url, "-H", f"User-Agent: {UA}"]
    for k, v in headers.items():
        cmd += ["-H", f"{k}: {v}"]
    if body is not None:
        cmd += ["--data", json.dumps(body)]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 30)
    except subprocess.TimeoutExpired:
        return 0, {"_error": "timeout curl"}
    if r.returncode != 0 or not r.stdout.strip():
        return 0, {"_error": (r.stderr or "curl sin salida")[:200]}
    try:
        *cuerpo, codigo = r.stdout.rstrip("\n").rsplit("\n", 1)
        st = int(codigo)
    except ValueError:
        return 0, {"_error": "respuesta no interpretable: " + r.stdout[:200]}
    txt = "\n".join(cuerpo).strip()
    if 200 <= st < 300:
        return st, (json.loads(txt) if txt else {})
    return st, {"_error": txt[:400]}


def mgmt_query(pat, sql):
    """Una consulta SQL por Management API (patron f26_aplicar_sql_20261202.py)."""
    cmd = ["curl", "-sS", "-m", "90", "-w", "\n%{http_code}", "-X", "POST",
           f"{MGMT}/database/query",
           "-H", f"Authorization: Bearer {pat}",
           "-H", "Content-Type: application/json",
           "-H", f"User-Agent: {UA}",
           "--data", json.dumps({"query": sql})]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return 0, {"_error": "timeout Management API"}
    if r.returncode != 0 or not r.stdout.strip():
        return 0, {"_error": (r.stderr or "curl sin salida")[:200]}
    try:
        *cuerpo, codigo = r.stdout.rstrip("\n").rsplit("\n", 1)
        st = int(codigo)
    except ValueError:
        return 0, {"_error": "respuesta no interpretable: " + r.stdout[:200]}
    txt = "\n".join(cuerpo).strip()
    if 200 <= st < 300:
        return st, (json.loads(txt) if txt else {})
    return st, {"_error": txt[:400]}


def cargar_dump(ruta):
    with open(ruta, "r", encoding="utf-8") as fh:
        rows = json.load(fh)
    return {r["clave"]: r.get("valor") for r in rows
            if isinstance(r, dict) and "clave" in r}


def leer_pat_local():
    """PAT de Canada desde el volcado local. Devuelve (pat, clave_usada) o (None, None).
    Solo se informa nombre de clave, longitud y prefijo; jamas el valor."""
    try:
        claves = cargar_dump(DUMP_CANADA)
    except (OSError, ValueError) as e:
        print(f"  volcado local Canada no legible ({DUMP_CANADA}): {e}")
        return None, None
    print(f"  volcado local Canada: {len(claves)} claves")
    valor = claves.get(PAT_KEY_LOCAL)
    if isinstance(valor, str):
        try:
            lista = json.loads(valor)
            if isinstance(lista, list) and lista and isinstance(lista[0], str) \
                    and lista[0].startswith("sbp_"):
                print(f"  PAT hallado en local: clave={PAT_KEY_LOCAL} "
                      f"len={len(lista[0])} prefijo=sbp_")
                return lista[0], PAT_KEY_LOCAL
        except (ValueError, TypeError):
            pass
        if valor.startswith("sbp_"):
            print(f"  PAT hallado en local: clave={PAT_KEY_LOCAL} "
                  f"len={len(valor)} prefijo=sbp_")
            return valor, PAT_KEY_LOCAL
    print(f"  clave {PAT_KEY_LOCAL} ausente o sin formato PAT en el volcado local")
    return None, None


def leer_anon_local():
    try:
        claves = cargar_dump(DUMP_COORD)
    except (OSError, ValueError) as e:
        print(f"  volcado local Coord no legible: {e}")
        return None
    anon = claves.get(ANON_KEY)
    if isinstance(anon, str) and anon.startswith("eyJ"):
        print(f"  anon Canada hallada en volcado Coord: clave={ANON_KEY} "
              f"len={len(anon)} prefijo=eyJ")
        return anon
    print(f"  clave {ANON_KEY} ausente en el volcado Coord")
    return None


def sondear_canada(anon, pat):
    """Maximo MAX_SONDAS intentos, con pausas. Devuelve (viva, detalle).
    OJO (medido 2026-12-08 19:53 -05): el root de PostgREST NO sirve como
    sonda de vida — sin clave da 401 y con anon da 401 ("Only the
    service_role API key can be used for this endpoint") incluso en un
    proyecto sano. La sonda decisiva es la lectura minima de relay_config
    con la anon: 200 = viva, 503 PGRST002 = BD caida. Sin anon, el
    desempate es la Management API (GET proyecto)."""
    for intento in range(1, MAX_SONDAS + 1):
        st_root, _ = curl_json("GET", f"{CANADA_REST}/", {}, timeout=30)
        print(f"  sonda {intento}/{MAX_SONDAS}: PostgREST root HTTP {st_root} "
              f"(informativo: el root rechaza anon con 401 aun estando sano)")
        if anon:
            h = {"apikey": anon, "Authorization": f"Bearer {anon}"}
            st, rows = curl_json(
                "GET", f"{CANADA_REST}/relay_config?select=clave&limit=1",
                h, timeout=30)
            n = len(rows) if isinstance(rows, list) else 0
            print(f"    relay_config (limit=1): HTTP {st}, filas={n}")
            if st == 200:
                return True, f"relay_config HTTP 200 en sonda {intento}"
        elif pat:
            st, _ = curl_json("GET", MGMT,
                              {"Authorization": f"Bearer {pat}"}, timeout=30)
            print(f"    Management API GET proyecto: HTTP {st}")
            if st == 200:
                return True, f"Management API HTTP 200 en sonda {intento}"
        if intento < MAX_SONDAS:
            print(f"  pausa {PAUSA_SONDA_S}s antes de la siguiente sonda...")
            time.sleep(PAUSA_SONDA_S)
    return False, f"sin lectura 200 tras {MAX_SONDAS} sondas"


def main():
    print("== Frente B — neutralizar fn_corpus_poda en Canada ==")
    print(f"   proyecto: {CANADA_REF}")
    print(f"   fecha: 2026-12-08 | jobs en riesgo: 264 (03:00 UTC), 231 (03:30 UTC)")

    # Paso 0: claves locales (solo lectura de archivos; sin red).
    anon = leer_anon_local()
    pat, pat_clave = leer_pat_local()

    # Paso 1: sonda. Si Canada sigue caida, salir sin hacer nada.
    print("\n== Paso 1: sonda Canada (max 3 intentos) ==")
    viva, detalle = sondear_canada(anon, pat)
    if not viva:
        print("\nRESULTADO: Canada SIGUE CAIDA — " + detalle)
        print("No se hizo nada. Nada tocado, nada escrito. "
              "Volver a correr este script cuando Canada responda.")
        return 0

    print(f"\nCanada RESPONDE ({detalle}). Sigo con la sonda fina...")

    # Sonda fina 1: lectura minima de relay_config por PostgREST.
    if anon:
        h = {"apikey": anon, "Authorization": f"Bearer {anon}"}
        st, rows = curl_json(
            "GET", f"{CANADA_REST}/relay_config?select=clave&limit=1", h, timeout=30)
        n = len(rows) if isinstance(rows, list) else 0
        print(f"  PostgREST relay_config (limit=1): HTTP {st}, filas devueltas={n}")
        if st != 200:
            print("\nRESULTADO: Canada responde en raiz pero relay_config no lee "
                  f"(HTTP {st}). No sigo: sin lectura no hay PAT vivo ni Mgmt fiable.")
            return 0
    else:
        print("  sin anon local: salto la lectura minima de relay_config")

    # Sonda fina 2: Management API (solo lectura del proyecto).
    if not pat:
        print("  sin PAT local: intento el fallback en vivo (patron E1)...")
        if not anon:
            print("\nRESULTADO: sin PAT local y sin anon para el fallback en vivo. "
                  "No se puede contactar Management API. Nada hecho.")
            return 0
        h = {"apikey": anon, "Authorization": f"Bearer {anon}"}
        st, rows = curl_json(
            "GET",
            f"{CANADA_REST}/relay_config?clave=eq.{PAT_KEY_LIVE}&select=valor",
            h, timeout=30)
        if st == 200 and isinstance(rows, list) and rows \
                and isinstance(rows[0].get("valor"), str) \
                and rows[0]["valor"].startswith("sbp_"):
            pat = rows[0]["valor"]
            pat_clave = PAT_KEY_LIVE + " (en vivo)"
            print(f"  PAT hallado en vivo: clave={PAT_KEY_LIVE} "
                  f"len={len(pat)} prefijo=sbp_")
        else:
            print(f"\nRESULTADO: fallback en vivo fallo (HTTP {st}). Nada hecho.")
            return 0
    st, res = curl_json("GET", MGMT,
                        {"Authorization": f"Bearer {pat}"}, timeout=30)
    print(f"  Management API GET proyecto: HTTP {st}")
    if st != 200:
        print("\nRESULTADO: Management API no responde 200 "
              f"(HTTP {st}). Nada hecho.")
        return 0

    # Paso 2: idempotencia — leer la definicion actual.
    print("\n== Paso 2: leer definicion actual de public.fn_corpus_poda ==")
    st, res = mgmt_query(pat, SQL_LEER_FIRMA)
    print(f"  pg_proc por Management API: HTTP {st}")
    if st != 200:
        print(f"  ERROR: {str(res)[:300]}")
        print("\nRESULTADO: no se pudo leer la funcion. Nada hecho.")
        return 1
    if not res:
        print("  La funcion public.fn_corpus_poda NO EXISTE en Canada.")
        print("  (Los jobs 264/231 fallarian como antes de E1; nada que neutralizar.)")
        print("\nRESULTADO: sin funcion, nada que hacer.")
        return 0
    cuerpo = (res[0] or {}).get("cuerpo") or ""
    args = (res[0] or {}).get("args") or ""
    print(f"  funcion presente. args: {args}")
    print(f"  cuerpo actual: {len(cuerpo)} caracteres")
    if MARCADOR in cuerpo:
        print("  El cuerpo YA es el no-op (marcador presente).")
        print("\nRESULTADO: ya neutralizada. No se hizo nada.")
        return 0
    if "DELETE FROM" in cuerpo.upper():
        print("  El cuerpo actual CONTIENE DELETE (es la poda E1). Hay que reemplazarla.")
    else:
        print("  El cuerpo actual no es el no-op y no contiene DELETE visible; "
              "se reemplaza igualmente por el no-op canonico.")

    # Paso 3: reemplazo por el no-op.
    print("\n== Paso 3: reemplazar por el no-op (misma firma) ==")
    st, res = mgmt_query(pat, FN_NOOP)
    print(f"  CREATE OR REPLACE FUNCTION: HTTP {st}")
    if st != 200:
        print(f"  ERROR: {str(res)[:300]}")
        print("\nRESULTADO: el reemplazo FALLO. Nada verificado; revisar y reintentar.")
        return 1
    print("  Reemplazo aceptado por Management API.")

    # Paso 4: verificacion — releer prosrc y confirmar no-op.
    print("\n== Paso 4: verificacion (releer prosrc) ==")
    st, res = mgmt_query(pat, SQL_LEER_FIRMA)
    print(f"  pg_proc tras el reemplazo: HTTP {st}")
    if st != 200 or not res:
        print("\nRESULTADO: reemplazo enviado pero NO VERIFICADO "
              "(no se pudo releer). Revisar a mano antes de darlo por hecho.")
        return 1
    cuerpo2 = (res[0] or {}).get("cuerpo") or ""
    args2 = (res[0] or {}).get("args") or ""
    ok_marcador = MARCADOR in cuerpo2
    ok_sin_delete = "DELETE FROM" not in cuerpo2.upper()
    ok_firma = args2 == "p_lote integer DEFAULT 5000, p_max_lotes integer DEFAULT 60"
    print(f"  marcador presente: {ok_marcador}")
    print(f"  sin DELETE en el cuerpo: {ok_sin_delete}")
    print(f"  firma: {args2} (esperada p_lote/p_max_lotes con defaults: {ok_firma})")
    if not (ok_marcador and ok_sin_delete):
        print("\nRESULTADO: VERIFICACION FALLIDA. El cuerpo releido no es el no-op.")
        return 1

    # Solo lectura: estado de los jobs 264/231 (no se tocan).
    st, res = mgmt_query(pat, SQL_JOBS)
    print(f"\n  jobs 264/231 (solo lectura, HTTP {st}):")
    if st == 200 and isinstance(res, list):
        for r in res:
            print(f"    job {r.get('jobid')}: {r.get('jobname')} "
                  f"schedule={r.get('schedule')} active={r.get('active')} "
                  f"command={r.get('command')}")
    else:
        print(f"    no se pudieron leer ({str(res)[:200]})")

    print("\nRESULTADO: NEUTRALIZADA Y VERIFICADA.")
    print("  public.fn_corpus_poda es ahora un no-op: los jobs 264/231, cuando")
    print("  corran, solo escribiran una fila en gossip_log (origen")
    print("  neutralizacion-poda, tipo fn_corpus_poda_deshabilitada) y no")
    print("  borraran nada. Horarios de jobs sin tocar; nada borrado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
