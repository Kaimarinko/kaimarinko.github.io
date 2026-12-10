---
layout: case-study
title: Reviewing drafts the way my team lead would
summary: A reviewer built from 149 pieces of my team lead's real feedback, so my team gets that judgment on enterprise emails without waiting in a queue for sign-off.
theme: ai-systems
order: 4
adopted: true
---

## The problem

Emails to our enterprise accounts went past my team lead before they were sent. The feedback was good, but it was a queue: drafts waited, and the same notes came up again and again. Generic AI review didn't fill the gap. When I tested it on real drafts it raised 7 to 9 flags each, where my team lead raised 1 to 3, and mostly about different things.

## What I built

I went back through 149 real pieces of feedback on my drafts, 106 from chat and 43 from meeting notes, paired each draft with what was changed and why, and looked for the pattern. It turned out to be judgment, not style. The edits were about commitments, how a no is framed, blame, confidentiality and commercial position. My tone was never touched.

That became a principles file, and a skill that reviews a draft against it. The output is a short list of flags, each with the reason in my team lead's terms and the smallest rewrite that fixes it, plus a verdict: send as is, a few small tidy-ups, or needs a proper look. It never edits anything by itself. The writer decides what to take.

## How it works

![Reviewer check flow](/assets/diagrams/04-reviewer-check.svg)

Calibration was the real work. The generic reviewer's 7 to 9 flags became the thing to beat: a profile that flags everything is just noise, so each principle had to earn its place with dated evidence.

## Results

- 149 real feedback instances distilled into one judgment profile <span class="label measured">Measured</span>
- Generic AI review: 7 to 9 flags a draft. My team lead: 1 to 3. The profile is tuned to the second <span class="label measured">Measured</span>
- My team lead reviewed the principles and validated them as a fair picture of how they judge a draft
- The team uses it, and fewer enterprise drafts need a manager's sign-off before they go out <span class="label estimate">Estimate</span>

## What I'd do next

Top up the evidence every quarter and run the validation with my team lead again, so the profile keeps up as their judgment and our accounts change. A profile that quietly drifts out of date is worse than none, because people keep trusting it.

## Proof

The general version of the skill is public in [claude-kit/skills/reviewer-check](https://github.com/Kaimarinko/claude-kit/tree/main/skills/reviewer-check), including the method for building a profile from someone's feedback. The profile itself stays with the company: it describes one real person's judgment, so it never goes in the public repo.
