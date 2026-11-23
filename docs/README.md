# Documentación del proyecto MUSK

Índice de la documentación. El código y los comandos están en `README.md`
(raíz); las reglas duras y el alcance, en `AGENTS.md` (raíz).

## Estructura

```
docs/
  producto/    Qué se construye: especificación, catálogo, matriz y base de conocimiento
  cliente/     Material de y para el cliente (Nicolás / MUSK / comercial)
  operacion/   Decisiones operativas y checklist antes de tocar leads reales
  guiones/     Guiones de demo y de conversación
  archivo/     Material histórico superado; se conserva como referencia
```

## producto/

| Fichero | Contenido |
|---|---|
| `producto/musk-mvp-spec.md` | Especificación completa del MVP |
| `producto/musk-catalogo-cursos-propuesta.md` | Propuesta de catálogo de cursos (fase 2) |
| `producto/matriz-validacion-cursos.md` | Validación de contenido por curso; origen de `app/content.py` |
| `producto/escuela-musk-base-conocimiento.md` | Base de conocimiento de la escuela; fuente de los 35 pasajes de `app/kb.py` |
| `producto/guia-voz-agente.md` | Gu�a de voz y contrato de salida del agente (borrador, pendiente de firma de MUSK) |
| `producto/adaptacion-guion-rag.md` | Adaptaci�n del guion RAG (Script9 v1.0) al MVP: matriz compliant por flujo, conflictos y plan por fases (borrador) |
| `producto/glosario-dominio.md` | Vocabulario can�nico: negocio, motor conversacional, m�tricas y proceso |
| `producto/nfr-piloto.md` | Requisitos no funcionales del piloto: rendimiento, seguridad, privacidad, coste |

## cliente/

| Fichero | Contenido |
|---|---|
| `cliente/pedido-nicolas.md` | Pedido de contenido a Nicolás; qué falta aprobar |
| `cliente/aprobacion-nicolas.md` | Resumen de lo que necesita firma de Nicolás, incluido el bloque del guion RAG (§4) |
| `cliente/conversaciones-tipo-nicolas.md` | Diez conversaciones tipo con transcripción real para validar con MUSK |
| `cliente/guia-comercial.md` | Guía de uso para el comercial (handoff y registro) |
| `cliente/gamma-preguntas-musk.md` | Batería de preguntas para probar el agente (demo) |
| `cliente/estado-de-seguridad.md` | Estado de la seguridad en lenguaje llano (para Nicolás): qué protege, qué falta y qué decisiones son suyas |
| `cliente/MUSK_Validacion_Funcional_MVP_Script9_28092026.pdf` | Validación funcional original del MVP (copia de referencia) |

## operacion/

| Fichero | Contenido |
|---|---|
| `operacion/decisiones-operativas-nicolas.md` | Decisiones de operación: llamada, aviso, cadencia |
| `operacion/checklist-canal-real.md` | Qué cerrar antes de tocar un lead real |
| `operacion/canal-whatsapp-opciones.md` | Comparativa del canal real de WhatsApp (Meta directa, Twilio, 360dialog): coste, alta y recomendación |
| `operacion/reset-datos.md` | Reinicio, conservación y migración de `musk.db`; requisitos antes de datos reales |
| `operacion/endurecimiento-pii.md` | Endurecimiento antes de datos reales (PII): auth, sesión, cabeceras y plan por fases |
| `operacion/retencion-y-borrado.md` | Qué datos personales se guardan, cuánto tiempo y cómo se borran (barrido y supresión por lead) |
| `operacion/control-accesos-musk.pdf` | PDF consolidado de control de accesos (técnico y comandos), regenerable con `python -m app.control_pdf` |

## guiones/

| Fichero | Contenido |
|---|---|
| `guiones/GUION_DEMO.md` | Guion de demo con las respuestas observadas |
| `guiones/guion-neuroventas.md` | Guion por momento conversacional: texto real, objetivo y mecanismo |

## archivo/

Material superado que se conserva como referencia. No es fuente de verdad.

| Fichero | Contenido |
|---|---|
| `archivo/plan-retrieval-hibrido.md` | Plan de retrieval híbrido (no implementado: hoy se usa BM25 + cobertura) |
| `archivo/instrucciones_de_optimizaci_n_de_costos.md` | Notas sobre optimización de costes de herramientas (ajenas al producto) |
| `archivo/como-documentar-flujo.pdf` | Export obsoleto; su markdown de origen ya se eliminó |

## Documentos de entrada (raíz)

| Fichero | Contenido |
|---|---|
| `README.md` | Qué hace el arnés, comandos y verificación |
| `INSTRUCCIONES.md` | Guía para que el equipo de MUSK lo pruebe en su equipo |
| `AGENTS.md` | Fuente de verdad del alcance, reglas duras y convenciones |
