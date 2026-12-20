---
key: parallel
kind: guide
path: /guides/parallel-claude-code-sessions/
topic: Parallel work
order: 5
title: Run several Claude Code sessions without losing track
seo_title: Run Parallel Claude Code Sessions With Git Worktrees
description: Give each Claude Code session its own worktree and name, run some in the background, and see which one needs you. With commands you can copy.
deck: Two sessions in the same folder will overwrite each other's edits sooner or later. A worktree per task, a clear name and one place to look are enough to avoid it.
date: 2026-12-19
updated: 2026-12-19
cta_title: One list for every session
cta_body: ClaudeWatch shows your recent sessions with their project, branch and last messages.
related:
- waiting
- limits
- second-screen
sources:
- [Claude Code docs: Run parallel sessions with worktrees](https://code.claude.com/docs/en/worktrees)
- [Claude Code docs: Manage sessions](https://code.claude.com/docs/en/sessions)
- [Claude Code docs: Agent view](https://code.claude.com/docs/en/agent-view)
---
::: answer Short answer
Start each task with `claude --worktree <name>`. Every session gets its own folder and branch, so edits never collide. Send the ones that don't need you to the background, and check them with `claude agents`.
:::

## One worktree per task

A worktree is a second checkout of the same repository, with its own files and its own branch. Open two terminals in your project and run one command in each:

```bash title="Terminal 1" copy
claude --worktree login-fix
```

```bash title="Terminal 2" copy
claude --worktree search-index
```

Claude Code creates both folders inside your repository:

```text title="Your project"
.claude/worktrees/
├── login-fix/       branch worktree-login-fix
└── search-index/    branch worktree-search-index
```

Add `.claude/worktrees/` to `.gitignore` so they don't show up as new files. If you've never used Claude Code in the repository, run `claude` there once and accept the trust dialog first.

### Bring your local files along

A new worktree contains only what's in Git, so your `.env` isn't there. List the ignored files you want copied in a `.worktreeinclude` file at the root of the project:

```text title=".worktreeinclude" copy
.env
.env.local
```

## Use names you'll recognize tomorrow

"Fix stuff" means nothing in a list of twelve sessions. Name them after the result you want:

```bash title="Terminal" copy
claude -n checkout-tax-rounding
```

Inside an open session, `/rename checkout-tax-rounding` does the same. Later, `claude --resume checkout-tax-rounding` takes you straight back.

## Let some of them run in the background

Not every task needs its own window. Start one in the background and get your terminal back:

```bash title="Terminal" copy
claude --bg "Find out why the date tests fail on Sundays. Don't change code, just explain the cause."
```

Then open the list:

```bash title="Terminal" copy
claude agents
```

Sessions are grouped by what they need: your input, still working, or completed. Press `Space` to read the latest output and reply, or `Enter` to go into the conversation. Anthropic labels this view a research preview, so shortcuts may change.

| To do this | Run |
| - | - |
| Read the latest output | `claude logs <id>` |
| Go into the session | `claude attach <id>` |
| Stop it | `claude stop <id>` |

## Follow them from your iPhone

ClaudeWatch puts your recent sessions in one list, whatever project they belong to. Each row shows the project, the Git branch, the messages and the tool calls. Since the branch carries the name of the worktree, a good name in the terminal is a good label on the phone.

On iPhone Duo, the list stays on the left while you read a session on the right.

## How many is too many?

Each session spends your plan on its own. Ten at once use it about ten times as fast, and you still have to review ten results. Start with two: one that needs your judgment and one that can run alone. Add a third when you notice you're waiting.

## Close up properly

When you leave a worktree session, Claude Code checks for unsaved work. If there are changes or commits, it asks whether to keep the folder. Removing it deletes the branch too, so commit what you want first. Ignored files such as `.env` don't count as work, and they go with the folder.
