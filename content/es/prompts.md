---
key: prompts
kind: guide
path: /es/guias/mensajes-para-claude-code/
topic: Plantillas
order: 1
title: 15 mensajes para Claude Code, listos para copiar
seo_title: 15 mensajes para Claude Code listos para copiar
description: Plantillas para entender un proyecto, planear, corregir errores, revisar cambios y cerrar el día con Claude Code. Copia, cambia los corchetes y envía.
deck: Cada uno dice qué quieres, qué no se toca y cómo se comprueba. Cambia lo que está entre corchetes y envíalo.
date: 2026-12-20
updated: 2026-12-20
cta_title: Envía el siguiente desde tu iPhone
cta_body: Elige una sesión en ClaudeWatch, escribe el mensaje y sigue el resultado sin volver al escritorio.
related:
- tips
- claude-md
- stuck
sources:
- [Documentación de Claude Code: biblioteca de mensajes (en inglés)](https://code.claude.com/docs/en/prompt-library)
- [Documentación de Claude Code: buenas prácticas (en inglés)](https://code.claude.com/docs/en/best-practices)
- [Documentación de Claude Code: skills (en inglés)](https://code.claude.com/docs/en/skills)
---
::: answer Cómo usarlos
Copia uno, cambia los corchetes y pégalo en tu sesión. Si ya tienes el archivo, el error o la captura, dáselo en lugar de describirlo: escribe `@` y la ruta, o pega la imagen.
:::

## Antes de tocar el código

### 1. Entender un proyecto que no conoces

```text title="Un mapa del proyecto" copy
Explícame este proyecto en una página: qué hace, sus carpetas principales y qué recorre una petición desde que entra hasta que sale. Cita los archivos. No cambies nada.
```

### 2. Pensar en voz alta
Sirve cuando sabes lo que quieres, pero no cómo debe funcionar.

```text title="Que te entreviste" copy
Quiero [agregar cupones de descuento] y todavía no lo he pensado bien. Entrévistame hasta que puedas escribir la especificación y guárdala en SPEC.md. No escribas código.
```

Después abre una sesión nueva y pídele que construya lo que dice `SPEC.md`.

### 3. Ver el plan primero

```text title="Plan sin cambios" copy
Planea cómo [cobrar en varias monedas]. Lista los archivos que tocarías, en qué orden y qué podría romperse. No edites nada hasta que te diga.
```

### 4. Borrar sin sorpresas

```text title="Antes de borrar" copy
¿Qué se rompería si borro [la función retryWithBackoff]? Busca también en la configuración, las pruebas y los textos. Solo contesta, no la borres.
```

## Para construir

### 5. Corregir un error con una prueba
Di el síntoma y cuándo pasa. La prueba que falla es la que después demuestra que quedó.

```text title="Error con prueba" copy
[La sesión se cierra] cuando [pasan 30 minutos sin actividad]. Escribe una prueba que falle por eso, corrige la causa y enséñame la salida de la prueba antes y después.
```

### 6. Seguir lo que ya existe

```text title="Igual que este otro" copy
Construye [la página de facturas] con la misma estructura que [src/pages/Pedidos.tsx]: mismos nombres, mismo manejo de errores. Sin librerías nuevas.
```

### 7. Copiar un diseño
Pega la captura junto con el mensaje. Claude necesita una forma de ver el resultado, como la app de escritorio o la extensión de Chrome.

```text title="De una captura a la pantalla" copy
Construye este diseño. Toma una captura del resultado, compárala con la original y corrige las diferencias antes de decirme que terminaste.
```

### 8. Pedir la versión completa
Claude suele construir lo mínimo que cumple lo que pediste. Si quieres más, dilo.

```text title="Sin quedarse corto" copy
Construye [la página de ajustes]. Sé ambicioso: estados vacíos y de error, que guarde de verdad y que se pueda usar con el teclado, no solo el diseño.
```

## Para revisar

### 9. Revisar antes del commit

```text title="Segunda mirada" copy
Revisa mis cambios sin confirmar. Dime qué te parece riesgoso, de lo más grave a lo más leve, con archivo y línea. No corrijas nada.
```

### 10. Un revisor que no escribió el código
Si no vio la conversación, juzga el resultado y no las intenciones.

```text title="Comparar con la especificación" copy
Usa un subagente nuevo, que no haya visto esta conversación, para comparar los cambios con SPEC.md. Que revise cada requisito y reporte solo lo que afecte el funcionamiento. Nada de estilo.
```

### 11. Pedir pruebas, no promesas

```text title="Enséñame la salida" copy
Antes de decir que terminaste, ejecuta [npm test] y pega el final de la salida. Si algo no lo pudiste comprobar, dímelo.
```

### 12. Escribir el pull request

```text title="Descripción del cambio" copy
Escribe la descripción del pull request: qué cambia, por qué, cómo probarlo y qué riesgo tiene. Máximo 150 palabras, sin repetir la lista de archivos.
```

## Cuando algo sale mal

### 13. Corregir el rumbo sin tirar todo

```text title="Así no" copy
Así no: [la función debe seguir aceptando los mismos parámetros]. Conserva [las pruebas nuevas], deshaz el resto de tus cambios y prueba otro enfoque.
```

### 14. Ir a la causa

```text title="La causa, no el parche" copy
Este es el error: [pega aquí el error completo]. Explícame por qué pasa antes de cambiar nada. Después corrige la causa y comprueba que ya no aparece.
```

## Para cerrar

### 15. Dejar lista la próxima sesión

```text title="Cierre del día" copy
Escribe en NOTAS.md qué hicimos, qué falta y qué decidimos. Luego propón hasta tres líneas para CLAUDE.md con lo que tuve que corregirte hoy.
```

## Qué tienen en común

| Ingrediente | Cómo se ve en el mensaje |
| - | - |
| Un resultado | "Que guarde de verdad", no "mejora los ajustes" |
| Una referencia | Un archivo, una captura o un error pegado |
| Un límite | "Sin librerías nuevas", "no edites nada" |
| Una comprobación | El comando que debe pasar y su salida |

No hace falta llenar los cuatro cada vez. Si a tu mensaje le falta uno, suele ser la comprobación.

## Convierte el que más uses en un comando

Guárdalo como *skill* y lo tendrás con una diagonal. Crea este archivo en tu proyecto:

```text title=".claude/skills/revisar/SKILL.md" copy
---
description: Revisa los cambios sin confirmar antes de un commit.
---
Revisa mis cambios sin confirmar. Dime qué te parece riesgoso, de lo más grave a lo más leve, con archivo y línea. No corrijas nada.
```

Desde ese momento, `/revisar` hace el trabajo. Si lo guardas en `~/.claude/skills/`, te sirve en todos tus proyectos.

## Cuáles funcionan desde el teléfono

Los que solo leen: 1, 3, 4 y 9. Los que editan o ejecutan comandos necesitan permiso, y desde ClaudeWatch no hay quien lo dé. [Aquí se explica cómo darles solo el espacio necesario](/es/guias/modos-de-permiso-de-claude-code/).
