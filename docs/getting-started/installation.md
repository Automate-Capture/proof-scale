# Installation

Install the latest version directly from GitHub:

```bash
pip install git+https://github.com/Automate-Capture/proof-scale.git
```

Requires Python ≥ 3.10. The only runtime dependency is `numpy`. The distribution is named `proof-scale`; the package you import is `llm_proof_tournament`.

### Development install

```bash
git clone https://github.com/Automate-Capture/proof-scale.git
cd proof-scale
pip install -e ".[dev]"
pytest -q
```

> Not published to PyPI — install from source as shown above.
