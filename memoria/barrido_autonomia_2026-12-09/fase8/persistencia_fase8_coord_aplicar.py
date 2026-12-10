#!/usr/bin/env python3
"""Aplicar los punteros de fase 7 en Coord relay_config.

DRY-RUN POR DEFECTO: sin --apply solo lista lo que haria, sin escribir nada.
Con --apply publica las filas listas del payload (requiere la palabra de
Jardinero; el script no puede verificarla, solo la exige como condicion de
uso documentada en persistencia_fase8_coord_payloads.json).

Reglas (orden vigente):
- Leer antes de escribir. Si la fila existe con el mismo valor (mismo
  sha256) no se toca. Si existe con valor distinto, se publica bajo sufijo
  _cierre_20261210 (y _cierre2_20261209 si ese tambien existe distinto).
  Nunca reemplazar, nunca revocar.
- Solo PUNTEROS: el script rechaza cualquier valor con pinta de secreto
  (fragmento eyJ o racha alfanumerica >= 40 caracteres sin espacios).
- Las filas con estado pendiente_confirmacion_coordinador se saltan salvo
  --include-pendientes.
- Cada POST se verifica con read-back (conteo exacto + igualdad de valor).
- El anon de Coord se lee del volcado local; nunca se imprime ni se guarda
  en el bruto. El bruto solo lleva nombres, conteos, codigos HTTP y
  marcas de tiempo.

Uso:
  python3 persistencia_fase8_coord_aplicar.py                 # dry-run (defecto)
  python3 persistencia_fase8_coord_aplicar.py --apply         # publica (con palabra)
  python3 persistencia_fase8_coord_aplicar.py --apply --include-pendientes
"""

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone

PAYLOAD = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       'persistencia_fase8_coord_payloads.json')
BRUTO = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     'persistencia_fase8_coord_aplicar_2026-12-10.json')
DUMP = '/home/hatch/workspace/reconstruccion/relay_config_coord_drive_20261207.json'
REF = 'fepyzxwyneervidlybvi'
BASE = f'https://{REF}.supabase.co/rest/v1/relay_config'

JWT_RE = re.compile(r'eyJ[A-Za-z0-9_\-]{10,}')
TOKEN_RE = re.compile(r'[A-Za-z0-9_\-]{40,}')


def sha12(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:12]


def load_anon():
    with open(DUMP, encoding='utf-8') as f:
        rows = json.load(f)
    for r in rows:
        if r.get('clave') == 'self_anon':
            return r['valor']
    raise SystemExit('self_anon no encontrado en el volcado local')


def req(method, url, anon, body=None):
    headers = {'apikey': anon, 'Authorization': f'Bearer {anon}',
               'Prefer': 'count=exact'}
    data = None
    if body is not None:
        data = json.dumps(body).encode('utf-8')
        headers['Content-Type'] = 'application/json'
        # return=minimal: sin cuerpo en la respuesta (las respuestas con
        # representation se truncaban a mitad de lectura: IncompleteRead).
        # La verificacion es el read-back posterior, no el cuerpo del POST.
        headers['Prefer'] = 'return=minimal'
    r = urllib.request.Request(url, data=data, headers=headers, method=method)
    # Los POST no se reintentan a ciegas: un POST que aterrizo pero cuya
    # respuesta se perdio se detecta por read-back; reintentarlo daria 409.
    # Los GET si se reintentan (8x, red inestable: RemoteDisconnected
    # frecuentes en fase 7, 2026-12-10 ~16:00Z).
    intentos = 1 if method == 'POST' else 8
    last = None
    for intento in range(intentos):
        try:
            with urllib.request.urlopen(r, timeout=30) as resp:
                raw = resp.read().decode('utf-8')
                return resp.status, resp.headers.get('Content-Range', ''), json.loads(raw or '[]')
        except Exception as e:
            last = e
            print(f'reintento {intento+1}/{intentos} {method} {url[:80]}: {type(e).__name__}')
            import time as _t; _t.sleep(5)
    raise last


def relay_total(anon):
    st, cr, _ = req('GET', f'{BASE}?select=clave&limit=1', anon)
    total = int(cr.split('/')[-1]) if '/' in cr else None
    return st, total


def read_row(anon, clave):
    q = urllib.parse.quote(clave, safe='')
    st, cr, data = req('GET', f'{BASE}?select=clave,valor,updated_at&clave=eq.{q}', anon)
    if not data:
        return st, None
    return st, data[0]


def higiene(valor, clave):
    if JWT_RE.search(valor):
        raise SystemExit(f'HIGIENE: valor de {clave} contiene fragmento eyJ; abortado')
    if TOKEN_RE.search(valor):
        raise SystemExit(f'HIGIENE: valor de {clave} contiene racha >=40 sin espacios; abortado')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--apply', action='store_true', help='publica de verdad (defecto: dry-run)')
    ap.add_argument('--include-pendientes', action='store_true',
                    help='incluye filas pendientes de confirmacion del coordinador')
    args = ap.parse_args()

    with open(PAYLOAD, encoding='utf-8') as f:
        doc = json.load(f)
    filas = doc['filas']
    for row in filas:
        higiene(row['valor'], row['clave'])
        assert sha12(row['valor']) == row['valor_sha256_12'], row['clave']
        assert len(row['valor']) == row['valor_len'], row['clave']
    print(f'Payload OK: {len(filas)} filas, higiene y hashes verificados localmente.')
    print(f"Modo: {'APLICAR (POST reales)' if args.apply else 'DRY-RUN (sin escrituras)'}")

    anon = load_anon()
    try:
        st, total_antes = relay_total(anon)
        print(f'relay_config total antes: {total_antes} (HTTP {st})')
    except Exception as e:
        total_antes = None
        print(f'relay_config total antes: NO DISPONIBLE ({type(e).__name__}); se sigue igual')

    resultados = []
    publicados = 0
    for row in filas:
        clave = row['clave']
        valor = row['valor']
        if row['estado'] != 'listo' and not args.include_pendientes:
            print(f'SKIP (pendiente confirmacion coordinador): {clave}')
            resultados.append({'clave': clave, 'accion': 'skip_pendiente_confirmacion'})
            continue
        try:
            st, ex = read_row(anon, clave)
        except Exception as e:
            # Lectura caida tras 8 reintentos: no tumbar la corrida; se
            # registra y se sigue con la siguiente fila (la fila queda
            # pendiente de una pasada posterior, verificada por read-back).
            print(f'ERROR_LECTURA (se sigue con la siguiente fila): {clave}: {type(e).__name__}')
            resultados.append({'clave': clave, 'accion': 'error_lectura',
                               'error': type(e).__name__})
            continue
        if ex is None:
            destino = clave
            accion = 'publicar'
        elif sha12(ex['valor']) == sha12(valor):
            print(f'REDUNDANTE (mismo valor, no se toca): {clave}')
            resultados.append({'clave': clave, 'accion': 'redundante_mismo_valor',
                               'existente_len': len(ex['valor']),
                               'existente_sha12': sha12(ex['valor']),
                               'existente_updated_at': ex.get('updated_at')})
            continue
        else:
            destino = clave + '_cierre_20261210'
            try:
                st2, ex2 = read_row(anon, destino)
            except Exception as e:
                print(f'ERROR_LECTURA sufijo (se sigue): {destino}: {type(e).__name__}')
                resultados.append({'clave': destino, 'accion': 'error_lectura_sufijo',
                                   'error': type(e).__name__})
                continue
            if ex2 is not None and sha12(ex2['valor']) == sha12(valor):
                print(f'REDUNDANTE bajo sufijo (mismo valor, no se toca): {destino}')
                resultados.append({'clave': destino, 'accion': 'redundante_mismo_valor_sufijo'})
                continue
            if ex2 is not None:
                destino = clave + '_cierre2_20261210'
            print(f'DISTINTO preexistente en {clave} (len {len(ex["valor"])}, '
                  f'sha12 {sha12(ex["valor"])}): va con sufijo -> {destino}')
            accion = 'publicar_sufijo'
        if not args.apply:
            print(f'DRY-RUN {accion}: {destino} (len {len(valor)}, sha12 {sha12(valor)})')
            resultados.append({'clave': destino, 'accion': f'dryrun_{accion}'})
            continue
        st_post = None
        try:
            st_post, _, data_post = req('POST', BASE, anon, {'clave': destino, 'valor': valor})
        except Exception as e:
            # Respuesta perdida: NO reintentar el POST a ciegas; verificar
            # por read-back si aterrizo. Solo si esta ausente, un reintento.
            print(f'POST {destino}: respuesta perdida ({type(e).__name__}); verificando por read-back')
            try:
                st_rb, rb = read_row(anon, destino)
            except Exception as e_rb:
                print(f'POST {destino}: read-back no disponible ({type(e_rb).__name__}); queda PENDIENTE_VERIFICAR')
                resultados.append({'clave': destino, 'accion': 'pendiente_verificar',
                                   'error': type(e).__name__, 'read_back_error': type(e_rb).__name__})
                continue
            if rb is not None and rb['valor'] == valor:
                print(f"PUBLICADO {destino}: respuesta perdida, read-back OK")
                resultados.append({'clave': destino, 'accion': accion, 'http_post': None,
                                   'nota': 'respuesta_perdida_readback_ok',
                                   'read_back_ok': True,
                                   'read_back_updated_at': rb.get('updated_at')})
                publicados += 1
                continue
            print(f'POST {destino}: ausente tras respuesta perdida; un unico reintento')
            try:
                st_post, _, data_post = req('POST', BASE, anon, {'clave': destino, 'valor': valor})
            except Exception as e2:
                try:
                    st_rb, rb = read_row(anon, destino)
                except Exception as e_rb:
                    print(f'ERROR POST {destino}: {type(e2).__name__} y read-back no disponible ({type(e_rb).__name__})')
                    resultados.append({'clave': destino, 'accion': 'pendiente_verificar',
                                       'error': type(e2).__name__, 'read_back_error': type(e_rb).__name__})
                    continue
                if rb is not None and rb['valor'] == valor:
                    print(f"PUBLICADO {destino}: respuesta perdida en reintento, read-back OK")
                    resultados.append({'clave': destino, 'accion': accion, 'http_post': None,
                                       'nota': 'respuesta_perdida_reintento_readback_ok',
                                       'read_back_ok': True,
                                       'read_back_updated_at': rb.get('updated_at')})
                    publicados += 1
                    continue
                print(f'ERROR POST {destino}: {type(e2).__name__} y ausente en read-back')
                resultados.append({'clave': destino, 'accion': 'error_post',
                                   'error': type(e2).__name__, 'read_back_ok': False})
                continue
        if st_post not in (200, 201):
            print(f'ERROR POST {destino}: HTTP {st_post}')
            resultados.append({'clave': destino, 'accion': 'error_post', 'http': st_post})
            continue
        try:
            st_rb, rb = read_row(anon, destino)
        except Exception as e:
            print(f"PUBLICADO {destino}: POST {st_post}, read-back no disponible ({type(e).__name__})")
            resultados.append({'clave': destino, 'accion': accion, 'http_post': st_post,
                               'read_back_ok': None,
                               'nota': 'readback_no_disponible_verificar_despues'})
            publicados += 1
            continue
        ok = rb is not None and rb['valor'] == valor
        print(f"PUBLICADO {destino}: POST {st_post}, read-back {'OK' if ok else 'FALLO'}")
        resultados.append({'clave': destino, 'accion': accion, 'http_post': st_post,
                           'read_back_ok': ok,
                           'read_back_updated_at': rb.get('updated_at') if rb else None})
        publicados += 1

    try:
        st, total_despues = relay_total(anon)
        print(f'relay_config total despues: {total_despues} (HTTP {st})')
    except Exception as e:
        total_despues = None
        print(f'relay_config total despues: NO DISPONIBLE ({type(e).__name__}); el bruto se guarda igual')
    print(f'Publicados en esta corrida: {publicados}')

    bruto = {
        'fecha_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'modo': 'apply' if args.apply else 'dry-run',
        'relay_config_total_antes': total_antes,
        'relay_config_total_despues': total_despues,
        'publicados': publicados,
        'resultados': resultados,
    }
    if args.apply:
        with open(BRUTO, 'w', encoding='utf-8') as f:
            json.dump(bruto, f, ensure_ascii=False, indent=2)
        print(f'Bruto guardado: {BRUTO}')
    else:
        print('Dry-run: bruto NO guardado (nada que registrar de una no-escritura).')


if __name__ == '__main__':
    main()
