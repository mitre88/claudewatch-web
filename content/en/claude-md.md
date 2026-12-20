---
key: claude-md
kind: guide
path: /guides/what-to-put-in-claude-md/
topic: Project memory
order: 3
title: CLAUDE.md: what to write and what to remove
seo_title: What to Put in CLAUDE.md, What to Cut, and a Template
description: What to put in CLAUDE.md so Claude Code stops repeating mistakes, which lines to delete, where each rule belongs, and a short template to copy.
deck: Claude Code reads this file at the start of every session. Every line competes for its attention, so the best one is usually the shortest.
date: 2026-12-20
updated: 2026-12-20
cta_title: Check your sessions from your iPhone
cta_body: ClaudeWatch shows which project and branch each session is working on, with its latest messages.
related:
- prompts
- stuck
- permissions
sources:
- [Claude Code docs: Memory and CLAUDE.md](https://code.claude.com/docs/en/memory)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices)
- [Claude Code docs: Hooks](https://code.claude.com/docs/en/hooks-guide)
---
::: answer Short answer
Write only what Claude can't work out from the code: the test command, the decisions nobody wrote down, and anything you've had to correct twice. Stay under 200 lines. If a rule can't have exceptions, it doesn't go here. It goes in a hook.
:::

## The two-question test

Before you add a line, ask yourself:

1. Could Claude find this by reading the code?
2. Would it actually go and look?

If both answers are yes, leave it out.

## What stays and what goes

| Write it | Remove it |
| - | - |
| The exact command to run a single test | The list of folders in the project |
| "Create errors with `src/lib/errors.ts`" | "Write clean code" |
| "`src/legacy/` is still live, but don't copy its style" | Files and commands that no longer exist |
| "Integration tests need `DATABASE_URL`" | Two rules that contradict each other |
| How releases go out and who approves them | Dependencies, which are already in `package.json` |

The right-hand column isn't just clutter. When two instructions contradict each other, Claude may follow either one.

## A template to start from

Swap in your own commands and delete what doesn't apply.

```text title="CLAUDE.md" copy
# Commands
- Install: pnpm install
- Run one test: pnpm vitest run path/to/file.test.ts
- Check types: pnpm tsc --noEmit

# Conventions
- Create errors with src/lib/errors.ts, never as raw strings
- src/legacy/ is still live, but don't copy its style into new code

# Watch out for
- Integration tests need DATABASE_URL (see .env.example)
- Someone else approves database changes before they ship
```

### Write it so it can be checked

| Instead of | Write |
| - | - |
| "Format the code properly" | "Use 2-space indentation" |
| "Test your changes" | "Run `npm test` before every commit" |
| "Keep files organized" | "API handlers live in `src/api/handlers/`" |

## When to add a line

- Claude made the same mistake a second time.
- You typed the same clarification you typed last session.
- A review caught something Claude should have known about this project.
- A new teammate would need the same fact.

You can ask for it on the spot:

```text title="From correction to rule" copy
That's the second time you've [used default exports]. Add a line to CLAUDE.md so it doesn't happen again, and show it to me before you save.
```

## Where each thing belongs

| Place | What it's for |
| - | - |
| `CLAUDE.md` in the project | What the whole team needs. Goes in Git |
| `CLAUDE.local.md` | Your preferences for that project. Add it to `.gitignore` |
| `~/.claude/CLAUDE.md` | Your preferences for all your projects |
| `.claude/rules/` with `paths:` | Rules for one part of the code. They load when Claude works there |
| A *skill* | A procedure with several steps, like cutting a release |
| A hook or a `deny` rule | Whatever can't have exceptions, like never reading `.env` |

The last row matters. Claude treats `CLAUDE.md` as context and nearly always follows it. "Nearly always" isn't enough for a file full of passwords. [Here's an example of `deny` rules](/guides/claude-code-permission-modes/).

## If you already have an AGENTS.md

Claude Code reads it as long as there's no `CLAUDE.md` or `CLAUDE.local.md` in your folder or the ones above it. If you add one, import the other so both are read:

```text title="CLAUDE.md" copy
@AGENTS.md

# Only for Claude Code
- Propose a plan before changing src/billing/
```

## Trim it in ten minutes

1. Starting from zero? Run `/init`. After that, your job is deleting.
2. Run `/doctor`. It suggests cutting what Claude can work out from the code.
3. Run `/doctor prompt-audit`. It looks for old rules, contradictions and files that no longer exist. It needs version 2.1.283 or later.
4. Open a new session and type `/context all`. Your file should be listed under **Memory files**.

## If Claude ignores a line

Writing IMPORTANT in capitals rarely fixes it. It's usually one of three things:

- **The file grew too long** and the line gets lost. Trim it.
- **Another rule says the opposite.** Check your `~/.claude/CLAUDE.md` too.
- **It can't have exceptions.** Move it to a hook, which runs every time whether or not Claude remembers.
