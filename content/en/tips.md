---
key: tips
kind: tips
path: /guides/tips/
topic: Tips
order: 11
title: 20 Claude Code tips you can use today
seo_title: 20 Claude Code Tips and Shortcuts Worth Keeping
description: Short Claude Code tips checked against the official docs: better prompts, shortcuts, lower usage, parallel sessions and prompts from your iPhone.
deck: Each one takes less than a minute to try. Copy the command, use it once, and keep the ones that stick.
date: 2026-12-19
updated: 2026-12-19
cta_title: Keep an eye on it from your iPhone
cta_body: Pair ClaudeWatch with your Mac and follow your sessions without switching windows.
related:
- limits
- permissions
- uses
sources:
- [Claude Code docs: Interactive mode](https://code.claude.com/docs/en/interactive-mode)
- [Claude Code docs: Commands](https://code.claude.com/docs/en/commands)
- [Claude Code docs: Manage costs effectively](https://code.claude.com/docs/en/costs)
- [Claude Code docs: Manage sessions](https://code.claude.com/docs/en/sessions)
---
## Ask better

### 1. Give it a way to check itself
Say how you'll know it's done: a test that must pass, an expected output, a screenshot to match. Claude catches its own mistakes when it has something to compare with.

```text title="Example" copy
Add a 10% discount for orders over $100. Done means npm test passes and an order of exactly $100 gets no discount.
```

### 2. Name the file
"Add validation to the login function in auth.ts" gets there faster than "improve the login". Type `@` to autocomplete the path.

### 3. Plan first when you're unsure
Press `Shift+Tab` until you see plan mode. You get a proposal to correct before any file changes.

### 4. Write long prompts in your editor
Press `Ctrl+G` to open the prompt in your default text editor. It beats fighting with line breaks in the terminal.

### 5. Ask on the side
`/btw` answers a quick question about the session without adding it to the conversation.

```text title="Claude Code" copy
/btw which file did you change first?
```

## Stay in control

### 6. Stop early
`Esc` interrupts Claude and keeps the work done so far. Correct the course in one sentence and go on.

### 7. Go back in time
With the prompt empty, press `Esc` twice to open the rewind menu. You can restore the conversation, the code or both.

### 8. Run a command without leaving
Start with `!` to run something in the shell. The output joins the session, so Claude can use it.

```text title="Claude Code" copy
! git status
```

### 9. Read what it changed
`/diff` shows the changes in your working tree, including the edits Claude has made so far.

### 10. Park a half-written prompt
`Ctrl+S` puts your draft aside. Press it again on an empty prompt to bring it back.

## Spend less

### 11. Clear between tasks
A conversation about the old task makes every new message heavier. Give it a name on the way out and you can come back to it.

```text title="Claude Code" copy
/clear invoice-export
```

### 12. Compact with instructions
Say what has to survive the summary.

```text title="Claude Code" copy
/compact keep the failing test names and the decisions we made
```

### 13. See what fills the context
`/context` draws a map of what's taking up space and suggests what to cut.

### 14. Keep your limits in view
Ask for a status line in plain words and Claude Code writes the script.

```text title="Claude Code" copy
/statusline show my five-hour and weekly usage percentages
```

## Run more than one

### 15. Give each task its own folder
`claude --worktree <name>` creates a separate checkout and branch. [Here's the full method](/guides/parallel-claude-code-sessions/).

### 16. Send work to the background
`Ctrl+B` moves a running command to the background. `/background` does the same with the whole session and gives you the terminal back.

### 17. Find the session that's waiting
`claude agents` groups background sessions by what they need from you.

## From your iPhone

### 18. Ask for text that fits the screen
Phones are good for decisions and bad for diffs. Set the length in the prompt.

```text title="Short on purpose" copy
Summarize today's changes in five lines. End with the one decision you need from me.
```

### 19. Allow the safe commands ahead of time
A prompt sent from ClaudeWatch can't stop to ask for approval. Add your test command to the allow list and it will run. [See the starting set](/guides/claude-code-permission-modes/).

### 20. Ask Siri while you pour the coffee
With the iPhone unlocked: "How are my agents in ClaudeWatch". It tells you what's active without opening the app.
