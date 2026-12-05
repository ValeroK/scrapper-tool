"""The upgraded stack, proved on the real installed packages.

Imports and metadata only: no browser, no socket, no fetcher instance, so the
hermeticity job (tier probe armed) runs this file too.

A case is skipped only when its *distribution* is not installed. An
``ImportError`` or ``AttributeError`` with the distribution present is the
failure this file exists to catch, so ``pytest.importorskip`` is not used.
"""

from __future__ import annotations

import importlib
import importlib.metadata
import subprocess
import sysconfig
import tomllib
import typing
from pathlib import Path

import pytest
import yaml
from packaging.requirements import Requirement
from packaging.utils import canonicalize_name

if typing.TYPE_CHECKING:
    from collections.abc import Callable
    from types import ModuleType

ROOT = Path(__file__).resolve().parents[2]
PYPROJECT = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))


def import_entry_point(
    dist: str,
    module: str,
    attr: str | None,
    version_lookup: Callable[[str], str] = importlib.metadata.version,
    import_fn: Callable[[str], ModuleType] = importlib.import_module,
) -> None:
    """Skip if ``dist`` is absent; fail if it is present and the entry point is broken."""
    try:
        installed = version_lookup(dist)
    except importlib.metadata.PackageNotFoundError:
        pytest.skip(f"{dist} is not installed")
    try:
        mod = import_fn(module)
    except ImportError as exc:
        pytest.fail(f"{dist} {installed} is installed but {module} does not import: {exc}")
    if attr is not None and not hasattr(mod, attr):
        pytest.fail(f"{dist} {installed} is installed but {module} has no {attr}")


def test_curl_cffi_imports_and_supports_ladder_head() -> None:
    from curl_cffi.requests.impersonate import BrowserTypeLiteral

    from scrapper_tool.ladder import IMPERSONATE_LADDER

    assert IMPERSONATE_LADDER[0] in typing.get_args(BrowserTypeLiteral)


@pytest.mark.parametrize(
    ("dist", "module", "attr"),
    [
        pytest.param(
            "scrapling", "scrapling.fetchers", "StealthyFetcher", id="scrapling-StealthyFetcher"
        ),
        pytest.param("crawl4ai", "crawl4ai", None, id="crawl4ai"),
        pytest.param("browser-use", "browser_use", None, id="browser_use"),
        pytest.param(
            "camoufox", "camoufox.async_api", "AsyncCamoufox", id="camoufox-AsyncCamoufox"
        ),
        pytest.param("mcp", "mcp.server.mcpserver", "MCPServer", id="mcp-MCPServer"),
        pytest.param("fastapi", "fastapi", "FastAPI", id="fastapi-FastAPI"),
    ],
)
def test_extra_entry_point_imports(dist: str, module: str, attr: str | None) -> None:
    import_entry_point(dist, module, attr)


def test_entry_point_helper_fails_on_import_error_but_skips_when_absent() -> None:
    def broken(_: str) -> ModuleType:
        raise ImportError("cannot import name 'MCPServer'")

    def absent(name: str) -> str:
        raise importlib.metadata.PackageNotFoundError(name)

    with pytest.raises(pytest.fail.Exception):
        import_entry_point("mcp", "mcp.server.mcpserver", "MCPServer", lambda _: "2.5.0", broken)
    with pytest.raises(pytest.skip.Exception):
        import_entry_point("mcp", "mcp.server.mcpserver", "MCPServer", absent, broken)
    with pytest.raises(pytest.fail.Exception):
        import_entry_point("mcp", "json", "MCPServer", lambda _: "2.5.0")


def _declared_specifiers(dist: str) -> list[str]:
    reqs = list(PYPROJECT["project"]["dependencies"])
    for extra in PYPROJECT["project"]["optional-dependencies"].values():
        reqs.extend(extra)
    reqs.extend(PYPROJECT["tool"]["uv"]["override-dependencies"])
    return [r for r in reqs if canonicalize_name(Requirement(r).name) == dist]


@pytest.mark.parametrize(
    "dist", ["curl-cffi", "scrapling", "crawl4ai", "browser-use", "camoufox", "mcp", "fastapi"]
)
def test_entry_point_versions_meet_declared_ranges(dist: str) -> None:
    declared = _declared_specifiers(dist)
    assert declared, f"pyproject declares no requirement for {dist}"
    if dist == "mcp":
        assert len(declared) == 2, f"expected the extra and the override, got {declared}"
    try:
        installed = importlib.metadata.version(dist)
    except importlib.metadata.PackageNotFoundError:
        pytest.skip(f"{dist} is not installed")
    for raw in declared:
        assert Requirement(raw).specifier.contains(installed), (
            f"{raw} not met by {dist} {installed}"
        )


def test_ruff_executable_equals_precommit_rev() -> None:
    try:
        importlib.metadata.version("ruff")
    except importlib.metadata.PackageNotFoundError:
        pytest.skip("ruff is not installed")
    exe = Path(sysconfig.get_path("scripts")) / "ruff"
    assert exe.exists(), f"ruff is installed but {exe} is missing"
    out = subprocess.run([str(exe), "--version"], capture_output=True, text=True, check=True).stdout
    config = yaml.safe_load((ROOT / ".pre-commit-config.yaml").read_text(encoding="utf-8"))
    (rev,) = [r["rev"] for r in config["repos"] if "astral-sh/ruff-pre-commit" in r["repo"]]
    assert out.strip() == f"ruff {str(rev).removeprefix('v')}"
