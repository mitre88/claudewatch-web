---
key: waiting
kind: guide
path: /es/guias/saber-cuando-claude-code-te-espera/
topic: Alertas
order: 1
title: Cómo saber cuándo Claude Code te está esperando
seo_title: Cómo saber cuándo Claude Code espera tu respuesta
description: Entérate de que Claude Code necesita una respuesta sin vigilar la terminal: un aviso de macOS, un push en el teléfono o el iPhone abierto en tu escritorio.
deck: Una solicitud de permiso puede quedarse media hora sin respuesta mientras lees el correo en otra ventana. Estas son cuatro formas de enterarte y cuándo sirve cada una.
date: 2026-12-19
updated: 2026-12-19
cta_title: Ten tus sesiones a la vista
cta_body: ClaudeWatch muestra tus sesiones recientes de Claude Code, con su rama y sus mensajes, en el iPhone que está junto a tu teclado.
related:
- remote
- permissions
- second-screen
sources:
- [Documentación de Claude Code: automatizar con hooks (en inglés)](https://code.claude.com/docs/en/hooks-guide)
- [Documentación de Claude Code: referencia del hook Notification (en inglés)](https://code.claude.com/docs/en/hooks#notification)
- [Documentación de Claude Code: Remote Control (en inglés)](https://code.claude.com/docs/en/remote-control)
- [Documentación de Claude Code: agent view (en inglés)](https://code.claude.com/docs/en/agent-view)
- [CC Status Bar en GitHub](https://github.com/usedhonda/cc-status-bar)
---
::: answer Respuesta corta
En la Mac, agrega un hook `Notification` que muestre un aviso de macOS. Si sales, activa Remote Control para que la app de Claude te mande un push. Si tienes el iPhone junto al teclado, deja ClaudeWatch abierto y échale un ojo.
:::

| Dónde estás | Qué usar | Qué necesita |
| - | - | - |
| En la Mac, en otra ventana | Hook de notificación | Unas líneas en `settings.json` |
| Lejos del escritorio | Push de Remote Control | Un plan de claude.ai y la app de Claude |
| En el escritorio, con el iPhone a la vista | ClaudeWatch abierto en pantalla | Mac y iPhone en la misma red Wi-Fi |
| Con muchas sesiones en segundo plano | `claude agents` | Una versión actual de Claude Code |

## En la Mac: un hook de notificación

Claude Code puede ejecutar un comando tuyo cuando necesita tu atención. En macOS, ese comando puede ser un aviso del sistema. Abre `~/.claude/settings.json` y agrega esto. Si el archivo no existe, créalo.

```json title="~/.claude/settings.json" copy
{
  "hooks": {
    "Notification": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "osascript -e 'display notification \"Claude Code te necesita\" with title \"Claude Code\"'"
          }
        ]
      }
    ]
  }
}
```

Si el archivo ya tiene la clave `hooks`, agrega `Notification` junto a los eventos que ya están. Si reemplazas todo el bloque, apagas tus otros hooks.

### Si no aparece ningún aviso

macOS entrega estos avisos a través de Editor de Scripts, que muchas veces no tiene permiso para notificar. Ejecuta esto una vez en Terminal:

```bash title="Terminal" copy
osascript -e 'display notification "prueba"'
```

Después abre Ajustes del Sistema, entra en Notificaciones, busca Editor de Scripts y permite las notificaciones. Repite el comando para confirmar que ya se ve.

### Escucha solo lo que te bloquea

Con `matcher` vacío, el hook responde a todas las notificaciones. Las dos que más importan son:

- `permission_prompt`: una aprobación lleva unos seis segundos esperando.
- `idle_prompt`: Claude terminó hace unos 60 segundos y no has escrito nada.

Escribe `"matcher": "permission_prompt"` si solo quieres saber de las aprobaciones. El hook funciona aunque tengas apagados los avisos de escritorio en Claude Code.

## Lejos del escritorio: un push en el teléfono

Remote Control es una función de Anthropic. Conecta una sesión de tu Mac con la app de Claude y puede mandarte un push cuando termina una tarea larga o cuando hace falta una decisión.

1. Instala la app de Claude y entra con la misma cuenta que usas en Claude Code.
2. En tu sesión, escribe `/remote-control`.
3. Ejecuta `/config` y activa **Push when actions required**. Agrega **Push when Claude decides** si también quieres avances.

También puedes pedirlo con tus palabras, por ejemplo: "avísame cuando terminen las pruebas". Claude Code no manda el push mientras escribes en la terminal, y un modo de concentración de iOS puede retrasarlo.

Necesitas un plan Pro, Max, Ultra, Team o Enterprise. No funciona con claves de API. Comparamos las dos opciones en [ClaudeWatch o Remote Control](/es/guias/claudewatch-o-remote-control/).

## En el escritorio: el iPhone como luz de estado

Pon el iPhone en una base y deja ClaudeWatch abierto. La app le pregunta a tu Mac cada cinco segundos y muestra las sesiones recientes, la rama de Git, los últimos mensajes y cuántas herramientas ha usado Claude.

Dos detalles hacen la diferencia:

- **Deja la app en pantalla.** iOS pausa la conexión con tu Mac cuando sales de la app, así que los avisos llegan mientras ClaudeWatch está abierta. Con el teléfono en el bolsillo, usa Remote Control.
- **Instala CC Status Bar en la Mac para ver el estado en vivo.** ClaudeWatch lee el archivo que guarda esta app gratuita de la barra de menús y con eso marca las sesiones en curso o en espera. Sin ella, sigues viendo la lista de sesiones y sus mensajes.

La instalación completa está en [la guía de la segunda pantalla](/es/guias/iphone-segunda-pantalla-para-claude-code/).

## Muchas sesiones: pregúntale a la terminal

`claude agents` abre una pantalla con todas las sesiones en segundo plano y agrupa las que necesitan respuesta. Si quieres un dato rápido desde cualquier terminal, pide el JSON y quédate con las que esperan:

```bash title="Terminal" copy
claude agents --json | jq -r '.[] | select(.status == "waiting") | "\(.name // .cwd): \(.waitingFor)"'
```

Cada línea dice qué sesión es y qué espera: un permiso, por ejemplo, o una respuesta tuya. El comando usa `jq`, que puedes instalar con Homebrew.

## Que te interrumpa menos

Los avisos resuelven el síntoma. Si apruebas lo mismo diez veces al día, escribe una regla para ese comando y la pregunta desaparece. La guía de [modos de permiso](/es/guias/modos-de-permiso-de-claude-code/) explica cómo hacerlo sin abrir la puerta a todo.
