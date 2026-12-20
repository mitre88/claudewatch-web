---
key: permissions
kind: guide
path: /es/guias/modos-de-permiso-de-claude-code/
topic: Permisos
order: 6
title: Modos de permiso de Claude Code y lo que tu teléfono no puede aprobar
seo_title: Modos de permiso de Claude Code: auto, plan, manual y más
description: Qué permite cada modo de Claude Code, por qué se rechaza un mensaje enviado desde el teléfono y qué reglas agregar para resolverlo sin riesgos.
deck: El mismo mensaje puede avanzar sin problemas en tu escritorio y fallar desde el iPhone. La razón es el modo de permiso, y casi siempre se arregla con dos líneas en un archivo.
date: 2026-12-19
updated: 2026-12-19
cta_title: Manda el siguiente mensaje desde tu iPhone
cta_body: Elige una sesión en ClaudeWatch y pide un resumen, una revisión o que corran las pruebas.
related:
- remote
- waiting
- tips
sources:
- [Documentación de Claude Code: elegir un modo de permiso (en inglés)](https://code.claude.com/docs/en/permission-modes)
- [Documentación de Claude Code: configurar permisos (en inglés)](https://code.claude.com/docs/en/permissions)
- [Documentación de Claude Code: uso sin interfaz (en inglés)](https://code.claude.com/docs/en/headless)
---
::: answer Respuesta corta
En la terminal, las versiones actuales de Claude Code arrancan en modo auto: un clasificador revisa las acciones en lugar de preguntarte. Un mensaje enviado desde ClaudeWatch se ejecuta con `claude -p`, que arranca en modo Manual y rechaza todo lo que necesite tu aprobación. Agrega reglas para los comandos en los que confías.
:::

## Los seis modos

Presiona `Shift+Tab` para recorrer los modos disponibles en tu sesión.

| Modo | Qué hace sin preguntar | Para qué sirve |
| - | - | - |
| Manual (`default`) | Leer archivos de tu proyecto | Trabajo delicado o código que no conoces |
| Aceptar ediciones (`acceptEdits`) | Leer, editar y usar comandos como `mkdir` o `mv` | Cambios que revisas sobre la marcha |
| Plan (`plan`) | Leer y explorar | Decidir antes de tocar nada |
| Auto (`auto`) | Todo, con una revisión de seguridad de fondo | Tareas largas |
| No preguntar (`dontAsk`) | Solo lo que aprobaste antes. Lo demás se rechaza | Scripts y CI |
| Omitir (`bypassPermissions`) | Casi todo, sin revisión | Contenedores y máquinas virtuales aisladas |

El modo auto es el de inicio en la terminal y en VS Code desde la versión 2.1.283. Aun así rechaza algunas acciones, como un push forzado, un despliegue a producción o `curl | bash`.

## Por qué el teléfono es distinto

Cuando escribes en tu escritorio, Claude Code puede detenerse a preguntar. Cuando ClaudeWatch manda un mensaje, tu Mac lo ejecuta como un comando aparte:

```text title="Lo que corre en tu Mac"
claude -p --resume <sesión> "tu mensaje"
```

Ahí no hay nadie que diga que sí. Desde la versión 2.1.302, estas ejecuciones arrancan en modo Manual, así que se rechaza lo que necesite aprobación y Claude sigue con lo que tiene. El modo que usabas en el escritorio no se hereda, salvo el modo plan.

## Dale solo el espacio necesario

Abre `.claude/settings.json` en tu proyecto y escribe los comandos que aprobarías siempre:

```json title=".claude/settings.json" copy
{
  "permissions": {
    "allow": [
      "Bash(npm test)",
      "Bash(npm run lint)",
      "Bash(npm run build)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)"
    ]
  }
}
```

Cambia los comandos por los de tu proyecto. Tres reglas prácticas:

- **Escribe el comando exacto.** `Bash(npm test)` permite eso y nada más. El `*` acepta cualquier cosa en su lugar, así que ponlo después del subcomando, como en `Bash(npm run *)`.
- **Gana la prohibición.** Una regla `deny` bloquea en todos los modos, incluso en el que omite permisos.
- **Primero confía en la carpeta.** Las reglas guardadas en un proyecto se aplican después de abrir `claude` ahí una vez y aceptar el aviso de confianza.

Con `/permissions` puedes ver y editar las reglas activas.

## Mensajes que funcionan bien desde el teléfono

Leer y explicar no requiere permisos extra, y además es lo que mejor se lee en una pantalla chica:

```text title="¿En qué vamos?" copy
Resume qué cambió en esta sesión y lista lo que falta.
```

```text title="Segunda opinión" copy
Revisa los cambios sin confirmar. Señala errores y pruebas que faltan. No edites nada.
```

```text title="Primera falla" copy
Corre las pruebas y explica la primera falla en tres oraciones. No la corrijas todavía.
```

Para el último, tu comando de pruebas debe estar en la lista de permitidos.

## Esto déjalo para el teclado

Las migraciones, los borrados, los despliegues y todo lo que toque credenciales merecen una pantalla completa y tu atención. Si quieres que Claude haga solo ese tipo de trabajo, hazlo dentro de un contenedor y deja `--dangerously-skip-permissions` ahí.
