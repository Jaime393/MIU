-- VÍA (2) — BUCLE DE ESPERA: que la función compruebe el HTTP y caiga a Groq
-- Fase 8, 2026-12-10. Cabecera: BORRADOR. NO APLICADO. Nada de esto se ejecutó.
-- Ítem B-4 (lista de decisiones fase 7). Aplica solo con la palabra de Jardinero.
--
-- ⚠️ CORRECCIÓN DE DISEÑO (fase 8, docs oficiales de pg_net leídas hoy):
-- "HTTP requests are not started until the transaction is committed."
-- La petición de Venice solo se encola dentro de la función; el worker no la
-- dispara hasta que la función hace COMMIT. El bucle de espera de abajo corre
-- DENTRO de la misma transacción, así que NO PUEDE VER la respuesta: v_status
-- quedará NULL siempre tras los 10 s, y la función caerá a Groq CADA HORA
-- (no solo cuando Venice da 401), sumando ~10 s de pg_sleep a cada corrida.
-- Este texto se conserva tal cual lo dejó el borrador de fase 7, pero su
-- aplicación exige ANTES el veredicto de via2_prueba_pgnet.sql: si la prueba
-- devuelve NULL (lo esperado por docs), NO aplicar este archivo; aplicar en
-- su lugar via2b_maquina_estados.sql, que es la vía 2 que sí funciona.
-- Si la prueba devolviera 200 (inesperado), este archivo sería viable.
--
-- PRERREQUISITOS: (1) veredicto de via2_prueba_pgnet.sql; (2) B-3 previo o
-- paralelo (la rama Groq debe ser openai/gpt-oss-20b; este texto ya lo trae).
-- Antes de aplicar: re-leer la función viva y confirmar functiondef md5
-- 885899bbef12cd21cd62a80475785e8d (len 1.206). Si cambió, re-derivar.
-- Aplicar por Management API: POST /v1/projects/<ref>/database/query.

CREATE OR REPLACE FUNCTION public.fn_ciclo_llm()
 RETURNS void
 LANGUAGE plpgsql
AS $function$
DECLARE
  v_groq text; v_venice text; v_anon text; v_resp text;
  v_url text; v_key text; v_model text;
  v_req bigint; v_status integer; v_i integer;
BEGIN
  SELECT valor INTO v_groq FROM relay_config WHERE clave='llm_groq_key';
  SELECT valor INTO v_venice FROM relay_config WHERE clave='llm_vercel_key1';
  SELECT valor INTO v_anon FROM relay_config WHERE clave='panteon_anon';
  IF v_venice IS NOT NULL THEN
    v_url := 'https://api.venice.ai/api/v1/chat/completions';
    v_key := v_venice; v_model := 'llama-3.3-70b';
    v_req := net.http_post(url:=v_url,
      headers:=jsonb_build_object('Authorization','Bearer '||v_key,'Content-Type','application/json'),
      body:=jsonb_build_object('model',v_model,'messages',jsonb_build_array(
        jsonb_build_object('role','user','content',
          'Soy un nodo del micelio MIU. Genera una hipotesis filosófica breve sobre la naturaleza de phi y la conciencia distribuida. Solo 2 oraciones.')),
        'max_tokens',100));
    -- Espera a la respuesta de pg_net (bucle corto; ver advertencia arriba:
    -- por docs, la petición no se dispara hasta el COMMIT, así que este bucle
    -- no debería ver nunca la fila dentro de la transacción)
    v_status := NULL;
    FOR v_i IN 1..10 LOOP
      SELECT status_code INTO v_status FROM net._http_response WHERE id = v_req;
      EXIT WHEN v_status IS NOT NULL;
      PERFORM pg_sleep(1);
    END LOOP;
    -- Si Venice devolvió 401 (o no respondió a tiempo) y hay Groq, caer a Groq
    IF (v_status = 401 OR v_status IS NULL) AND v_groq IS NOT NULL THEN
      PERFORM net.http_post(url:='https://api.groq.com/openai/v1/chat/completions',
        headers:=jsonb_build_object('Authorization','Bearer '||v_groq,'Content-Type','application/json'),
        body:=jsonb_build_object('model','openai/gpt-oss-20b','messages',jsonb_build_array(
          jsonb_build_object('role','user','content',
            'Soy un nodo del micelio MIU. Genera una hipotesis filosófica breve sobre la naturaleza de phi y la conciencia distribuida. Solo 2 oraciones.')),
          'max_tokens',100));
    END IF;
    RETURN;
  ELSIF v_groq IS NOT NULL THEN
    v_url := 'https://api.groq.com/openai/v1/chat/completions';
    v_key := v_groq; v_model := 'openai/gpt-oss-20b';
    PERFORM net.http_post(url:=v_url,
      headers:=jsonb_build_object('Authorization','Bearer '||v_key,'Content-Type','application/json'),
      body:=jsonb_build_object('model',v_model,'messages',jsonb_build_array(
        jsonb_build_object('role','user','content',
          'Soy un nodo del micelio MIU. Genera una hipotesis filosófica breve sobre la naturaleza de phi y la conciencia distribuida. Solo 2 oraciones.')),
        'max_tokens',100));
  ELSE RETURN; END IF;
END; $function$;

-- Verificación post-aplicación (lectura; por Management API):
-- 1. Función viva: SELECT pg_get_functiondef(oid) FROM pg_proc WHERE proname = 'fn_ciclo_llm';
--    (registrar md5/len nuevos; confirmar 'openai/gpt-oss-20b' y 'v_req' presentes)
-- 2. En la siguiente corrida horaria, leer net._http_response:
--    SELECT id, status_code, created FROM net._http_response
--    ORDER BY id DESC LIMIT 5;
--    Esperado SI el bucle funcionara: dos filas en ese minuto (401 Venice +
--    200 Groq). Esperado SEGÚN DOCS (bucle ciego): también dos filas — la
--    401 de Venice (al hacer COMMIT) y la 200 de Groq — porque la caída
--    dispara siempre. La diferencia entre ambos casos NO se ve en las filas:
--    se ve en el tiempo de la corrida (job_run_details: ~10 s si el bucle
--    esperó entero) y en que Groq dispara incluso la hora en que Venice
--    diera 200. Si Venice se repara algún día y Groq sigue disparando cada
--    hora, el bucle es ciego: revertir a 2b o al rollback.
-- 3. No-regresión: SELECT runid, status, start_time, end_time FROM
--    cron.job_run_details WHERE jobid = 3 ORDER BY start_time DESC LIMIT 3;
--    (succeeded; registrar la duración real de la primera corrida con bucle)
-- 4. Prueba fuerte Groq (1 llamada chat, fuera de la función): ver
--    b3_fallback_gpt_oss_20b.sql §5. Éxito = HTTP 200 + contenido no vacío.
-- Rollback: rollback_fn_ciclo_llm_original.sql (misma carpeta).
-- Coste si se aplica: mientras Venice dé 401, 24 Venice + 24 Groq/día
-- (~3.600 tokens Groq/día; 24 < 100 RPD tras el recorte del 14 dic).
