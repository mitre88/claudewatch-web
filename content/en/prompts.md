---
key: prompts
kind: guide
path: /guides/claude-code-prompt-templates/
topic: Templates
order: 1
title: 15 Claude Code prompts, ready to copy
seo_title: 15 Claude Code Prompts Ready to Copy and Adapt
description: Templates to understand a project, plan, fix bugs, review changes and wrap up the day with Claude Code. Copy one, change the brackets and send it.
deck: Each one says what you want, what stays untouched and how to check it. Change what's in brackets and send it.
date: 2026-12-20
updated: 2026-12-20
cta_title: Send the next one from your iPhone
cta_body: Pick a session in ClaudeWatch, type the prompt and follow the result without going back to your desk.
related:
- tips
- claude-md
- stuck
sources:
- [Claude Code docs: Prompt library](https://code.claude.com/docs/en/prompt-library)
- [Claude Code docs: Best practices](https://code.claude.com/docs/en/best-practices)
- [Claude Code docs: Skills](https://code.claude.com/docs/en/skills)
---
::: answer How to use them
Copy one, change the brackets and paste it into your session. If you already have the file, the error or the screenshot, hand it over instead of describing it: type `@` and the path, or paste the image.
:::

## Before touching code

### 1. Understand a project you don't know

```text title="A map of the project" copy
Explain this project in one page: what it does, its main folders, and what a request goes through from start to finish. Cite the files. Don't change anything.
```

### 2. Think out loud
For when you know what you want but not how it should work.

```text title="Have it interview you" copy
I want to [add discount codes] and I haven't thought it through yet. Interview me until you could write the spec, then save it to SPEC.md. Don't write code.
```

Then open a new session and ask it to build what `SPEC.md` says.

### 3. See the plan first

```text title="Plan without edits" copy
Plan how to [charge in several currencies]. List the files you'd touch, in what order, and what could break. Don't edit anything until I say so.
```

### 4. Delete without surprises

```text title="Before you delete" copy
What would break if I deleted [the retryWithBackoff helper]? Check config, tests and copy too. Just answer, don't delete it.
```

## To build

### 5. Fix a bug with a test
Give the symptom and when it happens. The failing test is what proves the fix later.

```text title="Bug with a test" copy
[The session closes] when [30 minutes pass without activity]. Write a test that fails because of it, fix the cause, and show me the test output before and after.
```

### 6. Follow what's already there

```text title="Just like this one" copy
Build [the invoices page] with the same structure as [src/pages/Orders.tsx]: same naming, same error handling. No new libraries.
```

### 7. Match a design
Paste the screenshot with the prompt. Claude needs a way to see the result, such as the desktop app or the Chrome extension.

```text title="From screenshot to screen" copy
Build this design. Take a screenshot of the result, compare it with the original, and fix the differences before you tell me you're done.
```

### 8. Ask for the full version
Claude tends to build the smallest thing that meets your request. If you want more, say so.

```text title="Don't stop short" copy
Build [the settings page]. Be ambitious: empty and error states, saving that really works, and keyboard navigation, not just the layout.
```

## To review

### 9. Review before you commit

```text title="Second look" copy
Review my uncommitted changes. Tell me what looks risky, most serious first, with file and line. Don't fix anything.
```

### 10. A reviewer who didn't write the code
If it hasn't seen the conversation, it judges the result and not the intentions.

```text title="Check against the spec" copy
Use a new subagent that hasn't seen this conversation to compare the changes with SPEC.md. Have it check every requirement and report only what affects how it works. Skip style.
```

### 11. Ask for proof, not promises

```text title="Show me the output" copy
Before you say you're done, run [npm test] and paste the end of the output. If there's something you couldn't check, tell me.
```

### 12. Write the pull request

```text title="Describe the change" copy
Write the pull request description: what changes, why, how to test it and what the risk is. 150 words at most, and don't repeat the file list.
```

## When something goes wrong

### 13. Change course without losing everything

```text title="Not like that" copy
Not like that: [the function has to keep accepting the same parameters]. Keep [the new tests], undo the rest of your changes and try a different approach.
```

### 14. Get to the cause

```text title="The cause, not a patch" copy
Here's the error: [paste the full error]. Explain why it happens before you change anything. Then fix the cause and check that it's gone.
```

## To wrap up

### 15. Set up the next session

```text title="End of the day" copy
Write what we did, what's left and what we decided in NOTES.md. Then suggest up to three lines for CLAUDE.md based on what I had to correct today.
```

## What they have in common

| Ingredient | What it looks like in the prompt |
| - | - |
| A result | "Saving that really works", not "improve settings" |
| A reference | A file, a screenshot or a pasted error |
| A limit | "No new libraries", "don't edit anything" |
| A check | The command that has to pass, and its output |

You don't need all four every time. When one is missing, it's usually the check.

## Turn your favorite into a command

Save it as a *skill* and it's one slash away. Create this file in your project:

```text title=".claude/skills/second-look/SKILL.md" copy
---
description: Reviews uncommitted changes before a commit.
---
Review my uncommitted changes. Tell me what looks risky, most serious first, with file and line. Don't fix anything.
```

From then on, `/second-look` does the job. Save it in `~/.claude/skills/` instead and it works in all your projects.

## Which ones work from your phone

The ones that only read: 1, 3, 4 and 9. Prompts that edit or run commands need permission, and from ClaudeWatch there's no one to grant it. [Here's how to give them just enough room](/guides/claude-code-permission-modes/).
