---
key: autonomy
kind: guide
path: /guides/how-long-to-leave-an-agent-alone/
topic: Article
order: 8
title: How long should you leave an agent alone?
seo_title: How Long Should You Leave a Coding Agent Alone?
description: What Claude Code usage data and METR's measurements say about agent autonomy, plus a simple rule for deciding when to stay close and when to walk away.
deck: The numbers people quote are in hours. The useful answer has less to do with the clock than with whether the agent can check its work without you.
date: 2026-12-20
updated: 2026-12-20
cta_title: Step away without losing track
cta_body: Put ClaudeWatch on your iPhone and see at a glance whether the session is working or waiting.
related:
- waiting
- permissions
- stuck
sources:
- [Anthropic: Measuring AI agent autonomy in practice, February 2026](https://www.anthropic.com/research/measuring-agent-autonomy)
- [METR: Time horizons of frontier AI models, updated September 2026](https://metr.org/time-horizons/)
- [Claude Code docs: Let Claude run without you](https://code.claude.com/docs/en/best-practices)
---
::: answer Short answer
Leave it alone for as long as it has a check that answers pass or fail and whatever it does can be undone. If there's no check, stay close, because the check is you. If it can't be undone, don't leave it alone.
:::

## What people actually do

Anthropic looked at millions of interactions and published the results in February 2026. These are the ones for Claude Code:

| Measure | Result |
| - | - |
| A typical turn | About 45 seconds |
| The longest turn in every thousand | From under 25 to over 45 minutes between October and January |
| Sessions that skip approving each action, for people with fewer than 50 sessions | About 20% |
| The same, for people with around 750 sessions | Over 40% |

One number seems to point the other way. People with more experience **interrupt more**: in about 9% of turns, against 5% for newcomers.

They don't supervise less, they supervise differently. They stop approving step by step and save their attention for the moment something drifts.

Two cautions. This is a study by the company that makes the product. And it predates auto mode becoming the starting mode, so today's proportions may be different.

## "Eight hours" doesn't mean eight hours alone

Another figure you'll see is the *time horizon* from METR, an organization that evaluates models. An eight-hour horizon doesn't mean the agent works on its own for eight hours. It means it completes **half** of the tasks that would take a human expert eight hours.

That changes how you read it:

- It measures how hard the task is, not how long the agent runs.
- At 50% success, the other half goes wrong.
- The test tasks are well described and graded automatically. Yours rarely are.

The third point is the one you can change.

## The rule: can it be checked? Can it be undone?

| Your task | How long to leave it | Example |
| - | - | - |
| It has a check and can be undone | Until it's done | Moving a module to a new API, with tests |
| It can be undone, but nothing checks it | One step at a time | Redesigning a screen |
| It has a check, but can't be undone | Let it prepare everything, and you make the last click | Shipping a release |
| Neither | Don't leave it alone | Deleting customer data |

A check can be a test suite, a command that exits with no errors or a screenshot to compare. If you don't have one, the best first task is asking for it.

## Five questions before you get up

They come from the official docs, and they work for ten minutes or for a whole night:

1. **Does it know what done looks like?** A condition, a spec or a test that fails today.
2. **Can it check its own work?** The command, and permission to run it.
3. **What can it touch?** A branch or a worktree, not main.
4. **What stops it?** A number of turns or a spending cap.
5. **Who signs off?** A person approves before anything is merged or published.

In an open session, most of that fits on one line:

```text title="Goal with a limit" copy
/goal npm test exits with no errors and only files in src/billing change, or stop after 20 turns
```

## Watch the first minute

Big detours tend to start early: it opens the wrong file or understands something else. Stay for the start. If it's going well, get up.

To build trust, we suggest stretching the time in stages. Start with ten-minute tasks and check everything. After several in a row without surprises, give it a half-hour one. If something goes wrong, don't blame the clock: find out which check was missing.

## In the meantime

The costly part isn't the agent getting it wrong. It's the agent waiting for you without you knowing. Set up [an alert for when it needs you](/guides/know-when-claude-code-is-waiting/) and leave your iPhone in view with ClaudeWatch. One glance tells you if it's still working.
