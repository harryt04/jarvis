# Benchmark snapshot

A dated copy of the benchmark sources for the times a live read fails. Tell the developer the date
of each table you use. What the numbers mean for routing is in [model-picks.md](model-picks.md).

## Artificial Analysis, index v5.1, read 2026-12-19

Intelligence Index v5.1 launched 2026-12-18. Scores fell about 3 points on average from v5.0.2, so
never put a v5.1 score beside an older one.

- Cost and seconds are per Intelligence Index task.
- Coding is computed here from two published scores, 60% FrontierCode-AA 2.0 and 40% Terminal-Bench
  4.1, the weights v5.1 gives them. The result matches the coding column on slopalytics.com.
- Hallucination is the AA-Omniscience v1.1 rate. Lower is better.
- Briefcase is the AA-Briefcase Elo for knowledge work such as reports and slides.
- Claude scores above Haiku use Anthropic's default fallback, where another Claude model answers a
  refused task.

| Model | Effort | Intelligence | Coding | Cost | Seconds | Hallucination | Briefcase |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GPT-6.3 Astra | low | 38.6 | 33.3 | $0.41 | 76 | 51% | 1168 |
| GPT-6.3 Astra | medium | 53.7 | 51.1 | $1.20 | 183 | 50% | 1486 |
| GPT-6.3 Astra | high | 57.6 | 52.6 | $2.39 | 306 | 53% | 1644 |
| GPT-6.3 Astra | xhigh | 58.9 | 53.5 | $3.37 | 436 | 58% | 1689 |
| GPT-6.3 Astra | max | 61.5 | 55.5 | $8.06 | 977 | 64% | 1750 |
| GPT-6.2 Sol | low | 35.9 | 34.0 | $0.22 | 141 | 66% | 1230 |
| GPT-6.2 Sol | medium | 47.9 | 46.3 | $0.47 | 272 | 61% | 1492 |
| GPT-6.2 Sol | high | 51.1 | 47.4 | $0.65 | 380 | 60% | 1536 |
| GPT-6.2 Sol | xhigh | 51.8 | 47.7 | $0.73 | 446 | 56% | 1571 |
| GPT-6.2 Sol | max | 53.8 | 50.7 | $1.14 | 718 | 55% | 1607 |
| GPT-6.1 Terra | low | 25.0 | 20.8 | $0.08 | 111 | 42% | 1032 |
| GPT-6.1 Terra | medium | 33.7 | 33.4 | $0.20 | 284 | 40% | 1193 |
| GPT-6.1 Terra | high | 37.9 | 39.6 | $0.31 | 398 | 37% | 1264 |
| GPT-6.1 Terra | xhigh | 41.1 | 40.7 | $0.46 | 614 | 37% | 1332 |
| GPT-6.1 Terra | max | 47.0 | 47.9 | $1.08 | 1323 | 35% | 1396 |
| GPT-6 Luna | low | 8.9 | 1.3 | under $0.01 | 31 | 85% | 744 |
| GPT-6 Luna | medium | 16.3 | 8.7 | $0.05 | 202 | 85% | 1096 |
| GPT-6 Luna | high | 18.8 | 13.2 | $0.11 | 322 | 85% | 1183 |
| GPT-6 Luna | xhigh | 20.6 | 14.3 | $0.16 | 423 | 84% | 1233 |
| GPT-6 Luna | max | 24.4 | 20.2 | $0.27 | 634 | 79% | 1335 |
| Fable 5.2 | low | 50.6 | 44.9 | $3.74 | 419 | 56% | 1559 |
| Fable 5.2 | medium | 53.5 | 46.6 | $4.61 | 502 | 58% | 1617 |
| Fable 5.2 | high | 58.1 | 53.5 | $11.00 | 1116 | 58% | 1672 |
| Fable 5.2 | xhigh | 59.0 | 53.2 | $18.26 | 1817 | 60% | 1731 |
| Fable 5.2 | max | 61.6 | 53.9 | $32.63 | 3074 | 59% | 1776 |
| Opus 5.5 | low | 31.8 | 22.0 | $1.16 | 219 | 66% | 1276 |
| Opus 5.5 | medium | 44.7 | 41.1 | $2.91 | 494 | 67% | 1612 |
| Opus 5.5 | high | 47.6 | 44.0 | $4.17 | 675 | 64% | 1675 |
| Opus 5.5 | xhigh | 53.6 | 50.4 | $7.40 | 1128 | 65% | 1753 |
| Opus 5.5 | max | 55.1 | 51.8 | $12.22 | 1728 | 50% | 1789 |
| Sonnet 5.5 | low | 23.1 | 12.4 | $0.63 | 204 | 48% | 1268 |
| Sonnet 5.5 | medium | 27.9 | 18.7 | $0.94 | 280 | 50% | 1433 |
| Sonnet 5.5 | high | 37.7 | 32.9 | $1.98 | 508 | 64% | 1628 |
| Sonnet 5.5 | xhigh | 46.4 | 44.0 | $4.96 | 1088 | 62% | 1730 |
| Sonnet 5.5 | max | 52.0 | 51.2 | $12.25 | 2333 | 43% | 1804 |
| Haiku 5.5 | low | 17.2 | 9.9 | $0.18 | 177 | 40% | 1109 |
| Haiku 5.5 | medium | 22.1 | 15.7 | $0.46 | 305 | 40% | 1361 |
| Haiku 5.5 | high | 26.3 | 23.0 | $0.84 | 474 | 39% | 1434 |
| Haiku 5.5 | xhigh | 31.2 | 29.5 | $1.33 | 685 | 39% | 1516 |
| Haiku 5.5 | max | 34.1 | 34.3 | $2.28 | 1092 | 34% | 1567 |
| Gemini 4 Neon | low | 38.8 | 29.3 | $1.02 | 209 | 19% | 1292 |
| Gemini 4 Neon | medium | 50.5 | 44.2 | $2.18 | 467 | 16% | 1517 |
| Gemini 4 Neon | high | 56.8 | 51.4 | $4.39 | 849 | 14% | 1627 |
| Gemini 4 Neon | xhigh | 59.1 | 52.7 | $7.52 | 1255 | 14% | 1692 |
| Gemini 4 Carbon | low | 50.2 | 42.6 | $8.01 | 1234 | 20% | 1567 |
| Gemini 4 Carbon | medium | 53.4 | 48.3 | $7.53 | 1341 | 4% | 1602 |
| Gemini 4 Carbon | high | 55.1 | 50.8 | $8.80 | 1550 | 11% | 1611 |
| Gemini Helium | low | 25.1 | 9.6 | $0.21 | 62 | 30% | 1197 |
| Gemini Helium | medium | 39.9 | 30.0 | $0.91 | 173 | 20% | 1518 |
| Gemini Helium | high | 49.8 | 45.5 | $2.28 | 383 | 16% | 1652 |
| Gemini Helium | xhigh | 54.8 | 48.7 | $3.80 | 649 | 18% | 1753 |
| Gemini 4 Hydrogen | low | 22.0 | 8.2 | $0.41 | 91 | 19% | 947 |
| Gemini 4 Hydrogen | medium | 36.0 | 30.2 | $0.90 | 250 | 12% | 1295 |
| Gemini 4 Hydrogen | high | 46.8 | 44.2 | $2.17 | 545 | 9% | 1496 |
| Gemini 4 Hydrogen | xhigh | 49.9 | 45.4 | $3.61 | 863 | 8% | 1563 |

GPT-6.3 Astra `persistent` has no v5.1 score. On v5.0.2 it scored 63, below max at 64, for three
times the cost.

## Artificial Analysis Coding Agent Index v2.1, read 2026-12-19

The same models inside their own CLI: Codex, Claude Code and Antigravity CLI. For coding work this
is closer to a real worker than the table above. The index averages FrontierCode-AA 2.0,
Terminal-Bench 4.1 and SWE-Atlas-QnA. Codebase Q&A is the SWE-Atlas-QnA score on its own. Cost and
minutes are per task. An effort that is missing here was not in the site's data.

| Model | Effort | Agent index | Codebase Q&A | Cost | Minutes |
| --- | --- | --- | --- | --- | --- |
| GPT-6.3 Astra | low | 34.4 | 33% | $0.52 | 6 |
| GPT-6.3 Astra | medium | 50.0 | 47% | $1.05 | 8 |
| GPT-6.3 Astra | high | 53.6 | 50% | $2.15 | 11 |
| GPT-6.3 Astra | xhigh | 53.6 | 52% | $3.35 | 14 |
| GPT-6.3 Astra | max | 55.3 | 55% | $6.20 | 23 |
| GPT-6.2 Sol | low | 37.2 | 42% | $0.33 | 7 |
| GPT-6.2 Sol | medium | 45.4 | 50% | $0.57 | 8 |
| GPT-6.2 Sol | high | 47.5 | 51% | $0.76 | 11 |
| GPT-6.2 Sol | xhigh | 49.8 | 51% | $0.90 | 13 |
| GPT-6.2 Sol | max | 48.6 | 46% | $1.22 | 18 |
| GPT-6.1 Terra | max | 48.6 | 54% | $1.53 | 28 |
| GPT-6 Luna | max | 25.9 | 38% | $0.19 | 24 |
| Fable 5.2 | low | 48.0 | 60% | $2.49 | 13 |
| Fable 5.2 | medium | 53.0 | 64% | $2.89 | 15 |
| Fable 5.2 | high | 58.2 | 62% | $7.51 | 31 |
| Fable 5.2 | xhigh | 58.5 | 62% | $15.47 | 53 |
| Fable 5.2 | max | 55.7 | 60% | $44.22 | 129 |
| Opus 5.5 | medium | 46.8 | 60% | $1.88 | 17 |
| Opus 5.5 | max | 58.2 | 66% | $12.61 | 65 |
| Sonnet 5.5 | medium | 29.5 | 42% | $0.63 | 11 |
| Sonnet 5.5 | max | 56.3 | 64% | $11.40 | 87 |
| Haiku 5.5 | max | 29.6 | 34% | $2.25 | 77 |
| Gemini 4 Neon | high | 55.2 | 59% | $4.10 | 23 |
| Gemini 4 Neon | xhigh | 58.6 | 68% | $6.86 | 30 |
| Gemini 4 Carbon | high | 55.5 | 64% | $9.75 | 34 |
| Gemini Helium | low | 13.8 | 19% | $0.22 | 4 |
| Gemini Helium | medium | 33.8 | 31% | $0.63 | 8 |
| Gemini Helium | high | 46.9 | 46% | $1.27 | 13 |
| Gemini Helium | xhigh | 50.1 | 51% | $1.73 | 15 |
| Gemini 4 Hydrogen | high | 50.4 | 55% | $2.24 | 20 |
| Gemini 4 Hydrogen | xhigh | 52.3 | 60% | $4.45 | 32 |

## DeepSWE v1.1, read 2026-12-19

The board's data is dated 2026-09-22. It covers **no model the three providers list today**: its
newest rows are GPT-6 Astra, Claude Opus 5, Claude Fable 5 and Gemini 3.8 Flash. Do not quote its
scores for their successors.

It does show how effort paid off on long coding tasks for those older models (pass rate, cost per
task):

| Model | Low | Medium | High | Max |
| --- | --- | --- | --- | --- |
| GPT-6 Astra | 67%, $1.60 | 73%, $3.08 | 73%, $3.92 | 73%, $7.50 |
| Claude Opus 5 | 58%, $1.66 | 69%, $3.29 | 73%, $6.08 | 74%, $11.84 |
| Claude Fable 5 | 60%, $3.76 | 65%, $6.09 | 69%, $9.18 | 70%, $21.63 |

Effort above high bought at most 1 point. Confidence intervals are 1 to 6 points wide.

## slopalytics.com, site snapshot 2026-12-16

This snapshot still holds the older v5.0.2 intelligence scores and costs, and has no Gemini Helium.
Its coding column matches the v5.1 table above.

## Sources

[Index v5.1 announcement](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1),
[model pages](https://artificialanalysis.ai/models/gpt-6-3-astra),
[coding agents](https://artificialanalysis.ai/agents/coding-agents),
[Gemini Helium article](https://artificialanalysis.ai/articles/gemini-helium),
[DeepSWE](https://deepswe.datacurve.ai/) and its
[changelog](https://deepswe.datacurve.ai/changelog), [slopalytics.com](https://slopalytics.com/).
