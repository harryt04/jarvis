# Briefing traps by model family

Read the lines for a worker's family before you write its brief, and put the matching guard in the
brief. Vendor-stated in each family's prompting guide, read 2026-11-24, unless marked observed.

Tell every research worker that its training data predates today's products, and that each claim
needs a page it opened in this session.

## Claude

- Opus 5.5 can end a long task with a text-only summary, which stops an unattended loop. Give it a
  checklist. Its default effort is medium.
- Sonnet 5.5 at low reports done without running checks, and adds tests and docs nobody asked for.
  State the done criteria and the scope.
- Haiku 5.5 at low skips searches and checks in long prompts. Use medium.
- Sonnet 5.5 and Haiku 5.5 answer from training data when a search would catch a changed fact. Tell
  them to search.
- Fable 5.2 ends turns early at low and medium, and reads "never" as absolute. Add "finish the
  whole task".

## OpenAI (Codex CLI)

- Web search is cached by default. Live search needs `--search` or the full-access sandbox, so say
  "live web search" in a research brief.
- The `ultra` effort lets the model spawn its own subagents. Leave it to a worker whose parent does
  not delegate.
- Keep briefs lean: authorized actions, completion checks, how to report a blocker. GPT-6 Astra may
  pause for clarification or run broader tests than asked.
- Naming: Astra is the frontier tier, Sol the workhorse, Terra the visual, computer-use and writing
  model, Luna the cheap tier.
- T3 Code reports a default effort of low for GPT-6.3 Astra, Sol and Terra, and medium for Luna.
  Astra scores 38.6 at low and 53.7 at medium, so always set it. Observed in
  `orchestrator_capabilities`, 2026-12-19.
- GPT-6.3 Astra's `persistent` effort gives the model a deadline of up to 24 hours instead of an
  effort level. Brief it with the stop condition and the check that proves it, or it spends the
  whole deadline. Third-party, Artificial Analysis, 2026-12-11.
- GPT-6.3 Astra abstains less and hallucinates more than GPT-6.2 Astra (64% on AA-Omniscience).
  Tell it to answer "not found" rather than guess, and to cite a source for each fact.
  Third-party, Artificial Analysis, 2026-12-11.

## Gemini (Antigravity)

- Naming: Carbon is the deepest tier, Neon the balanced one, Hydrogen the fast executor. An
  Orchestrator model plans with Carbon or Neon; its effort is fixed. Since 2026-12-18 it can
  execute with Helium.
- Gemini Helium (`gemini-helium`, released 2026-12-18) succeeds Hydrogen at the same price. Google
  aims it at parallel subagents and high-volume work, and Neon at planning. Its default effort is
  high. Vendor-stated, 2026-12-18, except the default and "succeeds", from Artificial Analysis.
- Helium's hallucination rate rises as effort falls: 16% at high, 20% at medium, 30% at low. Ask a
  low-effort worker to answer "not found" rather than guess. Third-party, Artificial Analysis,
  2026-12-19.
- A subagent starts with no parent history. Give it the verification commands.
- In the Gemini API, Google Search grounding and URL context are opt-in tools. Whether Antigravity
  sessions get web search by default was not found in Google's docs.
- No Gemini 4 model accepts the `minimal` thinking level. Helium does in the Gemini API.
- Observed in one research session: Gemini 4 Neon at medium took the longest of the three families
  on the same brief.

## T3 Code delegation (observed 2026-11-24)

- Provider ids are `claudeAgent`, `codex` and `antigravity`. The effort option is `effort` for
  Claude, `reasoningEffort` for Codex and `thought_level` for Gemini. `orchestrator_capabilities`
  is the live source; these names are here so a mismatch is easy to spot.
- Observed 2026-12-12: Codex efforts run up to `ultra`, plus `persistent` on GPT-6.3 Astra only.
  Claude efforts run up to `ultrathink`. Gemini 4 Neon and Hydrogen take `xhigh`; Carbon stops
  at `high`.
- Observed 2026-12-19: Helium takes low to `xhigh` in T3 Code. Its `minimal` level is not offered.

## Sources read on 2026-11-24

- Anthropic: the model overview, effort and release-notes pages, and the prompting guides for
  Fable 5.2, Opus 5.5, Sonnet 5.5 and Haiku 5.5, all under `platform.claude.com/docs`.
- OpenAI: the Codex model guide and prompting guide under `learn.chatgpt.com`, and the API model
  pages and changelog under `developers.openai.com/api/docs`.
- Google: the model, thinking, pricing and deprecation pages under `aistudio.google.com/docs`, and
  the model and subagent pages under `antigravity.google/docs`.

Added 2026-12-12 from the
[Artificial Analysis launch article](https://artificialanalysis.ai/articles/gpt-6-3-astra-new-number-two-intelligence)
for GPT-6.3 Astra. Added 2026-12-19 for Gemini Helium: the
[Google launch post](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/),
the [Antigravity post](https://antigravity.google/blog/gemini-helium-in-google-antigravity/) and the
[Artificial Analysis article](https://artificialanalysis.ai/articles/gemini-helium). The vendor
guides above were not re-read on either day, so their lines still date from 2026-11-24.

To refresh this page, follow [refresh-model-research.md](refresh-model-research.md).
