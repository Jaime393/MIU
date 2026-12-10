-- VÍA (2) — FUNCIÓN DE PRUEBA pg_net (verificación previa OBLIGATORIA)
-- Fase 8, 2026-12-10. Cabecera: BORRADOR. NO APLICADO. Nada de esto se ejecutó.
-- Aplica solo con la palabra de Jardinero, como parte de la vía 2.
--
-- QUÉ MIDE: si una función PL/pgSQL puede ver la respuesta de pg_net en
-- net._http_response DENTRO de la misma transacción (bucle de espera), o no.
-- Hace UN net.http_get a https://api.venice.ai/api/v1/models con la clave viva
-- (solo listado, sin chat; gasta 0 llamadas de chat) y espera hasta 20 s a que
-- aparezca su fila en net._http_response, devolviendo request_id, status y
-- segundos esperados.
--
-- POR QUÉ ES OBLIGATORIA (docs oficiales de pg_net, leídas hoy 2026-12-10):
-- "HTTP requests are not started until the transaction is committed."
-- (supabase.com/docs/guides/database/extensions/pg_net). La petición solo se
-- encola; el worker no la dispara hasta que la función hace COMMIT. Por eso el
-- veredicto esperado de esta prueba es status_code NULL tras 20 s: el bucle
-- de la vía 2 no puede ver la respuesta porque la respuesta aún no existe.
-- Si la prueba devuelve NULL, el diseño de bucle queda descartado por
-- evidencia y la vía 2 real es la variante 2b (máquina de estados,
-- via2b_maquina_estados.sql). Si devolviera 200, el bucle sería viable y se
-- aplicaría via2_caida_http_groq.sql.
--
-- CÓMO SE USA (por Management API, POST /v1/projects/<ref>/database/query):
-- 1. Aplicar este archivo (crea fn_ciclo_llm_prueba_pgnet).
-- 2. Ejecutar: SELECT * FROM fn_ciclo_llm_prueba_pgnet();
--    (tarda ~20 s si el veredicto es NULL; menos si aparece la fila)
-- 3. Leer el resultado: request_id / status_code / espera_s.
--    - status_code 200 en pocos segundos -> bucle viable (inesperado por docs).
--    - status_code NULL tras ~20 s -> bucle NO viable (esperado por docs).
-- 4. Confirmar por lectura independiente que la fila apareció DESPUÉS del
--    COMMIT (la corrida de la prueba ya terminó):
--      SELECT id, status_code, created FROM net._http_response
--      WHERE id = <request_id devuelto>;
--    Si la fila existe con created posterior al fin de la prueba, la petición
--    se disparó al hacer COMMIT: confirmación de que el bucle no la veía.
-- 5. Borrar la función de prueba (no dejar funciones de prueba en vivo):
--      DROP FUNCTION public.fn_ciclo_llm_prueba_pgnet();
--    Y re-leer pg_proc para confirmar que ya no existe.
--
-- RIESGO: ninguno sobre el ciclo (no toca fn_ciclo_llm ni el job 3). La única
-- escritura es la función de prueba misma, que se borra en el paso 5.

CREATE OR REPLACE FUNCTION public.fn_ciclo_llm_prueba_pgnet()
 RETURNS TABLE(request_id bigint, status_code integer, espera_s numeric)
 LANGUAGE plpgsql
AS $function$
DECLARE
  v_venice text;
  v_req bigint;
  v_status integer := NULL;
  v_i integer;
  v_t0 timestamptz := clock_timestamp();
BEGIN
  SELECT valor INTO v_venice FROM relay_config WHERE clave='llm_vercel_key1';
  -- GET a models/ con la clave viva. Nota: Venice /models no exige clave
  -- (verificado fase 8: sin clave -> 200), así que el 200 aquí mide solo el
  -- tiempo de escritura del worker, no la clave. Eso basta para esta prueba.
  v_req := net.http_get(url := 'https://api.venice.ai/api/v1/models',
    headers := jsonb_build_object('Authorization', 'Bearer ' || v_venice));
  FOR v_i IN 1..20 LOOP
    SELECT status_code INTO v_status FROM net._http_response WHERE id = v_req;
    EXIT WHEN v_status IS NOT NULL;
    PERFORM pg_sleep(1);
  END LOOP;
  RETURN QUERY SELECT v_req, v_status,
    EXTRACT(EPOCH FROM (clock_timestamp() - v_t0));
END;
$function$;

-- Limpieza (aplicar tras leer el veredicto; no dejar la prueba en vivo):
-- DROP FUNCTION public.fn_ciclo_llm_prueba_pgnet();
