---
key: second-screen
kind: guide
path: /es/guias/iphone-segunda-pantalla-para-claude-code/
topic: Configurar ClaudeWatch
order: 10
title: Convierte tu iPhone en una segunda pantalla para Claude Code
seo_title: Usa tu iPhone como segunda pantalla para Claude Code
description: Vincula ClaudeWatch con tu Mac, deja el iPhone encendido en una base y usa Siri, widgets y comandos rápidos. Incluye soluciones si no conecta.
deck: El teléfono que está junto a tu teclado es el monitor más barato que tienes. Así se configura para ver el avance de Claude Code, desde la instalación hasta las fallas más comunes.
date: 2026-12-19
updated: 2026-12-20
cta_title: Configúralo en unos minutos
cta_body: Descarga ClaudeWatch, vincúlalo con tu Mac y usa todas las funciones durante la prueba de 5 días.
related:
- uses
- waiting
- remote
sources:
- [ClaudeWatch en App Store](https://apps.apple.com/app/id6760924403)
- [Soporte de ClaudeWatch](/support)
- [CC Status Bar en GitHub](https://github.com/usedhonda/cc-status-bar)
---
::: answer Qué necesitas
Un iPhone con iOS 17 o posterior, una Mac con Claude Code instalado y los dos en la misma red Wi-Fi. ClaudeWatch se descarga gratis e incluye una prueba de 5 días. Después necesitas un plan Pro de pago.
:::

## 1. Instala el asistente en tu Mac

Pega esto en Terminal:

```bash title="Terminal" copy
curl -fsSL https://claudewatch-web.vercel.app/install.sh | bash
```

Conviene leer un script antes de ejecutarlo. [Abre install.sh](/install.sh) en tu navegador y verás cada paso. Instala el asistente en `~/Library/ClaudeWatch` y lo inicia cuando entras a tu sesión de Mac.

## 2. Vincula los dos dispositivos

```bash title="Terminal" copy
~/Library/ClaudeWatch/claudewatch link
```

Tu Mac abre una página con un código QR. En ClaudeWatch, entra en Conectar y escanéalo. Si no puedes usar la cámara, abre Configuración Manual y escribe la dirección, el puerto y el token que aparecen en la página.

Cuida ese código como una contraseña, porque permite leer tus sesiones y mandar mensajes a tu Mac. La página solo se abre en la propia Mac. Vincula en una red de confianza y, si algún día necesitas un código nuevo, este comando desconecta todos los iPhone y crea uno:

```bash title="Terminal" copy
~/Library/ClaudeWatch/claudewatch reset
```

## 3. Deja la pantalla encendida

ClaudeWatch se actualiza mientras está abierta. Para que el iPhone no se duerma, ponlo a cargar y cambia un ajuste:

1. Abre Ajustes y entra en Pantalla y brillo.
2. Toca Bloqueo automático y elige Nunca.
3. Regrésalo a como estaba cuando quites el teléfono de la base.

<figure class="shots">
<img src="/img/preview-home.webp" width="720" height="1565" loading="lazy" decoding="async" alt="Inicio de ClaudeWatch con dos sesiones activas, la estimación de cinco horas y la de la semana">
<img src="/img/preview-sessions.webp" width="720" height="1565" loading="lazy" decoding="async" alt="Detalle de una sesión en ClaudeWatch con los mensajes recientes de Claude">
<figcaption>Inicio muestra lo que está activo. Toca una sesión para leer sus últimos mensajes. Pantallas en inglés.</figcaption>
</figure>

## 4. Elige cada cuánto pregunta

La app consulta a tu Mac cada cinco segundos. En Ajustes puedes elegir entre 2 y 30. Un intervalo más largo basta si solo miras de vez en cuando.

Para ver en vivo si una sesión está en curso o en espera, instala [CC Status Bar](https://github.com/usedhonda/cc-status-bar) en tu Mac. Es una app gratuita de la barra de menús, y ClaudeWatch lee el archivo de estado que guarda.

## Úsala sin escribir

**Comandos rápidos.** En Remoto hay mensajes de un toque para correr las pruebas, corregir errores, explicar, revisar, compilar o ver el estado de Git. Los que cambian archivos o ejecutan programas necesitan una regla. [Así se agrega](/es/guias/modos-de-permiso-de-claude-code/).

**Siri.** Con el iPhone desbloqueado, prueba estas frases. Siri pide confirmación antes de mandar algo.

- "Cómo van mis agentes en ClaudeWatch"
- "Qué necesita Claude en ClaudeWatch"
- "Inicia una sesión de Claude en ClaudeWatch"
- "Cuánto uso de Claude me queda en ClaudeWatch"

**Widget.** Agrega Agentes Activos a la pantalla de inicio en tamaño chico, mediano o grande. Muestra el último estado que leyó la app, así que abre ClaudeWatch cuando quieras el actual.

## Si no conecta

1. **Revisa el Wi-Fi.** Los dos dispositivos deben estar en la misma red. Las redes de invitados y algunas VPN impiden que se vean.
2. **Revisa el asistente.** Ejecuta `~/Library/ClaudeWatch/claudewatch status`.
3. **Reinícialo.** Ejecuta `~/Library/ClaudeWatch/claudewatch restart`. Desde la versión 2.1 el código no cambia, así que un iPhone ya vinculado se reconecta sin volver a escanear.
4. **Vuelve a encontrar tu Mac.** Si cambió su dirección, abre Conectar y toca tu Mac cuando aparezca.
5. **Mira el firewall.** Si el de tu Mac está activo, permite las conexiones entrantes. El asistente usa el puerto 7432.
6. **Lee el registro.** Los errores se guardan en `/tmp/claudewatch-server.err`.

## Si lo instalaste antes de la versión 2.1

Vuelve a correr el instalador y escanea el código QR una vez. Desde entonces tu iPhone sigue vinculado aunque reinicies la Mac. Para saber qué versión tienes, ejecuta `~/Library/ClaudeWatch/claudewatch --version`.

## Para quitarlo

```bash title="Terminal" copy
curl -fsSL https://claudewatch-web.vercel.app/uninstall.sh | bash
```
