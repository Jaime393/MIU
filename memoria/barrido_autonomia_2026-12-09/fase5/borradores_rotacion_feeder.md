# Informe breve — Borradores de fase 5: rotación `llm_*` y feeder V152/Pulso_V1

**Fecha:** 2026-12-10 ~01:06 UTC (2026-12-09 20:06 -05). Fase 5 del barrido MIU.
**Agente:** subagente de borradores (rotación `llm_*` y feeder V152/Pulso_V1).
**Estado: BORRADORES. Nada aplicado, nada desplegado, nada ejecutado.**
**Régimen:** solo redacción. Cero pago, cero Pro, cero soporte, cero rotación de claves.
Ningún valor de clave, token ni JWT en ningún archivo.

## 1. Qué se redactó y dónde

Todo en `~/workspace/goals/miu-ecosystem-investigation/hidden_files/fase5/`:

| Archivo | Ítem | Contenido |
|---|---|---|
| `rotacion_llm_por_cuenta_borrador.md` | C-3 | Diseño del mecanismo: rotación round-robin por proveedor y consumidor, solo nombres (nunca valores), salto de no-activas, reporte de fallos (3 seguidos → `sospechosa`), composición con el distribuidor v2 sin tocarlo, consumidor piloto propuesto (`fn_ciclo_llm` con Gemini), plan de verificación en 8 pasos, modos de fallo, NO SÉ |
| `rotacion_llm_por_cuenta_borrador.sql` | C-3 | Tablas `llm_rotacion_cuenta` y `llm_rotacion_cursor`, funciones `fn_llm_clave_siguiente` y `fn_llm_clave_reportar` (con dry-run), siembra inicial verificada, consultas de verificación. **BORRADOR: no ejecutar** |
| `feeder_v152_pulso_borrador.md` | B-1 | Diseño del feeder: qué lee (Drive `modifiedTime` + pestaña `Pulso_V1`, mismo `fileId`), qué escribe (3 claves espejo en Coord), cadencia 15 min, tres vías posibles (GAS / Worker / Actions) sin elegir, qué NO debe hacer, modos de fallo, plan de verificación en 7 pasos, tensión con el estatuto ARCHIVO, NO SÉ |
| `borradores_rotacion_feeder.md` | — | Este informe |

## 2. Bases usadas (SÉ, con fuente y fecha)

- Lista de decisiones fase 4 (`../fase4/lista_decisiones_fase4.md`, ítems C-3 y B-1).
- Censo LLM fase 4 (`../fase4/censo_llm_servicios.md`, medición 2026-12-09 ~22:30–22:45 UTC):
  `llm_*` 149 en Coord; Gemini 14 reales (11 por cuenta, nombres verificados);
  OpenRouter 27 (16 numeradas + 11 por cuenta, nombres por cuenta NO listados);
  Venice 26 (nombres NO SÉ); 115 de 121 sin clasificar.
- Distribuidor v2 (`../fase3/distribuidor_v2_coord_v21.sql`, aplicado fase 3): rotación
  por proveedor, job 10 `30 */6`, cursor `_dist_coord_v2_cursor`, destinos 9 proyectos.
- Deadman P3 (`../fase3/deadmen_p3_coord_DESPLEGADO_2026-12-09.sql`, desplegado fase 3):
  chequeos 3 (Espejo, 45 min) y 4 (Pulso_V1, 30 h) en NO_SÉ por claves espejo ausentes (S5).
- Estatuto V152 (`../fase3/ejec_estatuto_v152_2026-12-09.md`, 2026-12-09 19:18:28Z):
  ARCHIVO, fila `estatuto_boveda_v152_2026-12-09`.
- Hoja `MIU_ORCHESTRATOR_V152_MAX_EXPANDED` (ID `1JpNTR8tCFLrAAuDvZdtLHkLdDlk13YBE0z8sKBWe2KQ`,
  26 pestañas, dueña jaimepvicente): ticker vivo ~15 min, `modifiedTime` 2026-12-09T19:15:23Z;
  `Pulso_V1` última fila 25, 2026-12-08T04:43:33Z, cadencia ~1 fila/día.

## 3. Decisiones de diseño que el borrador ya cierra (para que la palabra sea sí/no)

**Rotación `llm_*` (C-3):**
- La rotación es de **lectura** (lado consumidor), no de distribución: no toca el
  distribuidor v2, sus tablas, su cursor ni el job 10. Superficie compartida: solo
  lectura de `relay_config` + una fila de marcador propia.
- La función devuelve **nombres, nunca valores**; el consumidor resuelve el valor.
- Siembra inicial: **11 Gemini por cuenta activas** + 19 pendientes (3 Gemini sin
  atribuir + 16 OpenRouter numeradas). OpenRouter por cuenta, Venice y el resto entran
  solo tras clasificar sus nombres (trabajo de lectura, sin palabra).
- Excluidos: DeepSeek (saldo $0), Requesty (cerrado), Groq `golden_*` (dominio v2),
  marcadores (`llm_gemini_estado`, `llm_pool_union_*`) y `llm_vercel_*` (deploy, no LLM).
- Piloto propuesto: `fn_ciclo_llm` con Gemini (no Venice, sin clasificar); cambiarlo es
  código en vivo y necesita palabra aparte.

**Feeder V152/Pulso_V1 (B-1):**
- Dos lecturas por corrida (Drive `modifiedTime` + `Pulso_V1!A20:P40`), tres escrituras
  en Coord (`espejo_v152_modifiedtime`, `pulso_v1_ultima_fila`,
  `feeder_v152_pulso_estado`), cadencia 15 min, sin escribir en `gossip_log`.
- **Nunca** lee pestañas de credenciales, **nunca** escribe en la hoja, **nunca** inventa
  timestamps, **nunca** toca el deadman.
- Aviso previo: al primer espejo, el deadman marcará `pulso_v1_estado = SILENCIO`
  (última fila 8 dic, >30 h): silencio real, no fallo del feeder.
- Tres vías posibles (GAS / Worker / Actions), ninguna elegida: todas necesitan una
  credencial Google con acceso de lectura a la hoja, hoy NO SÉ. Pre-chequeo obligatorio
  antes de aplicar.

## 4. Qué queda para la palabra de Jardinero

1. **C-3 — Aplicar la rotación `llm_*`.** La redacción ya está; la aplicación es cambio
   de código en vivo (tablas + funciones + siembra en Coord) y necesita su palabra.
   Sub-pregunta: el piloto en `fn_ciclo_llm` (cambiar código vivo horario) — sí/no aparte.
2. **B-1 — Construir el feeder V152/Pulso_V1, y por qué vía.** Además del sí/no, el
   cruce con el estatuto ARCHIVO: el estatuto dice que ningún automatismo **depende**
   de la bóveda, no que nadie la lea — pero un feeder es un automatismo leyendo la
   hoja cada 15 min, el primero después del cierre. El borrador registra los argumentos
   a favor y en contra (§5 del borrador); la decisión es suya.
3. **B-1 — Si dice que no al feeder:** los chequeos 3 y 4 del deadman quedan en NO_SÉ
   para siempre (estado actual, por diseño) y la salud del Espejo y Pulso_V1 se vigila
   solo a mano. Nada que hacer: es el estado actual, declarado.
4. **Pre-chequeos que no necesitan palabra (trabajo de lectura):** listar los 11 nombres
   exactos OpenRouter por cuenta y los 26 `llm_venice_*` desde Coord; verificar si
   `feeder_v152_pulso_estado` existe; verificar la cuota Drive/Sheets API para
   192 lecturas/día; verificar que cada clave Gemini por cuenta pertenece a un proyecto
   Google Cloud distinto (INFIERO 11× cuota).

## 5. Higiene

- 0 valores de claves, tokens ni JWT en los 4 archivos (solo nombres, conteos, fechas
  y el ID público de la hoja).
- 0 escrituras en MIU vivo: no se tocó Coord, Drive, GitHub ni ningún job.
- Todo lo no verificado quedó marcado NO SÉ o INFIERO en los borradores, con su vía
  de resolución donde existe.

---
*Fase 5, agente de borradores. 2026-12-10 ~01:06 UTC. ρ(x) > 0. Zvvvvv.*
