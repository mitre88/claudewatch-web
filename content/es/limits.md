---
key: limits
kind: guide
path: /es/guias/limites-de-uso-de-claude-code/
topic: Uso
order: 3
title: Límites de uso de Claude Code: los dos relojes que los controlan
seo_title: Límites de uso de Claude Code: 5 horas y semanal
description: Cuándo empieza la ventana de cinco horas, cuándo se reinicia el límite semanal, cómo ver lo que te queda y qué hábitos hacen que rinda más.
deck: Hay dos relojes. Uno arranca con tu primer mensaje. El otro es de tu cuenta y no le importa a qué hora empezaste. Saber cuál te detuvo te dice qué hacer.
date: 2026-12-19
updated: 2026-12-19
cta_title: Un medidor aproximado en tu iPhone
cta_body: ClaudeWatch estima tus últimas cinco horas y tu semana con el historial de Claude Code de tu Mac.
related:
- tips
- parallel
- waiting
sources:
- [Centro de ayuda de Claude: cómo funcionan los límites (en inglés)](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)
- [Documentación de Claude Code: controlar el costo (en inglés)](https://code.claude.com/docs/en/costs)
- [Documentación de Claude Code: esperar a que se reinicie un límite (en inglés)](https://code.claude.com/docs/en/interactive-mode#wait-for-a-usage-limit-to-reset)
- [Documentación de Claude Code: línea de estado (en inglés)](https://code.claude.com/docs/en/statusline)
- [Anthropic: Claude Opus 5.5 (en inglés)](https://www.anthropic.com/claude-opus-5-5)
---
::: answer Respuesta corta
Los planes de pago tienen un límite de cinco horas que empieza con tu primer mensaje y se reinicia completo cinco horas después. También tienen un límite semanal que se reinicia a una hora fija asignada a tu cuenta. Claude Code, claude.ai y la app de escritorio gastan de los mismos dos. Para verlos, ejecuta `/usage`.
:::

## Los dos relojes

<figure class="clocks">
<div class="clock">
<p class="clock-name">Límite de cinco horas</p>
<div class="clock-track" role="img" aria-label="Ejemplo: un primer mensaje a las 9:10 abre la ventana, que se reinicia completa a las 14:10."><span class="clock-fill"></span><span class="clock-mark" style="--at:0%">9:10<small>primer mensaje</small></span><span class="clock-mark clock-end" style="--at:100%">14:10<small>reinicio completo</small></span></div>
</div>
<div class="clock">
<p class="clock-name">Límite semanal</p>
<div class="clock-track clock-week" role="img" aria-label="El límite semanal se reinicia el mismo día y a la misma hora cada semana, sin importar cuándo empieces."><span class="clock-fill"></span><span class="clock-mark" style="--at:0%">Tu reinicio<small>día y hora fijos</small></span><span class="clock-mark clock-end" style="--at:100%">Siguiente<small>una semana después</small></span></div>
</div>
<figcaption>El primer reloj se mueve contigo. El segundo no.</figcaption>
</figure>

**El límite de cinco horas** se abre con tu primer mensaje. Si lo mandas a las 9:10, se reinicia a las 14:10. Un mensaje corto a las 8:00, camino al escritorio, adelanta ese reinicio a las 13:00, antes de tu tarde de trabajo.

**El límite semanal** abarca todos los modelos y se reinicia el mismo día y a la misma hora cada semana. No depende de cuándo te suscribiste ni de cuándo empezaste a trabajar. Algunos planes tienen además un límite semanal aparte para Fable.

Las cuentas Ultra verificadas no tienen límite de cinco horas.

## Mira cuánto te queda

Dentro de Claude Code, escribe:

```text title="Claude Code" copy
/usage
```

Verás las barras de tu plan y un desglose de qué lo está gastando. Para tener los dos números siempre a la vista, pide una línea de estado con tus palabras:

```text title="Claude Code" copy
/statusline muestra el porcentaje de uso de cinco horas y el semanal, con la hora en que se reinicia cada uno
```

## Por qué sube si casi no escribiste

Claude Code manda la conversación junto con cada solicitud. Una pregunta de una línea, en una sesión abierta desde la mañana, carga con todo el día. También suman:

- **Volver después de una pausa larga.** El contexto guardado ya caducó y tu primer mensaje procesa todo otra vez.
- **Los subagentes y las sesiones en paralelo.** Cada uno hace sus propias solicitudes. Diez sesiones gastan unas diez veces más rápido que una.
- **Las tareas programadas y los bucles.** Trabajan aunque la sesión parezca quieta.

## Hábitos para que rinda

1. **Limpia entre tareas.** `/clear arreglo-login` empieza de cero y guarda la conversación anterior con ese nombre, para volver con `/resume`.
2. **Señala el archivo.** "Agrega validación a la función de login en auth.ts" lee mucho menos que "mejora este código".
3. **Planea antes de un cambio grande.** En modo plan corriges un párrafo en lugar de pagar por rehacer el trabajo.
4. **Detén a tiempo.** Presiona `Esc` en cuanto se desvíe y luego `/rewind` para volver al último punto bueno.
5. **Elige el modelo según la tarea.** Abre `/model` y presiona `s` sobre un modelo más ligero para usarlo solo en esta sesión.
6. **Compacta con instrucciones.** `/compact conserva las pruebas que fallan` guarda lo importante. Eso sí, lee toda la conversación una vez, así que `/clear` sale más barato si no necesitas el pasado.

## Cuando llegas al límite

Deja la sesión abierta. Si entraste con un plan de claude.ai, Claude Code te muestra a qué hora se reinicia el límite y en ese momento continúa la tarea solo. Si tu Mac estuvo dormida más de media hora, espera a que presiones Retorno.

Para seguir de inmediato, los planes de pago pueden comprar créditos de uso. Se cobran aparte del plan, según lo que consumas.

## Qué cambió este año

El 22 de septiembre, junto con Claude Opus 5.5, Anthropic subió los límites de cinco horas de los planes Pro, Max, Team y Enterprise por asiento. También avisa que puede ajustarlos en cualquier momento, así que créele a `/usage` antes que a cualquier número que leas en un artículo.

## Qué muestra ClaudeWatch

Las cifras de uso de ClaudeWatch son una estimación. La app cuenta los mensajes del historial de Claude Code de tu Mac en las últimas cinco horas y en la semana actual. No puede ver lo que usas en claude.ai ni en otra computadora, y no conoce el tope real de tu plan. Sirve para medir tu ritmo. Cuando necesites el número exacto, usa `/usage`.
