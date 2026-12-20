---
key: claude-md
kind: guide
path: /es/guias/claude-md-que-escribir/
topic: Memoria del proyecto
order: 3
title: CLAUDE.md: qué escribir y qué quitar
seo_title: CLAUDE.md: qué escribir, qué quitar y una plantilla corta
description: Qué poner en CLAUDE.md para que Claude Code no repita errores, qué líneas borrar, dónde va cada regla y una plantilla corta para copiar.
deck: Claude Code lee este archivo al empezar cada sesión. Cada línea compite por su atención, así que el mejor suele ser el más corto.
date: 2026-12-20
updated: 2026-12-20
cta_title: Revisa tus sesiones desde el iPhone
cta_body: ClaudeWatch muestra en qué proyecto y en qué rama trabaja cada sesión, con los últimos mensajes.
related:
- prompts
- stuck
- permissions
sources:
- [Documentación de Claude Code: memoria y CLAUDE.md (en inglés)](https://code.claude.com/docs/en/memory)
- [Documentación de Claude Code: buenas prácticas (en inglés)](https://code.claude.com/docs/en/best-practices)
- [Documentación de Claude Code: hooks (en inglés)](https://code.claude.com/docs/en/hooks-guide)
---
::: answer Respuesta corta
Escribe solo lo que Claude no puede averiguar leyendo el código: el comando de pruebas, las decisiones que nadie anotó y lo que ya tuviste que corregir dos veces. Quédate por debajo de 200 líneas. Si una regla no admite excepciones, no va aquí: va en un hook.
:::

## La prueba de dos preguntas

Antes de agregar una línea, pregúntate:

1. ¿Claude podría encontrar esto leyendo el código?
2. ¿De verdad iría a buscarlo?

Si las dos respuestas son sí, déjala fuera.

## Qué se queda y qué se va

| Escríbelo | Quítalo |
| - | - |
| El comando exacto para correr una sola prueba | La lista de carpetas del proyecto |
| "Los errores se crean con `src/lib/errors.ts`" | "Escribe código limpio" |
| "`src/legacy/` sigue en uso, pero no copies su estilo" | Archivos y comandos que ya no existen |
| "Las pruebas de integración necesitan `DATABASE_URL`" | Dos reglas que se contradicen |
| Cómo se publica y quién lo aprueba | Las dependencias, que ya están en `package.json` |

La columna derecha no solo sobra. Si dos instrucciones se contradicen, Claude puede seguir cualquiera de las dos.

## Una plantilla para empezar

Cambia los comandos por los tuyos y borra lo que no aplique.

```text title="CLAUDE.md" copy
# Comandos
- Instalar: pnpm install
- Correr una prueba: pnpm vitest run ruta/al/archivo.test.ts
- Revisar tipos: pnpm tsc --noEmit

# Convenciones
- Los errores se crean con src/lib/errors.ts, nunca como texto suelto
- src/legacy/ sigue en uso, pero no copies su estilo en código nuevo

# Cuidado con
- Las pruebas de integración necesitan DATABASE_URL (ver .env.example)
- Los cambios a la base de datos los aprueba otra persona antes de publicar
```

### Escríbelo para que se pueda comprobar

| En lugar de | Escribe |
| - | - |
| "Formatea bien el código" | "Sangría de 2 espacios" |
| "Prueba tus cambios" | "Ejecuta `npm test` antes de cada commit" |
| "Mantén ordenados los archivos" | "Las rutas de la API van en `src/api/handlers/`" |

## Cuándo agregar una línea

- Claude cometió el mismo error por segunda vez.
- Escribiste en el chat la misma aclaración que la sesión pasada.
- Una revisión encontró algo que Claude debía saber de este proyecto.
- Una persona nueva en el equipo necesitaría el mismo dato.

Puedes pedírselo ahí mismo:

```text title="De corrección a regla" copy
Es la segunda vez que [usas exportaciones por defecto]. Agrega una línea a CLAUDE.md para que no vuelva a pasar y enséñamela antes de guardar.
```

## Dónde va cada cosa

| Lugar | Para qué |
| - | - |
| `CLAUDE.md` en el proyecto | Lo que todo el equipo necesita. Va en Git |
| `CLAUDE.local.md` | Tus preferencias en ese proyecto. Agrégalo a `.gitignore` |
| `~/.claude/CLAUDE.md` | Tus preferencias en todos tus proyectos |
| `.claude/rules/` con `paths:` | Reglas de una sola parte del código. Se cargan cuando Claude trabaja ahí |
| Una *skill* | Un procedimiento con varios pasos, como publicar una versión |
| Un hook o una regla `deny` | Lo que no admite excepciones, como no leer `.env` |

La última fila importa. Claude toma `CLAUDE.md` como contexto y casi siempre lo sigue. "Casi siempre" no alcanza para un archivo con contraseñas. [Aquí hay un ejemplo de reglas `deny`](/es/guias/modos-de-permiso-de-claude-code/).

## Si ya tienes un AGENTS.md

Claude Code lo lee mientras no exista un `CLAUDE.md` ni un `CLAUDE.local.md` en tu carpeta o en las de arriba. Si agregas uno, importa el otro para que lea los dos:

```text title="CLAUDE.md" copy
@AGENTS.md

# Solo para Claude Code
- Antes de cambiar src/billing/, propón un plan
```

## Déjalo corto en diez minutos

1. Si empiezas de cero, ejecuta `/init`. Después, tu trabajo es borrar.
2. Ejecuta `/doctor`. Propone recortar lo que Claude puede deducir del código.
3. Ejecuta `/doctor prompt-audit`. Busca reglas viejas, contradicciones y archivos que ya no existen. Pide la versión 2.1.283 o posterior.
4. Abre una sesión nueva y escribe `/context all`. Tu archivo debe aparecer en **Memory files**.

## Si Claude no hace caso

Escribir IMPORTANTE en mayúsculas rara vez lo arregla. Suele ser una de estas tres cosas:

- **El archivo creció demasiado** y la línea se pierde. Recorta.
- **Otra regla dice lo contrario.** Revisa también tu `~/.claude/CLAUDE.md`.
- **No admite excepciones.** Pásala a un hook, que se ejecuta siempre, lo recuerde Claude o no.
