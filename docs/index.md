# ProofScale

**A prototype that writes many candidate proofs for one statement, scores each, repairs the weak ones and returns the best.**

ProofScale turns a single proof attempt into a population. For one statement it generates candidates, scores each with a verifier, rewrites candidates that score below a threshold, and selects one by score plus a small bonus for being different from the others. By default it uses no language model: the generator fills three fixed templates and the verifier counts keywords, so the score rewards the shape of a proof, not its logic.

The model-backed code paths (a causal language model for generation, a sequence classifier for scoring) are written but this repository records no run of them. There is no symbolic or formal proof checker, the reinforcement-learning trainer does not update the generator, and no benchmark result is recorded.

## Quick Start

```python
from llm_proof_tournament import Config, ProofPipeline

# With no model objects passed in, every stage uses its built-in rules.
pipeline = ProofPipeline(Config())

result = pipeline.run("Prove that n^2 - n is even for all integers n.")
print(result.proof_text)
print(result.confidence)
```

See [Installation](getting-started/installation.md) and the [Quick Start guide](getting-started/quick-start.md) to go further, or the [API Reference](reference.md).
