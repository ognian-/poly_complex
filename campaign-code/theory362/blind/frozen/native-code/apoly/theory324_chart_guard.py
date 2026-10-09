"""Versioned, fail-closed source-code guard for advisory managed V3 charts.

The literal below anchors the expected manifest; it is never learned from a
caller, a mutable receipt, or the current dependency bytes.  This module is the
trust root and deliberately is not a member of its own manifest.  See
theory324-chart.md for the trusted-interpreter and filesystem boundary.
"""
from __future__ import annotations

import hashlib
import importlib
import json
from pathlib import Path
import re
import sys
from types import MappingProxyType


_CODE_ROOT = Path(__file__).resolve().parents[1]
_PIN_MANIFEST = "theory324-chart-code-pins-v1.json"
_EXPECTED_MANIFEST_SHA256 = "fb23a1cb6e567871a3a004b32d01273d1fdd66e748be873ec13a5a6c71946576"
_SCHEMA = "Theory324AdvisoryChartCodeClosure-v1"
_CODE_PATHS = (
    "apoly/theory324_search.py",
    "apoly/theory323_search.py",
    "apoly/theory323_source_index.py",
    "apoly/theory323_cache.py",
    "apoly/theory253_global_index.py",
    "apoly/mechanism_discovery.py",
    "apoly/atlas_search_driver_v3.py",
    "apoly/atlas_search_driver_v2.py",
    "apoly/atlas_search_driver.py",
    "apoly/federated_atlas.py",
    "apoly/persistent_federated_atlas.py",
)


class ChartCodeIntegrityError(ValueError):
    """A versioned advisory-chart dependency does not match its frozen pin."""


def _file_bytes(relative):
    path = _CODE_ROOT / relative
    try:
        if path.is_symlink() or path.parent.is_symlink():
            raise ChartCodeIntegrityError("symlink in chart code closure: " + relative)
        return path.read_bytes()
    except OSError as error:
        raise ChartCodeIntegrityError("missing or unreadable chart code source: " + relative) from error


def _sha(raw):
    return hashlib.sha256(raw).hexdigest()


def _load_expected_pins():
    raw = _file_bytes(_PIN_MANIFEST)
    if _sha(raw) != _EXPECTED_MANIFEST_SHA256:
        raise ChartCodeIntegrityError("advisory chart expected-pin manifest mismatch")
    try:
        manifest = json.loads(raw)
    except (ValueError, UnicodeError) as error:
        raise ChartCodeIntegrityError("invalid advisory chart expected-pin manifest") from error
    if (type(manifest) is not dict or manifest.get("schema") != _SCHEMA
            or manifest.get("automatic_promotions") != 0
            or manifest.get("trust_root") != "apoly/theory324_chart_guard.py"):
        raise ChartCodeIntegrityError("invalid advisory chart code closure metadata")
    pins = manifest.get("code_pins")
    if (type(pins) is not dict or set(pins) != set(_CODE_PATHS)
            or any(type(value) is not str or re.fullmatch(r"[0-9a-f]{64}", value) is None
                   for value in pins.values())):
        raise ChartCodeIntegrityError("incomplete advisory chart code dependency closure")
    return MappingProxyType(pins)


def verify_code_closure():
    """Check fixed expected pins, including routing, without importing drivers.

    There is intentionally no expected-digest or manifest argument.  A changed
    dependency requires an explicitly reviewed new closure version, not a hash
    supplied by the caller whose code is being checked.
    """
    pins = _load_expected_pins()
    for relative, expected in pins.items():
        if _sha(_file_bytes(relative)) != expected:
            raise ChartCodeIntegrityError("advisory chart code source changed: " + relative)
        name = Path(relative).stem
        module = sys.modules.get(name)
        if module is not None:
            location = getattr(module, "__file__", None)
            if location is None or Path(location).resolve() != (_CODE_ROOT / relative).resolve():
                raise ChartCodeIntegrityError("advisory chart imported from unpinned location: " + name)
    return {
        "schema": _SCHEMA,
        "manifest": _PIN_MANIFEST,
        "manifest_sha256": _EXPECTED_MANIFEST_SHA256,
        "code_paths": len(pins),
        "authority": "runtime source-code integrity for advisory chart only",
        "automatic_promotions": 0,
    }


def code_closure_status():
    """Return an advisory receipt only after checking the live frozen closure."""
    return verify_code_closure()


def run_chart(query, *, root, manifest, overlay=(), adapters=None, cache_dir=None):
    """Run the actual managed chart with checks before and after execution.

    ``root`` and ``manifest`` select canonical atlas data, never code or expected
    pins. ``cache_dir=None`` retains Theory323's bounded managed cache default.
    The historical V3 result and digest are returned without modification.
    """
    verify_code_closure()
    driver = None
    try:
        validation = importlib.import_module("theory323_search")
        implementation = importlib.import_module("theory323_source_index")
        verify_code_closure()
        parsed = validation.validate_chart(query)
        supplied_overlay = list(overlay) if type(overlay) is tuple and not overlay else overlay
        if type(supplied_overlay) is not list or len(supplied_overlay) > 128:
            raise ValueError("overlay must be a list of at most128 proposal records")
        registry = {} if adapters is None else adapters
        validation.validate_adapters(registry)
        verify_code_closure()
        driver = implementation.ManagedChartDriver(
            Path(root), manifest, supplied_overlay, registry.get("adapters", ()),
            registry.get("commuting_squares", ()), registry.get("commuting_cubes", ()),
            cache_dir=cache_dir,
        )
        verify_code_closure()
        driver.atlas._verify_sources()
        return driver.run(parsed)
    finally:
        try:
            if driver is not None:
                try:
                    # Validate canonical files against constructor-frozen
                    # expectations, not any newly sampled source digest.
                    driver.atlas._verify_sources()
                finally:
                    driver.close()
        finally:
            # A return is not delivered if construction, run, or close changed
            # any pinned code or the manifest supplying its expected pins.
            verify_code_closure()
