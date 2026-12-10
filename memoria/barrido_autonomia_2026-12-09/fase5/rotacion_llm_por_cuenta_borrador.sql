-- ============================================================================
-- BORRADOR — Rotación llm_* por cuenta (ítem C-3, fase 5 del barrido MIU)
-- Fecha: 2026-12-10 ~01:06 UTC. Estado: BORRADOR. NO EJECUTAR sin palabra
-- de Jardinero. La redacción no necesita palabra; la APLICACIÓN sí.
-- Acompaña a rotacion_llm_por_cuenta_borrador.md (el diseño; este archivo
-- es solo su traducción a SQL).
-- Régimen: cero pago, cero Pro, cero soporte, cero rotación de claves.
-- Solo NOMBRES de claves, conteos y fechas. Ningún valor de clave, token
-- ni JWT. La función devuelve NOMBRES, nunca valores.
-- No toca el distribuidor v2: ni fn_distribuidor_coord_v2, ni sus tablas
-- (distribuidor_rotacion, distribuidor_envios, presupuesto_rotacion),
-- ni el job 10, ni _dist_coord_v2_cursor / _dist_coord_v2_last.
-- Lección heredada (fase 3, C1): relay_config NO tiene trigger de
-- updated_at; todo upsert en relay_config pone updated_at = now().
-- ============================================================================

-- 1. Tabla de claves en rotación (una fila por NOMBRE de clave) -------------
CREATE TABLE IF NOT EXISTS public.llm_rotacion_cuenta (
  proveedor        text NOT NULL,
  nombre_clave     text NOT NULL,
  cuenta           text NOT NULL DEFAULT 'NO_SE',
  estado           text NOT NULL DEFAULT 'pendiente'
    CHECK (estado IN ('activa','sospechosa','muerta','pendiente')),
  usos_ok          int  NOT NULL DEFAULT 0,
  usos_fallo       int  NOT NULL DEFAULT 0,
  fallos_seguidos  int  NOT NULL DEFAULT 0,
  ultimo_uso       timestamptz,
  ultimo_resultado text NOT NULL DEFAULT 'nunca'
    CHECK (ultimo_resultado IN ('ok','fallo','nunca')),
  origen           text NOT NULL DEFAULT '',
  PRIMARY KEY (proveedor, nombre_clave)
);

-- 2. Cursor por (proveedor, consumidor): dos consumidores no se pisan -------
CREATE TABLE IF NOT EXISTS public.llm_rotacion_cursor (
  proveedor           text NOT NULL,
  consumidor          text NOT NULL,
  ultimo_nombre_clave text,
  actualizado         timestamptz,
  PRIMARY KEY (proveedor, consumidor)
);

-- 3. Siguiente nombre de clave (SOLO el nombre; nunca el valor) ------------
-- Round-robin alfabético tras el cursor del consumidor; salta todo lo que
-- no esté 'activa'. Sin activas, devuelve NULL (no inventa nada).
-- p_dry_run = true: calcula sin avanzar el cursor ni escribir nada.
CREATE OR REPLACE FUNCTION public.fn_llm_clave_siguiente(
  p_proveedor text,
  p_consumidor text,
  p_dry_run boolean DEFAULT true)
RETURNS text
LANGUAGE plpgsql
AS $function$
DECLARE
  v_ultimo text;
  v_siguiente text;
BEGIN
  SELECT ultimo_nombre_clave INTO v_ultimo
    FROM public.llm_rotacion_cursor
   WHERE proveedor = p_proveedor AND consumidor = p_consumidor;

  -- Siguiente activa en orden alfabético tras el cursor; al final, vuelve.
  SELECT nombre_clave INTO v_siguiente
    FROM public.llm_rotacion_cuenta
   WHERE proveedor = p_proveedor AND estado = 'activa'
     AND (v_ultimo IS NULL OR nombre_clave > v_ultimo)
   ORDER BY nombre_clave ASC LIMIT 1;
  IF v_siguiente IS NULL THEN
    SELECT nombre_clave INTO v_siguiente
      FROM public.llm_rotacion_cuenta
     WHERE proveedor = p_proveedor AND estado = 'activa'
     ORDER BY nombre_clave ASC LIMIT 1;
  END IF;

  IF v_siguiente IS NULL THEN
    RETURN NULL;
  END IF;

  IF NOT p_dry_run THEN
    INSERT INTO public.llm_rotacion_cursor
      (proveedor, consumidor, ultimo_nombre_clave, actualizado)
    VALUES (p_proveedor, p_consumidor, v_siguiente, now())
    ON CONFLICT (proveedor, consumidor) DO UPDATE
      SET ultimo_nombre_clave = EXCLUDED.ultimo_nombre_clave,
          actualizado = now();
    UPDATE public.llm_rotacion_cuenta
       SET ultimo_uso = now()
     WHERE proveedor = p_proveedor AND nombre_clave = v_siguiente;
  END IF;

  RETURN v_siguiente;
END;
$function$;

-- 4. Reporte de resultado: el consumidor dice si su llamada fue ok/fallo ---
-- 3 fallos seguidos -> 'sospechosa' (sale de la rotación, NO se borra).
-- Solo el resondeo (job 11) o verificación manual con palabra marca
-- 'muerta' o devuelve una 'sospechosa' a 'activa'.
CREATE OR REPLACE FUNCTION public.fn_llm_clave_reportar(
  p_proveedor text,
  p_nombre_clave text,
  p_ok boolean)
RETURNS void
LANGUAGE plpgsql
AS $function$
BEGIN
  IF p_ok THEN
    UPDATE public.llm_rotacion_cuenta
       SET usos_ok = usos_ok + 1,
           fallos_seguidos = 0,
           ultimo_resultado = 'ok'
     WHERE proveedor = p_proveedor AND nombre_clave = p_nombre_clave;
  ELSE
    UPDATE public.llm_rotacion_cuenta
       SET usos_fallo = usos_fallo + 1,
           fallos_seguidos = fallos_seguidos + 1,
           ultimo_resultado = 'fallo'
     WHERE proveedor = p_proveedor AND nombre_clave = p_nombre_clave;
    UPDATE public.llm_rotacion_cuenta
       SET estado = 'sospechosa'
     WHERE proveedor = p_proveedor AND nombre_clave = p_nombre_clave
       AND fallos_seguidos >= 3 AND estado = 'activa';
  END IF;
END;
$function$;

-- 5. Siembra inicial — SOLO lo verificado en el censo fase 4 (2026-12-09) ---
-- Gemini: 11 por cuenta ACTIVAS (nombres y cuentas verificados).
-- Gemini key1/key3/key1_nueva: PENDIENTES (cuenta NO_SÉ).
-- OpenRouter: 16 numeradas PENDIENTES (cuenta NO_SÉ); las 11 por cuenta
-- NO se siembran: sus nombres exactos no quedaron listados en el censo.
-- Venice / Anthropic / Cohere / Nvidia / Mistral / HF: SIN FILAS hasta
-- clasificar (115 llm_* sin clasificar, fase 3 §2.7).
-- DeepSeek / Requesty / Groq golden_*: EXCLUIDOS (ver borrador §2.5).
INSERT INTO public.llm_rotacion_cuenta
  (proveedor, nombre_clave, cuenta, estado, origen)
VALUES
  ('gemini','llm_gemini_key_cipher19051997','cipher19051997','activa','censo_fase4_2026-12-09'),
  ('gemini','llm_gemini_key_dereckcito','dereckcito','activa','censo_fase4_2026-12-09'),
  ('gemini','llm_gemini_key_dieguito','dieguito','activa','censo_fase4_2026-12-09'),
  ('gemini','llm_gemini_key_franchescopalacios9','franchescopalacios9','activa','censo_fase4_2026-12-09'),
  ('gemini','llm_gemini_key_franrussell81','franrussell81','activa','censo_fase4_2026-12-09'),
  ('gemini','llm_gemini_key_jaimedanielmartinez75','jaimedanielmartinez75','activa','censo_fase4_2026-12-09'),
  ('gemini','llm_gemini_key_jaimepviccente','jaimepviccente','activa','censo_fase4_2026-12-09'),
  ('gemini','llm_gemini_key_jaimepvicente','jaimepvicente','activa','censo_fase4_2026-12-09'),
  ('gemini','llm_gemini_key_javier19051997','javier19051997','activa','censo_fase4_2026-12-09'),
  ('gemini','llm_gemini_key_jhuarcaya938','jhuarcaya938','activa','censo_fase4_2026-12-09'),
  ('gemini','llm_gemini_key_tabletonephantom','tabletonephantom','activa','censo_fase4_2026-12-09'),
  ('gemini','llm_gemini_key1','NO_SE','pendiente','censo_fase4_2026-12-09_cuenta_NO_SE'),
  ('gemini','llm_gemini_key3','NO_SE','pendiente','censo_fase4_2026-12-09_cuenta_NO_SE'),
  ('gemini','llm_gemini_key1_nueva_20261207','NO_SE','pendiente','censo_fase4_2026-12-09_cuenta_NO_SE'),
  ('openrouter','llm_openrouter_key1','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key2','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key3','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key4','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key5','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key6','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key7','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key8','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key9','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key10','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key11','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key12','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key13','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key14','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key15','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16'),
  ('openrouter','llm_openrouter_key16','NO_SE','pendiente','censo_fase4_2026-12-09_patron_key1-key16')
ON CONFLICT (proveedor, nombre_clave) DO NOTHING;

-- 6. Marcador en relay_config (LEER ANTES DE ESCRIBIR: si la clave ya
-- existe con otro valor, NO reemplazar: guardar bajo sufijo y anotar) ------
-- INSERT INTO relay_config (clave, valor, updated_at)
-- VALUES ('llm_rotacion_cuenta_estado',
--         'BORRADOR_fase5|prov=gemini,openrouter|activas=11|pendientes=19|sembrada=NO',
--         now())
-- ON CONFLICT (clave) DO UPDATE SET valor = EXCLUDED.valor, updated_at = now();
-- (Comentado a propósito: el marcador solo se escribe al aplicar, tras leer.)

-- 7. Consultas de verificación (borrador §3) -------------------------------
-- 7a. Conteos previos: los 14 Gemini y 27 OpenRouter existen en Coord.
-- SELECT count(*) FROM relay_config WHERE clave LIKE 'llm_gemini\_%' ESCAPE '\';
-- SELECT count(*) FROM relay_config WHERE clave LIKE 'llm_openrouter\_%' ESCAPE '\';
-- 7b. Dry-run de secuencia (12 llamadas; debe dar los 11 nombres + repetición,
--     sin escribir nada):
-- SELECT public.fn_llm_clave_siguiente('gemini','prueba_fase5', true);
-- 7c. Avance del cursor (dos llamadas reales con consumidor de prueba):
-- SELECT public.fn_llm_clave_siguiente('gemini','prueba_fase5', false);
-- SELECT * FROM public.llm_rotacion_cursor WHERE consumidor = 'prueba_fase5';
-- 7d. Salto de no-activa: marcar una 'sospechosa' y pedir 11 nombres.
-- 7e. Reporte de fallos (3 fallos -> 'sospechosa'):
-- SELECT public.fn_llm_clave_reportar('gemini','llm_gemini_key_dereckcito', false);
-- 7f. El distribuidor v2 intacto: job 10 succeeded; _dist_coord_v2_last sin
--     mención a esta rotación; distribuidor_rotacion sin cambios atribuibles.
