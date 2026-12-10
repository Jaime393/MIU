-- ============================================================================
-- BORRADOR — Enganche de la serie Canada en el job 6 (fase 5, item A-4)
-- Fecha del borrador: 2026-12-10 ~01:30 UTC (2026-12-09 20:30 -05).
-- NO APLICAR sin la palabra de Jardinero (item A-4, lista_decisiones_fase4).
-- Funcion editada: public.fn_vigia_retorno_canada() en Coord
--   (ref fepyzxwyneervidlybvi), job 6 vigia-retorno-canada (*/5).
-- Base: definicion viva leida por Management API 2026-12-10 01:26:10Z
--   (prosrc md5 3b36e4493601e69846b5459c17f8add8; def md5
--   783694070149faf20e2ad8f9b05001f0). El diff contra esa base es SOLO
--   inserciones: 22 lineas anadidas, 0 eliminadas (ver borrador .md §4).
-- Cambios: 2 llamadas a public.fn_canada_estado_registrar() (ya existe
--   en Coord, fase 3), solo para respuestas de la sonda (fase='sonda').
--   Las respuestas de las fases neutralizar/verificar son de la Management
--   API, no sondas a Canada, y NO se registran (ver borrador .md §4).
-- Sintaxis NO verificada por ejecucion en este borrador (no hay psql ni
--   parser PL/pgSQL local): la verificacion por ROLLBACK es el paso 0 del
--   plan de aplicacion (borrador .md §7). No aplicar sin ese paso.
-- Rollback: fn_vigia_retorno_canada_ORIGINAL_2026-12-10.sql (este mismo
--   directorio), un solo CREATE OR REPLACE con la definicion viva original.
-- Sin valores de claves, tokens ni JWT en este archivo.
-- ============================================================================

CREATE OR REPLACE FUNCTION public.fn_vigia_retorno_canada()
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
AS $functionx$
DECLARE
  v_estado jsonb;
  v_fase text;
  v_req bigint;
  v_ts timestamptz;
  v_code int;
  v_err text;
  v_content text;
  v_pat_raw text;
  v_pat text;
  v_ddl text;
  v_sql_verif text;
  v_nuevo_req bigint;
  v_fid text;
  v_estado_nuevo jsonb;
BEGIN
  -- 0. Si ya neutralizada, salir sin hacer nada (el job queda como guardia).
  SELECT valor::jsonb INTO v_estado FROM relay_config WHERE clave = 'vigia_canada_estado';
  IF v_estado IS NOT NULL AND (v_estado->>'estado') = 'neutralizada' THEN
    RETURN 'vigia: ya neutralizada (' || COALESCE(v_estado->>'fecha', '') || '); sin accion';
  END IF;

  v_fase := COALESCE(v_estado->>'fase', 'sonda');
  v_req := (NULLIF(v_estado->>'req', ''))::bigint;
  v_ts := (v_estado->>'ts')::timestamptz;

  -- 1. Leer la respuesta de la peticion pendiente (visible tras el COMMIT
  --    del tick anterior; dentro de la misma transaccion nunca se ve).
  IF v_req IS NOT NULL THEN
    SELECT r.status_code, r.error_msg, r.content INTO v_code, v_err, v_content
      FROM net._http_response r WHERE r.id = v_req;
    IF NOT FOUND THEN
      IF v_ts IS NOT NULL AND NOW() - v_ts > interval '30 minutes' THEN
        -- ENGANCHE SERIE CANADA (abandono de sonda): sin respuesta en 30 min.
        -- Solo fase sonda: en neutralizar/verificar el req es a la Management
        -- API, no una sonda a Canada.
        IF v_fase = 'sonda' THEN
          PERFORM public.fn_canada_estado_registrar('timeout');
        END IF;
        v_req := NULL;
      ELSE
        RETURN 'vigia: esperando respuesta pg_net req=' || v_req::text || ' fase=' || v_fase;
      END IF;
    ELSE
      -- ENGANCHE SERIE CANADA: solo la respuesta de la sonda (fase sonda)
      -- clasifica el estado de Canada. En neutralizar/verificar el req es
      -- a la Management API y su codigo no describe a Canada.
      -- 200 -> 'ok' (vivo); 503 -> '503'; 401 -> '401'; resto o NULL ->
      -- 'timeout' (error de red / sin status). Una llamada por respuesta:
      -- cada tick procesa como mucho una respuesta y retorna.
      IF v_fase = 'sonda' THEN
        PERFORM public.fn_canada_estado_registrar(
          CASE
            WHEN v_code = 200 THEN 'ok'
            WHEN v_code = 503 THEN '503'
            WHEN v_code = 401 THEN '401'
            ELSE 'timeout'
          END);
      END IF;
    END IF;
  END IF;

  -- 2a. Fase sonda con respuesta: 200 -> neutralizar; si no, re-sondear.
  IF v_req IS NOT NULL AND v_fase = 'sonda' THEN
    IF v_code = 200 THEN
      SELECT valor INTO v_pat_raw FROM relay_config WHERE clave = 'supa_sbp_dereckcito';
      IF v_pat_raw IS NULL THEN
        RETURN 'vigia: Canada responde 200 pero falta PAT supa_sbp_dereckcito; sin accion';
      END IF;
      IF left(ltrim(v_pat_raw), 1) = '[' THEN
        v_pat := (v_pat_raw::jsonb)->>0;
      ELSE
        v_pat := v_pat_raw;
      END IF;
      v_ddl := $ddl$
CREATE OR REPLACE FUNCTION public.fn_corpus_poda(p_lote int DEFAULT 5000, p_max_lotes int DEFAULT 60)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
AS $function$
DECLARE
  fid TEXT;
BEGIN
  -- NEUTRALIZADA_2026-12-08: no-op. La poda E1 borro 193359 filas de corpus_busqueda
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
$ddl$;
      v_nuevo_req := net.http_post(
        url := 'https://api.supabase.com/v1/projects/fxmupxpwzzxnjcscpyuw/database/query',
        headers := jsonb_build_object('Content-Type', 'application/json',
                                      'Authorization', 'Bearer ' || v_pat),
        body := jsonb_build_object('query', v_ddl),
        timeout_milliseconds := 30000);
      v_estado_nuevo := jsonb_build_object('estado', 'vigilando', 'fase', 'neutralizar',
                                           'req', v_nuevo_req, 'ts', NOW());
      INSERT INTO relay_config(clave, valor) VALUES ('vigia_canada_estado', v_estado_nuevo::text)
        ON CONFLICT (clave) DO UPDATE SET valor = EXCLUDED.valor;
      RETURN 'vigia: Canada responde 200; neutralizacion enviada req=' || v_nuevo_req::text;
    ELSE
      v_nuevo_req := public.fn_vigia_sonda_canada();
      v_estado_nuevo := jsonb_build_object('estado', 'vigilando', 'fase', 'sonda',
                                           'req', v_nuevo_req, 'ts', NOW());
      INSERT INTO relay_config(clave, valor) VALUES ('vigia_canada_estado', v_estado_nuevo::text)
        ON CONFLICT (clave) DO UPDATE SET valor = EXCLUDED.valor;
      RETURN 'vigia: Canada sigue caida (status=' || COALESCE(v_code::text, 'sin-respuesta')
        || ' err=' || COALESCE(v_err, '') || '); nueva sonda req=' || v_nuevo_req::text;
    END IF;
  END IF;

  -- 2b. Fase neutralizar con respuesta: 200/201 -> verificar releyendo prosrc.
  IF v_req IS NOT NULL AND v_fase = 'neutralizar' THEN
    IF v_code IN (200, 201) THEN
      v_sql_verif := 'SELECT p.proname AS nombre, pg_get_function_identity_arguments(p.oid) AS args, '
        || 'p.prosrc AS cuerpo FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace '
        || 'WHERE n.nspname = ''public'' AND p.proname = ''fn_corpus_poda''';
      SELECT valor INTO v_pat_raw FROM relay_config WHERE clave = 'supa_sbp_dereckcito';
      IF v_pat_raw IS NULL THEN
        RETURN 'vigia: verificacion imposible, falta PAT supa_sbp_dereckcito';
      END IF;
      IF left(ltrim(v_pat_raw), 1) = '[' THEN
        v_pat := (v_pat_raw::jsonb)->>0;
      ELSE
        v_pat := v_pat_raw;
      END IF;
      v_nuevo_req := net.http_post(
        url := 'https://api.supabase.com/v1/projects/fxmupxpwzzxnjcscpyuw/database/query',
        headers := jsonb_build_object('Content-Type', 'application/json',
                                      'Authorization', 'Bearer ' || v_pat),
        body := jsonb_build_object('query', v_sql_verif),
        timeout_milliseconds := 30000);
      v_estado_nuevo := jsonb_build_object('estado', 'vigilando', 'fase', 'verificar',
                                           'req', v_nuevo_req, 'ts', NOW());
      INSERT INTO relay_config(clave, valor) VALUES ('vigia_canada_estado', v_estado_nuevo::text)
        ON CONFLICT (clave) DO UPDATE SET valor = EXCLUDED.valor;
      RETURN 'vigia: neutralizacion aceptada (HTTP ' || v_code::text || '); verificando req=' || v_nuevo_req::text;
    ELSE
      v_fid := 'vigia-canada-' || extract(epoch from now())::bigint::text;
      IF NOT EXISTS (SELECT 1 FROM gossip_log WHERE origen = 'vigia-retorno-canada'
                     AND tipo = 'vigia_canada_fallo' AND ts > NOW() - interval '6 hours') THEN
        INSERT INTO public.gossip_log(origen, destino, tipo, payload, confianza, flow_id, ts)
        VALUES ('vigia-retorno-canada', 'ecosistema', 'vigia_canada_fallo',
          jsonb_build_object('fase', v_fase, 'status', v_code, 'err', COALESCE(v_err, '')),
          0.5, v_fid, NOW());
      END IF;
      v_nuevo_req := public.fn_vigia_sonda_canada();
      v_estado_nuevo := jsonb_build_object('estado', 'vigilando', 'fase', 'sonda',
                                           'req', v_nuevo_req, 'ts', NOW());
      INSERT INTO relay_config(clave, valor) VALUES ('vigia_canada_estado', v_estado_nuevo::text)
        ON CONFLICT (clave) DO UPDATE SET valor = EXCLUDED.valor;
      RETURN 'vigia: neutralizacion fallo (HTTP ' || COALESCE(v_code::text, '?')
        || ' err=' || COALESCE(v_err, '') || '); reintentando sonda req=' || v_nuevo_req::text;
    END IF;
  END IF;

  -- 2c. Fase verificar con respuesta: marcador presente y sin DELETE -> neutralizada.
  IF v_req IS NOT NULL AND v_fase = 'verificar' THEN
    IF v_content IS NOT NULL AND v_content ILIKE '%NEUTRALIZADA_2026-12-08%'
       AND v_content NOT ILIKE '%DELETE FROM%' THEN
      v_fid := 'vigia-canada-' || extract(epoch from now())::bigint::text;
      INSERT INTO public.gossip_log(origen, destino, tipo, payload, confianza, flow_id, ts)
      VALUES ('vigia-retorno-canada', 'ecosistema', 'canada_neutralizada',
        jsonb_build_object('funcion', 'public.fn_corpus_poda',
          'estado', 'neutralizada_verificada', 'fecha', '2026-12-08',
          'job', 'vigia-retorno-canada'), 0.95, v_fid, NOW());
      v_estado_nuevo := jsonb_build_object('estado', 'neutralizada', 'fecha', '2026-12-08',
        'detalle', 'fn_corpus_poda verificada como no-op por el vigia');
      INSERT INTO relay_config(clave, valor) VALUES ('vigia_canada_estado', v_estado_nuevo::text)
        ON CONFLICT (clave) DO UPDATE SET valor = EXCLUDED.valor;
      RETURN 'vigia: VERIFICADA neutralizada; marcador puesto; job queda como guardia';
    ELSE
      v_fid := 'vigia-canada-' || extract(epoch from now())::bigint::text;
      IF NOT EXISTS (SELECT 1 FROM gossip_log WHERE origen = 'vigia-retorno-canada'
                     AND tipo = 'vigia_canada_fallo' AND ts > NOW() - interval '6 hours') THEN
        INSERT INTO public.gossip_log(origen, destino, tipo, payload, confianza, flow_id, ts)
        VALUES ('vigia-retorno-canada', 'ecosistema', 'vigia_canada_fallo',
          jsonb_build_object('fase', v_fase, 'status', v_code, 'err', COALESCE(v_err, '')),
          0.5, v_fid, NOW());
      END IF;
      v_nuevo_req := public.fn_vigia_sonda_canada();
      v_estado_nuevo := jsonb_build_object('estado', 'vigilando', 'fase', 'sonda',
                                           'req', v_nuevo_req, 'ts', NOW());
      INSERT INTO relay_config(clave, valor) VALUES ('vigia_canada_estado', v_estado_nuevo::text)
        ON CONFLICT (clave) DO UPDATE SET valor = EXCLUDED.valor;
      RETURN 'vigia: verificacion fallo (contenido sin marcador); reintentando sonda req=' || v_nuevo_req::text;
    END IF;
  END IF;

  -- 3. Sin peticion pendiente (primer tick o tras abandono por >30 min sin respuesta).
  v_nuevo_req := public.fn_vigia_sonda_canada();
  v_estado_nuevo := jsonb_build_object('estado', 'vigilando', 'fase', 'sonda',
                                       'req', v_nuevo_req, 'ts', NOW());
  INSERT INTO relay_config(clave, valor) VALUES ('vigia_canada_estado', v_estado_nuevo::text)
    ON CONFLICT (clave) DO UPDATE SET valor = EXCLUDED.valor;
  RETURN 'vigia: primera sonda enviada req=' || v_nuevo_req::text;
END;
$functionx$
