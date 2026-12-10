#!/usr/bin/env python3
"""Genera persistencia_fase8_coord_payloads.json (11 punteros, fase 8).

Reglas: solo PUNTEROS (rutas, nombres cortos, conteos, fechas). Ningun valor
lleva fragmento eyJ ni racha [A-Za-z0-9_-]{40,}; por eso los nombres de
archivo largos (>=40 caracteres) NO se escriben tal cual en el valor: se
abrevian con espacios (p. ej. "correccion job 10 JSON"). El nombre exacto vive
en el manifiesto y en el payload local, no en el valor del puntero.
"""
import hashlib
import json
import os
import re

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase8'
OUT = os.path.join(BASE, 'persistencia_fase8_coord_payloads.json')


def sha12(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:12]


PREF = "Fase 8 barrido MIU, 2026-12-10: "
SUF = " Local: hidden_files/fase8/. Drive L7 (raiz MIU_PERSISTENCIA_L7) + GitHub Jaime393/MIU memoria/barrido_autonomia_2026-12-09/fase8/."

FILAS = [
    ("barrido_fase8_job12_2026-12-10",
     PREF + "Job 12: baseline, basal y funcion (3 scripts + 3 brutos) + "
     "reverificacion JSON + verif 1800 (script y bruto). 9 archivos, "
     "36.283 B en total." + SUF),
    ("barrido_fase8_job10_2026-12-10",
     PREF + "Job 10: verif 4a corrida (script y bruto) + correccion "
     "(script y bruto JSON de 27.478 B). 4 archivos." + SUF),
    ("barrido_fase8_sonda_canada_2026-12-10",
     PREF + "Sonda Canada vigia (script y bruto de 18.617 B) + fn vigia JSON "
     "+ 3 complementos JSON + lote 1830 (script, bruto y verif). 9 archivos." + SUF),
    ("barrido_fase8_rediag_canada_2026-12-10",
     PREF + "Re-diagnostico Canada: script sonda + 2 brutos sonda + informe "
     "viva (19.507 B) + relay probe JSON (44 B). 5 archivos." + SUF),
    ("barrido_fase8_ciclo_llm_2026-12-10",
     PREF + "Reparacion ciclo LLM vias SQL (29.524 B) + 7 SQL: fallback, "
     "rollback, via1 Venice, via2 Groq, via2 pgnet, via2b estados, via3 "
     "preferencia. 8 archivos." + SUF),
    ("barrido_fase8_vigilancia_2026-12-10",
     PREF + "Vigilancia job 10 y job 12 Groq (22.259 B): 1 informe." + SUF),
    ("barrido_fase8_prep_a12_2026-12-10",
     PREF + "Preparacion A12 C5 duplicados D2 (38.484 B): 1 informe." + SUF),
    ("barrido_fase8_prep_jobs_2026-12-10",
     PREF + "Preparacion jobs 9 y 11 (script y bruto JSON). 2 archivos." + SUF),
    ("barrido_fase8_relay_2026-12-10",
     PREF + "Relay diff Coord (script y bruto JSON de 11.542 B). 2 archivos." + SUF),
    ("barrido_fase8_verif_jobs_2026-12-10",
     PREF + "Verificacion jobs 264 y 231 (script, 8.333 B). 1 archivo." + SUF),
    ("barrido_fase8_2026-12-10",
     PREF + "Cierre: persistencia de los 42 archivos de fase 8 (348.784 B: "
     "job 12, job 10, sonda Canada, re-diagnostico Canada, ciclo LLM, "
     "vigilancia, prep A12, prep jobs, relay diff, verif jobs). Local: "
     "hidden_files/fase8/. Drive L7 raiz MIU_PERSISTENCIA_L7 + GitHub "
     "Jaime393/MIU memoria/barrido_autonomia_2026-12-09/fase8/. Punteros: "
     "barrido_fase8_*_2026-12-10. Excluidos del lote: lista_decisiones_fase8.md "
     "y el informe de ejecucion (los publica el coordinador)."),
]

TOKEN_RE = re.compile(r'[A-Za-z0-9_\-]{40,}')
JWT_RE = re.compile(r'eyJ[A-Za-z0-9_\-]{10,}')

filas = []
for clave, valor in FILAS:
    assert not JWT_RE.search(valor), clave
    m = TOKEN_RE.search(valor)
    assert not m, (clave, m.group(0))
    filas.append({'clave': clave, 'valor': valor, 'valor_len': len(valor),
                  'valor_sha256_12': sha12(valor), 'estado': 'listo'})

doc = {
    'documento': 'Payloads Coord fase 8 — PREPARACION, no aplicado',
    'fecha_preparacion_utc': '2026-12-10T19:30:00Z',
    'proyecto': 'coord',
    'ref': 'fepyzxwyneervidlybvi',
    'tabla': 'relay_config',
    'reglas': [
        'Solo PUNTEROS (rutas de archivo, nombres cortos, conteos, fechas). Ningun valor es ni parece una clave/token/JWT: verificado uno por uno (sin fragmento eyJ; sin racha alfanumerica >=40 caracteres sin espacios en el valor).',
        'Leer antes de escribir: cada fila se consulta antes de publicar. Si existe con el mismo valor (mismo sha256) no se toca. Si existe con valor distinto, se publica bajo sufijo _cierre_20261210 (y _cierre2_20261210 si ese tambien existe distinto). Nunca reemplazar, nunca revocar.',
        'Publicar solo con la palabra de Jardinero (skill miu_api_direct seccion 3: POST solo con orden explicita suya; la orden de esta tanda es el encargo de persistencia de fase 8, 2026-12-10 12:47 -05).',
        'Cero pago, cero Pro, cero soporte, cero rotacion de claves. Solo aditivo.',
    ],
    'resumen': {
        'filas_totales': len(filas),
        'listas_para_publicar': len(filas),
        'lote_contenido_archivos': 42,
        'lote_contenido_bytes': 348784,
    },
    'filas': filas,
}
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
print(f'Payloads OK: {len(filas)} filas -> {OUT}')
for r in filas:
    print(f"  {r['clave']} len={r['valor_len']} sha12={r['valor_sha256_12']}")
