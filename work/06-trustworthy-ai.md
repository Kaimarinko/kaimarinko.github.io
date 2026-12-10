---
layout: case-study
title: Keeping AI output trustworthy
summary: The setup that stops my AI tools drifting. My voice on every draft, memory that's checked every session and backed up daily, and a guard that keeps employer details out of anything I publish.
theme: ai-systems
order: 6
adopted: false
---

## The problem

Using AI every day for customer emails and data work, two things go wrong quietly. Drafts start sounding like a template instead of me. And the AI's memory of how things work goes stale, and stale memory gets trusted exactly as much as fresh memory. On top of that, anything I build for myself has to be something I can take with me, which means nothing that belongs to my employer can leak into it.

## What I built

claude-kit, a portable setup for working with Claude Code:

- **Voice:** a profile of how I write, with a hook that loads the whole profile whenever a prompt asks for writing, and a list of anti-patterns every draft is checked against.
- **Memory checks:** a lint that runs at the start of every session and catches orphaned notes, dead links and missing fields. It stays silent when everything is clean.
- **Backups:** daily snapshots of transcripts and memory, because neither is kept safe by default.
- **Audit:** a quarterly check of every memory note against what actually happened later, with fixes proposed and only applied when I approve them.
- **Guard:** a pre-commit check that refuses employer, customer and colleague names, plus a scan of a repo's full history before it goes public. It's the reason this site can exist.

## How it works

![Trustworthy AI setup](/assets/diagrams/06-trustworthy-ai.svg)

Rules that must never be missed live in the operating rules file, not in memory, because memory only loads when something asks for it.

## Results

- The guard stopped an employer-specific word in one of this site's own diagrams before it was committed <span class="label measured">Measured</span>
- The history scan found a work email on every commit in two repos, and both histories were rewritten before going public <span class="label measured">Measured</span>
- A backup job that had been failing silently for 14.6 weeks was found and fixed, with a health check added so it can't hide again <span class="label measured">Measured</span>

## What I'd do next

Put the quarterly audit on a schedule instead of running it by hand, and test the installer on a completely fresh machine at a new job, which is the moment it was built for.

## Proof

Everything above is public in [Kaimarinko/claude-kit](https://github.com/Kaimarinko/claude-kit), including the installer, the voice profile with its example details replaced by placeholders, and the guard.
