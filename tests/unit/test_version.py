import tomllib
from pathlib import Path

import backend


def test_package_version_matches_pyproject() -> None:
    pyproject_path = Path(__file__).resolve().parents[2] / "pyproject.toml"
    pyproject = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))

    assert backend.__version__ == pyproject["project"]["version"]
