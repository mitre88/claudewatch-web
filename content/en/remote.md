---
key: remote
kind: guide
path: /guides/claudewatch-vs-remote-control/
topic: Comparison
order: 2
title: ClaudeWatch or Remote Control: which one fits your day
seo_title: ClaudeWatch vs Remote Control for Claude Code on iPhone
description: A plain comparison of ClaudeWatch and Anthropic's Remote Control: where each one works, what it needs, where your data travels and which to pick.
deck: Both put Claude Code on your phone. One follows a session anywhere through Anthropic's servers. The other shows every project on your Mac over your own Wi-Fi.
date: 2026-12-19
updated: 2026-12-19
cta_title: See every project on one screen
cta_body: Try ClaudeWatch for 5 days with your own sessions before you decide.
related:
- waiting
- second-screen
- permissions
sources:
- [Claude Code docs: Remote Control](https://code.claude.com/docs/en/remote-control)
- [Claude Code docs: Run Claude Code programmatically](https://code.claude.com/docs/en/headless)
- [ClaudeWatch on the App Store](https://apps.apple.com/app/id6760924403)
---
::: answer Short answer
Pick Remote Control to steer a session from anywhere and approve what it asks, if you have a claude.ai plan. Pick ClaudeWatch to see all your projects at a glance at home or at your desk, to keep the traffic on your own network, or if you sign in with an API key or a cloud provider.
:::

## Side by side

| | ClaudeWatch | Remote Control |
| - | - | - |
| Made by | An independent developer | Anthropic |
| Price | 5-day trial, then a paid Pro plan | Included in Pro, Max, Ultra, Team and Enterprise |
| API key, Amazon Bedrock, Google Cloud or Microsoft Foundry | Yes, to follow sessions | No |
| Where it works | On the same Wi-Fi as your Mac | Anywhere with internet |
| Route | iPhone to Mac, over your local network | Through the Anthropic API, over TLS |
| What you see | Recent sessions from all your projects | The sessions you connected |
| Approve a permission prompt | No | Yes |
| Alerts with the app closed | No | Yes, by push |
| On the iPhone | Widgets, Siri Shortcuts, Live Activity, iPhone Duo layout | The Claude app, also on Android and the web |

## Pick Remote Control when

- **You leave the house.** It works over any connection, as long as your Mac stays awake and `claude` keeps running.
- **Claude will ask for approvals.** You can answer the prompt from the phone and the same session carries on.
- **You want to send files.** Photos and documents from the phone reach the session.

While Remote Control is connected, the transcript of the session is stored on Anthropic's servers so your devices stay in sync. Your code still runs on your Mac. Companies with Zero Data Retention can't turn it on.

## Pick ClaudeWatch when

- **You work in several projects.** The app lists your recent sessions together, with branch, messages and tool calls, without connecting them one by one.
- **You don't use a claude.ai plan.** ClaudeWatch reads the session files on your Mac, so it can follow them however you sign in to Claude Code.
- **You want it on the iPhone's own surfaces.** There's a Home Screen widget, Siri Shortcuts, and a two-pane view on iPhone Duo.
- **You'd rather not send the transcript to another service to view it.** The phone talks straight to your Mac.

The connection between iPhone and Mac is plain HTTP inside your network. Use it on a network you trust, such as your home Wi-Fi or your own hotspot, and stay off public ones.

## Prompts don't travel the same way

This is the difference people notice last. With Remote Control you type into the live session. With ClaudeWatch, the Mac runs your prompt as a separate `claude -p` command that picks up the same conversation.

That has one practical effect: nobody is there to approve anything, so a command that needs permission is denied. Reading, explaining and reviewing work right away. For tests or edits, add an allow rule first. [The permission guide](/guides/claude-code-permission-modes/) has a starting set.

## Can you use both?

Yes. They don't interfere with each other. A common split is ClaudeWatch on a stand while you work at home, and `/remote-control` in the one session you'll want to answer when you go out.
