---
key: parallel
kind: guide
path: /es/guias/sesiones-en-paralelo-de-claude-code/
topic: Trabajo en paralelo
order: 7
title: Varias sesiones de Claude Code sin perder el hilo
seo_title: Sesiones de Claude Code en paralelo con git worktrees
description: Dale a cada sesión de Claude Code su propia carpeta y nombre, manda algunas al segundo plano y mira cuál te necesita. Con comandos para copiar.
deck: Dos sesiones en la misma carpeta tarde o temprano se pisan los cambios. Para evitarlo bastan un worktree por tarea, un nombre claro y un solo lugar donde mirar.
date: 2026-12-19
updated: 2026-12-19
cta_title: Una lista para todas tus sesiones
cta_body: ClaudeWatch muestra tus sesiones recientes con su proyecto, su rama y los últimos mensajes.
related:
- waiting
- limits
- second-screen
sources:
- [Documentación de Claude Code: worktrees (en inglés)](https://code.claude.com/docs/en/worktrees)
- [Documentación de Claude Code: sesiones (en inglés)](https://code.claude.com/docs/en/sessions)
- [Documentación de Claude Code: agent view (en inglés)](https://code.claude.com/docs/en/agent-view)
---
::: answer Respuesta corta
Empieza cada tarea con `claude --worktree <nombre>`. Cada sesión tiene su propia carpeta y su propia rama, así que los cambios no chocan. Manda al segundo plano las que no te necesitan y revísalas con `claude agents`.
:::

## Un worktree por tarea

Un worktree es otra copia de trabajo del mismo repositorio, con sus archivos y su rama. Abre dos terminales en tu proyecto y ejecuta un comando en cada una:

```bash title="Terminal 1" copy
claude --worktree arreglo-login
```

```bash title="Terminal 2" copy
claude --worktree indice-busqueda
```

Claude Code crea las dos carpetas dentro de tu repositorio:

```text title="Tu proyecto"
.claude/worktrees/
├── arreglo-login/      rama worktree-arreglo-login
└── indice-busqueda/    rama worktree-indice-busqueda
```

Agrega `.claude/worktrees/` a `.gitignore` para que no aparezcan como archivos nuevos. Si nunca has usado Claude Code en ese repositorio, ejecuta `claude` ahí una vez y acepta el aviso de confianza.

### Lleva tus archivos locales

Un worktree nuevo solo trae lo que está en Git, así que tu `.env` no viene. Escribe los archivos ignorados que quieres copiar en `.worktreeinclude`, en la raíz del proyecto:

```text title=".worktreeinclude" copy
.env
.env.local
```

## Usa nombres que reconozcas mañana

"Arreglar cosas" no dice nada en una lista de doce sesiones. Nómbralas por el resultado que buscas:

```bash title="Terminal" copy
claude -n redondeo-iva-checkout
```

Dentro de una sesión abierta, `/rename redondeo-iva-checkout` hace lo mismo. Después, `claude --resume redondeo-iva-checkout` te lleva directo de vuelta.

## Deja que algunas trabajen de fondo

No toda tarea necesita su ventana. Empieza una en segundo plano y recupera tu terminal:

```bash title="Terminal" copy
claude --bg "Averigua por qué fallan las pruebas de fechas los domingos. No cambies código, solo explica la causa."
```

Luego abre la lista:

```bash title="Terminal" copy
claude agents
```

Las sesiones se agrupan según lo que necesitan: tu respuesta, en proceso o terminadas. Presiona `Espacio` para leer lo último y contestar, o `Enter` para entrar en la conversación. Anthropic la presenta como una vista preliminar, así que los atajos pueden cambiar.

| Para | Ejecuta |
| - | - |
| Leer lo último | `claude logs <id>` |
| Entrar en la sesión | `claude attach <id>` |
| Detenerla | `claude stop <id>` |

## Síguelas desde tu iPhone

ClaudeWatch reúne tus sesiones recientes en una lista, sin importar el proyecto. Cada fila muestra el proyecto, la rama de Git, los mensajes y las herramientas usadas. Como la rama lleva el nombre del worktree, un buen nombre en la terminal es una buena etiqueta en el teléfono.

En iPhone Duo, la lista se queda a la izquierda mientras lees una sesión a la derecha.

## ¿Cuántas son demasiadas?

Cada sesión gasta de tu plan por su cuenta. Diez a la vez lo consumen unas diez veces más rápido, y además tienes que revisar diez resultados. Empieza con dos: una que necesite tu criterio y otra que pueda avanzar sola. Agrega la tercera cuando notes que estás esperando.

## Cierra bien

Al salir de una sesión con worktree, Claude Code busca trabajo sin guardar. Si hay cambios o commits, te pregunta si quieres conservar la carpeta. Al quitarla también se borra la rama, así que antes confirma lo que te interese. Los archivos ignorados, como `.env`, no cuentan como trabajo y se van con la carpeta.
