---
key: second-screen
kind: guide
path: /guides/iphone-second-screen-claude-code/
topic: ClaudeWatch setup
order: 10
title: Turn your iPhone into a second screen for Claude Code
seo_title: Use Your iPhone as a Second Screen for Claude Code
description: Pair ClaudeWatch with your Mac, keep it awake on a stand, and use Siri, widgets and quick commands. Includes fixes for the usual connection problems.
deck: The phone beside your keyboard is the cheapest monitor you own. This is the setup that keeps Claude Code's progress on it, from the first install to the fixes you may need.
date: 2026-12-19
updated: 2026-12-20
cta_title: Set it up in a few minutes
cta_body: Download ClaudeWatch, pair it with your Mac and use every feature during the 5-day trial.
related:
- uses
- waiting
- remote
sources:
- [ClaudeWatch on the App Store](https://apps.apple.com/app/id6760924403)
- [ClaudeWatch support](/support)
- [CC Status Bar on GitHub](https://github.com/usedhonda/cc-status-bar)
---
::: answer What you need
An iPhone with iOS 17 or later, a Mac with Claude Code installed, and both on the same Wi-Fi. ClaudeWatch is free to download and includes a 5-day trial. After that it needs a paid Pro plan.
:::

## 1. Install the helper on your Mac

Paste this into Terminal:

```bash title="Terminal" copy
curl -fsSL https://claudewatch-web.vercel.app/install.sh | bash
```

It's a good habit to read a script before running it. [Open install.sh](/install.sh) in your browser and you'll see each step. It puts the helper in `~/Library/ClaudeWatch` and starts it when you log in.

## 2. Pair the two devices

```bash title="Terminal" copy
~/Library/ClaudeWatch/claudewatch link
```

Your Mac opens a page with a QR code. In ClaudeWatch, go to Connect and scan it. If the camera isn't an option, open Manual Setup and type the address, port and token shown on the page.

Treat that code like a password, because it lets a device read your sessions and send prompts to your Mac. The page opens only on the Mac itself. Pair on a network you trust, and if you ever need a new code, this command disconnects every iPhone and creates one:

```bash title="Terminal" copy
~/Library/ClaudeWatch/claudewatch reset
```

## 3. Keep the screen on

ClaudeWatch updates while it's open. To stop the iPhone from sleeping, put it on a charger and change one setting:

1. Open Settings, then Display & Brightness.
2. Tap Auto-Lock and choose Never.
3. Change it back when you take the phone off the stand.

<figure class="shots">
<img src="/img/preview-home.webp" width="720" height="1565" loading="lazy" decoding="async" alt="ClaudeWatch home screen with two active sessions, the five-hour estimate and the weekly estimate">
<img src="/img/preview-sessions.webp" width="720" height="1565" loading="lazy" decoding="async" alt="Session detail in ClaudeWatch with the recent messages from Claude">
<figcaption>Home shows what's active. Tap a session to read its latest messages.</figcaption>
</figure>

## 4. Choose how often it checks

By default the app asks your Mac for news every five seconds. In Settings you can go from 2 to 30. A longer interval is fine if you only look now and then.

For live Running and Waiting labels, install [CC Status Bar](https://github.com/usedhonda/cc-status-bar) on your Mac. It's a free menu bar app, and ClaudeWatch reads the status file it keeps.

## Use it without typing

**Quick commands.** In Remote you'll find one-tap prompts to run the tests, fix errors, explain, review, build or check Git status. Commands that change files or run programs need an allow rule. [Here's how to add one](/guides/claude-code-permission-modes/).

**Siri.** With the iPhone unlocked, try these phrases. Siri asks for confirmation before it sends anything.

- "How are my agents in ClaudeWatch"
- "What does Claude need in ClaudeWatch"
- "Start a Claude session in ClaudeWatch"
- "How much Claude usage is left in ClaudeWatch"

**Widget.** Add Active Agents to the Home Screen in small, medium or large. It shows the last state the app read, so open ClaudeWatch when you want the current one.

## If it doesn't connect

1. **Check the Wi-Fi.** Both devices must be on the same network. Guest networks and some VPNs keep devices from seeing each other.
2. **Check the helper.** Run `~/Library/ClaudeWatch/claudewatch status`.
3. **Restart it.** Run `~/Library/ClaudeWatch/claudewatch restart`. From version 2.1 the code stays the same, so a paired iPhone reconnects without a new scan.
4. **Find your Mac again.** If its address changed, open Connect and tap your Mac when it appears.
5. **Look at the firewall.** If your Mac's firewall is on, allow incoming connections. The helper uses port 7432.
6. **Read the log.** Errors are saved in `/tmp/claudewatch-server.err`.

## If you installed it before version 2.1

Run the installer again and scan the QR code once. From then on your iPhone stays paired when the Mac restarts. To see which version you have, run `~/Library/ClaudeWatch/claudewatch --version`.

## To remove it

```bash title="Terminal" copy
curl -fsSL https://claudewatch-web.vercel.app/uninstall.sh | bash
```
