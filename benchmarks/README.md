# Synthetic episodic recall fixtures

This is a **development scaffold**, not a validated model benchmark. It generates structured synthetic memories, not real videos, images or latent neural representations. No model has been trained or evaluated yet. The initial source has not been executed.

```bash
python benchmarks/generate.py --seed 1 --count 60 --out dev.jsonl
python benchmarks/generate.py --seed 2 --count 60 --out heldout.jsonl
```

Each line has a randomized memory store of 24 encounters; each encounter has a searchable index, coarse gist, and finer details. Cases include coarse recall, exact detail, missing evidence, ambiguous similar events, and temporal order.

**Do not provide the evaluation object to the model.** It includes the answer, ground-truth evidence IDs, task mode and structured filters. Structured filters are reserved for deterministic controls; report if they are supplied to a policy. Independent seeds randomize examples but do not create disjoint semantic templates: this is a pilot, not a substitute for held-out real or paraphrased tasks. Target and distractor days share the same range, and episode IDs are opaque; future versions must audit remaining shortcut features and add independently held-out templates, modalities and entities. Use real evaluation only after these limitations are addressed.

Next implement the common read interface for index/gist/detail, recording bytes accessed plus the answer and evidence IDs. Compare full-history, fixed-k retrieval, and adaptive policy at matched budgets; include abstentions and fabricated details as separate outcomes. A correct exact lookup by a deterministic oracle is not evidence of learned intelligence.

No heavy computation is necessary to generate the fixtures. Run any model training in an available Colab session, not the personal PC.
