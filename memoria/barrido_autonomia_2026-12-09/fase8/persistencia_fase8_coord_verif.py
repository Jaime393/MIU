#!/usr/bin/env python3
"""Verificacion independiente Coord fase 8 (solo lectura).
Lee cada puntero barrido_fase8_* y compara sha256 con el payload local;
mide el total de relay_config. Guarda el bruto en el mismo directorio.
"""
import hashlib
import json
import os
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8'
PAYLOAD = os.path.join(BASE, 'persistencia_fase8_coord_payloads.json')
OUT = os.path.join(BASE, 'persistencia_fase8_coord_verif_2026-12-10.json')
DUMP = '/home/hatch/workspace/reconstruccion/relay_config_coord_drive_20261207.json'
REF = 'fepyzxwyneervidlybvi'
URL = f'https://{REF}.supabase.co/rest/v1/relay_config'


def sha12(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:12]


def load_anon():
    with open(DUMP, encoding='utf-8') as f:
        rows = json.load(f)
    for r in rows:
        if r.get('clave') == 'self_anon':
            return r['valor']
    raise SystemExit('self_anon no encontrado en el volcado local')


def req(url, anon, intentos=8):
    last = None
    for i in range(intentos):
        try:
            r = urllib.request.Request(url, headers={'apikey': anon,
                        'Authorization': f'Bearer {anon}', 'Prefer': 'count=exact'})
            with urllib.request.urlopen(r, timeout=30) as resp:
                raw = resp.read().decode('utf-8')
                return resp.status, resp.headers.get('Content-Range', ''), json.loads(raw or '[]')
        except Exception as e:
            last = e
            time.sleep(5)
    raise last


def main():
    doc = json.load(open(PAYLOAD, encoding='utf-8'))
    anon = load_anon()
    st, cr, _ = req(f'{URL}?select=clave&limit=1', anon)
    total = int(cr.split('/')[-1]) if '/' in cr else None
    resultados = []
    for row in doc['filas']:
        clave = row['clave']
        try:
            _, _, data = req(f"{URL}?select=clave,valor,updated_at&clave=eq.{urllib.parse.quote(clave, safe='')}", anon)
        except Exception as e:
            resultados.append({'clave': clave, 'estado': 'ERROR_LECTURA',
                               'error': type(e).__name__})
            print(f'ERROR_LECTURA {clave}: {type(e).__name__}', flush=True)
            continue
        if not data:
            resultados.append({'clave': clave, 'estado': 'AUSENTE'})
            print(f'AUSENTE {clave}', flush=True)
            continue
        ex = data[0]
        ok = sha12(ex['valor']) == row['valor_sha256_12']
        resultados.append({'clave': clave, 'estado': 'OK' if ok else 'VALOR_DISTINTO',
                           'valor_len': len(ex['valor']),
                           'valor_sha256_12': sha12(ex['valor']),
                           'esperado_sha256_12': row['valor_sha256_12'],
                           'updated_at': ex.get('updated_at')})
        print(('OK ' if ok else 'DISTINTO ') + clave, flush=True)
    bruto = {'fecha_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
             'relay_config_total': total,
             'claves_ok': sum(1 for r in resultados if r['estado'] == 'OK'),
             'claves_totales': len(resultados),
             'resultados': resultados}
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(bruto, f, ensure_ascii=False, indent=2)
    print(f"OK {bruto['claves_ok']}/{bruto['claves_totales']} total={total} -> {OUT}")


if __name__ == '__main__':
    main()
