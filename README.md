# Latent Recall Lab

**Research project, not a released model.**

Can a small, GPU-resident reasoning system approach the usefulness of much larger models by recalling just the information it needs, at the resolution it needs, rather than processing all its knowledge for every token?

[日本語の研究概要](README.ja.md) · [Research protocol](docs/research-protocol.md) · [Synthetic benchmark fixtures](benchmarks/README.md)

## Hypothesis

Inspired by functional distinctions in human memory, we want to investigate two separate computational resources: a compact reasoning core (reused for additional inference steps when useful), and a much larger, selectively accessed memory of experiences and learned knowledge. Memory should expose coarse representations first, allow targeted recovery of finer details, and represent uncertainty when evidence is missing.

This is not a faithful model of the human brain, a claim of consciousness, or a claim of a new architecture already proven to work. Related work predates this project.

## Proposed architecture

```text
text / image / audio / video
            |
    modality encoders
            |
     working state  <--- recurrent reasoning core (GPU-resident)
            |                       ^
            v                       |
     learned recall policy ----------+
       |      |      |
    index    gist   detail        (RAM / storage)
       \      |      /
    episodic and semantic memory
            |
     offline consolidation (future research)
```

The first experiment separates memory retrieval, refinement and reasoning rather than training a foundation model from scratch. It will compare full-history reasoning, conventional retrieval, fixed-budget retrieval, and progressively refined recall at equivalent total compute and memory budgets.

## Goals

- Primary hardware target: a single 16 GB GPU; secondary: Apple Silicon with 16 GB unified memory.
- Stretch research goal: >=85% of a strong frontier reference's score on a *predefined task suite*, eventually 95%, with usable end-to-end latency. These are targets, not results. Different benchmarks are not an interchangeable measure of intelligence.
- Report accuracy, unsupported answers, task completion time, bytes read from RAM/storage, peak memory, and maximum context length together. Distinguish stored from accessed parameters.
- Start with controlled episodic recall, then add actual visual inputs, learned retrieval, recurrent-depth reasoning, and larger task suites only when earlier evidence justifies it.

## Status, December 2026

- [x] Public research question and protocol
- [x] Initial synthetic fixture generator (not yet run or validated)
- [ ] Reproduce retrieval baselines on held-out data
- [ ] Train a recall/refinement policy and compare to unmodified base models
- [ ] Evaluate visual evidence and long-horizon reasoning
- [ ] Measure full inference on 16 GB GPU and 16 GB Apple Silicon
- [ ] Release a verified checkpoint only if results warrant it

No weights, benchmark scores, training runs or claimed frontier-equivalent capabilities are released at this stage. No private user data or proprietary model weights are used.

## Starting points

- McClelland et al. / complementary learning systems: [review](https://pubmed.ncbi.nlm.nih.gov/22141588/)
- [Episodic pattern completion](https://www.nature.com/articles/ncomms8462)
- [Scaling up Test-Time Compute with Latent Reasoning](https://arxiv.org/abs/2502.05171) / [Huginn code](https://github.com/seal-rg/recurrent-pretraining)
- [Titans: Learning to Memorize at Test Time](https://arxiv.org/abs/2501.00663)
- [Engram: Conditional Memory via Scalable Lookup](https://arxiv.org/abs/2601.07372)
- [Multimodal Filesystem Memory](https://arxiv.org/abs/2610.22686)
- [VideoMemBench](https://arxiv.org/abs/2610.40131)

Repository code and documentation: MIT. Third-party models, assets and datasets retain their own licenses. Any future checkpoint will have a model card, provenance and applicable license.
