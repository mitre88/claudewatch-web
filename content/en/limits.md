---
key: limits
kind: guide
path: /guides/claude-code-usage-limits/
topic: Usage
order: 5
title: Claude Code usage limits: the two clocks behind them
seo_title: Claude Code Usage Limits: 5-Hour Window and Weekly Cap
description: When the five-hour window starts, when the weekly limit resets, how to see what you have left, and the habits that make your Claude Code usage last.
deck: There are two clocks. One starts with your first message. The other belongs to your account and ignores when you start. Knowing which one stopped you tells you what to do next.
date: 2026-12-19
updated: 2026-12-19
cta_title: A rough gauge on your iPhone
cta_body: ClaudeWatch estimates your last five hours and your week from the Claude Code history on your Mac.
related:
- tips
- parallel
- waiting
sources:
- [Claude Help Center: How do usage and length limits work?](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)
- [Claude Code docs: Manage costs effectively](https://code.claude.com/docs/en/costs)
- [Claude Code docs: Wait for a usage limit to reset](https://code.claude.com/docs/en/interactive-mode#wait-for-a-usage-limit-to-reset)
- [Claude Code docs: Customize your status line](https://code.claude.com/docs/en/statusline)
- [Anthropic: Claude Opus 5.5](https://www.anthropic.com/claude-opus-5-5)
---
::: answer Short answer
Paid plans have a five-hour limit that starts with your first message and resets in full five hours later. They also have a weekly limit that resets at a fixed time assigned to your account. Claude Code, claude.ai and the desktop app spend from the same two. Run `/usage` to see both.
:::

## The two clocks

<figure class="clocks">
<div class="clock">
<p class="clock-name">Five-hour limit</p>
<div class="clock-track" role="img" aria-label="Example: a first message at 9:10 AM opens the window, which resets in full at 2:10 PM."><span class="clock-fill"></span><span class="clock-mark" style="--at:0%">9:10 AM<small>first message</small></span><span class="clock-mark clock-end" style="--at:100%">2:10 PM<small>full reset</small></span></div>
</div>
<div class="clock">
<p class="clock-name">Weekly limit</p>
<div class="clock-track clock-week" role="img" aria-label="The weekly limit resets at the same day and time every week, whatever time you start."><span class="clock-fill"></span><span class="clock-mark" style="--at:0%">Your reset<small>fixed day and time</small></span><span class="clock-mark clock-end" style="--at:100%">Next reset<small>one week later</small></span></div>
</div>
<figcaption>The first clock moves with you. The second doesn't.</figcaption>
</figure>

**The five-hour limit** opens with your first message. If you send it at 9:10 AM, it resets at 2:10 PM. A light prompt at 8:00 AM, on your way to the desk, moves that reset to 1:00 PM, before your afternoon.

**The weekly limit** covers all models and resets on the same day and at the same time every week. It doesn't matter when you subscribed or when you started working. Some plans also have a separate weekly limit for Fable.

Verified Ultra accounts don't have a five-hour limit.

## See what you have left

Inside Claude Code, run:

```text title="Claude Code" copy
/usage
```

It shows your plan's bars and a breakdown of what's using them. To keep both numbers in view, ask for a status line in plain words:

```text title="Claude Code" copy
/statusline show my five-hour and weekly usage percentages with the time each one resets
```

## Why usage climbs when you barely typed

Claude Code sends the conversation along with each request. A one-line question in a session that has been open all day still carries the whole day. These also add up:

- **Coming back after a long break.** The saved context has expired, so your first message processes everything again.
- **Subagents and parallel sessions.** Each one makes its own requests. Ten sessions spend about ten times as fast as one.
- **Scheduled tasks and loops.** They run while the session looks idle.

## Habits that make it last

1. **Clear between tasks.** `/clear login-fix` starts fresh and saves the old conversation under that name, so you can return with `/resume`.
2. **Point at the file.** "Add validation to the login function in auth.ts" reads far less than "improve this codebase".
3. **Plan before big changes.** In plan mode you correct a paragraph instead of paying for a rewrite.
4. **Stop early.** Press `Esc` as soon as it goes the wrong way, then `/rewind` to the last good point.
5. **Match the model to the job.** Run `/model` and press `s` on a lighter model to use it in this session only.
6. **Compact with a purpose.** `/compact focus on the failing tests` keeps what you need. It does read the whole conversation once, so `/clear` is cheaper when you don't need the past.

## When you reach the limit

Leave the session open. If you're signed in with a claude.ai plan, Claude Code shows when the limit resets and continues the task by itself at that time. If your Mac slept for more than about half an hour, it waits for you to press Return.

To go on right away, paid plans can buy usage credits. They're billed apart from your plan, at pay-as-you-go rates.

## What changed this year

On September 22, along with Claude Opus 5.5, Anthropic raised the five-hour limits for Pro, Max, Team and seat-based Enterprise plans. It also says it can adjust limits at any time, so trust `/usage` over any number you read in an article.

## What ClaudeWatch shows

The usage figures in ClaudeWatch are an estimate. The app counts the messages in your Mac's Claude Code history for the last five hours and the current week. It can't see what you use on claude.ai or on another computer, and it doesn't know your plan's real cap. Use it to pace yourself, and `/usage` when the exact number matters.
