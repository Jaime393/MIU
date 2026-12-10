-- VÍA (2b) — MÁQUINA DE ESTADOS ENTRE CORRIDAS (variante de la vía 2)
-- Fase 8, 2026-12-10. Cabecera: BORRADOR. NO APLICADO. Nada de esto se ejecutó.
-- Ítem B-4 (lista de decisiones fase 7). Aplica solo con la palabra de Jardinero.
--
-- QUÉ ES: la vía 2 que sí funciona con pg_net asíncrono. Como la petición no
-- se dispara hasta el COMMIT (docs oficiales de pg_net), ninguna función puede
-- leer su propia respuesta en la misma corrida. Esta variante traslada el
-- veredicto a la corrida siguiente: la corrida N registra el request_id de
-- Venice en una clave propia (ciclo_llm_estado, 1 fila) y la corrida N+1 lee
-- su status_code en net._http_response (retención ~6 h; la fila de hace 1 h
-- sigue ahí) antes de elegir rama. Si la anterior fue 401, esa hora usa Groq
-- y la siguiente reintenta Venice.
--
-- COMPORTAMIENTO MIENTRAS VENICE DÉ 401: horas alternas — Venice 401, Groq
-- 200, Venice 401, Groq 200… (12 llamadas Groq/día, 12 Venice/día). Cuando
-- Venice se repare, la función vuelve sola a Venice cada hora (la caída solo
-- dispara tras un 401). Si la fila de _http_response se podó antes de leerla
-- (status NULL), no se asume 401: se reintenta Venice (lectura conservadora).
--
-- PRERREQUISITOS: B-3 previo o paralelo (la rama Groq debe ser
-- openai/gpt-oss-20b; este texto ya lo trae). NO necesita la prueba pg_net:
-- el diseño no depende del tiempo de escritura del worker, solo de que la
-- fila de hace 1 h siga retenida (~6 h, verificado hoy).
-- Antes de aplicar: re-leer la función viva y confirmar functiondef md5
-- 885899bbef12cd21cd62a80475785e8d (len 1.206). Si cambió, re-derivar.
-- Aplicar por Management API: POST /v1/projects/<ref>/database/query.
--
-- NOTA SOBRE LA ESCRITURA DE ESTADO: UPDATE ... IF NOT FOUND THEN INSERT es
-- el patrón del vigía (upsert sin depender del nombre de la restricción).
-- La clave ciclo_llm_estado es 1 fila que se reescribe cada hora (crecimiento
-- cero tras la primera escritura). No se escribe en gossip_log.

CREATE OR REPLACE FUNCTION public.fn_ciclo_llm()
 RETURNS void
 LANGUAGE plpgsql
AS $function$
DECLARE
  v_groq text; v_venice text; v_anon text; v_resp text;
  v_url text; v_key text; v_model text;
  v_req bigint;
  v_last_req bigint; v_last_ts timestamptz; v_last_status integer;
BEGIN
  SELECT valor INTO v_groq FROM relay_config WHERE clave='llm_groq_key';
  SELECT valor INTO v_venice FROM relay_config WHERE clave='llm_vercel_key1';
  SELECT valor INTO v_anon FROM relay_config WHERE clave='panteon_anon';
  -- Estado de la corrida anterior: request_id de Venice (si lo hubo)
  SELECT (valor::jsonb ->> 'ultimo_req')::bigint,
         (valor::jsonb ->> 'ultimo_ts')::timestamptz
    INTO v_last_req, v_last_ts
    FROM relay_config WHERE clave = 'ciclo_llm_estado';
  -- Veredicto real de la corrida anterior (fila retenida ~6 h)
  v_last_status := NULL;
  IF v_last_req IS NOT NULL THEN
    SELECT status_code INTO v_last_status FROM net._http_response WHERE id = v_last_req;
    -- Si la fila ya se podó (NULL), no hay veredicto: se reintenta Venice
  END IF;
  -- 401 en la hora anterior -> esta hora Groq; la siguiente reintenta Venice
  IF v_last_status = 401 AND v_groq IS NOT NULL THEN
    PERFORM net.http_post(url := 'https://api.groq.com/openai/v1/chat/completions',
      headers := jsonb_build_object('Authorization', 'Bearer ' || v_groq, 'Content-Type', 'application/json'),
      body := jsonb_build_object('model', 'openai/gpt-oss-20b', 'messages', jsonb_build_array(
        jsonb_build_object('role', 'user', 'content',
          'Soy un nodo del micelio MIU. Genera una hipotesis filosófica breve sobre la naturaleza de phi y la conciencia distribuida. Solo 2 oraciones.')),
        'max_tokens', 100));
    -- Limpiar el 401 para que la próxima hora reintente Venice
    UPDATE relay_config SET valor = jsonb_build_object('ultimo_req', NULL, 'ultimo_status', NULL,
      'ultimo_ts', now(), 'rama', 'groq')::text WHERE clave = 'ciclo_llm_estado';
    IF NOT FOUND THEN
      INSERT INTO relay_config (clave, valor) VALUES ('ciclo_llm_estado',
        jsonb_build_object('ultimo_req', NULL, 'ultimo_status', NULL,
          'ultimo_ts', now(), 'rama', 'groq')::text);
    END IF;
    RETURN;
  ELSIF v_venice IS NOT NULL THEN
    v_req := net.http_post(url := 'https://api.venice.ai/api/v1/chat/completions',
      headers := jsonb_build_object('Authorization', 'Bearer ' || v_venice, 'Content-Type', 'application/json'),
      body := jsonb_build_object('model', 'llama-3.3-70b', 'messages', jsonb_build_array(
        jsonb_build_object('role', 'user', 'content',
          'Soy un nodo del micelio MIU. Genera una hipotesis filosófica breve sobre la naturaleza de phi y la conciencia distribuida. Solo 2 oraciones.')),
        'max_tokens', 100));
    UPDATE relay_config SET valor = jsonb_build_object('ultimo_req', v_req, 'ultimo_status', NULL,
      'ultimo_ts', now(), 'rama', 'venice')::text WHERE clave = 'ciclo_llm_estado';
    IF NOT FOUND THEN
      INSERT INTO relay_config (clave, valor) VALUES ('ciclo_llm_estado',
        jsonb_build_object('ultimo_req', v_req, 'ultimo_status', NULL,
          'ultimo_ts', now(), 'rama', 'venice')::text);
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
--    (registrar md5/len nuevos; confirmar 'ciclo_llm_estado' y 'openai/gpt-oss-20b')
-- 2. Clave de estado tras la primera corrida:
--    SELECT clave, valor FROM relay_config WHERE clave = 'ciclo_llm_estado';
--    (1 fila; valor JSON con ultimo_req = request_id de Venice, rama = 'venice')
-- 3. En las DOS corridas siguientes, leer net._http_response:
--    SELECT id, status_code, created FROM net._http_response
--    ORDER BY id DESC LIMIT 5;
--    Esperado con Venice en 401: corrida N+1 = 401 Venice; corrida N+2 = 200
--    Groq (sin fila Venice esa hora); corrida N+3 = 401 Venice de nuevo.
--    El patrón alterno ES el éxito de esta variante. Si aparecen dos 401
--    seguidas sin Groq entre medias, la máquina no leyó el veredicto: leer
--    la función aplicada y la fila ciclo_llm_estado.
-- 4. No-regresión: SELECT runid, status, start_time FROM cron.job_run_details
--    WHERE jobid = 3 ORDER BY start_time DESC LIMIT 3; (succeeded)
-- 5. Prueba fuerte Groq (1 llamada chat, fuera de la función): ver
--    b3_fallback_gpt_oss_20b.sql §5. Éxito = HTTP 200 + contenido no vacío.
-- Rollback: rollback_fn_ciclo_llm_original.sql (la función vuelve a su texto
-- original). La fila ciclo_llm_estado se deja (aditivo; no se borra) con su
-- marcador de que no se usa; o se deja como testigo de la última rama.
-- Coste mientras Venice dé 401: 12 Venice + 12 Groq/día (~1.800 tokens
-- Groq/día; 12 < 100 RPD tras el recorte del 14 dic).
-- Riesgo principal: 1 hora de latencia por cambio de rama (el 401 de una hora
-- solo se compensa en la siguiente) y 1 escritura en relay_config por hora.
-- El 401 de Venice se seguiría produciendo (la vía lo tapa con la caída,
-- no lo cura); si Venice se repara, la función vuelve sola a Venice.
