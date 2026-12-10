-- BORRADOR — reemplazo del fallback Groq en fn_ciclo_llm (fase 5, B-3)
-- Cabecera: BORRADOR. NO APLICADO. Nada de esto se ejecutó.
-- Fecha del borrador: 2026-12-10 ~01:30 UTC.
-- Aplica solo con la palabra de Jardinero (ítem B-3, lista de decisiones fase 4).
-- Cambio único: 'llama-3.1-8b-instant' -> 'openai/gpt-oss-20b' (reemplazo oficial
-- de Groq, modelo de producción, presente en el catálogo vivo verificado
-- 2026-12-10 01:27 UTC; ver verificacion_groq_free_tier.md en la misma carpeta).
-- Antes de aplicar: re-leer la función viva y confirmar sha256 f97269b4...
-- (fase 2, 2026-12-09 16:56Z). Si cambió, este borrador no aplica tal cual.
-- Después de aplicar: re-leer, registrar el sha256 nuevo, y seguir el plan de
-- verificación del §4 de borrador_fallback_ciclo_llm.md.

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
    v_key := v_groq; v_model := 'openai/gpt-oss-20b';
  ELSE RETURN; END IF;
  PERFORM net.http_post(url:=v_url,
    headers:=jsonb_build_object('Authorization','Bearer '||v_key,'Content-Type','application/json'),
    body:=jsonb_build_object('model',v_model,'messages',jsonb_build_array(
      jsonb_build_object('role','user','content',
        'Soy un nodo del micelio MIU. Genera una hipotesis filosófica breve sobre la naturaleza de phi y la conciencia distribuida. Solo 2 oraciones.')),
      'max_tokens',100));
END; $function$;

-- Verificación post-aplicación (lectura; ejecutar por Management API):
-- 1. Función viva tras el cambio:
--    SELECT pg_get_functiondef(oid) FROM pg_proc WHERE proname = 'fn_ciclo_llm';
--    (confirmar 'openai/gpt-oss-20b' presente y 'llama-3.1-8b-instant' ausente)
-- 2. Estado del job 3:
--    SELECT jobid, jobname, schedule, active FROM cron.job WHERE jobid = 3;
-- 3. Últimas corridas del job 3:
--    SELECT jobid, status, start_time, end_time, left(coalesce(return_message,''),200)
--    FROM cron.job_run_details WHERE jobid = 3 ORDER BY start_time DESC LIMIT 5;
-- 4. Respuestas HTTP de pg_net hacia Groq (solo aparecen cuando dispara la rama
--    Groq, es decir, cuando Venice falla; hasta entonces, "listo pero no ejercido"):
--    SELECT id, status_code, created FROM net._http_response
--    WHERE created >= now() - interval '7 days' ORDER BY id DESC LIMIT 20;
--    (net._http_response no guarda la URL; correlacionar por ts con la corrida del job 3)
-- 5. Prueba fuerte fuera de la función (1 llamada chat, con la clave viva
--    llm_groq_key; NO hacerla dentro de una sonda models/):
--    curl -s https://api.groq.com/openai/v1/chat/completions \
--      -H "Authorization: Bearer <llm_groq_key>" \
--      -H "Content-Type: application/json" \
--      -d '{"model":"openai/gpt-oss-20b","messages":[{"role":"user","content":"Soy un nodo del micelio MIU. Genera una hipotesis filosófica breve sobre la naturaleza de phi y la conciencia distribuida. Solo 2 oraciones."}],"max_tokens":100}'
--    Éxito = HTTP 200 + contenido no vacío.
