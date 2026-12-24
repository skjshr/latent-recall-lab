# Research agent guide

Read README.md and docs/research-protocol.md first. Follow the current open issue rather than inventing a different project.

- Optimize for demonstrated capability per memory and end-to-end latency, not smaller parameter count alone.
- Review relevant primary research and existing implementations before claiming a new method.
- Establish strong controls and record negative results. Keep held-out evaluation independent from training and development; do not present a synthetic oracle as model intelligence.
- Start with the smallest informative experiment. Avoid infrastructure, abstractions, and large runs until evidence justifies them.
- Use available Google Colab resources for model training and substantial benchmarking; confirm capacity and checkpoint artifacts before long runs. Do not launch local PC training or substantial benchmarks. Do not buy additional compute or use paid APIs without explicit approval.
- Use public or procedurally generated data only. Respect third-party licenses. Never publish credentials, private data, or unapproved weight files.
- Write reproducible scripts, seeds and results. Every claim must distinguish measured, simulated, proposed and unknown.
- Do not claim parity with closed frontier models from parameter counts, unrelated benchmark scores or speculative results.
- No unnecessary deployment, external communication or automated publication of model weights.
