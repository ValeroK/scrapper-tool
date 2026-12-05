"""The declared dependency constraints are met by what is installed and locked.

``uv lock`` resolves whatever pyproject allows, so these tests cannot tell a
refreshed tree from an untouched one (``uv lock --upgrade --dry-run`` is the
done-check for that). What they do prove: every requirement and override in
pyproject holds for the installed versions, the committed lock was produced from
the current pyproject, the mcp cap is mirrored, and CI's pinned inputs (camoufox
build, action refs) agree with the lock and with each other.
"""

from __future__ import annotations

import importlib.metadata
import json
import re
import tomllib
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import pytest
import yaml
from packaging.markers import Marker
from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet
from packaging.utils import canonicalize_name
from packaging.version import Version

import scrapper_tool

ROOT = Path(__file__).resolve().parents[2]
WORKFLOWS = sorted((ROOT / ".github" / "workflows").glob("*.yml"))
PYPROJECT = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
LOCK = tomllib.loads((ROOT / "uv.lock").read_text(encoding="utf-8"))
EXTRAS: dict[str, list[str]] = PYPROJECT["project"]["optional-dependencies"]
OVERRIDES: list[str] = PYPROJECT["tool"]["uv"]["override-dependencies"]

# Surveyed 2026-12-02. 'Newest' has no offline oracle, so the survey result is
# pinned here and the next refresh updates it.
# https://github.com/actions/checkout/releases (v7.0.1; the repo tracks the major)
ACTIONS_CHECKOUT_REF = "v7"
# https://github.com/astral-sh/setup-uv/releases (v10.4.1; the repo pins exactly)
SETUP_UV_REF = "v10.4.1"
# https://github.com/actions/cache/releases (v6.1.0; the repo tracks the major)
ACTIONS_CACHE_REF = "v6"

# Locked prereleases that are deliberate: {package: (version, reason)}.
PRERELEASE_ALLOWLIST: dict[str, tuple[str, str]] = {}

Lookup = Callable[[str], str]


@dataclass(frozen=True)
class Check:
    violations: list[str]
    not_installed: list[str]
    evaluated: int


def check_requirements(label: str, requirements: list[str], lookup: Lookup) -> Check:
    """Check each requirement against the installed version ``lookup`` reports.

    Names go through ``Requirement.name`` (so ``uvicorn[standard]`` and
    ``PyYAML`` are looked up by their distribution name), requirements whose
    marker does not apply here are not evaluated, and a missing distribution is
    reported as not installed rather than as a pass.
    """
    violations: list[str] = []
    not_installed: list[str] = []
    evaluated = 0
    for raw in requirements:
        req = Requirement(raw)
        if req.marker is not None and not req.marker.evaluate():
            continue
        try:
            installed = lookup(req.name)
        except importlib.metadata.PackageNotFoundError:
            not_installed.append(raw)
            continue
        evaluated += 1
        if not req.specifier.contains(installed):
            violations.append(f"[{label}] {raw}: installed {installed}")
    return Check(violations, not_installed, evaluated)


def assert_core_installed(requirements: list[str], lookup: Lookup) -> None:
    check = check_requirements("dependencies", requirements, lookup)
    assert not check.not_installed, f"core dependencies not installed: {check.not_installed}"
    assert not check.violations, check.violations


def mcp_bound_problems(agent_req: str, override_req: str) -> list[str]:
    """Why the two mcp requirements are not a mirrored ``<3`` cap; [] if they are."""
    agent, override = Requirement(agent_req), Requirement(override_req)
    problems = []
    if agent.specifier != override.specifier:
        problems.append(f"extra says {agent.specifier} but override says {override.specifier}")
    for where, req in (("extra", agent), ("override", override)):
        spec = req.specifier
        if Version("3.0.0") in spec:
            problems.append(f"{where} admits mcp 3.0.0")
        if SpecifierSet(str(spec), prereleases=True).contains("3.0.0rc1"):
            problems.append(f"{where} admits mcp 3.0.0rc1")
        if Version("2.999") not in spec:
            problems.append(f"{where} rejects mcp 2.999")
    return problems


def workflow_action_refs(texts: dict[str, str]) -> dict[str, dict[str, set[str]]]:
    """``{action: {ref: {file names}}}`` over every ``uses:`` (list-item or bare)."""
    found: dict[str, dict[str, set[str]]] = {}
    for name, text in texts.items():
        for match in re.finditer(r"^\s*(?:-\s+)?uses:\s*([^\s#]+)", text, re.MULTILINE):
            target = match.group(1).strip("'\"")
            if target.startswith(("./", "docker://")) or "@" not in target:
                continue
            action, ref = target.rsplit("@", 1)
            found.setdefault(action, {}).setdefault(ref, set()).add(name)
    return found


def _workflow_texts() -> dict[str, str]:
    return {p.name: p.read_text(encoding="utf-8") for p in WORKFLOWS}


def _locked_version(name: str) -> str:
    versions = [p["version"] for p in LOCK["package"] if p["name"] == name]
    assert len(versions) == 1, f"expected one {name} in uv.lock, got {versions}"
    return str(versions[0])


def _installed(name: str) -> str:
    return importlib.metadata.version(name)


# --- the checkers themselves must be able to fail ---------------------------


def test_range_checker_reports_an_out_of_range_installed_version() -> None:
    reqs = ["mcp>=2.1.1,<3"]
    too_new = check_requirements("agent", reqs, lambda _: "3.0.0")
    assert len(too_new.violations) == 1
    for needle in ("agent", "mcp>=2.1.1,<3", "3.0.0"):
        assert needle in too_new.violations[0]
    assert len(check_requirements("agent", reqs, lambda _: "2.1.0").violations) == 1
    assert check_requirements("agent", reqs, lambda _: "2.5.0").violations == []
    gated = check_requirements("agent", ['foo>=1; python_version < "3.0"'], lambda _: "0.1")
    assert gated.violations == [] and gated.evaluated == 0

    def missing(_: str) -> str:
        raise importlib.metadata.PackageNotFoundError

    absent = check_requirements("agent", ["foo>=1"], missing)
    assert absent.not_installed == ["foo>=1"]
    assert absent.evaluated == 0


def test_absent_core_dependency_fails_rather_than_skips() -> None:
    def lookup(name: str) -> str:
        if name == "selectolax":
            raise importlib.metadata.PackageNotFoundError(name)
        return "99"

    with pytest.raises(AssertionError, match="selectolax"):
        assert_core_installed(["httpx>=0.27", "selectolax>=0.3.21"], lookup)


@pytest.mark.parametrize(("extra", "count"), [("dev", 9), ("http", 4)])
def test_always_installed_extras_are_actually_checked(extra: str, count: int) -> None:
    check = check_requirements(extra, EXTRAS[extra], _installed)
    assert check.evaluated == count, check
    assert check.not_installed == []


def test_mcp_mirror_check_rejects_a_bare_or_mismatched_override() -> None:
    assert mcp_bound_problems("mcp>=2.1.1,<3", "mcp>=2.1.1")
    assert mcp_bound_problems("mcp>=2.1.1,<3", "mcp>=2.2,<3")
    assert mcp_bound_problems("mcp>=2.1.1,<4", "mcp>=2.1.1,<4")
    assert mcp_bound_problems("mcp>=2.1.1,<3", "mcp<3,>=2.1.1") == []


def test_workflow_action_check_catches_a_split_ref_and_is_not_vacuous() -> None:
    refs = workflow_action_refs(
        {
            "a.yml": "      - uses: actions/checkout@v7\n      - uses: ./local\n",
            "b.yml": "        uses: actions/checkout@v6\n        uses: docker://alpine:3\n",
        }
    )
    assert refs == {"actions/checkout": {"v7": {"a.yml"}, "v6": {"b.yml"}}}
    real = workflow_action_refs(_workflow_texts())
    assert "astral-sh/setup-uv" in real
    seen_in = {name for files in real["actions/checkout"].values() for name in files}
    assert seen_in == {
        "ci.yml",
        "release.yml",
        "live-canary.yml",
        "live-agent.yml",
        "docker-release.yml",
    }


# --- the declared constraints hold ------------------------------------------


def test_core_dependencies_are_installed_and_in_range() -> None:
    assert_core_installed(PYPROJECT["project"]["dependencies"], _installed)


@pytest.mark.parametrize(
    "extra",
    [
        e
        for e, reqs in sorted(EXTRAS.items())
        if any(not r.startswith("scrapper-tool[") for r in reqs)
    ],
)
def test_installed_extra_requirements_are_in_range(extra: str) -> None:
    reqs = [r for r in EXTRAS[extra] if canonicalize_name(Requirement(r).name) != "scrapper-tool"]
    check = check_requirements(extra, reqs, _installed)
    assert not check.violations, "\n".join(check.violations)
    if not check.evaluated:
        pytest.skip(f"no requirement of extra {extra!r} is installed")


def test_installed_overrides_are_in_range() -> None:
    check = check_requirements("override-dependencies", OVERRIDES, _installed)
    assert not check.violations, "\n".join(check.violations)
    assert check.evaluated > 0, "no override was evaluated, the test is vacuous"


def test_mcp_bound_is_mirrored_and_capped() -> None:
    (agent,) = [r for r in EXTRAS["agent"] if Requirement(r).name == "mcp"]
    (override,) = [r for r in OVERRIDES if Requirement(r).name == "mcp"]
    assert mcp_bound_problems(agent, override) == []


# --- the committed lock and CI inputs agree with pyproject ------------------


def _norm(raw_name: str, extras: set[str], spec: SpecifierSet, marker: Marker | None) -> tuple:
    return (
        canonicalize_name(raw_name),
        tuple(sorted(canonicalize_name(e) for e in extras)),
        str(sorted(map(str, spec))),
        str(marker) if marker else None,
    )


def test_committed_lock_manifest_matches_pyproject() -> None:
    """Content check of the lock. Staleness is gated in CI by `uv sync --locked`:
    `uv run` re-locks a stale lock before this test can read it."""
    manifest = {
        _norm(o["name"], set(), SpecifierSet(o.get("specifier", "")), None)
        for o in LOCK["manifest"]["overrides"]
    }
    declared = {_norm(r.name, r.extras, r.specifier, r.marker) for r in map(Requirement, OVERRIDES)}
    assert manifest == declared, (
        f"uv.lock overrides differ from pyproject: lock-only {sorted(manifest - declared)}, "
        f"pyproject-only {sorted(declared - manifest)}"
    )

    (root,) = [p for p in LOCK["package"] if p["name"] == "scrapper-tool"]
    locked = {
        _norm(
            d["name"],
            set(d.get("extras", [])),
            SpecifierSet(d.get("specifier", "")),
            Marker(d["marker"]) if "marker" in d else None,
        )
        for d in root["metadata"]["requires-dist"]
    }
    expected = {
        _norm(r.name, r.extras, r.specifier, None)
        for r in map(Requirement, PYPROJECT["project"]["dependencies"])
    }
    for extra, reqs in EXTRAS.items():
        for r in map(Requirement, reqs):
            expected.add(_norm(r.name, r.extras, r.specifier, Marker(f"extra == '{extra}'")))
    assert locked == expected, (
        f"uv.lock requires-dist differs from pyproject: lock-only {sorted(locked - expected)}, "
        f"pyproject-only {sorted(expected - locked)}"
    )


def test_lock_root_package_version_equals_dunder_version() -> None:
    (root,) = [
        p
        for p in LOCK["package"]
        if p["name"] == "scrapper-tool" and p["source"] == {"editable": "."}
    ]
    assert root["version"] == scrapper_tool.__version__


def test_ci_camoufox_comment_matches_locked_camoufox() -> None:
    ci = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    locked = _locked_version("camoufox")
    for stated in re.findall(r"camoufox==(\d+\.\d+\.\d+)", ci):
        assert stated == locked, f"ci.yml says camoufox=={stated} but uv.lock has {locked}"


def test_ci_camoufox_build_equals_the_pin_camoufox_ships() -> None:
    try:
        importlib.metadata.version("camoufox")
    except importlib.metadata.PackageNotFoundError:
        pytest.skip("camoufox is not installed")
    from camoufox.browser_pin import load_pin

    pin = load_pin()
    assert pin is not None, "camoufox ships no browser-pin.json"
    ci = yaml.safe_load((ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8"))
    assert str(ci["env"]["CAMOUFOX_BUILD"]) == pin.spec


def test_workflow_action_versions_are_consistent() -> None:
    split = {
        action: sorted(refs)
        for action, refs in workflow_action_refs(_workflow_texts()).items()
        if len(refs) > 1
    }
    assert not split, f"actions pinned to more than one ref across workflows: {split}"


def test_workflow_actions_equal_the_surveyed_releases() -> None:
    refs = workflow_action_refs(_workflow_texts())
    for action, expected in (
        ("actions/checkout", ACTIONS_CHECKOUT_REF),
        ("astral-sh/setup-uv", SETUP_UV_REF),
        ("actions/cache", ACTIONS_CACHE_REF),
    ):
        assert set(refs[action]) == {expected}, f"{action} is at {sorted(refs[action])}"


def test_lock_has_no_prerelease_versions() -> None:
    prereleases = {
        p["name"]: p["version"]
        for p in LOCK["package"]
        if Version(p["version"]).is_prerelease
        and PRERELEASE_ALLOWLIST.get(p["name"], ("",))[0] != p["version"]
    }
    assert not prereleases, f"uv.lock holds prereleases: {prereleases}"
    assert "prerelease" not in PYPROJECT["tool"]["uv"]


def test_version_is_at_least_4_7_0() -> None:
    assert Version(scrapper_tool.__version__) >= Version("4.7.0")


def test_openapi_snapshot_version_matches_dunder_version() -> None:
    spec = ROOT / "docs" / "openapi"
    as_json = json.loads((spec / "openapi.json").read_text(encoding="utf-8"))
    as_yaml = yaml.safe_load((spec / "openapi.yaml").read_text(encoding="utf-8"))
    assert as_json["info"]["version"] == scrapper_tool.__version__
    assert as_yaml["info"]["version"] == scrapper_tool.__version__
