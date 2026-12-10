---
layout: case-study
title: Ownership change deals in three minutes
summary: Setting up the CRM deal when a customer site changes hands went from 20 minutes to about 3, across the team's roughly 14 deals a month.
theme: revenue-ops
order: 2
adopted: true
---

## The problem

When one of our customer sites is bought by a group, an ownership change form comes in and someone has to turn it into a deal. Check the form, find the right site and the right buyer in the CRM (there are often two or three duplicate records for each), create the deal with the right naming and fields, link everything together and plan the record move. About 20 minutes each, roughly 14 times a month across the team, and easy to get subtly wrong. A deal sitting on the wrong record quietly breaks reporting for months.

## What I built

A skill that works the form ticket from start to finish. It lists only the form's own fields and flags anything missing, matches the site and the buyer on the CRM's IDs with the email domain as a cross-check, then creates the deal card with the naming and fields our process asks for, linked to the buyer, the sites and the tickets. When one buyer sends several forms in a batch, they go on one deal rather than five.

The part I'm most deliberate about is what it doesn't do. It plans the move of the company records but doesn't make it. That waits until the signed purchase order is back, because moving records ahead of the paperwork is the mistake that's hardest to undo.

## How it works

![Ownership change deal flow](/assets/diagrams/02-ownership-change-deals.svg)

Every write is shown to me before it happens, and the skill re-reads the record afterwards to confirm it stuck. On its first live run the deal, its links and its labels all landed correctly first time.

## Results

- 20 min by hand, about 3 min now, 17 min saved per deal, 6.7x faster <span class="label estimate">Estimate</span>
- About 14 deals a month across the team, so about 4.0 hrs a month back <span class="label estimate">Estimate</span>
- Built in early December and already part of how the team works these deals
- Fewer deals on duplicate records, because matching runs on IDs rather than names

## What I'd do next

Once the purchase order step is tracked reliably in the CRM, let the skill make the record move itself the moment the signed order lands, with the same show-before-write rule.

## Proof

An illustrative deal card, with made-up businesses:

```
Deal: Harbour Health Group acquires Riverside Family Practice
Type: Acquisition
Linked: Harbour Health Group (primary), Riverside Family Practice, form ticket
Sites: 1      Seats: 6      Amount: left blank (the purchase order carries it)
Flagged from the form: new owner's phone number missing
Planned, not done: move Riverside under Harbour Health Group once the PO is back
```
