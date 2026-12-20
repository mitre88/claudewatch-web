---
key: waiting
kind: guide
path: /guides/know-when-claude-code-is-waiting/
topic: Alerts
order: 2
title: How to know when Claude Code is waiting for you
seo_title: How to Know When Claude Code Is Waiting for You
description: Find out when Claude Code needs an answer without watching the terminal: a macOS notification hook, a phone push, or an iPhone open on your desk.
deck: A permission prompt can sit unanswered for half an hour while you read email in another window. Here are four ways to hear about it, and when each one works.
date: 2026-12-19
updated: 2026-12-19
cta_title: Keep your sessions in view
cta_body: ClaudeWatch shows your recent Claude Code sessions, branches and messages on the iPhone next to your keyboard.
related:
- remote
- permissions
- second-screen
sources:
- [Claude Code docs: Automate actions with hooks](https://code.claude.com/docs/en/hooks-guide)
- [Claude Code docs: Notification hook reference](https://code.claude.com/docs/en/hooks#notification)
- [Claude Code docs: Remote Control](https://code.claude.com/docs/en/remote-control)
- [Claude Code docs: Agent view](https://code.claude.com/docs/en/agent-view)
- [CC Status Bar on GitHub](https://github.com/usedhonda/cc-status-bar)
---
::: answer Short answer
On your Mac, add a `Notification` hook that shows a macOS alert. Away from it, turn on Remote Control and let the Claude app send a push to your phone. If your iPhone sits beside the keyboard, leave ClaudeWatch open on it and look over.
:::

| Where you are | What to use | What it needs |
| - | - | - |
| At the Mac, in another window | Notification hook | A few lines in `settings.json` |
| Away from your desk | Remote Control push | A claude.ai plan and the Claude app |
| At your desk, phone in view | ClaudeWatch, open on screen | Mac and iPhone on the same Wi-Fi |
| Running many background sessions | `claude agents` | A current version of Claude Code |

## At the Mac: a notification hook

Claude Code can run a command of yours when it needs attention. On macOS that command can be a system notification. Open `~/.claude/settings.json` and add this. Create the file if it doesn't exist.

```json title="~/.claude/settings.json" copy
{
  "hooks": {
    "Notification": [
      {
        "matcher": "",
        "hooks": [
          {
            "type": "command",
            "command": "osascript -e 'display notification \"Claude Code needs your attention\" with title \"Claude Code\"'"
          }
        ]
      }
    ]
  }
}
```

If the file already has a `hooks` key, add `Notification` next to the events you have. Replacing the whole block would switch off your other hooks.

### If no alert appears

macOS delivers these alerts through Script Editor, which often has no permission to notify. Run this once in Terminal:

```bash title="Terminal" copy
osascript -e 'display notification "test"'
```

Then open System Settings, go to Notifications, find Script Editor and allow notifications. Run the command again to confirm that it shows up.

### Hear only the prompts that block you

An empty `matcher` fires for every type of notification. Two of them matter most:

- `permission_prompt` fires when an approval has waited for about six seconds.
- `idle_prompt` fires about 60 seconds after Claude finishes, if you haven't typed since.

Write `"matcher": "permission_prompt"` if you only want to hear about approvals. The hook runs even if you turned desktop notifications off in Claude Code.

## Away from your desk: a push to your phone

Remote Control is Anthropic's own feature. It links a session on your Mac to the Claude app, and it can send a push when a long task ends or when Claude needs a decision.

1. Install the Claude app and sign in with the same account you use in Claude Code.
2. In your session, run `/remote-control`.
3. Run `/config` and turn on **Push when actions required**. Add **Push when Claude decides** if you also want progress updates.

You can also ask for one in plain words, for example "notify me when the tests finish". Claude Code skips the push while you're typing in the terminal, and an iOS Focus mode can delay it.

It needs a Pro, Max, Ultra, Team or Enterprise plan, and it doesn't work with API keys. We compare both options in [ClaudeWatch or Remote Control](/guides/claudewatch-vs-remote-control/).

## At your desk: the iPhone as a status light

Put the iPhone on a stand and leave ClaudeWatch open. It asks your Mac for news every five seconds and shows your recent sessions, the Git branch, the latest messages and how many tools Claude has called.

Two details make this work well:

- **Keep the app on screen.** iOS pauses its connection to your Mac when you leave the app, so alerts arrive while ClaudeWatch is open. Use Remote Control when the phone is in your pocket.
- **Install CC Status Bar on the Mac for live labels.** ClaudeWatch reads the file this free menu bar app keeps, and uses it to mark sessions as Running or Waiting. Without it you still get the list of sessions and their messages.

[The second screen guide](/guides/iphone-second-screen-claude-code/) has the full setup.

## Many sessions: ask the terminal

`claude agents` opens one screen with every background session and groups the ones that need input. For a quick answer in any terminal, ask for JSON and keep the sessions that are waiting:

```bash title="Terminal" copy
claude agents --json | jq -r '.[] | select(.status == "waiting") | "\(.name // .cwd): \(.waitingFor)"'
```

Each line names a session and what it's waiting for, such as a permission prompt or an answer from you. The command uses `jq`, which you can install with Homebrew.

## Get interrupted less

Alerts treat the symptom. If the same approval shows up ten times a day, write an allow rule for that command and the prompt goes away. The guide to [permission modes](/guides/claude-code-permission-modes/) explains how to do it without opening the door to everything.
