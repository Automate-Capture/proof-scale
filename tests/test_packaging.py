"""The wheel must name the import package, since the distribution name differs."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_wheel_target_names_import_package():
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert "[tool.hatch.build.targets.wheel]" in text
    assert 'packages = ["src/llm_proof_tournament"]' in text
    assert (ROOT / "src" / "llm_proof_tournament" / "__init__.py").exists()
