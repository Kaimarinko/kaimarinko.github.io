---
layout: case-study
title: Churn call prep in one minute
summary: A churn call brief that took me 15 minutes to pull together by hand now takes about 1, and everyone on my team of six uses it.
theme: gtm-engineering
order: 1
adopted: true
---

## The problem

Every churn risk at the B2B healthtech SaaS I work for lands as a CRM ticket, and the first call decides a lot. Before that call I needed the account's usage, what they pay, what they get back for it and the history in the CRM. That meant four tabs, a warehouse query and often a message to the data or finance team, then waiting. Around 15 minutes a call on a good day, longer when I needed someone else. The real cost was the gap between a risk being raised and someone picking up the phone properly prepared.

## What I built

A Claude Code skill that turns a churn ticket into the brief for the call. It lists my draft tickets oldest first, I pick one, and it pulls the rest itself: usage from the warehouse, billing from an invoice tool I'd already built, and a snapshot of the CRM record. It works out the return on investment against the subscription cost, so the conversation starts from what the account actually gets out of us, and it drafts a paragraph for the follow-up email. Once I've checked it, it fills the ticket's required fields and moves it to the next stage.

I published it to the team's shared skills repo, and all six of us use it.

## How it works

![Churn call prep flow](/assets/diagrams/01-churn-call-prep.svg)

The hardest part wasn't the brief, it was finding the right account. Tickets sometimes sit on a duplicate CRM record with no IDs, so the skill works back from the ID on the record and stops to ask rather than guess from a name. Nothing writes back to the CRM until I've reviewed it.

## Results

- 15 min by hand, about 1 min now, 14 min saved per call <span class="label estimate">Estimate</span>
- 40 of my own sessions between late May and mid October, about 8.6 a month <span class="label measured">Measured</span>
- About 2.0 hrs a month back for me <span class="label estimate">Estimate</span>
- About 12.1 hrs a month across the team, if teammates run it at my rate <span class="label extrapolation">Extrapolation</span>
- No more waiting on the data or finance team before a call, and far less switching between tools <span class="label estimate">Estimate</span>

I've left a save rate off on purpose. Churn swings with pricing rounds and outside events, so a before and after comparison would mostly measure the month, not the tool.

## What I'd do next

Get my teammates' real monthly run counts so the team figure becomes an estimate instead of an extrapolation. Then flag a likely risk when usage drops, before anyone has to raise a ticket.

## Proof

An illustrative brief, with a made-up account and made-up figures:

```
Riverside Family Practice (fictional)       Ticket: Draft, raised 3 days ago
Reason given: price increase
Subscription: $640 a month ex GST           Seats: 6
New customers booked through us (90 days): 214
Estimated value of those bookings: $31,800
Return vs subscription: about 16x
Last CRM touch: quarterly review, 7 weeks ago
Suggested opener: lead with the 214 new bookings, then the price change
```
