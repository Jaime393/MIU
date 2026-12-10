#!/usr/bin/env python3
"""Genera persistencia_fase7_coord_payloads.json (10 punteros, fase 7).

Reglas: solo PUNTEROS (rutas, nombres cortos, conteos, fechas). Ningun valor
lleva fragmento eyJ ni racha [A-Za-z0-9_-]{40,}; por eso los nombres de
archivo largos (>=40 caracteres) NO se escriben tal cual en el valor: se
abrevian con espacios (p. ej. "bruto Canada 1 JSON"). El nombre exacto vive
en el manifiesto y en el payload local, no en el valor del puntero.
"""
import hashlib
import json
import os
import re

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase7'
OUT = os.path.join(BASE, 'persistencia_fase7_coord_payloads.json')


def size(rel):
    return os.path.getsize(os.path.join(BASE, rel))


def sha12(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:12]


PREF = "Fase 7 barrido MIU, 2026-12-10: "
SUF = " Local: hidden_files/fase7/. Drive L7 (raiz MIU_PERSISTENCIA_L7) + GitHub Jaime393/MIU memoria/barrido_autonomia_2026-12-09/fase7/."

FILAS = [
    ("barrido_fase7_replica_2026-12-10",
     PREF + "Replica: dry run de replica (745 nuevos / 363 iguales / 15 conflictos, "
     "2.280 escrituras en primera aplicacion) + sondas replica y sondas 2, 3 y 4 + "
     "net req + snapshot de nombres Coord (94.162 B el mayor) + rutas actualizado "
     "(44.974 B). 14 archivos." + SUF),
    ("barrido_fase7_venice_2026-12-10",
     PREF + "Venice 401 / ciclo LLM mudo: diagnostico (16.423 B) + reparacion borrador "
     "(26.174 B) + llamada diagnostica Venice (401 a las 15:03:40Z, modelo descartado) "
     "+ sondas Venice, Groq y Coord del frente B4 (6 archivos)." + SUF),
    ("barrido_fase7_borradores_2026-12-10",
     PREF + "Borradores listos para palabra (43.782 B) + verificacion de borradores "
     "(script y bruto JSON) + detalle de tokens (2 scripts, 2 brutos) + preparacion "
     "jobs 9 y 11 (0 corridas) + followup JSON. 10 archivos." + SUF),
    ("barrido_fase7_canada_2026-12-10",
     PREF + "Retorno Canada: informe (22.243 B) + 3 brutos JSON (233.901 B el mayor, "
     "sanitizado: 25 JWT y 55 tokens Telegram redactados) + 3 scripts de verificacion "
     "y sondas. Corpus 56.605; disco DB+WAL 1.714 MB. 7 archivos." + SUF),
    ("barrido_fase7_vigilancia_2026-12-10",
     PREF + "Vigilancia job 10 Groq (13.707 B): 3a corrida runid 10080, 12:30Z, succeeded; "
     "limites Groq 30 RPM / 1.000 RPD re-leidos 15:49Z. Par 3 PENDIENTE: 4a corrida "
     "18:30Z, se completa por cron 18:42Z. Script verif 4a corrida incluido." + SUF),
    ("barrido_fase7_cierre_fase6_2026-12-10",
     PREF + "Cierre fase 6 verificacion (16.559 B): Drive L7 41/41 md5 y GitHub 41/41 blob "
     "re-verificados por segunda via; Coord 13/13 punteros; relay 1.233 a las 15:32:54Z "
     "(testigo unico, sin bruto)." + SUF),
    ("barrido_fase7_consistencia_2026-12-10",
     PREF + "Verificacion de consistencia fase 7 (23.861 B): veredicto CONSISTENTE, "
     "9 discrepancias abiertas (1 heredada mayor, D-1 ultima vuelta) y 1 incidente "
     "de higiene (tokens Telegram en bruto Canada 1, ya sanitizado)." + SUF),
    ("barrido_fase7_l7_2026-12-10",
     PREF + "Verificacion fase 6 en almacenes: bruto Drive L7 fase 6 (55.081 B, 283 hijos) "
     "+ bruto GitHub fase 6 (12.667 B, 44 entradas) + scripts de verificacion Drive y "
     "GitHub. 4 archivos." + SUF),
    ("barrido_fase7_persistencia_2026-12-10",
     PREF + "Persistencia de fase 7: manifiesto + payloads Coord + scripts de aplicacion, "
     "subida a Drive y subida a GitHub + bruto de aplicacion JSON + higiene. Local: "
     "hidden_files/fase7/. Drive L7 (raiz) + GitHub Jaime393/MIU "
     "memoria/barrido_autonomia_2026-12-09/fase7/."),
    ("barrido_fase7_2026-12-10",
     PREF + "Cierre: persistencia de los 45 archivos de fase 7 (858.598 B: replica, Venice, "
     "borradores, Canada, vigilancia job 10, cierre fase 6, consistencia, verificacion "
     "L7 y GitHub fase 6). Local: hidden_files/fase7/. Drive L7 raiz MIU_PERSISTENCIA_L7 "
     "+ GitHub Jaime393/MIU memoria/barrido_autonomia_2026-12-09/fase7/. Punteros: "
     "barrido_fase7_*_2026-12-10. Excluidos del lote: lista_decisiones_fase7.md y el "
     "informe de ejecucion (los publica el coordinador)."),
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
    'documento': 'Payloads Coord fase 7 — PREPARACION, no aplicado',
    'fecha_preparacion_utc': '2026-12-10T16:05:00Z',
    'proyecto': 'coord',
    'ref': 'fepyzxwyneervidlybvi',
    'tabla': 'relay_config',
    'reglas': [
        'Solo PUNTEROS (rutas de archivo, nombres cortos, conteos, fechas). Ningun valor es ni parece una clave/token/JWT: verificado uno por uno (sin fragmento eyJ; sin racha alfanumerica >=40 caracteres sin espacios en el valor).',
        'Leer antes de escribir: cada fila se consulta antes de publicar. Si existe con el mismo valor (mismo sha256) no se toca. Si existe con valor distinto, se publica bajo sufijo _cierre_20261210 (y _cierre2_20261210 si ese tambien existe distinto). Nunca reemplazar, nunca revocar.',
        'Publicar solo con la palabra de Jardinero (skill miu_api_direct seccion 3: POST solo con orden explicita suya; la orden de esta tanda es el encargo de persistencia de fase 7, 2026-12-10 09:58 -05).',
        'Cero pago, cero Pro, cero soporte, cero rotacion de claves. Solo aditivo.',
    ],
    'resumen': {
        'filas_totales': len(filas),
        'listas_para_publicar': len(filas),
        'lote_contenido_archivos': 45,
        'lote_contenido_bytes': 858598,
    },
    'filas': filas,
}
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
print(f'Payloads OK: {len(filas)} filas -> {OUT}')
for r in filas:
    print(f"  {r['clave']} len={r['valor_len']} sha12={r['valor_sha256_12']}")
