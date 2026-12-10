-- B-3 — Reemplazo del fallback Groq en fn_ciclo_llm (fase 8, 2026-12-10)
-- Cabecera: BORRADOR. NO APLICADO. Nada de esto se ejecutó.
-- Ítem B-3 (lista de decisiones fase 7). Aplica solo con la palabra de Jardinero.
-- Cambio único, una línea: 'llama-3.1-8b-instant' -> 'openai/gpt-oss-20b'
-- (reemplazo oficial de Groq; modelo de producción; presente en el catálogo
-- vivo re-verificado 2026-12-10 17:49Z: sonda models/ Groq 200, 11 modelos,
-- gpt-oss-20b presente, llama-3.1-8b-instant ausente).
-- Base de partida verificada hoy 17:49Z: functiondef md5
-- 885899bbef12cd21cd62a80475785e8d (len 1.206); prosrc md5
-- b84e0526333c61d528b6fdf26fcfb8be (len 1.101). Si al aplicar ya no es esa,
-- este archivo no aplica tal cual: re-derivar el diff desde el texto vivo.
-- B-3 es PREVIO O PARALELO a las vías 2 y 3 (sin él, la caída a Groq es una
-- caída a un modelo muerto). NO sustituye a la vía 1.
-- Límites Groq vigentes (página pública de límites, leída por terceros
-- 2026-12-08; recorte anunciado 14 dic: 10 RPM / 100 RPD, tokens sin cambio):
-- hoy 30 RPM / 1.000 RPD / 8.000 TPM / 200.000 TPD; 24 llamadas/día del ciclo
-- quedan por debajo del techo en ambos regímenes.
-- Aplicar por Management API: POST /v1/projects/<ref>/database/query.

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

-- Verificación post-aplicación (lectura; por Management API):
-- 1. Función viva tras el cambio:
--    SELECT pg_get_functiondef(oid) FROM pg_proc WHERE proname = 'fn_ciclo_llm';
--    (confirmar 'openai/gpt-oss-20b' presente y 'llama-3.1-8b-instant' ausente;
--    registrar el md5/len nuevos)
-- 2. Estado del job 3:
--    SELECT jobid, jobname, schedule, active FROM cron.job WHERE jobid = 3;
-- 3. Últimas corridas del job 3:
--    SELECT runid, status, start_time FROM cron.job_run_details
--    WHERE jobid = 3 ORDER BY start_time DESC LIMIT 5;
-- 4. Respuestas HTTP de pg_net (la rama Groq solo dispara si Venice falla;
--    hasta entonces, "fallback listo pero no ejercido en vivo"):
--    SELECT id, status_code, created FROM net._http_response
--    ORDER BY id DESC LIMIT 20;
--    (net._http_response no guarda la URL; correlacionar por ts con la corrida)
-- 5. Prueba fuerte fuera de la función (1 llamada chat, con la clave viva
--    llm_groq_key; NO hacerla dentro de una sonda models/):
--    curl -s https://api.groq.com/openai/v1/chat/completions \
--      -H "Authorization: Bearer <llm_groq_key>" \
--      -H "Content-Type: application/json" \
--      -d '{"model":"openai/gpt-oss-20b","messages":[{"role":"user","content":"Soy un nodo del micelio MIU. Genera una hipotesis filosófica breve sobre la naturaleza de phi y la conciencia distribuida. Solo 2 oraciones."}],"max_tokens":100}'
--    Éxito = HTTP 200 + contenido no vacío.
-- Rollback: rollback_fn_ciclo_llm_original.sql (misma carpeta).
