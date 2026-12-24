# Research protocol v0

## Hypotheses, not claims

H1. Progressive recall (coarse index → gist → fine evidence) can improve recall accuracy per byte transferred compared with fixed-retrieval and full-history baselines.
H2. A learned policy can decide when to read higher-resolution memory and when to abstain; it must outperform a prompted unmodified base model plus retrieval at the same byte and time budget.
H3. Repeating a shared reasoning block can improve reasoning under fixed resident parameter capacity. Compare at equal wall-clock time and FLOPs as well as equal parameter capacity; a longer computation is not a free speedup.
H4. Modality-specific detail can be preserved without making all stored memories high-resolution working context. A compressed representation should not be treated as exact evidence.

## Phase 0: controlled, falsifiable tasks

Generate synthetic event records with distractors, ambiguous cues, chronology and withheld details. Each event has an index, coarse gist and optional fine evidence. Include exact ground-truth evidence IDs and unanswerable examples. The fixture generator is a protocol scaffold, not a validated benchmark or learned architecture.

Split by independently seeded episode IDs, entity combinations and task templates, and reserve previously unseen real examples. Do not select models using the final test set.

## Phase 1: memory read policy

1. Full-history baseline, no selection.
2. Strong query-conditioned lexical/vector retrieval with fixed byte budget, followed by the same answer model.
3. Progressive retrieval with a hand-coded scheduler (control).
4. Learned action policy choosing recall, refine, reason or finish.
5. Oracle evidence selection (upper bound; not comparable as deployed performance).

Keep the answer model, decoding settings, evaluation questions and evidence availability matched. Log both indexing and recall costs. Measure actual retrieval I/O rather than treating nominal parameter count or token count as bytes transferred. Evaluate missing evidence and similar competing episodes; count unsupported confident guesses as errors. Compare recall systems on unseen generated and authentic public-data tasks, not the development examples.

## Phase 2: model architecture

Start from reproducible open-weight baselines and public datasets. Evaluate recurrent-depth models against dense and MoE controls. Test whether shared compute and external memory can preserve more useful capacity at the same memory/latency budget. Do not assume output-only distillation reproduces teacher internal reasoning; use accessible licensed reference models rather than claiming to copy proprietary weights.

Prior art: [Huginn](https://arxiv.org/abs/2502.05171), [Titans](https://arxiv.org/abs/2501.00663), [Engram](https://arxiv.org/abs/2601.07372), [multimodal filesystem memory](https://arxiv.org/abs/2610.22686). Establish differences by ablation and literature review; combinations alone are not proof of novelty.

## Phase 3: actual multimodal memory and local hardware

Use licensed or procedurally generated images first. Store coarse visual embeddings and retain referenceable higher-res evidence when appropriate. Distinguish a recovered original observation from generated reconstruction. Then add audio/video understanding only after the image benchmark works.

Report:
- task exact-match, evidence recall and unsupported-answer rates, with uncertainty intervals;
- total stored bytes, peak VRAM and system RAM, bytes fetched per query and per generated token;
- end-to-end TTFT, generation throughput (p50/p95), seconds per correct task, and context size;
- separate benchmark component scores; benchmark ratios are not general IQ.

Reproducibility: pinned checkpoints and commits, explicit license and provenance, configs, seeds, environment, raw aggregate logs. Release negative results as well as gains. No private logs or identifiers. Resource budgets: only the existing available Colab allocation for experimentation; no guarantee of capacity and no paid upgrades. Initial target 16 GB GPU and 16 GB Apple Silicon. Stretch performance targets not established by Phase 0.

## Stop criteria

Do not scale a candidate when the result is explained by additional compute, extra read bytes, a weaker baseline, evidence leakage, or a synthetic-only oracle. Relate the claims to the tested task distributions and report what remains unknown.
