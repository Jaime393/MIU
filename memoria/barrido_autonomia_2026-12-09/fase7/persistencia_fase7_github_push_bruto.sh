#!/bin/bash
# push-files del bruto grande fase 7 (233.901 B > ~120 KB: no va por create_or_update_file).
# Uso: bash persistencia_fase7_github_push_bruto.sh
# Staging: /tmp/fase7_push (copia byte a byte del local; md5 verificado antes).
# source-dir es el PADRE de la ruta del repo (memoria/...), paths-file NUL-delimited.
set -e
/opt/hatch/bin/github push-files --owner Jaime393 --repo MIU --branch main \
  --message 'fase7: verificacion_retorno_canada_bruto_2026-12-10.json (barrido autonomia 2026-12-09)' \
  --source-dir /tmp/fase7_push --paths-file /tmp/fase7_push_paths
