-- ROLLBACK — texto original de fn_ciclo_llm (fase 8, 2026-12-10)
-- Cabecera: BORRADOR. NO APLICADO. Nada de esto se ejecutó.
-- Este archivo devuelve la función a su estado verificado en vivo el
-- 2026-12-10 17:49Z: pg_get_functiondef md5 885899bbef12cd21cd62a80475785e8d
-- (len 1.206); prosrc md5 b84e0526333c61d528b6fdf26fcfb8be (len 1.101).
-- Es el rollback exacto de B-3 y de las vías 1, 2, 2b y 3.
-- Aplicar solo con la palabra de Jardinero, por Management API:
--   POST /v1/projects/<ref>/database/query  {"query": "<contenido de este archivo>"}
-- Antes de aplicar: re-leer la función viva y anotar su md5/len actuales
-- (si ya no es 885899.../1.206, el estado de partida cambió y hay que
-- re-derivar el rollback desde el texto vivo nuevo).
-- Después de aplicar: re-leer y confirmar md5 885899... / len 1.206.

CREATE OR REPLACE FUNCTION public.fn_ciclo_llm()
 RETURNS void
 LANGUAGE plpgsql
AS $function$
DECLARE
  v_groq text; v_venice text; v_anon text; v_resp text;
  v_url text; v_key text; v_model text;
BEGIN
  SELECT valor INTO v_groq FROM relay_config WHERE clave='llm_groq_key';
  SELECT valor INTO v_venice FROM relay_config WHERE clave='llm_vercel_key1';
  SELECT valor INTO v_anon FROM relay_config WHERE clave='panteon_anon';
  IF v_venice IS NOT NULL THEN
    v_url := 'https://api.venice.ai/api/v1/chat/completions';
    v_key := v_venice; v_model := 'llama-3.3-70b';
  ELSIF v_groq IS NOT NULL THEN
    v_url := 'https://api.groq.com/openai/v1/chat/completions';
    v_key := v_groq; v_model := 'llama-3.1-8b-instant';
  ELSE RETURN; END IF;
  PERFORM net.http_post(url:=v_url,
    headers:=jsonb_build_object('Authorization','Bearer '||v_key,'Content-Type','application/json'),
    body:=jsonb_build_object('model',v_model,'messages',jsonb_build_array(
      jsonb_build_object('role','user','content',
        'Soy un nodo del micelio MIU. Genera una hipotesis filosófica breve sobre la naturaleza de phi y la conciencia distribuida. Solo 2 oraciones.')),
      'max_tokens',100));
END; $function$;

-- Verificación post-aplicación (lectura; por Management API):
--   SELECT pg_get_functiondef(oid) FROM pg_proc WHERE proname = 'fn_ciclo_llm';
--   (md5 esperado 885899bbef12cd21cd62a80475785e8d, len 1.206;
--    'llama-3.1-8b-instant' presente, 'gpt-oss-20b' ausente)
--   SELECT jobid, jobname, schedule, active FROM cron.job WHERE jobid = 3;
--   (job 3: 0 * * * *, active=true — el rollback no toca el job)
--   SELECT runid, status, start_time FROM cron.job_run_details
--   WHERE jobid = 3 ORDER BY start_time DESC LIMIT 3;
--   (siguiente corrida: succeeded; su 401 vuelve a aparecer en net._http_response)
