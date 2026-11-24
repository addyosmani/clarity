# Sample provenance

These samples demonstrate different workflows. They are examples, not detector benchmarks.

| Pair | Workflow | Provenance and limits |
|---|---|---|
| `how-ai-works.before.md` → `how-ai-works.after.md` | Fact-preserving rewrite | Produced by Clarity 0.3.0 with Claude Opus 5.5 during the evaluation in `evals/results/2026-11-opus-5-5/`. The rewrite uses only claims present in the source. The unsourced scaling claim is flagged for the author in the change note rather than backed with invented research. |
| `what-it-means-to-be-human.before.md` → `what-it-means-to-be-human.after.md` | Fact-preserving rewrite | Produced the same way. The rewrite changes structure and language without adding quotations, dates, studies, or examples absent from the source. "Experts argue" and "Studies show" keep their original strength; the change note asks the author to source or cut them. |
| `what-it-means-to-be-human.transcript.txt` → `what-it-means-to-be-human.after-interview.md` | Co-write from an interview | The draft is built from Addy's supplied language. It intentionally preserves some repetition and conversational phrasing. It demonstrates provenance, not a claim that every sentence is maximally polished. |

The PNG files record an exploratory detector check from the earlier project. They do not establish
authorship, writing quality, or a general performance claim, and the runtime skill does not optimize
for them.
