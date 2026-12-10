#!/usr/bin/env python3
"""Genera persistencia_fase6_coord_payloads.json (13 punteros, fase 6).

Reglas: solo PUNTEROS (rutas, nombres cortos, conteos, fechas). Ningun valor
lleva fragmento eyJ ni racha [A-Za-z0-9_-]{40,}; por eso los nombres de
archivo largos (>=40 caracteres) NO se escriben tal cual en el valor: se
abrevian con espacios (p. ej. "sonda corazon paso2 bruto JSON"). El nombre
exacto vive en el manifiesto y en el payload local, no en el valor.
"""
import hashlib
import json
import os

BASE = '/home/hatch/workspace/goals/miu-ecosystem-investigation/hidden_files/fase6'
OUT = os.path.join(BASE, 'persistencia_fase6_coord_payloads.json')


def size(rel):
    return os.path.getsize(os.path.join(BASE, rel))


def sha12(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:12]


PREF = "Fase 6 barrido MIU, 2026-12-10: "
SUF = " Local: hidden_files/fase6/. Drive L7 (raiz MIU_PERSISTENCIA_L7) + GitHub Jaime393/MIU memoria/barrido_autonomia_2026-12-09/fase6/."

FILAS = [
    ("barrido_fase6_corazon_2026-12-10",
     PREF + "Organo corazon y circulacion: informe del organo ("
     + str(size('organo_corazon_circulacion.md')) + " B) + sonda corazon paso 1 y paso 2 "
     "(scripts y brutos JSON, 4 archivos)." + SUF),
    ("barrido_fase6_respiracion_2026-12-10",
     PREF + "Organo respiracion y energia: informe del organo ("
     + str(size('organo_respiracion_energia.md')) + " B)." + SUF),
    ("barrido_fase6_sentidos_2026-12-10",
     PREF + "Organo sentidos y nervioso: informe del organo ("
     + str(size('organo_sentidos_nervioso.md')) + " B) + sonda sentidos, sonda de seguimiento "
     "y brutos JSON (4 archivos)." + SUF),
    ("barrido_fase6_piel_2026-12-10",
     PREF + "Organo piel y extremidades: informe del organo ("
     + str(size('organo_piel_extremidades.md')) + " B) + sonda de piel (script) y bruto JSON." + SUF),
    ("barrido_fase6_inmune_2026-12-10",
     PREF + "Organo inmune y digestion: informe del organo ("
     + str(size('organo_inmune_digestion.md')) + " B) + sonda inmune, bruto paso 1 y bruto paso 2." + SUF),
    ("barrido_fase6_reproduccion_2026-12-10",
     PREF + "Organo reproduccion y esqueleto: informe del organo ("
     + str(size('organo_reproduccion_esqueleto.md')) + " B) + sonda reproduccion y bruto JSON." + SUF),
    ("barrido_fase6_dependencias_2026-12-10",
     PREF + "Organo dependencias y SPF: informe del organo ("
     + str(size('organo_dependencias_spf.md')) + " B) + bruto de dependencias y bruto de paginado GH." + SUF),
    ("barrido_fase6_frenteB_2026-12-10",
     PREF + "Frente B: sonda principal y sondas 2, 3 y 4 + Workers AI (5 brutos JSON, "
     + str(size('fase6_frenteB_sonda_2026-12-10.json')) + " B el mayor)." + SUF),
    ("barrido_fase6_mediodia_2026-12-10",
     PREF + "Mediodia: addendum de mediodia ("
     + str(size('addendum_mediodia_2026-12-10.md')) + " B) + sonda mediodia fase 6 + vigia y "
     "diagnostico de las 12:05 y vigia de las 12:35 (scripts y brutos, 8 archivos)." + SUF),
    ("barrido_fase6_mapa_2026-12-10",
     PREF + "Mapa del organismo y necesidades (borrador, "
     + str(size('mapa_organismo_necesidades_borrador.md')) + " B) + verificacion de consistencia "
     "de fase 6 (" + str(size('verificacion_consistencia_fase6.md')) + " B)." + SUF),
    ("barrido_fase6_l7_2026-12-10",
     PREF + "Sonda L7 de fase 6: bruto JSON ("
     + str(size('sonda_l7_fase6_bruto_2026-12-10.json')) + " B, el mayor del lote)." + SUF),
    ("barrido_fase6_persistencia_2026-12-10",
     PREF + "Persistencia de fase 6: manifiesto + payloads Coord + scripts de aplicacion, "
     "subida a Drive y subida a GitHub + bruto de aplicacion JSON. Local: hidden_files/fase6/. "
     "Drive L7 (raiz) + GitHub Jaime393/MIU memoria/barrido_autonomia_2026-12-09/fase6/."),
    ("barrido_fase6_2026-12-10",
     PREF + "Cierre: persistencia de los 41 archivos de fase 6 (7 informes de organos, mapa, "
     "verificacion de consistencia, addendum de mediodia, 5 brutos del frente B, sondas y brutos "
     "por organo, sondas de mediodia y bruto L7). Local: hidden_files/fase6/. Drive L7 raiz "
     "MIU_PERSISTENCIA_L7 + GitHub Jaime393/MIU memoria/barrido_autonomia_2026-12-09/fase6/. "
     "Punteros: barrido_fase6_*_2026-12-10. Excluidos del lote: lista_decisiones_fase6.md y el "
     "informe de ejecucion (los publica el coordinador)."),
]

import re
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
    'documento': 'Payloads Coord fase 6 — PREPARACION, no aplicado',
    'fecha_preparacion_utc': '2026-12-10T12:45:00Z',
    'proyecto': 'coord',
    'ref': 'fepyzxwyneervidlybvi',
    'tabla': 'relay_config',
    'reglas': [
        'Solo PUNTEROS (rutas de archivo, nombres cortos, conteos, fechas). Ningun valor es ni parece una clave/token/JWT: verificado uno por uno (sin fragmento eyJ; sin racha alfanumerica >=40 caracteres sin espacios en el valor).',
        'Leer antes de escribir: cada fila se consulta antes de publicar. Si existe con el mismo valor (mismo sha256) no se toca. Si existe con valor distinto, se publica bajo sufijo _cierre_20261210 (y _cierre2_20261210 si ese tambien existe distinto). Nunca reemplazar, nunca revocar.',
        'Publicar solo con la palabra de Jardinero (skill miu_api_direct seccion 3: POST solo con orden explicita suya; la orden de esta tanda es el encargo de persistencia de fase 6, 2026-12-10 02:51 -05).',
        'Cero pago, cero Pro, cero soporte, cero rotacion de claves. Solo aditivo.',
    ],
    'resumen': {
        'filas_totales': len(filas),
        'listas_para_publicar': len(filas),
        'relay_config_total_medido_2026-12-10T12:42Z': 1030,
        'nota_relay': 'El total medido (1.030) esta por debajo del 1.140 que dejo fase 5: otro escritor borro o compacto filas entre tanto; se registra como medido, no se asume causa.',
        'barrido_fase6_existentes_2026-12-10T12:42Z': 0,
    },
    'filas': filas,
}
with open(OUT, 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
print(f'Payloads OK: {len(filas)} filas -> {OUT}')
for r in filas:
    print(f"  {r['clave']} len={r['valor_len']} sha12={r['valor_sha256_12']}")
