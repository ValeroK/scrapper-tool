"""Contributor and image tooling must match what the lock and CI actually use.

``.pre-commit-config.yaml`` and the ``Dockerfile`` are read by nothing that runs
in CI, so they drift silently: the pre-commit ruff sat on v0.9.0 while the lock
carried 0.17.x, and the image stayed on Python 3.13 after CI moved to 3.14. These
tests read each file as text, TOML or YAML and tie it to the value it must follow.
"""

from __future__ import annotations

import importlib.metadata
import re
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]

# Surveyed 2026-12-02. 'Newest' has no offline oracle, so the survey result is
# pinned here; the next refresh updates these two constants with the survey.
# pre-commit-hooks: https://github.com/pre-commit/pre-commit-hooks/releases
PRE_COMMIT_HOOKS_REV = "v6.0.0"
# uv Docker tag is a minor, never a patch or `latest`.
# https://github.com/astral-sh/uv/releases (0.13.12 at the survey date)
UV_IMAGE_MINOR = "0.13"


def _precommit_rev(repo_fragment: str) -> str:
    config = yaml.safe_load((ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8"))
    revs = [r["rev"] for r in config["repos"] if repo_fragment in r["repo"]]
    assert len(revs) == 1, f"expected one {repo_fragment} entry in .pre-commit-config.yaml"
    return str(revs[0])


def _locked_version(name: str) -> str:
    lock = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
    versions = [p["version"] for p in lock["package"] if p["name"] == name]
    assert len(versions) == 1, f"expected one {name} entry in uv.lock, got {versions}"
    return str(versions[0])


def _dockerfile() -> str:
    return (ROOT / "Dockerfile").read_text(encoding="utf-8")


def test_precommit_ruff_rev_equals_locked_ruff() -> None:
    rev = _precommit_rev("astral-sh/ruff-pre-commit")
    locked = "v" + _locked_version("ruff")
    assert rev == locked, f".pre-commit-config.yaml ruff rev is {rev!r} but uv.lock has {locked!r}"
    try:
        installed = "v" + importlib.metadata.version("ruff")
    except importlib.metadata.PackageNotFoundError:
        return
    assert rev == installed, f"pre-commit ruff rev is {rev!r} but ruff {installed!r} is installed"


def test_precommit_hooks_rev_is_the_surveyed_release() -> None:
    assert _precommit_rev("pre-commit/pre-commit-hooks") == PRE_COMMIT_HOOKS_REV


def test_dockerfile_uv_image_is_the_surveyed_minor() -> None:
    tags = re.findall(r"ghcr\.io/astral-sh/uv:(\S+)", _dockerfile())
    assert len(tags) == 1, f"expected exactly one uv image reference, got {tags}"
    assert re.fullmatch(r"\d+\.\d+", tags[0]), f"uv tag {tags[0]!r} must be a minor, e.g. 0.13"
    assert tags[0] == UV_IMAGE_MINOR


def test_dockerfile_stages_use_ci_python_slim_bookworm() -> None:
    ci = yaml.safe_load((ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8"))
    versions = ci["jobs"]["test"]["strategy"]["matrix"]["python-version"]
    assert versions == ["3.14"]
    froms = re.findall(r"^FROM (python:\S+) AS (\w+)\s*$", _dockerfile(), flags=re.MULTILINE)
    assert [stage for _, stage in froms] == ["builder", "runtime"]
    for image, _ in froms:
        assert image == f"python:{versions[0]}-slim-bookworm"


def test_dockerfile_mentions_no_python_313() -> None:
    lines = [n for n, line in enumerate(_dockerfile().splitlines(), 1) if "3.13" in line]
    assert not lines, f"Dockerfile still mentions 3.13 on lines {lines}"
