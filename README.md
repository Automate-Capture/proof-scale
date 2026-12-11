# ProofScale

ProofScale writes many candidate proofs for one mathematical statement, scores each one, repairs the weak ones, and returns the single best proof.

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)
[![Docs](https://img.shields.io/badge/docs-online-blue.svg)](https://automate-capture.github.io/proof-scale/)

**Status:** an experimental implementation, installed from source, not published to PyPI. Its default mode runs with no language model and produces template proofs scored by keyword rules; the model-backed code paths are written but this repository does not record a run of them. The repository has a test suite (`tests/`) and reports no benchmark results.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/assets/figures/pipeline-dark.svg">
    <img src="docs/assets/figures/pipeline-light.svg" alt="One theorem goes through ProofScale. The generator writes a population of candidate proofs, the verifier gives each a confidence score and marks suspect words, the repair step rewrites candidates scoring below the threshold, and the tournament selector returns the one proof with the best score, adjusted for diversity." width="820">
  </picture>
</p>

## The idea

A language model asked for one proof can hand back a plausible argument with a flaw in it. *Test-time scaling* means spending extra effort when the answer is requested, not during training. Here the extra effort is a *population*: many drafts of the same proof. Each draft is checked, drafts that look wrong are rewritten, and a selection step keeps one. The selection adds a small bonus for drafts that differ from the others, so the population does not collapse into copies of one draft.

The code also has a reinforcement-learning trainer that is meant to use the verifier's scores as a reward for improving the generator. See [What is and is not implemented](#what-is-and-is-not-implemented).

## Install

```bash
pip install git+https://github.com/Automate-Capture/proof-scale.git
```

Python 3.10 or later. The only runtime dependency is `numpy`. The distribution is named `proof-scale`; the Python package you import is **`llm_proof_tournament`**.

To work on it locally:

```bash
git clone https://github.com/Automate-Capture/proof-scale.git
cd proof-scale
pip install -e ".[dev]"
pytest -q
```

## Try it

```python
from llm_proof_tournament import Config, ProofPipeline

# With no model objects passed in, every stage uses its built-in rules.
pipeline = ProofPipeline(Config())

result = pipeline.run("Prove that n^2 - n is even for all integers n.")
print(result.proof_text)
print(result.confidence)
```

This prints one proof text and its confidence score between 0 and 1. In this mode the proof is filled in from three fixed templates (direct, contradiction, induction), so it shows how the pipeline runs, not that anything was proved. In one run the text read "Let n be an arbitrary integer. Then n can be written as 2j for some integer j. ..." with a confidence near 0.94, which makes the point: the keyword-based score rewards the shape of a proof, not its logic.

The pipeline takes its stages as optional arguments, so a real model can be supplied: `ProofPipeline(config, generator=ProofGenerator(config, model=m, tokenizer_obj=t), verifier=..., repair=...)`. `model` and `tokenizer_obj` are Hugging Face-style objects (`generate`, calling the tokenizer with `return_tensors="pt"`); the code imports `torch` only on that path, and `torch` is not a declared dependency.

## How it works

For one statement, `ProofPipeline.run` does the following (`src/llm_proof_tournament/main.py`):

1. **Generate.** `ProofGenerator.generate` draws `population_size` candidates (default 8), each a `ProofCandidate` holding the text and its per-token log-probabilities.
2. **Verify.** `ProofVerifier.score` returns a `VerifierOutput`: a `confidence` from 0 to 1 and an `error_mask`, one number per token marking where something looks wrong. In rule mode the score combines counts of logical connectives, mathematical terms and a conclusion marker, plus a penalty for patterns such as `3 = 5`. In model mode it is the class-1 probability of a sequence classifier, and the error mask is all zeros.
3. **Repair.** Every candidate whose confidence is below `verifier_threshold` (0.5) goes to `ProofRepair.repair`, which rewrites it using the error mask. A repaired draft replaces the original only if its re-scored confidence is higher. This repeats for up to `max_repair_rounds` (2) rounds.
4. **Select.** `TournamentSelector.select` ranks drafts by `confidence + diversity_weight × diversity` (weight 0.1). Diversity is the draft's mean normalised Levenshtein distance to the others. The top draft is returned. `select_top_k` returns several.

Alongside this, `RLTrainer.step` records each draft's score as a reward in a replay buffer.

## What is and is not implemented

| Part | What the code does |
|---|---|
| Rule mode (default) | The generator fills fixed templates; the verifier counts keywords; the repair step applies regular-expression substitutions. No model is loaded. |
| Model mode | Used only when you pass `model` and `tokenizer_obj` objects to `ProofGenerator`, `ProofVerifier` or `ProofRepair`. `Config` names default models (`gpt2`, `roberta-base`) but nothing downloads or loads them. |
| `Config.use_heuristic` | A field that no code reads. Rule mode is chosen by not passing a model. |
| Verification | There is no symbolic or formal checker. The verifier scores text; it does not check that a proof is correct. |
| `RLTrainer` | Computes a clipped policy-gradient loss from stored rewards. Its optimiser step builds a fresh tensor from the loss value, so it does not update the generator's weights. Treat it as a sketch. |
| Results | No benchmark or evaluation result is recorded in this repository. The paper in `paper/` says it reports none. |

## Modules

All under `src/llm_proof_tournament/`.

| Module | Description |
|--------|-------------|
| `config` | `Config` dataclass: population size, tournament settings, model names, thresholds, RL settings. |
| `data` | Dataset loading for proof tournament training and evaluation. |
| `generator` | `ProofGenerator`: candidate proofs by template (rule mode) or transformer sampling (model mode). |
| `main` | `ProofPipeline`: the orchestrator shown above. |
| `repair` | `ProofRepair`: fixes flawed proofs using verifier error masks. |
| `rl_trainer` | `RLTrainer`: PPO-style loss and replay buffer for the generator. |
| `tournament` | `TournamentSelector`: ranks a population by confidence and diversity. |
| `utils` | `ProofCandidate`, `VerifierOutput`, a tokenizer, `levenshtein`, `calibrate_confidence`. |
| `verifier` | `ProofVerifier`: scores candidates and builds the error mask. |

## Documentation and paper

- [Documentation site](https://automate-capture.github.io/proof-scale/)
- The write-up in this repository, "MaxProof: Scaling Mathematical Proof with Generative-Verifier RL and Population-Level Test-Time Scaling" (Young, 2026), is in [`paper/`](paper/) as [LaTeX source](paper/main.tex) and [PDF](paper/ProofScale-Young2026.pdf). It describes this prototype and states that no empirical results are reported. Some of its wording, and parts of the docs site, describe components (such as a symbolic checker) that the code here does not contain.
- The figure is rebuilt by `docs/assets/figures/src/figures.py`.

## Licence

[MIT](LICENSE) © Andrew Young / Automate Capture Research

This is an experimental implementation produced by an autonomous research pipeline. Published code alone does not establish independent reproduction or production readiness.
