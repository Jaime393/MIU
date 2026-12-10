# Addendum de persistencia — cierre de fase 5 (2026-12-10 ~02:35 UTC)

El §12 del informe de cierre (`informe_ejecucion_fase5_2026-12-10.md`) dejó
pendientes 2 punteros Coord + la subida de 2 archivos a Drive L7 y GitHub.
Todo confirmado en esta corrida; el informe no se reescribe (sus valores
esperados coincidieron exactamente con lo verificado).

## Coord relay_config — 2 punteros publicados, read-back OK

- `barrido_fase5_decisiones_2026-12-10` — POST 201, read-back OK (nuevo).
- `barrido_fase5_2026-12-10` YA EXISTÍA con valor distinto (587 caracteres,
  sha12 `bacd08214286`, publicado por el lote de persistencia 02:03:24Z).
  Por leer-antes-de-escribir, el puntero de cierre fue con sufijo, sin
  reemplazar: `barrido_fase5_2026-12-10_cierre_20261210` — POST 201, read-back OK.
- Total relay_config: **1.140 → 1.142** (el valor esperado en §12).
- Bruto: `cierre_coord_publicar_2026-12-10.json` (script:
  `cierre_coord_publicar.py`). Hubo reintentos por `IncompleteRead` /
  `RemoteDisconnected` en lecturas; ningún POST duplicado (un solo POST por
  fila, con read-back).

## Drive L7 — 2 archivos, md5 verificado

- `lista_decisiones_fase5.md` — id `1L6Own8rZO9YdMuklaOlU4oU-hMZvw2KW`,
  md5 `22ddfedd60fce4e9497e683918fde0f6`, 55.367 B.
- `informe_ejecucion_fase5_2026-12-10.md` — id
  `1oMOeJi3Jch-3TccwIYMM-pAq8pqzCqOY`,
  md5 `e4c54cedd832f61d5f71cac18fa96ccf`, 45.032 B.
- 0 tarjetas de aprobación pedidas por Drive (patrón ya observado en fases 3–5).

## GitHub Jaime393/MIU, main, `memoria/barrido_autonomia_2026-12-09/fase5/` — 2 archivos, blob verificado

- `lista_decisiones_fase5.md` — blob
  `d0d4116eef89eac72036d389a8c720e0cc53a5a0`, commit
  `6f2b82c2ca5043d7d86acc686641e65ee0700143` (2026-12-10T02:31:40Z).
  Incidente: el primer intento agotó el timeout de 600 s sin respuesta; el
  commit sí había aterrizado. Se verificó el blob remoto ANTES de reintentar
  y coincidió — no se re-subió, no hay commit duplicado.
- `informe_ejecucion_fase5_2026-12-10.md` — blob
  `dedf57d7ef0790df5de35b915e69cc3f929a38ec`, OK en primer intento.
- Log: `/tmp/cierre_subir_log.jsonl`.

## Observado durante la corrida (sin impacto en fase 5)

- `~/MEMORY.md` cambió en disco por una edición externa (otro chat) mientras
  corría la subida; el contenido de fase 5 no depende de ese archivo.
