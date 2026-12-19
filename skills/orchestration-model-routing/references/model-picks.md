# Model picks by task

Read 2026-12-19. A starting point for SKILL.md step 6: confirm the numbers with the live read in
step 5, then apply quota and the developer's limits. Numbers come from
[benchmark-snapshot.md](benchmark-snapshot.md). The picks are inference from those numbers, not a
bake-off on Harry's repositories.

Each row gives the best pick overall, then the pick inside each family for when quota or a limit
rules the first one out.

| Task | First pick | Codex | Claude | Antigravity |
| --- | --- | --- | --- | --- |
| Scoped code change, default worker | Sol medium | Sol medium | Fable 5.2 medium | Helium high |
| Harder code change, developer waiting | Astra 6.3 medium | Astra 6.3 medium | Fable 5.2 medium | Helium xhigh |
| Hardest code, unattended | Neon xhigh | Astra 6.3 max | Fable 5.2 high | Neon xhigh |
| Planning, architecture, synthesis | Astra 6.3 high | Astra 6.3 high | Fable 5.2 high | Neon high |
| Code review, reading a codebase | Fable 5.2 medium | Astra 6.3 high | Fable 5.2 medium | Neon high |
| Fact-check, cited research | Neon medium | Astra 6.3 medium | Fable 5.2 medium | Neon medium |
| Reports, slides, documents | Helium xhigh | Astra 6.3 high | Opus 5.5 xhigh | Helium xhigh |
| Bulk search and extraction | Sol low | Sol low | Haiku 5.5 medium | Helium medium |
| Simple bulk classification | Terra low | Terra low | Haiku 5.5 medium | Helium low |
| Council, one per family at high | all three | Astra 6.3 high | Fable 5.2 high | Neon high |

A review or fact-check still goes to a family other than the author's, so take the first pick from
another column when it matches the author.

## Why these picks

- **Sol medium stays the default.** It scores 47.9 for $0.47 per task. Opus 5.5 medium scores 44.7
  for $2.91.
- **Astra 6.3 medium is the first step up.** It matches Sol max (53.7 against 53.8) for about the
  same cost in a quarter of the time. In Codex it beats Sol high (50.0 against 47.5) in 8 minutes
  against 11.
- **Astra 6.3 high is the stop for a waiting developer.** In Codex, xhigh scores the same 53.6 and
  costs 56% more.
- **Fable 5.2 replaces Opus 5.5 for code and reasoning inside Claude.** Fable medium scores 53.5
  for $4.61 in 8 minutes. Opus xhigh scores 53.6 for $7.40 in 19 minutes. Fable low also beats Opus
  high at a lower cost. Keep Fable at high or below: in Claude Code, xhigh adds 0.3 points for twice
  the cost, and max scores lower than high.
- **Opus 5.5 keeps documents.** At xhigh it has 1753 Elo on AA-Briefcase, level with Helium xhigh
  and above Fable at the same effort, though Helium costs half as much.
- **Neon replaces Carbon.** Neon high beats Carbon high on the intelligence index (56.8 against
  55.1), for half the cost.
- **Helium replaces Hydrogen, except on hallucination.** Helium scores 3 to 5 points higher at each
  shared effort for a similar or lower cost. Its hallucination rate is 16% at high against 9% for
  Hydrogen.
- **Gemini checks facts.** Neon medium hallucinates at 16%, against about 50% to 67% for every
  Astra, Sol, Fable and Opus effort. Carbon medium has the lowest rate, 4%, but takes 22 minutes a task and
  answers fewer questions correctly (49% against 58%).
- **Codex is weaker at reading code than at changing it.** Astra 6.3 high answers 50% of codebase
  questions, Fable 5.2 medium 64%, Neon high 59%. Using that test for review is inference: no
  source here measures review.
- **Sonnet 5.5 and Luna have no row.** Sonnet below xhigh loses to cheaper models, and at max it
  takes 39 minutes a task. Luna hallucinates at 79% or more.

## Limits

- Costs are API prices. On a subscription they show which model drains a quota faster within one
  provider. They do not compare one provider's quota with another's.
- Antigravity also offers Opus 5.5 and Sonnet 5.5. The Claude Code scores do not cover them there.
- `ultra`, `ultrathink` and the Orchestrator models are unbenchmarked.
- Long-context recall and live web research are unbenchmarked.
