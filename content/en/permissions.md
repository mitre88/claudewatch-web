---
key: permissions
kind: guide
path: /guides/claude-code-permission-modes/
topic: Permissions
order: 6
title: Claude Code permission modes, and what your phone can't approve
seo_title: Claude Code Permission Modes: Auto, Plan, Manual and More
description: What each Claude Code permission mode allows, why a prompt sent from your phone is denied, and a small set of allow rules that fixes it safely.
deck: The same prompt can run straight through at your desk and fail from your iPhone. The permission mode is the reason, and two lines in a settings file usually solve it.
date: 2026-12-19
updated: 2026-12-19
cta_title: Send the next prompt from your iPhone
cta_body: Pick a session in ClaudeWatch and ask for a summary, a review or a test run.
related:
- remote
- waiting
- tips
sources:
- [Claude Code docs: Choose a permission mode](https://code.claude.com/docs/en/permission-modes)
- [Claude Code docs: Configure permissions](https://code.claude.com/docs/en/permissions)
- [Claude Code docs: Run Claude Code programmatically](https://code.claude.com/docs/en/headless)
---
::: answer Short answer
In the terminal, current versions of Claude Code start in auto mode, where a classifier reviews actions instead of asking you. A prompt sent from ClaudeWatch runs through `claude -p`, which starts in Manual mode and denies whatever would need your approval. Add allow rules for the commands you trust.
:::

## The six modes

Press `Shift+Tab` to move through the modes available in your session.

| Mode | Runs without asking | Good for |
| - | - | - |
| Manual (`default`) | Reading files in your project | Sensitive work, code you don't know |
| Accept edits (`acceptEdits`) | Reading, editing, and commands such as `mkdir` or `mv` | Changes you review as you go |
| Plan (`plan`) | Reading and exploring | Deciding before touching anything |
| Auto (`auto`) | Everything, with a safety review in the background | Long tasks |
| Don't ask (`dontAsk`) | Only what you approved in advance. The rest is denied | Scripts and CI |
| Bypass (`bypassPermissions`) | Nearly everything, with no review | Isolated containers and virtual machines |

Auto mode became the starting mode for the terminal and VS Code in version 2.1.283. It still refuses some things by default, such as force pushes, production deploys and `curl | bash`.

## Why the phone is different

When you type at your desk, Claude Code can stop and ask. When ClaudeWatch sends a prompt, your Mac runs it as a separate command:

```text title="What runs on your Mac"
claude -p --resume <session> "your prompt"
```

There's no one at that prompt to say yes. Since version 2.1.302, these runs start in Manual mode, so a call that needs approval is denied and Claude works with what it has. The mode you were using at your desk doesn't carry over, except for plan mode.

## Give it just enough room

Open `.claude/settings.json` in your project and list the commands you'd approve every time:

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

Change the commands to the ones your project uses. Three rules of thumb:

- **Write the exact command.** `Bash(npm test)` allows that and nothing else. A `*` covers whatever comes in its place, so put it after the subcommand, as in `Bash(npm run *)`.
- **Deny wins.** A deny rule blocks in every mode, including bypass.
- **Trust the folder first.** Allow rules saved in a project apply only after you run `claude` there once and accept the trust dialog.

You can see and edit the active rules with `/permissions`.

## Prompts that work well from a phone

Reading and explaining need no extra permission, and they're also what reads best on a small screen:

```text title="Where are we?" copy
Summarize what changed in this session and list what's still open.
```

```text title="Second opinion" copy
Review the uncommitted changes. Point out bugs and missing tests. Don't edit anything.
```

```text title="First failure" copy
Run the tests and explain the first failure in three sentences. Don't fix it yet.
```

The last one needs your test command in the allow list.

## Keep these for the keyboard

Migrations, deletions, deploys and anything that touches credentials deserve a full screen and your attention. If you want Claude to work alone on that kind of task, do it inside a container and keep `--dangerously-skip-permissions` there.
