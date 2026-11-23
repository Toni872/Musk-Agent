# Lead profile (ficha del lead) + CAL limit

- Objective: fill a persisted lead profile and cap the qualification questions.
- Branch: none (working tree). Delivery: ask-on-risk. Test runner: `uv run pytest`.
- Docs: `docs/producto/adaptacion-guion-rag.md`, `Agente_Escuela_Musk_Guion_RAG.md`.

## Specs

- S1 — Ficha del lead persistida con: estado emocional (positivo/neutro/negativo),
  objetivo (CAL-01), nivel (CAL-02), disponibilidad (CAL-03), plazo (CAL-04),
  decisor (CAL-05), nombre (con consentimiento) y marca "no contactar".
  Fuente: "Ficha del lead que el agente rellena · Campo / Origen / Uso · Estado
  emocional de entrada (positivo, neutro, negativo) — Respuesta a la apertura —
  Elegir rama y tono · Objetivo en sus propias palabras — CAL-01 — Reutilizarlo en
  la presentación y el cierre · Nivel, disponibilidad, plazo, decisor — CAL-02 a
  CAL-05 — Elegir qué chunks de datos recuperar · Nombre y contacto (con
  consentimiento) — Cierre o derivación — Entrega al equipo humano · Marca "no
  contactar" — RAM-06 — Bloquear nuevos mensajes".
- S2 — RAM-06 ("no me interesa", "no me escribas") marca "no contactar" y bloquea
  nuevos mensajes de ese lead.
- S3 — CAL: máximo 2 a 4 preguntas, una por mensaje, siempre precedidas de una
  línea que reconoce la respuesta anterior.
  Fuente: "4 · Preguntas de calificación CAL · Máximo 2 a 4 preguntas, una por
  mensaje, siempre precedidas de una línea que reconoce la respuesta anterior."
- S4 — CAL-01..05 mapean a campos de la ficha: CAL-01→objetivo, CAL-02→nivel,
  CAL-03→disponibilidad, CAL-04→plazo, CAL-05→decisor.
- S5 — La ficha y el estado CAL se serializan/deserializan (sobreviven a reload).
- S6 — La ficha se expone en `/session/state` (API) y en el informe PDF (operador).

Non-goals: selección de chunks por ficha (RAG estructural, fuera de alcance);
captura de nombre por texto libre (solo patrón "me llamo/soy/mi nombre es");
nombre/contacto siguen con el aviso de finalidad ya aprobado.

## Tasks

- [x] T1 — `LeadProfile` + serialización/deserialización + `qualification_answers`.
- [x] T2 — Máquina CAL: tope 2–4, una por mensaje, captura y mapeo a ficha.
- [x] T3 — Estado emocional (apertura), marca "no contactar" (RAM-06), captura de nombre.
- [x] T4 — Modelos/API: `LeadProfileOut` y `profile` en `SessionStateOut`.
- [x] T5 — PDF: sección de ficha + reenvío desde `app.js`.
- [x] T6 — Tests (RED→GREEN) y gate completo.

## Log

- L1 — Verbatim: "si" (continuar: implementar la ficha del lead y el límite CAL).
- L2 — Verbatim: "has creado una iamgen nueva en docker ... ya la he borrado yo,
  continua, me confirmas que esto esta perfectamente implementado? 3 · Árbol de
  conversación RAM ... 4 · Preguntas de calificación CAL ... Ficha del lead que el
  agente rellena ..."
- L3 — Verificación: `uv run pytest -q` 297 passed; `ruff` y `mypy` limpios;
  `pilot_gate` OK; `eval` kb recall 0.96 / 0 falsos positivos / 0 guard (bloqueos de
  ablación preexistentes, sin regresión). Sin commit (pendiente de instrucción).
