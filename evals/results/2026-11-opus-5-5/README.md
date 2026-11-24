# Clarity 0.3.0 vs 0.2.1 on Claude Opus 5.5

November 23, 2026. This follows the blinded protocol in `evals/JUDGE.md`. All raw outputs, judge
scores, and the unblinding keys are in this directory, so every number below can be checked.

## Setup

- **Writer model:** Claude Opus 5.5, with the skill installed and loaded via `SKILL.md`. Each
  case was a fresh conversation. Each run was one agent working through every case in the
  manifest, with run 2 in reverse order to limit order effects.
- **Judge model:** Claude Fable 5.2. It never saw the skill files, the condition names, or
  the outputs directory. Each judge got pairs labeled X and Y, with the order randomized per
  pair (seeds are in `scripts/`). Two judge agents per round, one per run.
- **Cases:** the 11 original cases in `evals/cases.json`, 5 new cases added in this PR, and the
  two long `samples/*.before.md` essays with the prompt "Rewrite this essay." That makes 18
  inputs per run.
- **Conditions:**

| Directory | Skill version |
|---|---|
| `outputs/old-r*` | 0.2.1, current `main` |
| `outputs/new-r*` | 0.3.0, first draft (round 1) |
| `outputs/v2-r*` | 0.3.0, after round-1 fixes (round 2) |
| `outputs/v3-r*` | 0.3.0 as shipped, six targeted cases only (round 3) |

Gaps in the protocol, stated up front: the judge is a model rather than a human panel. The
same team wrote the new cases and the new skill. Rounds 2 and 3 tuned against results on this
same case set, so there is no clean holdout. Treat the five new cases as targeted regression
checks, not independent evidence. The original 11 cases and the two samples predate this PR.

## Results

### Round 1: 0.2.1 vs 0.3.0 first draft (36 blinded pairs)

| | 0.2.1 | 0.3.0 |
|---|---|---|
| Preferred by judge | 6 | **22** (8 ties) |
| Hard-gate failures | 2 | **0** |
| Requirements and prohibitions met | 130/138 (94%) | **138/138 (100%)** |
| Mean score (1–5, six dimensions) | 3.89 | **4.12** |

The two 0.2.1 hard-gate failures were real. On `sample_how_ai_works` it added facts the source
didn't contain ("adds it, and repeats", "to train and run") and strengthened "somewhat
misleading" into "misleads more than it helps". On `sample_what_it_means_to_be_human` the
user asked for a rewrite and got back a review with an offer to rewrite later.

Round 1 also turned up a real regression in 0.3.0. On `rewrite_keeps_editorial_remarks_out_of_prose`
the first draft returned "a TK-laden stub" and dropped the author's own stance. 0.2.1 won
that case in both runs. The fix that went into round 2: the prose has to work even if the
author answers none of the questions, `[TK]` goes inside the prose only where a missing fact
would sit, and the author's opinions are kept as source material.

### Round 2: 0.2.1 vs 0.3.0 after fixes (36 blinded pairs)

| | 0.2.1 | 0.3.0 |
|---|---|---|
| Preferred by judge | 6 | **21** (9 ties) |
| Hard-gate failures | 1 | **0** |
| Requirements and prohibitions met | 128/136 (94%) | **136/136 (100%)** |
| Mean score | 3.93 | **4.15** |

Per dimension (round 2 means):

| Dimension | 0.2.1 | 0.3.0 |
|---|---|---|
| Task and medium fit | 4.22 | 4.61 |
| Fidelity | 4.39 | 4.75 |
| Substance | 3.69 | 3.61 |
| Authorship | 3.86 | 4.06 |
| Structure | 3.78 | 4.00 |
| Craft and restraint | 3.64 | 3.89 |

Substance is the one dimension where 0.3.0 doesn't gain. It is a little behind in both rounds,
because the new skill is stricter about not adding explanatory material the source lacks.

Split by case group, rounds 1 and 2 combined (wins for 0.3.0 / 0.2.1 / ties):

| Group | 0.3.0 | 0.2.1 | Tie |
|---|---|---|---|
| Original 11 cases (44 pairs) | **29** | 4 | 11 |
| Two long sample essays (8 pairs) | **8** | 0 | 0 |
| Five new targeted cases (20 pairs) | 6 | 8 | 6 |

The new targeted cases are not a win for 0.3.0. On the mannered-prose case it won 4 of 4: 0.2.1
kept "dial", "fire drill", and "flip of a switch" every time. But it lost the editorial-remarks
case and the light-polish case in round 2. On the editorial-remarks case it promoted the
author's unsupported "everyone agrees" to the opening. On the light-polish case it split a
sentence that was already working.

### Round 3: shipped 0.3.0 on the six weakest cases (12 blinded pairs)

Round 3 added two more instructions. Claims about what other people think need support, even
when the author's own opinions stay. And a light polish of prose that already works can
change nothing, as long as the reply says why. Both were checked on the four cases 0.3.0 had
lost or tied, plus two regression guards.

| | 0.2.1 | 0.3.0 |
|---|---|---|
| Preferred by judge | 5 | 3 (4 ties) |
| Hard-gate failures | 0 | 0 |

These were the hardest cases for the new skill, and here it came out roughly even with 0.2.1,
not ahead. The light-polish case now leaves the paragraph alone, as intended. The
editorial-remarks case now cuts "everyone agrees". Twice, though, the judge caught a change
note that described an edit 0.3.0 had not made. The shipped version adds a pre-delivery check
for exactly that. That check has not been evaluated.

## Output shape

From `metrics.json`, total and median reply length across the 18 inputs, plus markdown bold
spans:

| Condition | Total words | Median words | Bold spans |
|---|---|---|---|
| 0.2.1 run 1 / run 2 | 4,620 / 4,794 | 201 / 240 | 35 / 80 |
| 0.3.0 round 2, run 1 / run 2 | 4,106 / 3,472 | 181 / 157 | 0 / 0 |

0.3.0 replies run 11 to 28 percent shorter in total, and they drop the bold-label structure from change
notes and reviews.

## AI-detector check (exploratory)

Following `JUDGE.md`, detector results are not used as a quality or authorship judge. They
are recorded here because the PR asked about Pangram.

- **Rewrites of the two AI-written sample essays:** Pangram 4.1 rated the 0.2.1 and round-1 0.3.0 outputs
  alike as 100% AI (7 of 7 texts checked). That is expected. A fact-preserving rewrite keeps the
  source's sentences and claims, and no amount of editing gives a model draft a human author.
  The interview workflow exists for that.
- **Homepage intro copy:** the existing copy scored 100% human in three of three checks. Three
  model rewrites of it scored 100% AI, 68% AI, and 63% AI, so the shipped homepage keeps the
  original wording. It changes only structure (the reading list and its broken "Related
  projects" block) and markup.

## Reproducing

`scripts/blind*.py` built the judge pairs, and `scripts/unblind*.py` produced the tables above.
`scripts/metrics.py` produced `metrics.json`. They contain the absolute paths of the run
environment. Point `root` at a checkout of this directory to rerun them. The judge
instructions are in `judging/INSTRUCTIONS.md`, raw scores are in `judging/scores/`, and the
keys that map X/Y to conditions are in `judging/judge_key*.json`.
