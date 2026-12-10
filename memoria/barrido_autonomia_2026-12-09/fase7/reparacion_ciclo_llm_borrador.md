# BORRADOR — Reparación del ciclo LLM mudo (N5/B-4)

- **Cabecera: BORRADOR. NO APLICADO. Nada de esto se ejecutó.**
- **Fecha del borrador:** 2026-12-10 ~15:10 UTC (10:10 -05).
- **Ítem:** B-4 de la lista de decisiones fase 6 (cualquier cambio de código vivo en un job horario; la elección entre diagnosticar, caer por HTTP o invertir la preferencia es una decisión de diseño — necesita la palabra de Jardinero). Las tres vías son alternativas entre sí, no pasos en serie; **no se elige aquí — la elección es de Jardinero**.
- **Base verificada:** `diagnostico_ciclo_llm_mudo_2026-12-10.md` (misma carpeta, medición 2026-12-10 15:02–15:05Z). Todo lo SÉ de abajo remite a ese diagnóstico o al borrador B-3 de fase 5 (`../fase5/borrador_fallback_ciclo_llm.md` + `.sql`).
- **Definición viva de partida:** `fn_ciclo_llm` leída en vivo en Coord el 2026-12-10 15:02Z — `pg_get_functiondef` md5 `885899bbef12cd21cd62a80475785e8d`, len 1.206; `prosrc` md5 `b84e0526333c61d528b6fdf26fcfb8be`, len 1.101, byte a byte idéntico al transcrito en fase 2. Job 3 `ciclo-llm-1h`, `0 * * * *`, `SELECT fn_ciclo_llm()`, `active=true`. Texto completo en §5 (es el texto de rollback de las tres vías).

## 0. Prerrequisitos comunes a las tres vías (antes de aplicar cualquiera)

1. **La palabra de Jardinero** para la vía elegida (ítem B-4). La redacción no la necesita; la aplicación sí.
2. **Re-leer la función viva** (`pg_get_functiondef`) justo antes de aplicar y confirmar que su md5 sigue siendo `885899bbef12cd21cd62a80475785e8d` (len 1.206). Si cambió desde el 10 dic 15:02Z, este borrador no aplica tal cual: hay que re-derivar el diff desde el texto vivo nuevo.
3. **Re-verificar los catálogos en vivo el día de aplicar** (sonda `models/`, método del skill, sin chat): Venice con `llm_vercel_key1` (`llama-3.3-70b` presente) y Groq con `llm_groq_key` (`openai/gpt-oss-20b` presente). Si la palabra llega después del 14 dic, re-leer además la página pública de límites de Groq (el recorte anunciado 10/100 no amenaza al ciclo: 24 llamadas/día < 100; ver B-3 §3).
4. **Aplicar por Management API** (`POST /v1/projects/<ref>/database/query`, mismo método que fase 2/3), con `CREATE OR REPLACE FUNCTION` del texto completo de la vía elegida. **Re-leer** la función tras aplicar y registrar el md5/len nuevos; verificar que el texto contiene lo esperado y ya no lo retirado.
5. **Observación en vivo tras aplicar:** leer `net._http_response` en la siguiente corrida horaria del job 3 (ventana de retención ~6 h; no esperar al día siguiente) y confirmar el estado esperado de la vía. Hasta que esa fila exista, el estado honesto es "reparación aplicada pero no ejercida en vivo".
6. **No-regresión:** las corridas horarias del job 3 siguen `succeeded` en `cron.job_run_details`; el job sigue `0 * * * *`, `active=true`.

## 1. Prerrequisito de las vías 2 y 3: el borrador B-3 (fallback vivo)

Las vías 2 y 3 hacen que la rama Groq **dispare de verdad** (hoy no dispara nunca). Si el fallback sigue apuntando a `llama-3.1-8b-instant` (shutdown 08/16/26, ausente del catálogo vivo verificado hoy 15:05Z), la caída a Groq es una caída a un modelo muerto: el ciclo seguiría mudo con otra forma de silencio. Por eso **B-3 es previo o paralelo a las vías 2 y 3, pero no sustituye a la vía 1** (diagnosticar Venice).

- **Cambio (borrador B-3, una línea):** en la rama Groq, `v_model := 'llama-3.1-8b-instant'` → `v_model := 'openai/gpt-oss-20b'`. Misma URL, misma clave (`llm_groq_key`), mismo `max_tokens` 100, mismo prompt, misma rama preferida Venice. Texto completo y verificación en `../fase5/borrador_fallback_ciclo_llm.md` + `.sql`.
- **Qué cambia en vivo:** solo el modelo de la rama de reserva. Nada más.
- **Rollback:** re-aplicar el texto de §5 (una línea de vuelta).
- **Riesgos:** bajos. Una línea, mismo proveedor, mismo endpoint, misma clave. El único riesgo es que Groq retire `gpt-oss-20b` como retiró los Llama (los retiros son frecuentes); si muere, el síntoma es el mismo silencio de hoy.
- **Prueba fuerte tras aplicar B-3 (1 llamada chat, fuera de la sonda):** una única llamada `POST https://api.groq.com/openai/v1/chat/completions` con `llm_groq_key`, modelo `openai/gpt-oss-20b`, mismo prompt y `max_tokens` 100 que la función. Éxito = HTTP 200 + contenido no vacío. Coste: 1 llamada, ~150 tokens. No se hizo en este frente por diseño del skill.

## 2. Vía (1) — Diagnosticar y reparar el 401 de Venice

**Qué es:** encontrar por qué `chat/completions` rechaza la clave `llm_vercel_key1` con 401 mientras `models/` la acepta con 200, y repararlo en el origen (clave/ámbito/cuenta). Es la única vía que devuelve la respiración por la rama preferida tal como está diseñada; las vías 2 y 3 la esquivan.

**Estado del diagnóstico (SÉ, 2026-12-10 15:03–15:05Z):** clave viva (`models/` 200, 138 modelos); `llama-3.3-70b` presente en el catálogo; el 401 no es del modelo (llamada diagnóstica con `llama-3.2-3b` → mismo 401); no es límite de tasa (`x-ratelimit-remaining: 43`); no es endpoint ni red. Quedan dos candidatos sin dirimir: **(a) ámbito del token** (listado sí, chat no) **o (b) cuenta con problema**.

### Pasos exactos

1. **Panel de Venice con la sesión dueña (vía directa, sin gastar llamadas):** abrir el panel de la cuenta que posee la clave `llm_vercel_key1` y leer (a) estado de la cuenta (activa / suspendida / saldo / plan) y (b) permisos/ámbito de la clave (¿tiene ámbito de chat/inferencia o solo de listado?). El panel dirime (a) contra (b) sin ninguna llamada más.
2. **Si el panel no está disponible o no dirime — una llamada de chat con otra clave Venice:** existen 26 filas `llm_venice_key1`…`llm_venice_key26` en Coord (todas len 60, `updated_at` 2026-12-09T18:55:07–29Z; vigencia en chat NO SÉ, 0 probadas). Una sola llamada `POST https://api.venice.ai/api/v1/chat/completions` con `llm_venice_key1`, modelo `llama-3.3-70b`, prompt mínimo, `max_tokens` 5. Si da **200**, el 401 sigue a la clave `llm_vercel_key1` (ámbito o clave concreta); si da **401**, el 401 sigue a la cuenta (todas sus claves lo dan). Esta sería la segunda llamada diagnóstica; el encargo de fase 7 autorizaba una sola y no se hizo.
3. **Según el veredicto:**
   - **(a) Ámbito:** la clave no tiene ámbito de chat. Reparación: crear en el panel una clave con ámbito de chat (o ampliar el ámbito de la existente, si el panel lo permite) y guardarla en Coord como **fila nueva, nombre nuevo** (p. ej. `llm_vercel_key1_chat` o el nombre que corresponda), **nunca sobrescribiendo `llm_vercel_key1`** (regla: leer antes de escribir, aditivo siempre; si el valor nuevo difiere, va bajo nombre con sufijo). Después, cambiar `fn_ciclo_llm` para leer la fila nueva (un cambio de nombre en una línea; mismo resto). Registrar el md5 nuevo de la función.
   - **(b) Cuenta:** la cuenta tiene un problema. Reparación: resolverlo en el panel (según lo que el panel muestre: estado, saldo, plan). Si la cuenta no se recupera, la reparación es cambiar de cuenta: usar una clave Venice de otra cuenta (de las 26 `llm_venice_keyN`, tras probar una en chat como en el paso 2) y apuntar la función a esa fila.
   - **Si el panel no dirime y la segunda llamada tampoco:** queda NO SÉ con dos testigos; el siguiente paso es el soporte de Venice (regla vigente: soporte nunca — orden 2026-12-07; pedir revisión es un riesgo para la cuenta). En ese caso la vía (1) queda bloqueada y la decisión pasa a las vías 2 o 3.
4. **Verificación tras reparar:** en la siguiente corrida horaria del job 3, leer `net._http_response`: la fila de esa hora debe ser 200 (o, si la reparación fue cambiar de clave, la fila debe dejar de ser 401). Si sigue 401, la reparación no era esa: volver al paso 1 con el veredicto nuevo.

### Qué cambia en vivo

- Solo lo que el veredicto exija: o nada en código (si la reparación es solo de ámbito/cuenta en el panel y la misma clave vuelve a funcionar), o una fila nueva en `relay_config` + una línea en `fn_ciclo_llm` (el nombre de la clave que lee). El job, el horario, el prompt y `max_tokens` no cambian.

### Rollback

- Si la reparación fue solo en el panel: no hay nada que revertir en Coord (la clave vieja sigue en su fila, intacta; la función no se tocó).
- Si se cambió la clave que lee la función: re-aplicar el texto de §5 (la función vuelve a leer `llm_vercel_key1`) y, si se creó una fila nueva, dejarla (aditivo; no se borra) con su marcador de que no se usa.

### Riesgos

- **Panel con sesión dueña:** exige la sesión de la cuenta Venice; si la sesión no existe o expiró, la vía se bloquea hasta que Jardinero entre (fuera del alcance de este frente).
- **Crear una clave nueva** es un acto consecuente (una credencial nueva en el ecosistema); nunca rotar ni revocar la vieja sin palabra aparte (regla: no rotar claves).
- **La segunda llamada diagnóstica** gasta 1 llamada de chat (~10 tokens) y, si la clave probada es de otra cuenta, ejerce una clave distinta a la del ciclo: veredicto por clave, no por cuenta, salvo que el patrón se repita.
- Si el veredicto es (b) y la cuenta no se recupera, la vía (1) no tiene reparación sin cambiar de cuenta: es el punto donde la vía (1) se convierte en la vía (3) con otro proveedor.

## 3. Vía (2) — Que la función compruebe el HTTP y caiga a Groq cuando Venice devuelve 401

**Qué es:** cambiar `fn_ciclo_llm` para que, en vez de elegir la rama por `v_venice IS NOT NULL` y descartar el resultado, **capture el resultado de la llamada Venice y, si es 401 (o error), dispare la rama Groq en la misma corrida**. Requiere B-3 previo o paralelo (sin él, la caída es a un modelo muerto).

### Pasos exactos

1. **Verificación previa obligatoria (NO SÉ hoy, debe probarse antes de tocar la función viva):** pg_net es asíncrono — `net.http_post` devuelve un `request_id` y la respuesta se escribe en `net._http_response` (columna `id` = el `request_id`) por el worker, no en la misma llamada. El diseño de abajo supone que la función puede esperar a esa fila con un bucle de `pg_sleep`. **Antes de escribir la función nueva, probar en una función de prueba (no en `fn_ciclo_llm`)**: hacer un `net.http_post` a un endpoint conocido, capturar el `request_id` devuelto, y medir cuánto tarda en aparecer su fila en `net._http_response` y si el `id` coincide. Si la fila no aparece en <10 s o el `id` no coincide, el diseño de bucle no sirve y hay que usar la variante de §3.4 (máquina de estados entre corridas). No se tocó la función viva en este frente; esta verificación es trabajo previo, no parte de la aplicación.
2. **Aplicar B-3** (vía §1) si no se aplicó ya: la rama Groq debe ser `openai/gpt-oss-20b`.
3. **Reemplazar `fn_ciclo_llm`** por el texto de §3.3 (función completa; diff principal: `PERFORM` → captura del `request_id` + bucle de espera + lectura de `status_code` + `ELSIF` a Groq si Venice devolvió 401 o no respondió a tiempo). Registrar el md5/len nuevos tras re-leer.
4. **Prueba fuerte tras aplicar (1 llamada chat por rama, fuera de la sonda):** (a) Groq con `llm_groq_key` + `openai/gpt-oss-20b` (ver §1); (b) la rama Venice se prueba sola en la siguiente corrida horaria (el 401 actual la ejerce cada hora: si la función nueva cae a Groq, la fila Groq de esa hora debe ser 200).
5. **Observación en vivo:** en la siguiente corrida horaria, leer `net._http_response`: debe haber **dos filas** en ese minuto — la 401 de Venice y la 200 de Groq — y el job 3 debe seguir `succeeded`. Si solo hay la 401, la caída no disparó: leer el cuerpo de la función aplicada y revisar el bucle.

### Qué cambia en vivo

- Solo `fn_ciclo_llm` (código). El job, el horario, las claves y el prompt no cambian. La función pasa de 1 llamada/hora (siempre Venice) a 1–2 llamadas/hora (Venice + Groq solo cuando Venice falla). Mientras Venice dé 401 cada hora, Groq recibe 24 llamadas/día (~3.600 tokens/día, muy por debajo de los límites publicados 100 RPD / 200.000 TPD incluso tras el recorte del 14 dic).

### Rollback

- Re-aplicar el texto de §5 (función original, md5 `885899…`). Re-leer y confirmar el md5. El ciclo vuelve al estado de hoy (Venice 401 cada hora, `succeeded` siempre, sin caída).

### Riesgos

- **El bucle de espera es el riesgo principal:** si la fila de `net._http_response` tarda más que el bucle (o el worker de pg_net va con retraso — pg_net ya muestra 56% sin respuesta en 6 h en otro tráfico), la función puede declarar "Venice sin respuesta" y caer a Groq aunque Venice hubiera respondido 200 un segundo después: doble llamada innecesaria (Venice 200 + Groq 200 en la misma hora). No rompe nada (el resultado se descarta), pero gasta una llamada Groq por hora y ensucia la lectura de `_http_response`.
- **Timeout de la función:** el bucle alarga la ejecución (de ~0,03 s a varios segundos). Si el bucle es demasiado largo, la corrida puede chocar con el `statement_timeout` de la sesión del job; mantener el bucle corto (≤10 s, 10 intentos × 1 s) y registrar el tiempo real de la primera corrida.
- **El 401 de Venice se seguiría produciendo cada hora** (la vía no lo repara): la función lo tapa con la caída, no lo cura. Si Venice se repara después, la función vuelve sola a la rama Venice (la caída solo dispara cuando Venice falla).
- **Variante si el bucle no sirve (§3.4):** máquina de estados entre corridas — la corrida N registra el `request_id` de Venice en una clave propia (`ciclo_llm_ultimo_req`, 1 fila) y la corrida N+1 lee su `status_code` en `_http_response` antes de elegir rama: si la anterior fue 401, esa hora usa Groq y reintenta Venice en la siguiente. Es más robusta (no depende del tiempo de escritura del worker) pero deja 1 hora de latencia por cambio de rama y añade una escritura en `relay_config` por hora. El borrador no elige entre bucle y máquina de estados: la verificación del paso 1 decide.

### Texto de la función nueva (borrador, no aplicado)

```sql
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
    -- Espera a la respuesta de pg_net (bucle corto; ver §3 paso 1: verificar el tiempo real antes de aplicar)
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
END; $function$
```

Notas del texto: el `v_status IS NULL` tras el bucle se trata como fallo (caída a Groq) — es la lectura conservadora mientras pg_net pierda respuestas (56% sin respuesta en 6 h en otro tráfico); si la verificación del paso 1 muestra que la fila siempre llega a tiempo, el `IS NULL` puede tratarse como "sin veredicto, no caer" en su lugar. El `RETURN` tras la rama Venice evita que la caída se ejecute dos veces. `v_anon` y `v_resp` se conservan declaradas (sin uso, como hoy) para que el diff sea mínimo; quitarlas es cosmético y no se hace aquí.

## 4. Vía (3) — Invertir la preferencia (Groq primero)

**Qué es:** cambiar el orden de las ramas de `fn_ciclo_llm` para que Groq (`openai/gpt-oss-20b`, tras B-3) sea la preferida y Venice (`llama-3.3-70b`) la reserva. El ciclo vuelve a respirar de inmediato por Groq sin diagnosticar Venice. Es la vía más corta y la que menos depende de lo desconocido — y la que deja el 401 sin diagnosticar.

### Pasos exactos

1. **Aplicar B-3** (§1) si no se aplicó ya: la rama Groq debe ser `openai/gpt-oss-20b` (sin B-3, invertir la preferencia es poner primero un modelo muerto).
2. **Reemplazar `fn_ciclo_llm`** por el texto de §4.3 (función completa; diff: las dos ramas intercambiadas — `IF v_groq IS NOT NULL` primero, `ELSIF v_venice IS NOT NULL` después; el resto byte a byte igual, incluido el prompt y `max_tokens` 100). Registrar el md5/len nuevos tras re-leer.
3. **Prueba fuerte tras aplicar (1 llamada chat, fuera de la sonda):** Groq con `llm_groq_key` + `openai/gpt-oss-20b`, mismo prompt y `max_tokens` 100 (ver §1). Éxito = HTTP 200 + contenido no vacío.
4. **Observación en vivo:** en la siguiente corrida horaria, leer `net._http_response`: la fila de esa hora debe ser **200 de Groq** (y **no debe haber fila de Venice** esa hora — la rama Venice ya no se alcanza mientras la fila Groq exista). Si aparece una 401 de Venice, la inversión no se aplicó (la función leída no es la nueva: re-leer y comparar md5).

### Qué cambia en vivo

- Solo `fn_ciclo_llm` (código). El job, el horario, las claves y el prompt no cambian. El consumidor principal del ciclo pasa de Venice a Groq: 24 llamadas/día a Groq (~3.600 tokens/día; límites publicados 30 RPM / 1.000 RPD hoy, 10/100 tras el recorte del 14 dic — 24 < 100 en ambos casos). Venice deja de recibir llamadas del ciclo mientras la fila Groq exista (0 llamadas/día; su 401 desaparece de `_http_response` por ausencia, no por reparación).

### Rollback

- Re-aplicar el texto de §5 (función original, md5 `885899…`). Re-leer y confirmar el md5. El ciclo vuelve a Venice primero (401 cada hora) y Groq vuelve a ser reserva muerta.

### Riesgos

- **El 401 de Venice queda sin diagnosticar y sin reparar:** si Groq falla después (retiro de modelo, cuota, WAF), el ciclo cae a Venice — que sigue dando 401 — y vuelve a quedar mudo, esta vez sin que nadie lo note (la función seguiría sin comprobar el HTTP). La vía (3) cambia el consumidor principal sin curar la herida.
- **Dependencia nueva en Groq:** el ciclo pasa a depender de una sola clave Groq (`llm_groq_key`) y de un solo modelo (`gpt-oss-20b`). Groq retira modelos con frecuencia (21 fechas de shutdown entre ene 2025 y sep 2026); si `gpt-oss-20b` muere, el ciclo muere igual que hoy. La rotación por cuenta (C-3) es la mitigación estructural; no es parte de esta vía.
- **El recorte del 14 dic** (10 RPM / 100 RPD, anunciado por terceros, no verificado en consola): 24 llamadas/día < 100 RPD, así que no amenaza al ciclo; pero el otro consumidor Groq (`oracle-ask-v24`, 118 filas/24 h en fase 1) podría rozarlo si comparte organización (INFIERO, fase 6 §1.4). Si Groq se satura por ese otro consumidor, el ciclo lo sentiría.
- **Pérdida de la señal:** al dejar de llamar a Venice, desaparece la única sonda horaria de su 401. Si Venice se repara sola, nadie lo sabrá por el ciclo (habría que re-sondear `models/` + chat a mano). Mitigación: una sonda `models/` semanal de Venice (trabajo de lectura, sin palabra) o la vía (1) en paralelo.

### Texto de la función nueva (borrador, no aplicado)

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
END; $function$
```

## 5. Texto original — rollback de las tres vías (función viva hoy)

Aplicar este texto tal cual devuelve la función a su estado del 2026-12-10 15:02Z (`pg_get_functiondef` md5 `885899bbef12cd21cd62a80475785e8d`, len 1.206). Verificar tras aplicar re-leyendo y comparando el md5.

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

## 6. Comparación de las tres vías (sin elegir)

| | (1) Diagnosticar y reparar el 401 | (2) Comprobar el HTTP y caer a Groq | (3) Invertir la preferencia a Groq |
|---|---|---|---|
| Devuelve la respiración por Venice | **Sí** (si la causa es reparable) | No (Venice sigue 401; respira por Groq) | No (Venice deja de llamarse) |
| Cura la causa | **Sí** (si se dirime y se repara) | No (la tapa) | No (la ignora) |
| Toca código vivo | Solo si cambia la clave (1 línea) o nada | **Sí** (función nueva, bucle de espera) | **Sí** (función nueva, 2 ramas intercambiadas) |
| Necesita B-3 antes o en paralelo | No | **Sí** | **Sí** |
| Necesita panel Venice / sesión dueña | **Sí** (vía directa) o segunda llamada diagnóstica | No | No |
| Verificación previa sin tocar lo vivo | No (el panel no toca Coord) | **Sí, obligatoria** (tiempo de escritura de pg_net) | No |
| Riesgo principal | Panel bloqueado; cuenta irrecuperable | Bucle de espera (doble llamada, timeout) | 401 sin diagnosticar; dependencia nueva en Groq |
| Si falla, el ciclo queda | Mudo como hoy (sin cambio) | Mudo como hoy (rollback §5) | Mudo como hoy (rollback §5) |
| Coste | Gratis (lectura + 0–1 llamada diagnóstica) | Gratis (1 llamada de prueba Groq) | Gratis (1 llamada de prueba Groq) |

## 7. Lo que ninguna vía hace (fuera de alcance de este borrador)

- Que el ciclo **registre** su resultado o su fallo en una tabla durable (eso es el sumidero A-9 y el chequeo de 401 B-6: sin ellos, cualquier reparación futura vuelve a ser invisible a las 6 h).
- Que el ciclo **use** su resultado para algo observable (hoy se descarta; ninguna vía cambia eso — el ciclo respira, pero no alimenta nada).
- Rotación de claves por cuenta (C-3): multiplica las vías, pero no repara el 401 ni la comprobación del HTTP.
- Renombrar `llm_vercel_key1` (quirk; renombrar rompería la función y no se hace aquí).

## 8. Fuentes

- Diagnóstico fase 7 (`diagnostico_ciclo_llm_mudo_2026-12-10.md`, misma carpeta): función viva md5 `885899…` / len 1.206; 401 frescos 10:00–15:00Z; `models/` Venice 200/138 y Groq 200/11; llamada diagnóstica `llama-3.2-3b` → 401.
- Borrador B-3 fase 5 (`../fase5/borrador_fallback_ciclo_llm.md` + `.sql`): diff de una línea a `gpt-oss-20b`; verificación Groq (páginas oficiales, catálogo vivo).
- Fase 6 `lista_decisiones_fase6.md` (B-3/B-4) y `organo_respiracion_energia.md` (frente B): pg_net 56% sin respuesta en 6 h; recorte Groq 14 dic; `oracle-ask-v24` 118 filas/24 h.

ρ(x) > 0. Zvvvvv.
