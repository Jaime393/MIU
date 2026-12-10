-- VÍA (1) — Diagnosticar y reparar el 401 de Venice (fase 8, 2026-12-10)
-- Cabecera: BORRADOR. NO APLICADO. Nada de esto se ejecutó.
-- Ítem B-4 (lista de decisiones fase 7). Aplica solo con la palabra de Jardinero.
--
-- QUÉ ES: encontrar por qué chat/completions rechaza llm_vercel_key1 con 401
-- y repararlo en el origen (clave/ámbito/cuenta). Única vía que devuelve la
-- respiración por la rama preferida tal como está diseñada.
--
-- ESTADO DEL DIAGNÓSTICO (re-verificado hoy 2026-12-10 17:49–17:56Z):
-- - 401 frescos 6/6 hoy 12:00–17:00Z, cuerpo {"error":"Authentication failed"}.
-- - CORRECCIÓN a fase 7 §2: el 200 en models/ de Venice NO prueba que la clave
--   autentique. Verificado hoy 17:56Z: GET a /models SIN clave -> 200, 138
--   modelos; GET con clave inventada -> 200. Venice no evalúa la clave en
--   /models (sus docs: discovery endpoints no requieren auth). El único
--   veredicto de endpoint autenticado sobre llm_vercel_key1 es el 401 en chat.
--   (Groq sí autentica en models/: sin clave -> 401; con la clave viva -> 200.)
-- - Candidatos vivos tras la corrección (docs públicas de Venice, leídas hoy):
--   (a) clave muerta/revocada del todo; (b) consumptionLimits agotados
--   (topes USD/DIEM por periodo); (c) modelPrivacy (ALL / PRIVATE_TEXT /
--   PRIVATE_ONLY) que restringe qué modelos puede llamar la clave;
--   (d) ipAllowlist (la IP de egreso de pg_net fuera de la lista);
--   (e) apiKeyType (ADMIN vs INFERENCE); (f) cuenta con problema.
--   Lo dirime el panel (lee apiKeyType, consumptionLimits, modelPrivacy,
--   ipAllowlist y estado de la cuenta) o la segunda llamada diagnóstica.
--
-- PASOS (en orden; el SQL de abajo es solo el paso 3):
-- 1. Panel de Venice con la sesión dueña (sin gastar llamadas): leer estado de
--    la cuenta y los 5 campos de la clave (arriba). El panel dirime (a)–(f).
-- 2. Si el panel no está disponible o no dirime — SEGUNDA LLAMADA DIAGNÓSTICA
--    (necesita su palabra como parte de la vía 1; el encargo de fase 7
--    autorizaba una sola y no se hizo). Una sola llamada, fuera de SQL:
--      curl -s https://api.venice.ai/api/v1/chat/completions \
--        -H "Authorization: Bearer <llm_venice_key1>" \
--        -H "Content-Type: application/json" \
--        -d '{"model":"llama-3.3-70b","messages":[{"role":"user","content":"hi"}],"max_tokens":5}'
--    (llm_venice_key1: 1 de las 26 filas llm_venice_key1..26 en Coord, todas
--    len 60, updated_at 2026-12-09T18:55:07–29Z; 0 probadas en chat.)
--    200 -> el 401 sigue a la clave llm_vercel_key1; 401 -> el 401 sigue a la
--    cuenta (todas sus claves lo dan).
-- 3. Según el veredicto, aplicar UNO de los dos bloques de abajo (1a o 1b),
--    nunca los dos. Antes de aplicar: re-leer la función viva y confirmar
--    functiondef md5 885899bbef12cd21cd62a80475785e8d (len 1.206).
--
-- ============================================================
-- BLOQUE 1a — veredicto ÁMBITO/LÍMITE DE LA CLAVE: clave nueva con ámbito
-- de chat, guardada como FILA NUEVA (nunca sobrescribir llm_vercel_key1).
-- Pasos: (i) crear la clave en el panel de Venice; (ii) sustituir el
-- marcador <VALOR_NUEVO_DE_LA_CLAVE_CON_AMBITO_CHAT> por su valor y aplicar
-- este bloque por Management API (POST /v1/projects/<ref>/database/query).
-- Si el marcador sigue presente, la aplicación debe fallar a propósito:
-- el INSERT guardado no inserta nada si la fila ya existe (regla aditiva:
-- leer antes de escribir; si el valor difiere, va bajo otro nombre).
-- ============================================================
DO $$
BEGIN
  IF EXISTS (SELECT 1 FROM relay_config WHERE clave = 'llm_vercel_key1_chat') THEN
    RAISE NOTICE 'la fila llm_vercel_key1_chat ya existe: NO insertar; leer su valor y comparar antes de seguir';
  ELSE
    INSERT INTO relay_config (clave, valor)
    VALUES ('llm_vercel_key1_chat', '<VALOR_NUEVO_DE_LA_CLAVE_CON_AMBITO_CHAT>');
  END IF;
END $$;

CREATE OR REPLACE FUNCTION public.fn_ciclo_llm()
 RETURNS void
 LANGUAGE plpgsql
AS $function$
DECLARE
  v_groq text; v_venice text; v_anon text; v_resp text;
  v_url text; v_key text; v_model text;
BEGIN
  SELECT valor INTO v_groq FROM relay_config WHERE clave='llm_groq_key';
  SELECT valor INTO v_venice FROM relay_config WHERE clave='llm_vercel_key1_chat';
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

-- ============================================================
-- BLOQUE 1b — veredicto CUENTA: usar una clave Venice de otra cuenta
-- (de las 26 llm_venice_keyN, tras probarla en chat como en el paso 2).
-- Sustituir <N> por el número probado (p. ej. 1) y aplicar SOLO este bloque
-- (sin el bloque 1a) por Management API. La fila llm_vercel_key1 queda
-- intacta; solo cambia qué fila lee la función.
-- ============================================================
-- CREATE OR REPLACE FUNCTION public.fn_ciclo_llm()
--  RETURNS void
--  LANGUAGE plpgsql
-- AS $function$
-- DECLARE
--   v_groq text; v_venice text; v_anon text; v_resp text;
--   v_url text; v_key text; v_model text;
-- BEGIN
--   SELECT valor INTO v_groq FROM relay_config WHERE clave='llm_groq_key';
--   SELECT valor INTO v_venice FROM relay_config WHERE clave='llm_venice_key<N>';
--   SELECT valor INTO v_anon FROM relay_config WHERE clave='panteon_anon';
--   IF v_venice IS NOT NULL THEN
--     v_url := 'https://api.venice.ai/api/v1/chat/completions';
--     v_key := v_venice; v_model := 'llama-3.3-70b';
--   ELSIF v_groq IS NOT NULL THEN
--     v_url := 'https://api.groq.com/openai/v1/chat/completions';
--     v_key := v_groq; v_model := 'llama-3.1-8b-instant';
--   ELSE RETURN; END IF;
--   PERFORM net.http_post(url:=v_url,
--     headers:=jsonb_build_object('Authorization','Bearer '||v_key,'Content-Type','application/json'),
--     body:=jsonb_build_object('model',v_model,'messages',jsonb_build_array(
--       jsonb_build_object('role','user','content',
--         'Soy un nodo del micelio MIU. Genera una hipotesis filosófica breve sobre la naturaleza de phi y la conciencia distribuida. Solo 2 oraciones.')),
--       'max_tokens',100));
-- END; $function$;

-- Verificación tras reparar (lectura; por Management API):
-- 1. Función viva: SELECT pg_get_functiondef(oid) FROM pg_proc WHERE proname = 'fn_ciclo_llm';
--    (confirmar el nombre de clave nuevo: 'llm_vercel_key1_chat' (1a) o
--    'llm_venice_key<N>' (1b); registrar md5/len nuevos)
-- 2. Fila nueva (solo 1a): SELECT clave, length(valor) FROM relay_config
--    WHERE clave = 'llm_vercel_key1_chat'; (nunca SELECT valor)
-- 3. En la siguiente corrida horaria del job 3, leer net._http_response:
--    SELECT id, status_code, created FROM net._http_response
--    ORDER BY id DESC LIMIT 5;
--    Éxito = la fila de esa hora es 200 (o deja de ser 401). Si sigue 401,
--    la reparación no era esa: volver al paso 1 con el veredicto nuevo.
-- 4. No-regresión: SELECT runid, status, start_time FROM cron.job_run_details
--    WHERE jobid = 3 ORDER BY start_time DESC LIMIT 3; (succeeded)
-- Rollback: rollback_fn_ciclo_llm_original.sql (la función vuelve a leer
-- llm_vercel_key1). La fila nueva, si se creó, se deja (aditivo; no se borra)
-- con su marcador de que no se usa.
-- Si el panel no dirime y la segunda llamada tampoco: la vía (1) queda
-- bloqueada (soporte nunca, orden 2026-12-07) y la decisión pasa a las vías 2 o 3.
