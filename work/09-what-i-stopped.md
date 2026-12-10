---
layout: case-study
title: What I stopped building
summary: Two working tools for tracking my own commitments both went unused, so I switched the second off after 356 runs instead of building a third.
theme: strategy
order: 9
adopted: false
---

## The problem

My commitments were scattered across email, chat and meeting notes. I wanted one list of everything I'd told someone I would do, so nothing slipped. It's a common problem and it looks like a tooling problem, which turned out to be the trap.

## What I built

The first attempt was a task database that I kept up to date by hand. It worked, and I stopped opening it.

The second was designed as a direct answer to everything that killed the first. Nothing was maintained by hand: an hourly job read my email, chat and meeting notes, pulled out commitments and requests, and kept a priority-sorted list where every item linked back to where it came from. Nothing had to be classified at capture time, and the list sat where I already worked. Technically it did everything I'd asked of it. It surfaced 59 real items with their sources and a separate pane for things that didn't turn into tasks.

## How it works

![What I stopped](/assets/diagrams/09-what-i-stopped.svg)

The signal was simple. Over seven weeks it ran 356 times and I didn't use it. Two working systems had now failed the same way, which meant the constraint wasn't the tooling. Building a third, better list would have been the comfortable choice and the wrong one.

## Results

- 356 runs over 7 weeks, with the output unused <span class="label measured">Measured</span>
- Switched off and deleted rather than rebuilt <span class="label measured">Measured</span>
- Written up as a working lesson, so any future build like it starts with a different question <span class="label measured">Measured</span>

## What I'd do next

Before building anything like this again, for me or for a team, I'd ask what the person does today instead, when they last opened a list like it, and what would make them open this one. A pilot that changes one habit beats a complete system nobody opens. Knowing when to stop matters as much as knowing how to build.

## Proof

The lesson is public in [claude-kit/lessons](https://github.com/Kaimarinko/claude-kit/blob/main/lessons/feedback_unused_productivity_systems.md), written so it applies to anyone building a productivity system, not just me.
