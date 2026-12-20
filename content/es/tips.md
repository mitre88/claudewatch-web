---
key: tips
kind: tips
path: /es/guias/trucos/
topic: Trucos
order: 11
title: 20 trucos de Claude Code para usar hoy
seo_title: 20 trucos y atajos de Claude Code que vale la pena guardar
description: Trucos cortos de Claude Code, revisados con la documentación oficial: mejores mensajes, atajos, menos gasto, sesiones en paralelo y uso desde el iPhone.
deck: Cada uno se prueba en menos de un minuto. Copia el comando, úsalo una vez y quédate con los que te sirvan.
date: 2026-12-19
updated: 2026-12-19
cta_title: Síguelo desde tu iPhone
cta_body: Vincula ClaudeWatch con tu Mac y mira tus sesiones sin cambiar de ventana.
related:
- limits
- permissions
- uses
sources:
- [Documentación de Claude Code: modo interactivo (en inglés)](https://code.claude.com/docs/en/interactive-mode)
- [Documentación de Claude Code: comandos (en inglés)](https://code.claude.com/docs/en/commands)
- [Documentación de Claude Code: controlar el costo (en inglés)](https://code.claude.com/docs/en/costs)
- [Documentación de Claude Code: sesiones (en inglés)](https://code.claude.com/docs/en/sessions)
---
## Pide mejor

### 1. Dale una forma de comprobar su trabajo
Di cómo sabrás que terminó: una prueba que debe pasar, un resultado esperado, una captura que debe igualar. Claude detecta sus errores cuando tiene con qué comparar.

```text title="Ejemplo" copy
Agrega 10% de descuento a pedidos de más de $1,000. Está listo cuando npm test pasa y un pedido de exactamente $1,000 no recibe descuento.
```

### 2. Nombra el archivo
"Agrega validación a la función de login en auth.ts" llega más rápido que "mejora el login". Escribe `@` para autocompletar la ruta.

### 3. Si tienes dudas, primero el plan
Presiona `Shift+Tab` hasta ver el modo plan. Recibes una propuesta para corregir antes de que cambie un archivo.

### 4. Escribe los mensajes largos en tu editor
`Ctrl+G` abre el mensaje en tu editor de texto. Es más cómodo que pelear con los saltos de línea en la terminal.

### 5. Pregunta aparte
`/btw` contesta una duda rápida sobre la sesión sin agregarla a la conversación.

```text title="Claude Code" copy
/btw ¿qué archivo cambiaste primero?
```

## No pierdas el control

### 6. Detén a tiempo
`Esc` interrumpe a Claude y conserva lo que lleva hecho. Corrige el rumbo en una oración y sigue.

### 7. Regresa en el tiempo
Con el mensaje vacío, presiona `Esc` dos veces para abrir el menú de retroceso. Puedes recuperar la conversación, el código o los dos.

### 8. Ejecuta un comando sin salir
Empieza con `!` para usar la terminal. El resultado entra en la sesión y Claude puede aprovecharlo.

```text title="Claude Code" copy
! git status
```

### 9. Lee lo que cambió
`/diff` muestra los cambios de tu carpeta de trabajo, incluidos los que ha hecho Claude.

### 10. Guarda un mensaje a medias
`Ctrl+S` aparta tu borrador. Presiónalo otra vez con el mensaje vacío para recuperarlo.

## Gasta menos

### 11. Limpia entre tareas
La conversación de la tarea anterior hace más pesado cada mensaje nuevo. Ponle nombre al salir y podrás volver.

```text title="Claude Code" copy
/clear exportar-facturas
```

### 12. Compacta con instrucciones
Di qué tiene que sobrevivir al resumen.

```text title="Claude Code" copy
/compact conserva los nombres de las pruebas que fallan y las decisiones que tomamos
```

### 13. Mira qué llena el contexto
`/context` dibuja un mapa de lo que ocupa espacio y sugiere qué recortar.

### 14. Ten tus límites a la vista
Pide una línea de estado con tus palabras y Claude Code escribe el script.

```text title="Claude Code" copy
/statusline muestra el porcentaje de uso de cinco horas y el semanal
```

## Trabaja con más de una

### 15. Una carpeta por tarea
`claude --worktree <nombre>` crea una copia de trabajo y una rama aparte. [Aquí está el método completo](/es/guias/sesiones-en-paralelo-de-claude-code/).

### 16. Manda trabajo al segundo plano
`Ctrl+B` pasa un comando en ejecución al segundo plano. `/background` hace lo mismo con toda la sesión y te devuelve la terminal.

### 17. Encuentra la sesión que espera
`claude agents` agrupa las sesiones en segundo plano según lo que necesitan de ti.

## Desde tu iPhone

### 18. Pide texto que quepa en la pantalla
El teléfono es bueno para decidir y malo para leer diffs. Pon la extensión en el mensaje.

```text title="Corto a propósito" copy
Resume los cambios de hoy en cinco líneas. Termina con la única decisión que necesitas de mí.
```

### 19. Permite antes los comandos seguros
Un mensaje enviado desde ClaudeWatch no puede detenerse a pedir permiso. Agrega tu comando de pruebas a la lista y va a correr. [Mira el punto de partida](/es/guias/modos-de-permiso-de-claude-code/).

### 20. Pregúntale a Siri mientras te sirves un café
Con el iPhone desbloqueado: "Cómo van mis agentes en ClaudeWatch". Te dice qué está activo sin abrir la app.
