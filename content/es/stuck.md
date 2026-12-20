---
key: stuck
kind: guide
path: /es/guias/claude-code-se-atoro/
topic: Solución de problemas
order: 4
title: ¿Claude Code se atoró? Qué significa cada señal y cómo salir
seo_title: Claude Code se atoró: qué significa cada señal y qué hacer
description: Cómo saber si Claude Code está trabajando, esperando o trabado, qué significa cada mensaje de la terminal y cómo retomar sin perder lo que llevas.
deck: Casi nunca hay que cerrar la terminal. La última línea suele decir si conviene esperar, interrumpir o empezar de nuevo.
date: 2026-12-20
updated: 2026-12-20
cta_title: Mira si avanza sin volver al escritorio
cta_body: Abre la sesión en ClaudeWatch y lee los últimos mensajes desde tu iPhone.
related:
- waiting
- limits
- prompts
sources:
- [Documentación de Claude Code: solución de problemas (en inglés)](https://code.claude.com/docs/en/troubleshooting)
- [Documentación de Claude Code: errores (en inglés)](https://code.claude.com/docs/en/errors)
- [Documentación de Claude Code: puntos de control (en inglés)](https://code.claude.com/docs/en/checkpointing)
- [Documentación de Claude Code: buenas prácticas (en inglés)](https://code.claude.com/docs/en/best-practices)
---
::: answer Respuesta corta
Si ves una cuenta regresiva, espera: Claude Code reintenta solo. Si trabaja en lo que no es, presiona `Esc` y corrige. Si ya lo corregiste dos veces, usa `/clear` y escribe un mensaje mejor. Si la ventana no responde, presiona `Ctrl+C`, ciérrala y vuelve con `claude --resume`.
:::

## Lee la última línea

| Lo que ves | Qué pasa | Qué hacer |
| - | - | - |
| `Waiting for API response` | Pasaron 20 segundos o más sin recibir datos. Todavía no falla | Espera. Si se repite, revisa tu red |
| `retrying in 8s · attempt 2/10` | Está reintentando solo, hasta 10 veces | Espera |
| `Repeated 529 Overloaded errors` | El servicio está saturado para todos. No gasta tu límite | Intenta en unos minutos o cambia de modelo con `/model` |
| `You've hit your session limit` | Se terminó tu ventana de uso | Mira `/usage`. [Así funcionan los límites](/es/guias/limites-de-uso-de-claude-code/) |
| `Context limit reached` | La conversación ya no cabe | `/compact` para resumir o `/clear` para empezar |
| `Autocompact is thrashing` | Algo enorme vuelve a llenar el contexto | Pide leer ese archivo por partes |
| Una pregunta o un permiso | Te está esperando | Contesta. [Para enterarte antes, pon un aviso](/es/guias/saber-cuando-claude-code-te-espera/) |

Si el servicio falla para todos, lo verás en `status.claude.com`.

## Trabaja, pero en lo que no es

No esperes a que termine. `Esc` lo detiene y conserva lo que lleva hecho. Corrige el rumbo en una oración:

```text title="Después de Esc" copy
Detente ahí. El problema está en [src/auth/], no en la pantalla de inicio. Deshaz lo que cambiaste fuera de esa carpeta y sigue desde ahí.
```

Si solo quieres agregar un dato, no interrumpas. Escríbelo y presiona `Enter`: queda en fila y Claude lo lee en cuanto puede.

## Da vueltas con el mismo error

Cada intento fallido se queda en la conversación, y Claude lo vuelve a leer en cada mensaje. Por eso la tercera corrección rara vez funciona. La documentación oficial recomienda empezar de nuevo después de dos.

1. Pide un resumen de lo que se intentó.
2. Ejecuta `/clear`.
3. Empieza con lo que aprendiste:

```text title="Mensaje nuevo" copy
Objetivo: [que el pago se confirme una sola vez]. Ya probamos [bloquear el botón] y [revisar el estado antes de cobrar], y falló porque [llegan dos avisos del banco]. No repitas esos caminos. Explica la causa y propón un plan antes de editar.
```

## Rompió algo que funcionaba

Con el mensaje vacío, presiona `Esc` dos veces o escribe `/rewind`. Elige un punto anterior y decide si recuperas el código, la conversación o los dos.

Tiene dos límites:

- No recupera archivos que solo cambió un comando de la terminal.
- Por lo general, tampoco lo que editó un subagente.

Para eso está Git. Haz un commit antes de pedir un cambio grande y siempre tendrás a dónde volver.

## Dice que terminó, y no

Claude se detiene cuando el trabajo *parece* terminado. Dale algo que conteste "pasa" o "falla":

```text title="Una meta que se comprueba" copy
/goal npm test termina sin errores y no cambia ningún archivo fuera de src/pagos, o detente después de 20 turnos
```

Con `/goal`, otro modelo revisa la condición al final de cada turno y Claude sigue hasta cumplirla.

## La terminal no responde

1. Presiona `Ctrl+C` para cancelar lo que esté en curso.
2. Si no reacciona, cierra la ventana.
3. Abre otra en la misma carpeta y retoma la conversación:

```bash title="Terminal" copy
claude --resume
```

Para volver directo a la más reciente, usa `claude --continue`.

## Va lento o gasta mucha memoria

- `/compact` reduce la conversación. Cierra y vuelve a abrir entre tareas grandes.
- Agrega a `.gitignore` las carpetas pesadas que se generan solas.
- Ejecuta `claude --safe-mode`. Si mejora, la causa es un plugin, un servidor MCP o un hook.
- `/doctor` revisa la instalación y propone arreglos.

## Antes de darlo por perdido

Una tarea larga puede pasar varios minutos sin escribir texto. Presiona `Ctrl+T` para ver su lista de pendientes o `Ctrl+O` para ver cada herramienta que usa. Desde el teléfono, abre la sesión en ClaudeWatch: si aparecen mensajes nuevos o sube el número de herramientas, sigue avanzando.
