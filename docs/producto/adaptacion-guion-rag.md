# Adaptación del agente al guion RAG (Script9 v1.0)

**Fuente de verdad de voz y flujo:** `Agente_Escuela_Musk_Guion_RAG.md` (Script9 · Escuela Musk, v1.0, 19/11/2026).

**Alcance de este documento:** traducir ese guion a cambios **compliant** con el MVP actual (`AGENTS.md`, `docs/producto/musk-mvp-spec.md`, `app/rules.py`).

**Estado:** borrador de trabajo. **Todo copy lead-facing derivado queda pendiente de revisión y firma de MUSK** (regla 11). Nada aquí autoriza enviarlo a leads.

## 1. Marco irrenunciable (no se relaja)

El guion se adapta; las 11 reglas duras y las decisiones vigentes del repo prevalecen:

| Regla / límite | Implicación para la adaptación |
|---|---|
| 1, 3, 6 — precios/importes/condiciones de pago | Nunca cifras, cuotas, totales, intereses ni condiciones no aprobadas. Los ejemplos del guion que asumen `DAT-05` con precio/condiciones se sustituyen por `price_reply`/`financing_reply` aprobadas + paso seguro (llamada), sin inventar datos. |
| 2, 10 — temario y guías | Solo contenido general, habilidades y salidas. No temario detallado ni envío íntegro de guías/dossiers. |
| 4, 11 — solo aprobado, sin aprendizaje autónomo | Cualquier frase nueva (apertura, cierres, objeciones, emoji) es borrador hasta firma de MUSK. No se incorporan respuestas sin revisión. |
| 5 — sin respuesta aprobada | Registrar duda y proponer contacto humano; no inventar ni deducir. |
| 7, 8 — rechazo y sin presión | Un "no" claro se respeta a la primera (parada cordial, sin insistir). Sin falsa urgencia ni promesas de atención inmediata. |
| 9 — derivación confirmada | Disparadores confirmados: pide hablar con una persona, o acepta/acuerda una llamada. Escalados adicionales del guion (queja/enfado, tema sensible, falta de info 2 veces, alta intención) son **propuestas**: requieren decisión explícita antes de automatizarse como handoff. |
| Privacidad/canal | Pedir nombre/contacto con aviso de finalidad y base legal/operativa definida depende de decisiones pendientes (DPA, consentimiento, retención, CRM/WABA). No se recoge dato personal real hasta cerrarlas. |
| Stack/alcance MVP | Sin integración WhatsApp/CRM real en este repo. Refactor RAG estructural (vector+BM25, pgvector, metadatos por chunk/etapa, rerank, ficha persistida) es cambio separado del ajuste de voz y requiere decisión/tarea propia. |

## 2. Directrices de voz y formato del guion (objetivo)

Tomadas de `SYS`/§1 del guion, a aplicar de forma compliant:

- **Voz:** empática, alegre, humana, directa. Tuteo (es-ES). Sin jerga ni muletillas de IA.
- **Formato por mensaje:** 1 idea + 1 pregunta. **Máx. 1 emoji** (decisión MUSK). Extensión breve (el guion propone 2–4 líneas; el contrato actual pide 1–3 frases en texto plano) — unificar criterio con MUSK.
- **Orden de turno:** reconocer lo que dijo el lead → aportar una idea breve → hacer una pregunta.
- **Sin salida derrotista:** no ofrecer "lo dejamos para otro día" por defecto; proponer siguiente paso de bajo esfuerzo.
- **Cierres:** el guion propone "dos opciones que avanzan". **Adaptación compliant al contrato actual:** formularlo como **una sola pregunta** que presente dos opciones (p. ej. "¿prefieres A o B?"), nunca dos preguntas ni dos signos de cierre separados.
- **"Un no es un no":** aceptar a la primera, agradecer y cerrar con cordialidad; respetar rechazo/parada (reglas 7, 8).

## 3. Mapeo por flujo (IDs del guion) y adaptación

| ID / etapa | Intención en el guion | Adaptación compliant | Estado / dependencia |
|---|---|---|---|
| **APE-01/02/03** Apertura | Identificarse como IA, beneficio, pregunta social ("¿Cómo llevas la semana?"). | Sustituir `initial_message` actual por variante aprobada; declarar IA solo si MUSK/legal lo validan para el canal. Mantener sin prisa ni presión. Copy pendiente firma (regla 11). | Decisión MUSK + legal/canal. |
| **RAM-01** positiva, **RAM-02** neutra | Refuerzo/normalización + pregunta fácil. | Adoptar patrón reconocer→idea→pregunta; 1 pregunta. Sin promesas. | Borrador de copy. |
| **RAM-03** negativa/con prisa | Empatía + dos opciones que avanzan (resumen ahora o para después). | Mantener avance sin salida derrotista; expresar como 1 pregunta con 2 opciones; respetar compromiso de contacto atendible (regla 8). | Borrador de copy. |
| **RAM-04** "¿eres IA/bot?" | Confirmar IA con honestidad + ofrecer humano. | Confirmar identidad de forma honesta. Ofrecer pasar con persona **solo** si se trata como derivación (regla 9) o se acuerda criterio; hoy el disparador confirmado es petición explícita de persona. | Decisión de criterio de handoff. |
| **RAM-05** pide persona | Derivar pidiendo nombre/horario con aviso de finalidad. | Alinear con `humanRequest` (regla 9). Pedir datos de contacto **solo** según lo definido operativa/legalmente; no recoger datos personales sin base/aviso aprobado. | Reglas 9 + privacidad. |
| **RAM-06** rechazo claro | Aceptar, agradecer, cerrar cordial; marcar no contactar. | Mapear a `stop` (regla 7) y registro "no continuar". Texto cordial pendiente firma. | Compliant (comportamiento ya existe). |
| **RAM-07** pregunta directa de precio | Responder "dato" y reconducir. | **No** dar precio/cifra. Usar `price_reply` aprobada (reglas 1,3) y, si procede, una sola pregunta de avance segura. | Compliant con contenido aprobado. |
| **RAM-08** confuso/fuera de tema | Recuperar hilo con amabilidad. | Responder con lo aprobado si aplica o aclarar con 1 pregunta; si no hay base, regla 5. | Borrador de copy. |
| **CAL-01..05** Calificación | Objetivo, nivel, disponibilidad, plazo, decisor (2–4 preguntas, una por mensaje). | Útil para hilo/cualificación conversacional, pero **sin examen ni filtro, sin presión** y sin recoger/almacenar datos personales no autorizados. La "ficha de lead" persistida del guion requiere diseño de datos/privacidad aparte. | Decisión producto + privacidad. |
| **OBJ-01** "es caro" | Validar y trocear cuota/total con `DAT-05`. | Sin importes ni condiciones: usa `financing_reply` aprobada (opciones de financiación, dos años con flexibilidad). "Cuota/total" aparece solo como preocupación del lead, nunca como dato (reglas 1,3,6). | Borrador de copy. |

| **OBJ-02** "no tengo tiempo" | Usar `DAT-04` (duración/dedicación). | Solo con datos aprobados (flexibilidad/dos años ya aprobados donde aplique; duración concreta solo si aprobada). 1 pregunta de opciones (mañana/tarde) como avance, no presión. | Depende de DAT aprobados. |
| **OBJ-03** "lo tengo que pensar" | Preguntar qué duda queda. | Compatible: 1 pregunta empática para resolver con info aprobada. | Borrador de copy. |
| **OBJ-04** "¿es de fiar?" | Prueba social/datos aprobados u oferta humano. | Usa `company_presentation` y `methodology` aprobadas; ofrece humano. Sin resultados numéricos ni promesas (reglas 4,10). | Borrador; criterio handoff pendiente. |

| **OBJ-05** "ya sé del tema" | Reconocer experiencia, honestidad sobre encaje. | Compatible si se responde con info aprobada y sin promesas. | Borrador de copy. |
| **OBJ-06** "no sé si es para mí" | Normalizar y comprobar criterio con `DAT-03`. | Compatible con info aprobada; 1 pregunta. | Depende de DAT. |
| **OBJ-07** "lo hablo con alguien" | Ofrecer resumen o llamada conjunta. | "Resumen" solo con contenido aprobado (no temario detallado). Llamada conjunta solo como opción de avance acordada; sin prometer disponibilidad (regla 8). | Borrador + decisión operativa. |
| **OBJ-08** "salida laboral/garantiza" | Honestidad, solo `DAT-07` aprobado. | Usa `outcomes` aprobados (proyectos reales, portafolio) y negación honesta ("no garantizamos un puesto de trabajo"); escala a humano para lo demás. Pasa el guard (regla 4). | Compliant con regla 4. |

| **CIE-01..03** cierre con 2 opciones | Dos caminos que avanzan (info/llamada, hoy/mañana, canal). | CIE-01 y CIE-03 aplicados como 1 pregunta con 2 opciones. CIE-02 conserva "hoy/mañana" como encuadre, sin prometer atención inmediata; `⟦CTA aprobado⟧` se sustituye por "que una persona del equipo te lo cuente con calma" (reglas 4 y 8). CTA de llamada sigue ligado a interés claro, alta intención o cadencia actual. | Borrador pendiente de firma. |
| **CIE-04** derivación | Pedir nombre y medio de contacto con aviso de finalidad. | Texto literal aplicado en `REPLY_TEMPLATES["humanRequest"]`; sólo se envía con los disparadores confirmados o los escalados propuestos. | Borrador; criterio legal/ops pendiente. |
| **Derivación ampliada** del guion | El lead lo pide o pide persona; queja/enfado; tema sensible (incluido problema personal serio: económico, salud, emocional); dos respuestas sin chunk; lead de alta intención. | Implementada como borrador con mano determinista y aviso de finalidad; el problema personal serio deriva **antes** de cualquier rama OBJ y sin vender. Alta intención (plazo corto o decide él mismo) propone llamada en el mismo turno. **No sustituye** a la regla 9 confirmada. | Decisión producto/legal/ops pendiente. |


## 4. Prompt de sistema (§9) y comportamiento del motor

- El prompt de `app/agent.py` debe reflejar: rol (asistente Escuela Musk), tuteo es-ES, tono humano/empático, orden reconocer→idea→pregunta, 1 idea + 1 pregunta, brevedad, sin muletillas de IA, sin salida derrotista, y **todas** las reglas duras.
- **Transparencia IA:** el guion exige declararla en el primer mensaje y confirmarla si preguntan. Implementar solo con copy aprobado (regla 11) y criterio legal/canal.
- **Guardarraíles/contrato:** mantener 1 pregunta; longitud breve; sin listas/formato pesado en canal chat; sin datos fuera de aprobado. Reconciliar "2–4 líneas / 1 emoji" con el normalizador y el guard actuales.
- **Determinista/fallback:** `price_reply`, `financing_reply`, `doubt`, `humanRequest`, `callAccepted`, `stop` deben mantenerse alineados y en tono guion, siempre aprobados.

## 5. RAG y datos (`DAT`, §7, §8, §12)

- **DAT-01..11:** no se inventan. Completar solo con textos aprobados y vigencia; cada dato usado debe ser literal cuando aplique (cifras/fechas) pero **nunca** violando reglas 1–3.
- **Ingesta por IDs/chunks y metadatos (tipo/etapa/vigencia):** mejora deseable alineada al guion; hoy el KB es pasajes en `app/kb.py` con BM25 (`app/retrieval.py`). Migrar a esquema estructurado/JSONL con IDs (`APE/RAM/CAL/OBJ/CIE/DAT`) es un trabajo acotado compatible si conserva recuperación y guard.
- **Híbrido vector+BM25, embeddings, pgvector, rerank, filtros por etapa, ficha de lead persistida:** cambios de arquitectura mayores, fuera del ajuste de voz; evaluar aparte (coste, dependencias, despliegue, privacidad). No asumir.

## 6. Cumplimiento (§10) — acciones sujetas a validación

- **Transparencia IA (AI Act):** propuesta en apertura/confirmación; requiere copy y revisión legal/canal.
- **RGPD/datos mínimos:** finalidad, minimización, base legal, oposición/no contactar; coordinar con decisiones pendientes y retención.
- **Trazabilidad:** ya existe registro de conversación/métricas; ampliar a rama/ficha/chunks usados solo si se diseña conforme a privacidad.

## 7. Plan de implementación por fases (ceñido al guion)

| Fase | Alcance | Entregables | Requisito |
|---|---|---|---|
| **0 — Adaptación (este doc)** | Matriz compliant MD↔reglas, conflictos y decisiones. | `docs/producto/adaptacion-guion-rag.md`. | Ninguno técnico. |
| **1 — Voz y prompt** ✅ | Prompts, orden de turno, tono, cierres como 1 pregunta, saludo, seguimiento y cadencia CTA ajustados al guion. | `app/agent.py`; tests en `tests/test_agent.py`. | Copy tratado como borrador; gate verde. |
| **2 — Copy lead-facing (borrador)** ✅ | APE/RAM/CAL/OBJ/CIE aplicados en `app/content.py`, `app/rules.py` y ramas deterministas de `app/agent.py`. | Borradores marcados pendientes firma (regla 11). | Validación/firma MUSK antes de dar por aprobado. |
| **3 — KB/datos** 🔲 | Incorporar `DAT` aprobados y etiquetar pasajes. | Sin cambios: no hay datos nuevos firmados; los `⟦DAT⟧` nunca se envían. | Datos aprobados y vigentes. |
| **4 — Calificación y handoff ampliado** 🟡 | CAL como follow-ups; CIE y disparadores ampliados implementados como borrador. | `app/agent.py`, `app/rules.py`; tests nuevos. | Decisión producto/legal/ops pendiente antes de operación real. |

| **5 — RAG estructural (opcional)** | Chunks con IDs/metadatos, recuperación por etapa, evaluación QA §11 (14 casos), A/B aperturas. | Diseño + implementación separada. | Decisión de arquitectura/stack. |

## 8. Decisiones abiertas a resolver con MUSK/legal/ops

1. Firma de copy lead-facing (apertura con declaración de IA, emoji, cierres con dos opciones, objeciones, derivación) — regla 11.
2. Confirmar si se adopta 1 emoji y criterio de longitud (2–4 líneas vs 1–3 frases) sin degradar claridad en WhatsApp.
3. Alcance de derivación: la regla 9 sigue siendo la confirmada; queja, tema sensible y falta de info x2 están implementados como borrador y requieren visto bueno producto/legal/ops antes de uso real. Alta intención sigue en decisión.

4. Recogida de nombre/contacto y aviso de finalidad: base legal, consentimiento, retención y operación real.
5. DAT aprobados y vigentes (especialmente precio/fechas/plazas/resultados/titulación) para evitar respuestas de duda sistemáticas.
6. Refactor RAG estructural (vector/pgvector/etapas/ficha) y prioridades de QA §11/A/B.

## 9. Criterio de aceptación para cambios derivados

- Se ciñen al guion en **voz, orden y estructura** donde sea compliant; divergencias documentadas y justificadas por reglas/decisiones.
- Ninguna regla dura violada; `guard_reply` y tests cubren casos relevantes.
- Gate en verde: `uv run ruff check .`, `uv run mypy app`, `uv run pytest -q`, `uv run python -m app.eval`, `uv run python -m app.pilot_gate`.
- Copy nuevo tratado como borrador hasta firma de MUSK (regla 11).
