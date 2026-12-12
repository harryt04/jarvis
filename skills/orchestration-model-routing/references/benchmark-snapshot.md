# Benchmark snapshot

A dated copy of the benchmark sources for the times a live read fails. Tell the developer the date
of each table you use.

## slopalytics.com, site snapshot 2026-11-18

The site still served this snapshot on 2026-12-12. All rows are at **medium** effort. Cost and
seconds are per benchmark task.

| Model | Intelligence | Coding | Cost per task | Seconds per task |
| --- | --- | --- | --- | --- |
| Gemini 4 Carbon | 58.3 | 47.9 | $4.16 | 1777 |
| GPT-6.2 Astra | 57.0 | 51.4 | $1.62 | 270 |
| Fable 5.2 | 56.4 | 46.8 | $3.80 | 385 |
| Gemini 4 Neon | 54.9 | 44.0 | $1.90 | 496 |
| GPT-6.2 Sol | 52.7 | 47.3 | $0.41 | 195 |
| Opus 5.5 | 48.2 | 40.9 | $2.45 | 412 |
| Gemini 4 Hydrogen | 41.2 | 30.6 | $0.80 | 246 |
| GPT-6.1 Terra | 38.2 | 33.7 | $0.17 | 175 |
| Sonnet 5.5 | 30.8 | 18.5 | $0.78 | 224 |
| Haiku 5.5 | 24.6 | 15.7 | $0.09 | 239 |
| GPT-6 Luna | 18.5 | 8.7 | $0.04 | 209 |

What these numbers said on that date (inference, not a measured bake-off):

- GPT-6.2 Sol at medium had the best score per dollar and was the fastest of the strong models.
- At high effort: GPT-6.2 Astra 60.1 / 52.3 at $2.07, Gemini 4 Neon 59.6 / 50.6 at $3.74, Fable 5.2
  61.8 / 53.3 at $9.08.
- Claude needed effort: Opus 5.5 scored 48.2 at medium and 57.4 at xhigh; Sonnet 5.5 scored 30.8 at
  medium and 49.9 at xhigh.
- For cheap bulk work GPT-6.1 Terra at low (29.4 at $0.07) outscored Haiku 5.5 at medium.
- Gemini 4 Carbon took about 30 minutes per task.

## GPT-6.3 Astra, Artificial Analysis, read 2026-12-12

Released 2026-12-11 as `gpt-6.3-astra`. Not on slopalytics.com yet. Intelligence Index v5.0.2,
which may not match the index version behind the slopalytics table above, so compare the two
tables with care. Price is unchanged from GPT-6.2 Astra: $8 in and $40 out per million tokens up
to 272K input tokens, then $16 and $60 for the whole request. Context window 1M tokens.

| Effort | Intelligence | Minutes per task | Output tokens per task | Cost per task |
| --- | --- | --- | --- | --- |
| low | 43 | 1.0 | 3.1k | not published |
| medium | 57 | 2.2 | 7.9k | not published |
| high | 61 | 4.1 | 14k | not published |
| xhigh | 62 | 5.6 | 20k | not published |
| max | 64 | 12.5 | 45k | $6.13 |
| persistent | 63 | not published | 84k | about 3x max |

For comparison in the same index: Fable 5.2 at max 65 for $26.54 per task, Gemini 4 Neon at xhigh 62
for $6.44, Opus 5.5 at max 59.1 for $10.04. Codex running GPT-6.3 Astra at max scores 55 on the
Artificial Analysis Coding Agent Index. Its AA-Omniscience hallucination rate is 64%, up 5 points
from GPT-6.2 Astra, against 59% for Fable 5.2. It abstains less often than GPT-6.2 Astra.

When to pick GPT-6.3 Astra (inference from these numbers):

- **Over GPT-6.2 Astra, at every effort.** Same score at medium (57), same price per token, and
  less time per task: 2.2 minutes against 4.5 in the older snapshot. OpenAI says 25% faster.
- **Hardest reasoning and coding with a developer waiting:** high or xhigh, 61 to 62 in 4 to 6
  minutes. Fable 5.2 at high scored 61.8 but took about 15 minutes for $9.08.
- **Hardest work run unattended:** max. It scores one point under Fable 5.2 at max for about a
  quarter of the cost per task.
- **Default worker and bulk work: stay on GPT-6.2 Sol.** At medium, Astra scores about 4 points
  above Sol (57 against 52.7, across index versions) at four times Sol's per-token price.
- **Persistent:** a deadline of up to 24 hours replaces the effort level. It scored 63, below max,
  at about three times the cost. Coding gained (FrontierCode 45 to 48) and Terminal-Bench-Science
  fell (83% to 79%). Use it only for a long unattended job with a test or metric to iterate
  against, such as a performance target or a failing suite.
- **Fact-checks and citations:** use another family. Astra 6.3 guesses more than Fable 5.2.

Sources: [model page](https://artificialanalysis.ai/models/gpt-6-3-astra),
[Artificial Analysis launch article](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence),
[The Decoder launch report](https://the-decoder.com/openai-launches-gpt-6-3-astra-with-direct-audio-video-processing-and-a-day-long-persistent-mode/).
