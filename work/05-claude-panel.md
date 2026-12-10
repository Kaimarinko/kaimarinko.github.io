---
layout: case-study
title: "Claude Panel: one click, then keep working"
summary: A native Mac app I use after every meeting. One click turns the transcript into next steps, draft emails and escalation paths while I carry on with whatever is in front of me.
theme: gtm-engineering
order: 5
adopted: false
---

## The problem

My most useful prompts lived in a notes file. After every meeting it was the same routine: copy the prompt, open a new session, paste it, wait, and watch it work. The waiting was the expensive part. It pulled me out of whatever I was doing next, and a day of meetings meant a day of small context switches.

## What I built

A floating panel of buttons for macOS, written in Swift as a native app. Each button holds a saved prompt and runs it one of three ways:

- **Fill in:** opens a new Claude Code session with the prompt ready, and I press Enter.
- **Fill in and send:** the same, but the panel sends it for me.
- **Run in background:** the prompt runs out of sight and a notification tells me when it's done.

Background runs get read-only tools by default, so a button can't send an email or change a record by accident. The panel also hides itself from screen shares and recordings, because it sits on my screen during customer calls. For screenshots like the ones in the repo there's a demo mode with made-up buttons.

## How it works

![Claude Panel flow](/assets/diagrams/05-claude-panel.svg)

I built it test-first, without Xcode, using Apple's command line tools and Swift Testing. The tests cover the button store, the guards on what a background run can touch, and the links that open sessions.

## Results

- Used after every meeting: transcript in, next steps, draft emails, suggestions and escalation paths out, without leaving the task I'm on <span class="label estimate">Estimate</span>
- 211 automated tests, all passing <span class="label measured">Measured</span>
- My most common prompts now run in the background while I keep working, which takes a lot of friction out of moving between tasks <span class="label estimate">Estimate</span>

## What I'd do next

Package it so teammates can install it without building from source, and let a background run hand back a richer result than a notification, like a checklist I can tick off.

## Proof

![Claude Panel in demo mode, with six made-up buttons](/assets/images/claude-panel.png)

The full source is public at [Kaimarinko/claude-panel](https://github.com/Kaimarinko/claude-panel): the app, the tests, the build script and the design notes I wrote before building each feature.
