---
key: uses
kind: uses
path: /es/guias/formas-de-uso/
topic: Formas de uso
order: 12
title: Seis formas de usar ClaudeWatch en tu día
seo_title: Formas de usar ClaudeWatch con Claude Code en iPhone
description: Situaciones reales en las que ayuda ClaudeWatch: cambios largos, pruebas, el sillón, varios proyectos, iPhone Duo y la revisión antes de algo grande.
deck: Qué preparar, qué pedir y dónde está el límite en cada caso.
date: 2026-12-19
updated: 2026-12-19
cta_title: Prueba una hoy
cta_body: La prueba de 5 días incluye todas las funciones, así que puedes usarla con tus propios proyectos.
related:
- second-screen
- permissions
- tips
sources:
- [ClaudeWatch en App Store](https://apps.apple.com/app/id6760924403)
- [Documentación de Claude Code: modos de permiso (en inglés)](https://code.claude.com/docs/en/permission-modes)
---
## 1. Sigue un cambio largo sin cambiar de ventana

Claude va a la mitad de cuarenta archivos y tú quieres seguir leyendo la especificación. Pon el iPhone en una base con ClaudeWatch abierta. Con una mirada sabes si la sesión avanza y qué hizo al final.

**Prepara:** Bloqueo automático en Nunca y el teléfono cargando.

**Ten en cuenta:** la app se actualiza mientras está en pantalla. Si sales del cuarto, usa mejor [Remote Control](/es/guias/claudewatch-o-remote-control/).

## 2. Recibe el resultado de las pruebas en el sillón

Te levantaste, pero sigues en el Wi-Fi de tu casa. Abre Remoto, elige la sesión y toca **correr tests**. El resultado llega al teléfono.

**Prepara:** agrega tu comando de pruebas a la lista del proyecto. Si no, se rechaza.

```json title=".claude/settings.json" copy
{ "permissions": { "allow": ["Bash(npm test)"] } }
```

## 3. Retoma lo de ayer

Antes de sentarte, abre la última sesión y pregunta dónde se quedó. Cuando el café esté listo ya sabrás por dónde empezar.

```text title="Mensaje de la mañana" copy
¿En qué nos quedamos ayer? Dime cómo va el trabajo, qué falta y qué debería hacer primero.
```

## 4. Ordena varios proyectos

El sitio, la API y el proyecto personal están abiertos. ClaudeWatch los reúne con su rama y su última actividad, y así notas el que terminó hace veinte minutos.

**Prepara:** dale a cada tarea su propio worktree. El nombre de la rama es la etiqueta que lees en el teléfono.

## 5. Lee y contesta lado a lado en iPhone Duo

Ábrelo y la lista se queda a la izquierda mientras la conversación ocupa la derecha. Ciérralo y vuelves a una sola sesión en la pantalla exterior.

<figure class="wide-shot">
<img src="/img/demo-duo-open.webp" width="1320" height="928" loading="lazy" decoding="async" alt="ClaudeWatch en un iPhone Duo abierto, con la lista de sesiones junto a una terminal">
<figcaption>La pantalla interior de iPhone Duo con la lista y una sesión abierta. Pantalla en inglés.</figcaption>
</figure>

## 6. Revisa antes de empezar algo grande

Son las cuatro de la tarde y quieres lanzar una migración. Mira primero la estimación de uso. Si las últimas cinco horas fueron pesadas, empieza después del reinicio.

**Ten en cuenta:** la cifra es una estimación hecha con el historial de tu Mac. Para el número exacto de tu plan, ejecuta `/usage` en Claude Code.
