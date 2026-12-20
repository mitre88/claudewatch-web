---
key: uses
kind: uses
path: /guides/ways-to-use/
topic: Ways to use it
order: 12
title: Six ways to use ClaudeWatch during your day
seo_title: Ways to Use ClaudeWatch With Claude Code on iPhone
description: Real situations where ClaudeWatch helps: long refactors, test runs, the sofa, several projects, iPhone Duo and the last check before a big task.
deck: What to set up, what to ask and where the limit is in each case.
date: 2026-12-19
updated: 2026-12-19
cta_title: Try one of these today
cta_body: The 5-day trial includes every feature, so you can test it with your own projects.
related:
- second-screen
- permissions
- tips
sources:
- [ClaudeWatch on the App Store](https://apps.apple.com/app/id6760924403)
- [Claude Code docs: Permission modes](https://code.claude.com/docs/en/permission-modes)
---
## 1. Watch a long refactor without switching windows

Claude is halfway through forty files and you want to keep reading the spec. Put the iPhone on a stand with ClaudeWatch open. A look tells you if the session is still moving and what it did last.

**Set up:** Auto-Lock on Never and the phone on a charger.

**Good to know:** the app updates while it's on screen. If you leave the room, use [Remote Control](/guides/claudewatch-vs-remote-control/) instead.

## 2. Get the test results from the sofa

You stepped away, still on your home Wi-Fi. Open Remote, pick the session and tap **run tests**. The output arrives on the phone.

**Set up:** add your test command to the project's allow list, or the run will be denied.

```json title=".claude/settings.json" copy
{ "permissions": { "allow": ["Bash(npm test)"] } }
```

## 3. Pick up yesterday's thread

Before you sit down, open the last session and ask where it stopped. By the time the coffee is ready, you know what comes first.

```text title="Morning prompt" copy
Where did we stop yesterday? Give me the state of the work, what's left, and the first thing I should do.
```

## 4. Keep several projects straight

The site, the API and the side project are all open. ClaudeWatch lists them together with the branch and the last activity, so you notice the one that finished twenty minutes ago.

**Set up:** give every task its own worktree. The branch name becomes the label you read on the phone.

## 5. Read and reply side by side on iPhone Duo

Unfold it and the session list stays on the left while the conversation fills the right. Fold it and you're back to one session on the outer screen.

<figure class="wide-shot">
<img src="/img/demo-duo-open.webp" width="1320" height="928" loading="lazy" decoding="async" alt="ClaudeWatch on an open iPhone Duo, with the session list next to a terminal">
<figcaption>The inner display of iPhone Duo with the list and one session open.</figcaption>
</figure>

## 6. Check before you start something big

It's four in the afternoon and you want to launch a migration. Look at the usage estimate first. If the last five hours were heavy, start after the reset.

**Good to know:** the figure is an estimate from your Mac's history. For your plan's exact numbers, run `/usage` in Claude Code.
