# Architecture

For one statement, `ProofPipeline.run` runs four stages in order:

```mermaid
flowchart LR
    A["Generator"]
    B["Verifier"]
    C["Repair"]
    D["Tournament"]
    A --> B
    B --> C
    C --> D
```

1. **Generate.** `ProofGenerator.generate` draws `population_size` candidates (default 8). Without a model it fills three fixed templates; with a model and tokenizer passed in it samples from the model.
2. **Verify.** `ProofVerifier.score` returns a confidence from 0 to 1 and a per-token error mask. Without a model it counts logical connectives, mathematical terms and a conclusion marker and penalises patterns such as `3 = 5`. With a model it is the class-1 probability of a sequence classifier.
3. **Repair.** Candidates below `verifier_threshold` (0.5) go to `ProofRepair.repair`. A repaired draft replaces the original only if its re-scored confidence is higher. This repeats for up to `max_repair_rounds` (2) rounds.
4. **Select.** `TournamentSelector.select` ranks by confidence plus `diversity_weight` (0.1) times the draft's mean normalised Levenshtein distance to the others, and returns the top draft.

`RLTrainer.step` also records each draft's score as a reward in a replay buffer. `RLTrainer.update_policy` computes a clipped policy-gradient loss from it, but its optimiser step does not update the generator's weights, so training is a sketch.

## Modules

| Module | Description |
|--------|-------------|
| `config` | `Config` dataclass of settings. The model names it holds are not loaded by any code, and `use_heuristic` is not read. |
| `data` | `ProofDataset`: ten built-in elementary number-theory statements with proofs. It does not download data. |
| `generator` | `ProofGenerator`: template proofs, or sampling from a model passed in. |
| `main` | `ProofPipeline`: the orchestrator described above. |
| `repair` | `ProofRepair`: regular-expression substitutions, or a model passed in. |
| `rl_trainer` | `RLTrainer` and a replay buffer; a sketch that does not update weights. |
| `tournament` | `TournamentSelector`: ranking by confidence and diversity. |
| `utils` | `ProofCandidate`, `VerifierOutput`, a tokenizer, `levenshtein`, `calibrate_confidence`. |
| `verifier` | `ProofVerifier`: keyword scoring, or a classifier passed in. It scores text; it does not check that a proof is correct. |
