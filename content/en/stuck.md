---
key: stuck
kind: guide
path: /guides/claude-code-stuck/
topic: Troubleshooting
order: 4
title: Is Claude Code stuck? What each sign means and how to get out
seo_title: Claude Code Stuck? What Each Sign Means and What to Do
description: How to tell whether Claude Code is working, waiting or frozen, what each terminal message means, and how to pick up again without losing your progress.
deck: You almost never need to close the terminal. The last line usually tells you whether to wait, interrupt or start over.
date: 2026-12-20
updated: 2026-12-20
cta_title: See if it's moving from anywhere
cta_body: Open the session in ClaudeWatch and read the latest messages on your iPhone.
related:
- waiting
- limits
- prompts
sources:
- [Claude Code docs: Troubleshooting](https://code.claude.com/docs/en/troubleshooting)
- [Claude Code docs: Error reference](https://code.claude.com/docs/en/errors)
- [Claude Code docs: Checkpointing](https://code.claude.com/docs/en/checkpointing)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices)
---
::: answer Short answer
If you see a countdown, wait: Claude Code retries on its own. If it's working on the wrong thing, press `Esc` and redirect it. If you've already corrected it twice, use `/clear` and write a better prompt. If the window doesn't respond, press `Ctrl+C`, close it and come back with `claude --resume`.
:::

## Read the last line

| What you see | What's happening | What to do |
| - | - | - |
| `Waiting for API response` | At least 20 seconds without any data. It hasn't failed yet | Wait. If it keeps coming back, check your network |
| `retrying in 8s · attempt 2/10` | It's retrying on its own, up to 10 times | Wait |
| `Repeated 529 Overloaded errors` | The service is at capacity for everyone. It doesn't use up your limit | Try again in a few minutes or switch models with `/model` |
| `You've hit your session limit` | Your usage window ran out | Check `/usage`. [Here's how the limits work](/guides/claude-code-usage-limits/) |
| `Context limit reached` | The conversation no longer fits | `/compact` to summarize or `/clear` to start over |
| `Autocompact is thrashing` | Something huge keeps refilling the context | Ask it to read that file in parts |
| A question or a permission prompt | It's waiting for you | Answer it. [To hear about it sooner, set up an alert](/guides/know-when-claude-code-is-waiting/) |

If the service is down for everyone, `status.claude.com` will say so.

## It's working, but on the wrong thing

Don't wait for it to finish. `Esc` stops it and keeps what it has done so far. Redirect it in one sentence:

```text title="After Esc" copy
Stop there. The problem is in [src/auth/], not on the login screen. Undo what you changed outside that folder and continue from there.
```

If you only want to add a detail, don't interrupt. Type it and press `Enter`: it joins the queue and Claude reads it as soon as it can.

## It's going in circles on the same error

Every failed attempt stays in the conversation, and Claude rereads it with every message. That's why a third correction rarely works. The official docs recommend starting over after two.

1. Ask for a summary of what was tried.
2. Run `/clear`.
3. Start with what you learned:

```text title="Fresh prompt" copy
Goal: [each payment is confirmed only once]. We already tried [disabling the button] and [checking the status before charging], and it failed because [the bank sends two notices]. Don't repeat those paths. Explain the cause and propose a plan before you edit.
```

## It broke something that worked

With the prompt empty, press `Esc` twice or type `/rewind`. Pick an earlier point and choose whether to restore the code, the conversation or both.

It has two limits:

- It doesn't restore files that only a terminal command changed.
- It usually doesn't restore what a subagent edited either.

That's what Git is for. Commit before you ask for a big change and you'll always have somewhere to go back to.

## It says it's done, and it isn't

Claude stops when the work *looks* done. Give it something that answers pass or fail:

```text title="A goal it can check" copy
/goal npm test exits with no errors and no file outside src/payments changes, or stop after 20 turns
```

With `/goal`, a separate model checks the condition after every turn, and Claude keeps going until it's met.

## The terminal doesn't respond

1. Press `Ctrl+C` to cancel whatever is running.
2. If nothing happens, close the window.
3. Open another one in the same folder and pick up the conversation:

```bash title="Terminal" copy
claude --resume
```

To go straight back to the most recent one, use `claude --continue`.

## It's slow or using a lot of memory

- `/compact` shrinks the conversation. Close and reopen between big tasks.
- Add large generated folders to `.gitignore`.
- Run `claude --safe-mode`. If that helps, the cause is a plugin, an MCP server or a hook.
- `/doctor` checks your installation and suggests fixes.

## Before you give up on it

A long task can go several minutes without writing any text. Press `Ctrl+T` to see its to-do list, or `Ctrl+O` to see every tool it uses. From your phone, open the session in ClaudeWatch: if new messages appear or the tool count goes up, it's still moving.
