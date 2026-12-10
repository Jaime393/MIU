#!/usr/bin/env python3
"""Higiene fase 7: escaneo de secretos en todo fase7/ ANTES de subir nada.
Solo conteos y contexto ENMASCARADO (el valor coincidente se sustituye por
[REDACTED-MATCH]); nunca se imprime ni se guarda ningun valor real.
Patrones: JWT real (eyJ + 10+ base64), token de bot Telegram (NNNN:35),
sbp_/sk-/ghp_/gsk_/AIza/xoxb/AKIA como valor, Bearer largo.
Uso: python3 persistencia_fase7_higiene.py
"""
import json
import os
import re
from datetime import datetime, timezone

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7'
OUT = os.path.join(BASE, 'persistencia_fase7_higiene_2026-12-10.json')

PATRONES = {
    'jwt_eyJ_10plus': re.compile(r'eyJ[A-Za-z0-9_\-]{10,}'),
    'jwt_eyJ_20plus': re.compile(r'eyJ[A-Za-z0-9_\-]{20,}'),
    'telegram_bot_token': re.compile(r'\b[0-9]{8,10}:[A-Za-z0-9_\-]{35}\b'),
    'sbp_valor': re.compile(r'sbp_[A-Za-z0-9]{20,}'),
    'sk_valor': re.compile(r'sk-[A-Za-z0-9_\-]{20,}'),
    'sk_proj_valor': re.compile(r'sk-proj-[A-Za-z0-9_\-]{20,}'),
    'ghp_valor': re.compile(r'ghp_[A-Za-z0-9]{20,}'),
    'gsk_valor': re.compile(r'gsk_[A-Za-z0-9]{20,}'),
    'AIza_valor': re.compile(r'AIza[A-Za-z0-9_\-]{20,}'),
    'xoxb_valor': re.compile(r'xoxb-[A-Za-z0-9\-]{10,}'),
    'AKIA_valor': re.compile(r'AKIA[A-Z0-9]{16}'),
    'bearer_largo': re.compile(r'Bearer [A-Za-z0-9_\-\.]{30,}'),
    'flag_jwt_redactado': re.compile(r'\[JWT-REDACTADO\]'),
    'flag_telegram_redacted': re.compile(r'\[TELEGRAM-BOT-TOKEN-REDACTED\]'),
}

# Contextos benignos conocidos: la coincidencia es literal de codigo de
# guarda / patron de grep / texto de higiene, no un valor. Se clasifican
# por el contexto enmascarado, no por el valor.
BENIGNO_RE = re.compile(
    r'(startswith\(|re\.compile\(|JWT_RE|TOKEN_RE|eyJ\[|forma_eyJ|\"eyJ\"|'
    r'\[REDACTED-MATCH\]\s*(como|en|de|es)|patr[oó]n|grep|higiene)',
    re.IGNORECASE)


def main():
    archivos = []
    for root, dirs, files in os.walk(BASE):
        dirs[:] = [d for d in dirs if d != '__pycache__']
        for fn in sorted(files):
            archivos.append(os.path.join(root, fn))
    archivos.sort()
    totales = {k: 0 for k in PATRONES}
    por_archivo = {}
    hallazgos = []  # solo contexto enmascarado, nunca valores
    for path in archivos:
        rel = os.path.relpath(path, BASE)
        try:
            with open(path, 'r', encoding='utf-8', errors='replace') as f:
                texto = f.read()
        except Exception as e:
            por_archivo[rel] = {'error_lectura': type(e).__name__}
            continue
        conteos = {}
        for nombre, rx in PATRONES.items():
            hits = list(rx.finditer(texto))
            n = len(hits)
            if n:
                conteos[nombre] = n
                totales[nombre] += n
                # Clasificar cada hit por contexto enmascarado (max 3 por
                # patron y archivo; el resto solo cuenta).
                for h in hits[:3]:
                    inicio = max(0, h.start() - 60)
                    fin = min(len(texto), h.end() + 60)
                    ctx = texto[inicio:h.start()] + '[REDACTED-MATCH]' + texto[h.end():fin]
                    ctx = ' '.join(ctx.split())
                    benigno = bool(BENIGNO_RE.search(ctx))
                    hallazgos.append({'archivo': rel, 'patron': nombre,
                                      'benigno_probable': benigno,
                                      'contexto_enmascarado': ctx})
        por_archivo[rel] = conteos
    informe = {
        'fecha_utc': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'archivos_escaneados': len(archivos),
        'totales_por_patron': totales,
        'por_archivo': por_archivo,
        'hallazgos_contexto_enmascarado': hallazgos,
    }
    with open(OUT, 'w', encoding='utf-8') as f:
        json.dump(informe, f, ensure_ascii=False, indent=2)
    print(f"Archivos escaneados: {len(archivos)}")
    for k, v in totales.items():
        print(f"  {k}: {v}")
    print(f"Informe: {OUT}")


if __name__ == '__main__':
    main()
