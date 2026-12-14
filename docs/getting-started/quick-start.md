# Quick Start

The following example runs against the installed package. It uses the built-in rules, so no model is downloaded:

```python
from llm_proof_tournament import Config, ProofPipeline

# With no model objects passed in, every stage uses its built-in rules.
pipeline = ProofPipeline(Config())

result = pipeline.run("Prove that n^2 - n is even for all integers n.")
print(result.proof_text)
print(result.confidence)
```

This prints one proof text and a confidence score between 0 and 1. In this mode the proof is filled in from three fixed templates, so the output shows how the pipeline runs, not that anything was proved.

To use a model, pass Hugging Face-style objects to the stages, for example `ProofGenerator(config, model=m, tokenizer_obj=t)`. `torch` is imported only on that path and is not a declared dependency. This repository records no run of the model paths.

For the full public API, see the [API Reference](../reference.md). For how the
pieces fit together, see [Architecture](../architecture.md).
