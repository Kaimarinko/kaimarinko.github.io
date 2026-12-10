---
layout: case-study
title: Data you can defend
summary: The standard I hold AI-run analysis to before a number reaches a customer, and two real catches it made, including a filter that dropped about 85% of the real result.
theme: data
order: 7
adopted: false
---

## The problem

AI makes running a query cheap, which also makes a confident wrong number cheap. A data answer to a customer gets forwarded to owners and boards, and once a number is wrong the next ten right ones get second-guessed. I wanted AI doing the heavy lifting on analysis, but I needed every figure to survive the question "how do you know?"

## What I built

A short set of rules that every AI-run analysis follows, written into my operating rules and working lessons so they load every time:

- State the grain before reporting a number, and name what's being counted.
- Every figure is computed by the query, never typed by hand. Derived columns like totals and differences live in the SQL, and the final table is checked against the result as written.
- Check a premise before building on it, and say how it was checked.
- Prefer a blank or a loud failure over a fake zero.
- Report the system's number. If it differs from what the customer expects, give both and explain why.
- Close every investigation with a route note: the grain, the join path, the trap, a reconciliation check and where it came from.

## How it works

![Data validation flow](/assets/diagrams/07-data-you-can-defend.svg)

The route note is the part that compounds. The next time a similar question comes in, the hard thinking about which table to trust is already written down.

## Results

- Caught a net change typed by hand as minus 9 where the data said minus 7, which is now why derived numbers must come from the query <span class="label measured">Measured</span>
- Caught a keyword filter that counted 6 outcomes where counting every outcome in the window gave 42, dropping about 85% of the real result <span class="label measured">Measured</span>
- 23 route notes written so far, each one a reusable map for a type of question <span class="label measured">Measured</span>

## What I'd do next

Turn each route note's reconciliation check into an automated test for the reports that recur every week, so a drift in the underlying data gets caught before the report goes out.

## Proof

The rules are public as working lessons in [claude-kit/lessons](https://github.com/Kaimarinko/claude-kit/tree/main/lessons), and the route note format is in [methods/route-note-template.md](https://github.com/Kaimarinko/claude-kit/blob/main/methods/route-note-template.md). Both are written without company examples, so they work anywhere.
