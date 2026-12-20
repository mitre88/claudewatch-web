---
key: remote
kind: guide
path: /es/guias/claudewatch-o-remote-control/
topic: Comparación
order: 9
title: ClaudeWatch o Remote Control: cuál te conviene
seo_title: ClaudeWatch o Remote Control para usar Claude Code en iPhone
description: Comparación clara entre ClaudeWatch y Remote Control de Anthropic: dónde funciona cada uno, qué necesita, por dónde viajan tus datos y cuál elegir.
deck: Los dos llevan Claude Code a tu teléfono. Uno sigue una sesión en cualquier lugar a través de los servidores de Anthropic. El otro te muestra todos los proyectos de tu Mac por tu propio Wi-Fi.
date: 2026-12-19
updated: 2026-12-19
cta_title: Todos tus proyectos en una pantalla
cta_body: Prueba ClaudeWatch 5 días con tus propias sesiones antes de decidir.
related:
- waiting
- second-screen
- permissions
sources:
- [Documentación de Claude Code: Remote Control (en inglés)](https://code.claude.com/docs/en/remote-control)
- [Documentación de Claude Code: uso sin interfaz (en inglés)](https://code.claude.com/docs/en/headless)
- [ClaudeWatch en App Store](https://apps.apple.com/app/id6760924403)
---
::: answer Respuesta corta
Elige Remote Control para manejar una sesión desde cualquier lugar y aprobar lo que pida, si tienes un plan de claude.ai. Elige ClaudeWatch para ver todos tus proyectos de un vistazo en casa o en tu escritorio, para que el tráfico se quede en tu red, o si entras con una clave de API o un proveedor de nube.
:::

## Frente a frente

| | ClaudeWatch | Remote Control |
| - | - | - |
| Quién lo hace | Un desarrollador independiente | Anthropic |
| Precio | Prueba de 5 días y después un plan Pro de pago | Incluido en Pro, Max, Ultra, Team y Enterprise |
| Clave de API, Amazon Bedrock, Google Cloud o Microsoft Foundry | Sí, para seguir las sesiones | No |
| Dónde funciona | En el mismo Wi-Fi que tu Mac | En cualquier lugar con internet |
| Ruta | Del iPhone a la Mac, por tu red local | Por la API de Anthropic, con TLS |
| Qué ves | Las sesiones recientes de todos tus proyectos | Las sesiones que conectaste |
| Aprobar un permiso | No | Sí |
| Avisos con la app cerrada | No | Sí, por push |
| En el iPhone | Widgets, atajos de Siri, Actividad en directo y vista para iPhone Duo | La app de Claude, también en Android y en la web |

## Elige Remote Control cuando

- **Vas a salir.** Funciona con cualquier conexión, siempre que tu Mac siga despierta y `claude` siga abierto.
- **Claude va a pedir permisos.** Respondes desde el teléfono y la misma sesión continúa.
- **Quieres mandar archivos.** Las fotos y los documentos del teléfono llegan a la sesión.

Mientras está conectado, la conversación se guarda en los servidores de Anthropic para mantener sincronizados tus dispositivos. El código se ejecuta en tu Mac. Las empresas con Zero Data Retention no pueden activarlo.

## Elige ClaudeWatch cuando

- **Trabajas en varios proyectos.** La app reúne tus sesiones recientes con su rama, sus mensajes y las herramientas usadas, sin conectarlas una por una.
- **No usas un plan de claude.ai.** ClaudeWatch lee los archivos de sesión de tu Mac, así que puede seguirlas sin importar cómo entres a Claude Code.
- **Lo quieres en el propio iPhone.** Tiene widget para la pantalla de inicio, atajos de Siri y una vista de dos paneles en iPhone Duo.
- **Prefieres no mandar la conversación a otro servicio para verla.** El teléfono habla directo con tu Mac.

La conexión entre el iPhone y la Mac es HTTP simple dentro de tu red. Úsala en una red de confianza, como el Wi-Fi de tu casa o tu propio punto de acceso, y evita las redes públicas.

## Los mensajes no viajan igual

Esta es la diferencia que se descubre al final. Con Remote Control escribes en la sesión abierta. Con ClaudeWatch, la Mac ejecuta tu mensaje como un comando `claude -p` aparte, que retoma la misma conversación.

El efecto práctico: nadie está ahí para aprobar, así que un comando que necesita permiso se rechaza. Leer, explicar y revisar funciona de inmediato. Para pruebas o cambios, agrega antes una regla. En [la guía de permisos](/es/guias/modos-de-permiso-de-claude-code/) hay un punto de partida.

## ¿Se pueden usar los dos?

Sí, no se estorban. Un reparto común: ClaudeWatch en una base mientras trabajas en casa y `/remote-control` en la sesión que vas a querer contestar cuando salgas.
