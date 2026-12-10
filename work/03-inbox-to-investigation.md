---
layout: case-study
title: From inbox to investigated answer
summary: Inbox triage that took me 30 to 60 minutes a day now takes about 5, and customer data questions that took 3 to 6 hours come back as a checked answer in about 5 minutes.
theme: ai-systems
order: 3
adopted: true
---

## The problem

My customer inbox mixes three kinds of question that each need a different source. Billing questions meant waiting on the finance team, sometimes for days. Data questions meant finding the right table, writing the query and checking it, 3 to 6 hours and sometimes longer. Product questions meant digging through internal docs and the public help centre. Just sorting the inbox each morning took 30 to 60 minutes before any of that work started.

## What I built

A daily triage skill and three investigators it hands work to.

- **Triage** summarises every unread email in one line each, gives me an overview, and flags which emails match an investigator. I choose which ones to send on.
- **Billing** searches the email history, pulls invoice totals from the warehouse, cross-checks what the customer is claiming, and drafts a note for the finance team only when one is actually needed.
- **Data** finds the right table or saved question, runs the query, and writes the answer with its grain and caveats stated.
- **Product** searches internal docs and the public help centre, cites its sources, and says plainly when it doesn't know.

All four are read-only. None of them send, draft into my mailbox or label anything. I decide what goes out.

The team uses them too. I shared the skill files, and each teammate had their own Claude adapt them to their setup, which is a good test of whether a tool is written clearly enough to travel.

## How it works

![Inbox to investigation flow](/assets/diagrams/03-inbox-to-investigation.svg)

Triage is deliberately light, and the investigators only run when I ask. That keeps a long thread from burning time on a question I can answer myself in a sentence.

## Results

- Triage: 30 to 60 min a day down to about 5, so 8.8 to 19.2 hrs a month back <span class="label estimate">Estimate</span>
- Data questions: 3 to 6 hrs down to about 5 min, 36 to 72x faster <span class="label estimate">Estimate</span>
- Invoice questions: days waiting on finance down to about 5 min <span class="label estimate">Estimate</span>
- My own sessions: invoice lookups 52, triage 5, data investigations 3 <span class="label measured">Measured</span>

## What I'd do next

Run triage on a schedule each morning so the summary is waiting when I open my laptop, and log which flags I act on so the matching gets sharper over time.

## Proof

An illustrative triage summary, with made-up senders:

```
12 unread, 3 worth a look

1. Harbour Health Group: "Why did our invoice go up in March?"    -> billing
2. Riverside Family Practice: "How many online bookings last quarter?"
                                                                  -> data
3. Northside Medical: "Can one kiosk cover two of our sites?"     -> product
4 to 12. Newsletters, calendar changes, internal FYIs (one line each)
```
