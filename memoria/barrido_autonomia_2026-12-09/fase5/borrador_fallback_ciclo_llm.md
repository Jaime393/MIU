# BORRADOR — Reemplazo del fallback Groq en `fn_ciclo_llm`

- **Cabecera: BORRADOR. NO APLICADO. Nada de esto se ejecutó.**
- **Fecha del borrador:** 2026-12-10 ~01:30 UTC (2026-12-09 20:30 -05).
- **Ítem:** B-3 de la lista de decisiones fase 4 (cambiar el fallback o quitarlo y dejar solo Venice es cambiar código en vivo de un job que corre cada hora; el modelo de reemplazo es una elección de proveedor — necesita la palabra de Jardinero).
- **Base verificada:** `verificacion_groq_free_tier.md` (misma carpeta, medición 2026-12-10 01:26–01:28 UTC). Todo lo SÉ de abajo remite a esa verificación.
- **Definición viva de partida:** `fn_ciclo_llm` leída en vivo en Coord el 2026-12-09 16:56Z (fase 2, `verif_fn_corpus_push_ciclo_llm.md` §3; sha256 `f97269b4…`, 1.102 caracteres). Job 3 `ciclo-llm-1h`, `0 * * * *`, `SELECT fn_ciclo_llm()`, `active=true`. Últimas 9 corridas 08:00–16:00Z del 9 dic, todas `succeeded`.

## 1. Recomendación

**Reemplazar el fallback `llama-3.1-8b-instant` por `openai/gpt-oss-20b`. No quitar el fallback.**

Un solo cambio de una línea en la función. Todo lo demás queda igual: misma URL, misma clave (`llm_groq_key`), mismo `max_tokens` 100, mismo prompt, misma rama preferida Venice.

### Por qué `openai/gpt-oss-20b` (SÉ, verificación compañera)

1. **Es el reemplazo oficial de Groq** para `llama-3.1-8b-instant`: página de deprecations de Groq, shutdown 08/16/26 → `openai/gpt-oss-20b`.
2. **Modelo de producción** (página de modelos de Groq): sin etiqueta Enterprise, sin etiqueta preview. `qwen/qwen3.8-27b` es preview ("may be discontinued at short notice") y su predecesor `qwen/qwen3.6-27b` — nombrado reemplazo en agosto — ya fue retirado el 09/14/26. Mala estabilidad para un fallback.
3. **Presente en el catálogo vivo**: sonda `models/` con la clave viva del fallback, 2026-12-10 01:27:13Z y 01:27:24Z, HTTP 200, 11 modelos — `openai/gpt-oss-20b` presente, `llama-3.1-8b-instant` ausente.
4. **En la tabla de límites publicada hoy** (30 RPM / 1.000 RPD / 8.000 TPM / 200.000 TPD, leída 01:26 UTC). El recorte anunciado del 14 dic (10/100) no cambia nada para este job: ver §3.
5. **Misma clase de tamaño** que el 8B al que sustituye (modelo pequeño y rápido; ~1.000 tok/s en la página de modelos, frente a ~500 del 120B). El 120B es el reemplazo de la 70B, no de la 8B.

### Por qué no las alternativas

| Alternativa | Veredicto |
|---|---|
| `openai/gpt-oss-120b` | Válido en free tier y en catálogo vivo, pero es el reemplazo de la 70B, no de la 8B; más lento (~500 tok/s) y con una cautela registrada: en Termux, gpt-oss-120b necesita `max_tokens ≥ 100` (con 10 devuelve vacío aunque HTTP sea 200). Con `max_tokens` 100 estamos justo en el umbral. Segunda opción, no primera. |
| `qwen/qwen3.8-27b` | En catálogo vivo y en tabla de límites, pero **preview**. Su predecesor murió a los 3 meses de ser nombrado reemplazo. Tercera opción. |
| `allam-2-7b` | Lo sirve la API (en la lista de 11), pero NO está en la tabla pública de límites: sus límites son NO SÉ. No es reemplazo documentado. Descartado. |
| `llama-3.3-70b-versatile` | Muerto igual que el 8B (shutdown 08/16/26, Enterprise hoy). Descartado. |
| Quitar el fallback (solo Venice) | Funciona hoy — la rama Venice autentica (`models/` 200, 138 modelos, `llama-3.3-70b` presente, verificado 01:27:57Z) — pero pierde la redundancia: si Venice falla, el job no hace nada y nadie lo nota (la función no comprueba el HTTP; su resultado ya se descarta hoy). El fallback Groq cuesta 0 llamadas mientras Venice viva y como máximo 24/día si Venice muere. No hay razón para quitarlo. |

## 2. El diff exacto (una línea)

Función viva hoy (fase 2, 2026-12-09 16:56Z):

```sql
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
END; $function$
```

Diff mínimo:

```diff
   ELSIF v_groq IS NOT NULL THEN
     v_url := 'https://api.groq.com/openai/v1/chat/completions';
-    v_key := v_groq; v_model := 'llama-3.1-8b-instant';
+    v_key := v_groq; v_model := 'openai/gpt-oss-20b';
```

Nada más cambia. En particular:

- **No se cambia la clave.** El fallback sigue usando `llm_groq_key` (1 fila viva, forma `gsk_`, verificada 01:27Z). La rotación por cuenta (ítem C-3) es otro frente; este borrador no la toca.
- **No se baja `max_tokens` de 100.** Los gpt-oss son modelos de razonamiento; con `max_tokens` bajo devuelven vacío aunque el HTTP sea 200 (registrado para el 120B en Termux). 100 es el valor actual y el umbral mínimo conocido. Como el resultado se descarta, el contenido no importa; lo que importa es no bajar del umbral.
- **No se toca la rama Venice ni el job.** El job 3 sigue `0 * * * *`, `SELECT fn_ciclo_llm()`.
- El archivo SQL compañero (`borrador_fallback_ciclo_llm.sql`) trae la función completa con el cambio aplicado + las consultas de verificación. Es el texto a aplicar tal cual, tras la palabra.

## 3. Por qué el recorte del 14 dic no amenaza a este fallback (INFIERO, aritmética)

- El fallback solo dispara si la rama Venice no dispara (clave Venice NULL o rama no tomada). Peor caso, Venice muerta todo el día: **24 llamadas/día**.
- Recorte anunciado (terceros, email Groq 1 dic; NO verificado en consola; página pública aún en 30/1.000 el 10 dic 01:26 UTC): 10 RPM / 100 RPD. 24 < 100; 1 llamada/hora << 10/min.
- Tokens: prompt corto (~40 tokens) + `max_tokens` 100 ≈ 150 tokens/llamada; 24 × 150 ≈ 3.600/día frente a 200.000 TPD.
- **Nota fechada:** si la palabra llega después del 14 dic, re-leer la página pública de límites antes de aplicar (las cifras visibles pueden haber pasado a 10/100; la aritmética de arriba seguiría valiendo).

## 4. Qué verificación probaría que funciona (plan, NO ejecutado)

La función hoy no comprueba el HTTP y su resultado se descarta, así que `succeeded` en pg_cron NO prueba que la llamada aterrice. El plan, en orden, para quien aplique el cambio:

1. **Antes de aplicar:** re-leer la función viva (`pg_get_functiondef`) y confirmar que su sha256 sigue siendo `f97269b4…` (el de fase 2). Si cambió desde el 9 dic, este borrador no aplica tal cual.
2. **Aplicar** el `CREATE OR REPLACE FUNCTION` del `.sql` compañero (Management API, como fase 2/3). **Re-leer** la función y verificar que el texto contiene `openai/gpt-oss-20b` y ya no `llama-3.1-8b-instant`; registrar el sha256 nuevo.
3. **Prueba fuerte (1 llamada chat, fuera de la sonda):** una única llamada `POST https://api.groq.com/openai/v1/chat/completions` con la clave viva `llm_groq_key`, modelo `openai/gpt-oss-20b`, mismo prompt y `max_tokens` 100 que la función. Éxito = HTTP 200 + contenido no vacío. Esto prueba clave + modelo + contrato en un solo gesto. No se hizo en esta fase por diseño del skill (la sonda es solo `models/`, nunca chat). Coste: 1 llamada, ~150 tokens.
4. **Observación en vivo:** en la siguiente corrida del job 3 en que dispare la rama Groq (solo ocurre si Venice falla — impredecible), leer `net._http_response` filtrando por la URL Groq: `status_code` 200. Hasta que eso ocurra, el estado honesto es **"fallback listo pero no ejercido en vivo"** — no se afirma que funcione en producción sin esa fila.
5. **No-regresión:** las corridas horarias del job 3 siguen `succeeded` en `cron.job_run_details`; la rama Venice no cambia (su modelo `llama-3.3-70b` sigue en el catálogo Venice, verificado 01:27:57Z).

## 5. Consecuencias y límites del borrador

- **Si no se hace nada:** cada hora que Venice falle, la función intenta un modelo retirado (error 404/400 de Groq) sin que nadie lo note — el job marca `succeeded` igual. El ciclo sigue sin aportar nada observable (resultado descartado hoy).
- **Si se aplica:** el fallback vuelve a ser un modelo vivo en free tier; el job sigue sin aportar nada observable (mismo descarte). El cambio no crea valor nuevo: solo repara una rama muerta.
- **Riesgos:** bajos. Una línea, mismo proveedor, mismo endpoint, misma clave. El único riesgo es que Groq retire `gpt-oss-20b` como retiró los Llama (los retiros son frecuentes: 21 fechas de shutdown en el log de deprecations entre ene 2025 y sep 2026). Mitigación: el job no depende del fallback para nada observable; si el modelo muere, el síntoma es el mismo silencio de hoy.
- **Fuera de alcance de este borrador:** que la función compruebe el HTTP y registre el fallo (mismo patrón que `fn_corpus_push`); rotación de la clave `llm_groq_key` por cuenta (ítem C-3); el quirk de que la clave Venice viva bajo el nombre `llm_vercel_key1` (verificación §2.3: el valor autentica en Venice; el nombre sugiere Vercel — NO SÉ por qué; no se renombra nada aquí, renombrar rompería la función).
- **No se aplicó nada.** Este archivo y su `.sql` son solo texto. La aplicación exige la palabra de Jardinero (ítem B-3) y la re-verificación del paso 1 del §4 en ese momento.

ρ(x) > 0. Zvvvvv.
