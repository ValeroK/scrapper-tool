"""Smoke tests — package importability + top-level re-exports.

Replaced piecemeal by milestone-specific test modules. Until M9
release, the smoke checks here keep the broader CI surface honest.
"""

from __future__ import annotations

import datetime
import hashlib
import importlib.metadata
import re
import tomllib
import typing
from pathlib import Path

import pytest
from packaging.requirements import Requirement
from packaging.utils import canonicalize_name

import scrapper_tool
import scrapper_tool.patterns


def test_version_is_set() -> None:
    """``scrapper_tool.__version__`` is a non-empty string."""
    assert isinstance(scrapper_tool.__version__, str)
    assert scrapper_tool.__version__


def test_version_matches_pyproject() -> None:
    """The version is declared twice and nothing kept the two in step.

    ``pyproject.toml`` feeds the sdist/wheel and PyPI; ``__version__`` feeds
    ``/version``, ``/ready``, the OpenAPI spec's ``info.version`` and doctor's
    banner. A bump that touches one and not the other publishes a package whose
    own API reports a different number, and every existing assertion compares
    a surface to ``__version__`` rather than to the packaging metadata, so all
    of them would still pass.
    """
    import tomllib
    from pathlib import Path

    pyproject = Path(__file__).resolve().parents[2] / "pyproject.toml"
    declared = tomllib.loads(pyproject.read_text(encoding="utf-8"))["project"]["version"]
    assert declared == scrapper_tool.__version__, (
        f"pyproject.toml says {declared!r} but __version__ is "
        f"{scrapper_tool.__version__!r} — bump both"
    )


def test_patterns_subpackage_importable() -> None:
    """The ``patterns`` subpackage imports without error.

    Submodules (``a``, ``b``, ``c``, ``d``) are populated by milestones
    M3-M5; only the subpackage namespace is asserted here.
    """
    assert scrapper_tool.patterns.__name__ == "scrapper_tool.patterns"


def test_top_level_reexports() -> None:
    """The most commonly used symbols are reachable from ``scrapper_tool``."""
    assert hasattr(scrapper_tool, "vendor_client")
    assert hasattr(scrapper_tool, "request_with_retry")
    assert hasattr(scrapper_tool, "VendorHTTPError")
    assert hasattr(scrapper_tool, "ScrapingError")
    assert hasattr(scrapper_tool, "BlockedError")
    assert hasattr(scrapper_tool, "ParseError")


# --- CHANGELOG entry for the current version -------------------------------

_ROOT = Path(__file__).resolve().parents[2]
_ENTRY_HEADING = re.compile(r"^## \[(\d+\.\d+\.\d+)\] - (\d{4}-\d{2}-\d{2})$", re.MULTILINE)
# sha256 of the whole 4.7.0 section as committed in c061e80 (heading to the next
# "## [" heading). The release history is append-only.
_CHANGELOG_4_8_0_SHA256 = "80971da2cf281756a36b28cedac73edbe40934897b772d042998f0c1d01855a8"


def _changelog_entries(text: str) -> list[tuple[str, str, str]]:
    """Versioned entries as (version, date, section), newest first.

    ``section`` runs from the heading line to the next ``## [`` heading, so
    ``## [Unreleased]`` is never an entry and one entry's text cannot leak
    into another's.
    """
    found = list(_ENTRY_HEADING.finditer(text))
    entries = []
    for match in found:
        end = text.find("\n## [", match.end())
        section = text[match.start() : end + 1 if end != -1 else len(text)]
        entries.append((match.group(1), match.group(2), section))
    return entries


def _first_entry(text: str) -> tuple[str, str, str]:
    entries = _changelog_entries(text)
    assert entries, "CHANGELOG.md has no versioned entry"
    return entries[0]


def _current_entry() -> tuple[str, str, str]:
    return _first_entry((_ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))


def _subsection(section: str, title: str) -> str:
    """Text under ``### title`` up to the next ``### `` heading, or ''."""
    match = re.search(rf"^### {re.escape(title)}\n(.*?)(?=^### |\Z)", section, re.M | re.S)
    return match.group(1) if match else ""


def _bullets(text: str) -> list[str]:
    return [b.strip() for b in re.split(r"(?m)^- ", text)[1:]]


def test_changelog_heading_parser_skips_unreleased() -> None:
    text = "# Changelog\n\n## [Unreleased]\n\n- x\n\n## [9.9.9] - 2026-01-01\n\n- a\n"
    assert _first_entry(text)[0] == "9.9.9"
    two = (
        "## [9.9.9] - 2026-01-02\n\n- a\n\n"
        "## [9.9.8] - 2026-01-01\n\n### Held back\n\n- tls.peet.ws\n"
    )
    _, _, section = _first_entry(two)
    assert "- a" in section
    assert "### Held back" not in section
    assert "tls.peet.ws" not in section
    with pytest.raises(AssertionError, match="no versioned entry"):
        _first_entry("# Changelog\n\n## [Unreleased]\n")


def test_changelog_top_version_matches_dunder_version() -> None:
    version, date, _ = _current_entry()
    assert version == scrapper_tool.__version__
    datetime.date.fromisoformat(date)


def test_changelog_current_entry_has_changed_and_held_back() -> None:
    _, _, section = _current_entry()
    assert section.find("### Changed") != -1
    assert section.find("### Changed") < section.find("### Held back")
    assert _bullets(_subsection(section, "Changed"))
    assert _bullets(_subsection(section, "Held back"))


def _upper_cap(dist: str) -> str:
    """The ``<X`` specifier pyproject declares for ``dist`` in any extra."""
    pyproject = tomllib.loads((_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    for reqs in pyproject["project"]["optional-dependencies"].values():
        for raw in reqs:
            req = Requirement(raw)
            if canonicalize_name(req.name) == dist:
                for spec in req.specifier:
                    if spec.operator == "<":
                        return f"<{spec.version}"
    raise AssertionError(f"pyproject declares no upper cap for {dist}")


def test_changelog_held_back_names_the_rechecked_pins() -> None:
    _, _, section = _current_entry()
    held = _subsection(section, "Held back")
    bullets = _bullets(held)
    browser_use = [b for b in bullets if "browser-use" in b.lower()]
    assert browser_use, "no Held back bullet names browser-use"
    for reason in ("sandbox", "on_step_end", "ChatOllama"):
        assert any(reason.lower() in b.lower() for b in browser_use), (
            f"browser-use refusal reason {reason!r} is missing from Held back"
        )
    for dist in ("mcp", "camoufox", "browser-use"):
        cap = _upper_cap(dist)
        assert any(dist in b.lower() and cap in b for b in bullets), (
            f"no Held back bullet names {dist} with its cap {cap}"
        )
    assert any("crawl4ai" in line and re.search(r"\d+\.\d+", line) for line in section.splitlines())


def test_changelog_states_ladder_status_with_probe_evidence() -> None:
    from curl_cffi.requests.impersonate import BrowserTypeLiteral

    from scrapper_tool.ladder import IMPERSONATE_LADDER

    _, _, section = _current_entry()
    head = IMPERSONATE_LADDER[0]
    assert head in section
    numbers = [
        int(m.group(1))
        for v in typing.get_args(BrowserTypeLiteral)
        if (m := re.fullmatch(r"chrome(\d+)", str(v)))
    ]
    newest = f"chrome{max(numbers)}"
    if "Ladder unchanged" in section:
        # An unchanged ladder is only honest while no fresher Chrome exists.
        assert max(numbers) <= int(head.removeprefix("chrome"))
    else:
        assert newest in section
        for host in ("tls.peet.ws", "yad2.co.il"):
            assert any(
                host in line and re.search(r"\b\d{3}\b", line) for line in section.splitlines()
            ), f"no probe line with an HTTP status for {host}"


def _bullet_for(held: str, name: str, *needles: str) -> bool:
    return any(name in b.lower() and all(n in b for n in needles) for b in _bullets(held))


def test_changelog_held_back_names_browser_use_exact_pins() -> None:
    try:
        installed = importlib.metadata.version("browser-use")
        requires = importlib.metadata.requires("browser-use") or []
    except importlib.metadata.PackageNotFoundError:
        pytest.skip("browser-use is not installed")
    held = _subsection(_current_entry()[2], "Held back")
    for name in ("httpx", "pydantic-settings"):
        pins = [
            spec.version
            for req in map(Requirement, requires)
            if canonicalize_name(req.name) == name
            and (req.marker is None or "extra" not in str(req.marker))
            for spec in req.specifier
            if spec.operator == "=="
        ]
        assert pins, f"browser-use {installed} no longer pins {name} exactly"
        assert _bullet_for(held, name, pins[0], installed), (
            f"Held back has no {name} bullet naming pin {pins[0]} and browser-use {installed}"
        )


def test_changelog_names_the_paired_camoufox_build() -> None:
    try:
        version = importlib.metadata.version("camoufox")
    except importlib.metadata.PackageNotFoundError:
        pytest.skip("camoufox is not installed")
    from camoufox.browser_pin import load_pin

    pin = load_pin()
    assert pin is not None, "camoufox ships no browser-pin.json"
    section = _current_entry()[2]
    assert pin.spec in section
    assert version in section


def test_changelog_entry_is_dated_after_4_8_0_and_history_is_untouched() -> None:
    entries = _changelog_entries((_ROOT / "CHANGELOG.md").read_text(encoding="utf-8"))
    assert entries[1][:2] == ("4.8.0", "2026-12-12")
    assert datetime.date.fromisoformat(entries[0][1]) > datetime.date(2026, 12, 12)
    assert hashlib.sha256(entries[1][2].encode()).hexdigest() == _CHANGELOG_4_8_0_SHA256
