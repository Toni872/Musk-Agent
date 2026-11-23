# Lo que necesita aprobación de Nicolás para el MVP MUSK

Estado a 22 de noviembre de 2026. Ya no quedan huecos `TODO(decisión)` en el
contenido: el perfil único de `app/content.py`, las plantillas de `app/rules.py`
y las ramas de `app/agent.py` están escritos y los usa el simulador, la interfaz
y el bucle de evaluación. Lo que falta es la **firma**. El resumen de octubre
sigue vigente; el §4 añade el copy del guion RAG pendiente de firma.

## 1) Firmar el copy unificado (imprescindible)

Todo el texto de cara al lead vive en `app/content.py` (`APPROVED_CONTENT`), en
las plantillas de `app/rules.py` y en las ramas deterministas de `app/agent.py`,
y está marcado como **copy unificado pendiente de firma de MUSK** (reglas 4 y 11).
Hasta que Nicolás lo firme, el agente no debe atender leads reales.

| Bloque | Qué pedirle |
|---|---|
| Mensaje inicial | Texto literal del primer WhatsApp que retoma el contacto. Corto, en español de España, sin vender. |
| Presentación de Escuela Musk | Cómo quiere que se presente la escuela. |
| Pregunta de cualificación `goal` | La única pregunta de conversación: qué busca el lead, para conducirlo a la llamada. |
| FAQ curada | Las respuestas escritas a mano para las preguntas frecuentes (precio, temario, financiación, modalidad, orientación, etc.). |
| Base de conocimiento (35 pasajes) | Los 35 pasajes de `app/kb.py`, que ahora viajan en el perfil único. |

El agente solo puede emitir lo que está escrito ahí y cada respuesta pasa por el
guardián de salida (`guard_reply`): sin importes, sin condiciones de pago, sin
promesas de empleo ni garantías.

## 2) Un punto concreto que conviene decidir

| Pasaje | Situación | Qué decidir |
|---|---|---|
| `kb-python-contenido` | Enumera tecnologías: Django, Flask, SQL, MongoDB, pandas, NumPy y modelos de lenguaje. | ¿Es contenido general permitido (la regla 2 permite explicar habilidades y salidas) o se considera temario detallado? Si es lo segundo, se sustituye por una descripción genérica sin listado. |

`kb-practicas` ya está corregido: habla de un convenio de colaboración y del
acompañamiento en la búsqueda, sin garantizar prácticas ni empresa.

## 3) Decisiones operativas (checklist de canal real)

Fuera del texto, quedan por confirmar en `docs/operacion/checklist-canal-real.md`:

| Punto | Qué se necesita |
|---|---|
| Cadencia de seguimiento | Cuántos intentos y con qué intervalo se vuelve a contactar si no responde. |
| Regla de parada | Ratificar que «para ya» / «no me escribas más» detiene el seguimiento y lo registra (ya está implementado). |
| Cobertura de Laura | Confirmar que Laura sigue siendo la destinataria de los avisos de handoff para esta muestra. |
| Base legal / privacidad | Aprobar el uso del lote para esta prueba controlada, o indicar qué añadir al mensaje. |
| Canal de WhatsApp | Confirmar si se activa el canal real o se sigue en simulación. |
| Paso a lote real | Cuándo se considera cerrado el checklist como para tocar leads reales. |

## 4) Firma del guion RAG (22 de noviembre de 2026)

**Respuesta corta:** hay un bloque nuevo de copy, aplicado en local y con el gate
en verde, que necesita la firma de Nicolás antes de usarse con leads reales. No
sustituye a las decisiones de §1–§3: las complementa.

### Cómo revisarlo

1. Leer las tablas siguientes: cada fila es un texto literal que el agente puede enviar.
2. Marcar **OK** o indicar la corrección. Los iconos forman parte del texto propuesto.
3. Registrar la firma aquí y en `docs/operacion/checklist-canal-real.md`.

### Apertura, precio y financiación

| ID | Texto propuesto (aplicado en local) |
|---|---|
| APE-01 | ¡Buenas! 😊 Soy el asistente de Escuela Musk y, para que lo sepas desde el principio, soy una IA. Te escribo por la formación: me encantaría ayudarte a ver si es lo que necesitas. ¿Cómo llevas la semana? |
| RAM-07 / `price_reply` | Buena pregunta, voy a lo concreto: ese detalle prefiero confirmártelo bien con una persona del equipo. Sí hay opciones de financiación y puedes completarla en dos años con flexibilidad. ¿Qué te gustaría conseguir con la formación? |
| Financiación (`financing_reply`) | Sí, hay opciones de financiación y puedes completarla en dos años con flexibilidad. |

### RAM — respuesta a la apertura

| ID | Texto propuesto (aplicado en local) |
|---|---|
| RAM-01 | ¡Qué bien, me alegro! 😊 Pues mira, para ver si la formación te encaja de verdad, ¿qué te gustaría conseguir con ella? |
| RAM-02 | Te entiendo, hay semanas así. Te lo pongo fácil: ¿buscas formarte para tu trabajo actual o para cambiar de rumbo? |
| RAM-03 | Vaya, ánimo, y gracias por contestar igualmente 💪 Te lo dejo en una sola pregunta: ¿prefieres que te cuente en dos líneas de qué va o que te mande un resumen para mirarlo cuando puedas? |
| RAM-04 | Soy una IA, sí 😊 pero estoy aquí para resolverte las dudas igual de bien. ¿Seguimos o prefieres que te ponga con alguien del equipo? |
| RAM-05 | Sustituido por CIE-04: «Perfecto, te paso con alguien del equipo. Solo necesito tu nombre y un medio de contacto, que usaremos únicamente para esto. ¿Me los dejas?» |
| RAM-06 | Entendido, gracias por decírmelo con claridad 🙂 Si más adelante te surge, aquí estaré. ¡Que tengas una gran semana! |
| RAM-08 | Creo que me he perdido un poquito 😅 ¿Me lo cuentas con otras palabras? Estoy aquí para ayudarte con lo de la formación. |

### CAL — preguntas de conversación

| ID | Texto propuesto (aplicado en local) |
|---|---|
| CAL-01 | ¿Qué te gustaría conseguir con la formación? |
| CAL-02 | ¿Vienes de este mundo o estarías empezando de cero? |
| CAL-03 | ¿Cómo lo ves de tiempo, más por las mañanas o por las tardes? |
| CAL-04 | ¿Tienes pensado empezar pronto o es algo más para más adelante? |
| CAL-05 | ¿Esto lo decides tú o lo comentarías con alguien más? |

Son conversación, no examen: una por mensaje, sin puntuación ni exclusión automática.

### OBJ — objeciones

| ID | Texto propuesto (aplicado en local) |
|---|---|
| OBJ-01 | Tiene sentido que mires bien el precio, es una decisión importante. Sí hay opciones de financiación y puedes completarla en dos años con flexibilidad. ¿Qué te preocupa más, la cuota o el total? |
| OBJ-02 | Te entiendo, el tiempo es lo más escaso. Puedes completarla en dos años con flexibilidad. ¿Te encajaría mejor por la mañana o por la tarde? |
| OBJ-03 | Por supuesto, conviene pensarlo. Para que lo pienses con toda la información, ¿qué es lo que más dudas te genera ahora mismo? |
| OBJ-04 | Haces muy bien en preguntarlo. Te cuento lo que puedo respaldar con datos: Escuela Musk es la escuela de formación tecnológica que imparte esta formación, con un método práctico y acompañado. Clases en directo, tutorías y proyectos guiados, con acompañamiento durante todo el programa. ¿Quieres que te ponga con alguien del equipo para resolverte cualquier duda en persona? |
| OBJ-05 | ¡Genial, entonces partes con ventaja! Cuéntame qué has hecho y qué te faltó, y te digo con sinceridad si esto te aporta algo nuevo. |
| OBJ-06 | Es una duda muy normal. Va dirigida a personas que quieren dar el salto profesional en el sector tecnológico. ¿Te reconoces en eso o te encaja más otra cosa? |
| OBJ-07 | Claro, es mejor decidirlo en equipo. ¿Te preparo un resumen claro para que se lo enseñes, o prefieres que alguien del equipo lo comente con vosotros? |
| OBJ-08 | Prefiero ser honesto contigo: solo te puedo decir lo que está confirmado. Lo confirmado es que trabajarás por proyectos reales y construirás un portafolio de proyectos propios; no garantizamos un puesto de trabajo. Si necesitas algo más concreto, lo escalamos a una persona del equipo para que no te prometa nada que no sea cierto. ¿Qué necesitas saber para decidir? |

### CIE — cierre y derivación

| ID | Texto propuesto (aplicado en local) |
|---|---|
| CIE-01 | Por lo que me cuentas, creo que esto puede encajarte. ¿Prefieres que te envíe toda la información por aquí o que alguien del equipo te llame unos minutos? |
| CIE-02 | Si te parece, el siguiente paso es que una persona del equipo te lo cuente con calma. ¿Lo hacemos hoy o prefieres que te deje el resumen y lo miramos mañana? |
| CIE-03 | Te dejo lo importante en un mensaje corto y, si te surge cualquier duda, me escribes. ¿Te lo mando por aquí o por correo? |
| CIE-04 | Perfecto, te paso con alguien del equipo. Solo necesito tu nombre y un medio de contacto, que usaremos únicamente para esto. ¿Me los dejas? |

### Derivación ampliada — borrador, no confirmada

| Disparador | Texto propuesto (aplicado en local) |
|---|---|
| Queja o enfado | Lo siento, no era mi intención molestarte. No voy a insistir: prefiero que una persona del equipo te atienda directamente. ¿Te parece si te paso con alguien ahora? |
| Tema sensible (salud, legal, económica personal) | Siento que estés pasando por eso. No quiero darte consejos sobre algo que no me compete: una persona del equipo puede escucharte mejor. ¿Te parece si te pongo con alguien? |
| Dos respuestas seguidas sin chunk aprobado | Prefiero que te lo confirme una persona antes de decirte algo incorrecto. ¿Te parece si te paso con alguien del equipo? |
| El lead lo pide o pide hablar con una persona | CIE-04 inmediato. |
| Lead de alta intención (plazo corto o decide él mismo) | Propuesta de llamada prioritaria: se ofrece en el mismo turno, sin esperar la cadencia de 5 turnos. |

La regla 9 sigue siendo la única derivación confirmada. Estas tres están
implementadas como borrador y necesitan visto bueno de producto, legal y
operaciones antes de usarse con leads reales.

### Desviaciones conscientes respecto al MD

- Los marcadores `⟦DAT⟧` y `⟦CTA⟧` **nunca se envían**: se sustituyen por contenido ya aprobado, por una adaptación compliant o por derivación a persona.
- `RAM-07` y `OBJ-01` usan el texto aprobado de financiación (opciones y dos años con flexibilidad), sin importes, intereses ni condiciones; `OBJ-01` nombra "cuota/total" solo como preocupación del lead, nunca como dato. `OBJ-02` solo usa el plazo aprobado de dos años; `OBJ-04`, `OBJ-06` y `OBJ-08` usan información general aprobada y `OBJ-08` añade la negación honesta de garantía de empleo.
- Regla de seguridad del §5: si el lead menciona un problema personal serio (económico, de salud o emocional), se deriva a persona con empatía y sin vender, antes de cualquier rama OBJ.
- `CIE-02` mantiene "hoy/mañana" del guion como encuadre de la conversación, no como compromiso de atención: el comercial confirma disponibilidad. El marcador `⟦CTA aprobado⟧` se sustituye por "que una persona del equipo te lo cuente con calma" porque no hay CTA firmado por MUSK (reglas 4 y 8).
- `OBJ-07` no promete "los tres en una llamada": ofrece resumen o que alguien del equipo lo comente.
- `RAM-05` usa el texto de `CIE-04`, con aviso de finalidad más explícito.
- La transparencia de IA queda en `APE-01` y `RAM-04`; legal/canal deben confirmar si basta o requiere más.
- La variante de "segunda duda" del §8 sigue sin aplicarse: el comportamiento equivalente es el escalado por dos respuestas sin chunk de esta sección.

### Lo que NO se ha aplicado

- Variantes A/B `APE-02` y `APE-03`.
- Ficha del lead del §4 del guion (objetivo, nivel, disponibilidad, plazo, decisor, contacto): requiere diseño de datos y privacidad.
- Prioridad de llamada para lead de alta intención (última fila de criterios de derivación): aplicado como borrador, pendiente de firma operativa.
- RAG estructural con chunks `APE/RAM/...`, híbrido vector+BM25 y QA §11: decisión de arquitectura aparte.

### Verificación ya ejecutada

`uv run ruff check .`, `uv run mypy app`, `uv run pytest -q` (**285 passed**),
`uv run python -m app.pilot_gate` y `uv run python -m app.eval` sin cambios de
retrieval respecto a la baseline. Sin commit, push ni deploy.

### Checklist de firma

- [ ] APE-01, con declaración de IA y emoji.
- [ ] RAM-01..08, con RAM-05 sustituido por CIE-04.
- [ ] CAL-01..05.
- [ ] OBJ-01..08, sin importes ni plazos no aprobados.
- [ ] CIE-01..04, con CIE-02 sin fecha/urgencia.
- [ ] Derivación ampliada: ¿se autoriza como borrador operativo o se deja sólo la regla 9?
- [ ] Regla de seguridad del §5: derivar sin vender ante problema personal serio (económico, salud, emocional).
- [ ] Precio y financiación: mismo texto que §1, sin cifras.
- [ ] APE-02/03, ficha de lead y alta intención: descartar o diferir.
- [ ] Transparencia IA y privacidad: visto bueno de legal/canal.

## Petición concreta

- **Mínimo para poder atender un lead real:** la firma del copy unificado (§1) y del bloque del guion RAG (§4).
- **Para cerrar el punto técnico pendiente:** el criterio sobre `kb-python-contenido` (§2).
- **Para el lote real:** las decisiones operativas de §3 y el checklist de canal.
