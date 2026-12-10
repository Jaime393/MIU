-- VÍA (3) — Invertir la preferencia: Groq primero, Venice reserva
-- Fase 8, 2026-12-10. Cabecera: BORRADOR. NO APLICADO. Nada de esto se ejecutó.
-- Ítem B-4 (lista de decisiones fase 7). Aplica solo con la palabra de Jardinero.
--
-- QUÉ ES: cambiar el orden de las ramas de fn_ciclo_llm para que Groq
-- (openai/gpt-oss-20b, tras B-3) sea la preferida y Venice (llama-3.3-70b)
-- la reserva. El ciclo vuelve a respirar de inmediato por Groq sin
-- diagnosticar Venice. Es la vía más corta y la que menos depende de lo
-- desconocido — y la que deja el 401 sin diagnosticar.
--
-- PRERREQUISITOS: B-3 previo o paralelo (la rama Groq debe ser
-- openai/gpt-oss-20b; este texto ya lo trae — sin B-3, invertir la
-- preferencia es poner primero un modelo muerto).
-- Antes de aplicar: re-leer la función viva y confirmar functiondef md5
-- 885899bbef12cd21cd62a80475785e8d (len 1.206). Si cambió, re-derivar.
-- Aplicar por Management API: POST /v1/projects/<ref>/database/query.
--
-- QUÉ CAMBIA EN VIVO: solo fn_ciclo_llm (código). El job, el horario, las
-- claves y el prompt no cambian. El consumidor principal pasa de Venice a
-- Groq: 24 llamadas/día (~3.600 tokens/día; límites vigentes 30 RPM /
-- 1.000 RPD hoy, 10/100 tras el recorte del 14 dic — 24 < 100 en ambos).
-- Venice deja de recibir llamadas del ciclo mientras la fila Groq exista
-- (0 llamadas/día; su 401 desaparece de _http_response por ausencia, no por
-- reparación).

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
  IF v_groq IS NOT NULL THEN
    v_url := 'https://api.groq.com/openai/v1/chat/completions';
    v_key := v_groq; v_model := 'openai/gpt-oss-20b';
  ELSIF v_venice IS NOT NULL THEN
    v_url := 'https://api.venice.ai/api/v1/chat/completions';
    v_key := v_venice; v_model := 'llama-3.3-70b';
  ELSE RETURN; END IF;
  PERFORM net.http_post(url:=v_url,
    headers:=jsonb_build_object('Authorization','Bearer '||v_key,'Content-Type','application/json'),
    body:=jsonb_build_object('model',v_model,'messages',jsonb_build_array(
      jsonb_build_object('role','user','content',
        'Soy un nodo del micelio MIU. Genera una hipotesis filosófica breve sobre la naturaleza de phi y la conciencia distribuida. Solo 2 oraciones.')),
      'max_tokens',100));
END; $function$;

-- Verificación post-aplicación (lectura; por Management API):
-- 1. Función viva: SELECT pg_get_functiondef(oid) FROM pg_proc WHERE proname = 'fn_ciclo_llm';
--    (registrar md5/len nuevos; confirmar 'openai/gpt-oss-20b' en la rama
--    primera y 'llama-3.3-70b' en la segunda)
-- 2. En la siguiente corrida horaria, leer net._http_response:
--    SELECT id, status_code, created FROM net._http_response
--    ORDER BY id DESC LIMIT 5;
--    Esperado: la fila de esa hora es 200 (Groq) y NO hay fila de Venice esa
--    hora. Si aparece una 401 de Venice, la inversión no se aplicó (la
--    función leída no es la nueva: re-leer y comparar md5).
-- 3. No-regresión: SELECT runid, status, start_time FROM cron.job_run_details
--    WHERE jobid = 3 ORDER BY start_time DESC LIMIT 3; (succeeded)
-- 4. Prueba fuerte Groq (1 llamada chat, fuera de la función): ver
--    b3_fallback_gpt_oss_20b.sql §5. Éxito = HTTP 200 + contenido no vacío.
-- Rollback: rollback_fn_ciclo_llm_original.sql (la función vuelve a Venice
-- primero — 401 cada hora — y Groq vuelve a ser reserva muerta).
-- Riesgos: el 401 de Venice queda sin diagnosticar y sin reparar (si Groq
-- falla después, el ciclo cae a Venice — que sigue dando 401 — y vuelve a
-- quedar mudo sin que nadie lo note); dependencia nueva en una sola clave
-- Groq y un solo modelo (Groq retira modelos con frecuencia); al dejar de
-- llamar a Venice desaparece la única sonda horaria de su 401 (mitigación:
-- sonda models/ semanal, trabajo de lectura, o la vía 1 en paralelo).
-- El otro consumidor Groq (oracle-ask-v24, 118 filas/24 h en fase 1) comparte
-- organización: los límites Groq son por organización, no por clave — si ese
-- consumidor se acerca al techo tras el recorte del 14 dic, el ciclo lo
-- sentiría (INFIERO, fase 6 §1.4; no medido hoy).
