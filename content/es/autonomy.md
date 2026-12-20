---
key: autonomy
kind: guide
path: /es/guias/cuanto-tiempo-dejar-solo-a-un-agente/
topic: Artículo
order: 8
title: ¿Cuánto tiempo conviene dejar solo a un agente?
seo_title: Cuánto tiempo dejar solo a un agente de programación
description: Qué dicen los datos de uso de Claude Code y las mediciones de METR sobre la autonomía de los agentes, y una regla para decidir cuándo quedarte cerca.
deck: Los números que circulan hablan de horas. La respuesta útil no depende del reloj, sino de si el agente puede comprobar su trabajo sin ti.
date: 2026-12-20
updated: 2026-12-20
cta_title: Aléjate sin perderlo de vista
cta_body: Pon ClaudeWatch en tu iPhone y mira de reojo si la sesión trabaja o te espera.
related:
- waiting
- permissions
- stuck
sources:
- [Anthropic: medir la autonomía de los agentes en la práctica, febrero de 2026 (en inglés)](https://www.anthropic.com/research/measuring-agent-autonomy)
- [METR: horizontes de tiempo de los modelos, actualizado en septiembre de 2026 (en inglés)](https://metr.org/time-horizons/)
- [Documentación de Claude Code: dejar que trabaje sin ti (en inglés)](https://code.claude.com/docs/en/best-practices)
---
::: answer Respuesta corta
Déjalo solo mientras tenga una prueba que conteste "pasa" o "falla" y lo que haga se pueda deshacer. Si falta la prueba, quédate cerca, porque la prueba eres tú. Si no se puede deshacer, no lo dejes solo.
:::

## Qué hace la gente en realidad

Anthropic midió millones de interacciones y publicó los resultados en febrero de 2026. Estos son los de Claude Code:

| Dato | Resultado |
| - | - |
| Duración típica de un turno | Unos 45 segundos |
| El turno más largo de cada mil | De menos de 25 a más de 45 minutos entre octubre y enero |
| Sesiones sin aprobar cada acción, con menos de 50 sesiones de experiencia | Cerca del 20% |
| Lo mismo, con unas 750 sesiones de experiencia | Más del 40% |

Hay un dato que parece ir al revés. Quienes tienen más experiencia **interrumpen más**: en cerca del 9% de los turnos, contra el 5% de quienes empiezan.

No vigilan menos, vigilan distinto. Dejan de aprobar paso por paso y se guardan la atención para intervenir cuando algo se desvía.

Dos cautelas al leerlo. Es un estudio de la empresa que hace el producto. Y es anterior a que el modo automático fuera el punto de partida, así que hoy las proporciones pueden ser otras.

## "Ocho horas" no significa ocho horas solo

Otra cifra muy citada es el *horizonte de tiempo* de METR, una organización que evalúa modelos. Un horizonte de ocho horas no dice que el agente trabaje ocho horas por su cuenta. Dice que resuelve **la mitad** de las tareas que a una persona experta le tomarían ocho horas.

Cambia bastante la lectura:

- Mide qué tan difícil es la tarea, no cuánto dura el agente.
- Con 50% de acierto, la otra mitad sale mal.
- Las tareas de la prueba están bien descritas y se califican de forma automática. Las de tu proyecto, pocas veces.

El tercer punto es el que puedes cambiar.

## La regla: ¿se comprueba? ¿se deshace?

| Tu tarea | Cuánto dejarlo solo | Ejemplo |
| - | - | - |
| Tiene prueba y se puede deshacer | Hasta que termine | Pasar un módulo a una API nueva, con pruebas |
| Se puede deshacer, pero nadie la comprueba | Un paso a la vez | Rediseñar una pantalla |
| Tiene prueba, pero no se puede deshacer | Que lo prepare, y tú das el último clic | Publicar una versión |
| Ni una cosa ni la otra | No lo dejes solo | Borrar datos de clientes |

Una prueba puede ser una suite, un comando que termina sin errores o una captura para comparar. Si no tienes ninguna, la mejor primera tarea es pedir que la escriba.

## Cinco preguntas antes de levantarte

Vienen de la documentación oficial, y sirven igual para diez minutos que para toda la noche:

1. **¿Sabe qué es terminar?** Una condición, una especificación o una prueba que hoy falla.
2. **¿Puede comprobarlo solo?** El comando, y permiso para ejecutarlo.
3. **¿Qué puede tocar?** Una rama o un worktree, no la principal.
4. **¿Qué lo detiene?** Un número de turnos o un tope de gasto.
5. **¿Quién lo revisa?** Una persona aprueba antes de unir o publicar.

En una sesión abierta, casi todo cabe en una línea:

```text title="Meta con límite" copy
/goal npm test termina sin errores y solo cambian archivos de src/facturas, o detente después de 20 turnos
```

## Mira el primer minuto

Los desvíos grandes suelen empezar pronto: abre el archivo equivocado o entiende otra cosa. Quédate a ver cómo arranca. Si va bien, levántate.

Para ganar confianza, sugerimos alargar los tiempos por etapas. Empieza con tareas de diez minutos y revisa todo. Cuando pasen varias seguidas sin sorpresas, dale una de media hora. Si algo sale mal, no culpes al reloj: busca qué prueba faltó.

## Mientras tanto

Lo que más tiempo cuesta no es que se equivoque, sino que te espere sin que lo sepas. Pon [un aviso para cuando te necesite](/es/guias/saber-cuando-claude-code-te-espera/) y deja el iPhone a la vista con ClaudeWatch. Con una mirada sabes si sigue trabajando.
