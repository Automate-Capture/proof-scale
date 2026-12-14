# Research Background

## What problem this addresses

A language model asked for one mathematical proof can return a plausible argument that contains a flaw. *Test-time scaling* spends extra effort when the answer is requested instead of during training. Here the extra effort is a *population*: several drafts of the same proof, each scored, with the weak ones rewritten and one selected.

## Related work

| Approach | Core idea |
|----------|-----------|
| Chain-of-thought prompting (Wei et al., 2022) | Prompt the model to write intermediate reasoning steps. |
| Self-consistency (Wang et al., 2022) | Sample several reasoning paths and take the most common answer. |
| ReAct (Yao et al., 2022) | Interleave reasoning with actions such as tool calls. |
| Training verifiers (Cobbe et al., 2021) | Train a verifier that ranks sampled solutions to math word problems. |
| Population Based Training (Jaderberg et al., 2017) | Train a population of models and copy settings from better members to worse ones. |

ProofScale does not reproduce or compare against any of these.

## What this implementation is

The `llm_proof_tournament` package combines three pieces in one pipeline: a population of candidates, a scoring and repair step, and diversity-aware selection. See [Architecture](architecture.md) for the stages.

- The default mode uses no language model. The generator fills three fixed templates and the verifier counts keywords, so a high score reflects the shape of a proof, not its correctness.
- Generation, scoring and repair accept a Hugging Face-style model if you pass one in. This repository records no run of those paths.
- There is no symbolic or formal checker, and no use of SymPy or a proof assistant.
- `RLTrainer` stores rewards and computes a clipped policy-gradient loss, but does not update the generator's weights.
- The test suite (`tests/`, 55 tests) checks that the code behaves as written in rule mode: for example that a scripted valid proof scores above a scripted corrupted one. It does not measure whether the system can tell correct proofs from incorrect ones.
- No benchmark result is recorded. Measuring accuracy against population size on a theorem benchmark is not done.

## References

1. Wei, J., et al. "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models." arXiv:2201.11903, 2022.
2. Wang, X., et al. "Self-Consistency Improves Chain of Thought Reasoning in Language Models." arXiv:2203.11171, 2022.
3. Yao, S., et al. "ReAct: Synergizing Reasoning and Acting in Language Models." arXiv:2210.03629, 2022.
4. Cobbe, K., et al. "Training Verifiers to Solve Math Word Problems." arXiv:2110.14168, 2021.
5. Jaderberg, M., et al. "Population Based Training of Neural Networks." arXiv:1711.09846, 2017.
