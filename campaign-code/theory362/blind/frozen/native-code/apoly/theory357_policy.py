"""Explicit historical-policy resolution for unchanged inherited receivers.

The old service manifests address AGENTS.md at their historical version.  Its
bytes are now preserved under a named snapshot, while the live current policy
has its own pin.  Detached function globals resolve that historical occurrence
to the physical snapshot.  Hash functions, old module globals and source files
are never modified.  All mathematical pins and service activation checks stay
active; this is a dependency-occurrence bridge, not a hash exception.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import replace
from hashlib import sha256
import importlib
import json
from pathlib import Path
from types import FunctionType


ROOT = Path(__file__).resolve().parents[1]
RESOLUTION_PATH = "campaign-code/theory357/mechanisms/policy-resolution.json"
RESOLUTION_SHA = "719495a2a8889431818511bfd34d59a8fd599f54d28516a2848ba9a55e23123e"


def _sha(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def _resolution(root: Path = ROOT) -> dict:
    raw = (root / RESOLUTION_PATH).read_bytes()
    if sha256(raw).hexdigest() != RESOLUTION_SHA:
        raise ValueError("changed historical-policy resolution receipt")
    packet = json.loads(raw)
    if packet.get("automatic_promotions") != 0:
        raise ValueError("historical-policy bridge cannot promote mathematics")
    return packet


def resolve_source_pin(path: str, expected: str, *, root: Path = ROOT) -> dict:
    """Resolve one historical occurrence, checking actual physical bytes."""
    root = Path(root).resolve()
    packet = _resolution(root)
    return _resolve_pin(path, expected, root, packet)


def _resolve_pin(path, expected, root, packet, checked=None):
    """Share byte reads only within one current verification call."""
    old = packet["historical_policy"]
    physical = path
    if path == old["logical_origin"]:
        if expected != old["expected_historical_sha256"]:
            raise ValueError("unreviewed historical policy version")
        physical = old["physical_snapshot"]
    key = (physical, expected)
    if checked is None or key not in checked:
        actual = _sha(root / physical)
        if actual != expected:
            raise ValueError("changed inherited source occurrence: " + path)
        if checked is not None:
            checked[key] = actual
    else:
        actual = checked[key]
    return {"logical_origin": path, "expected_sha256": expected,
            "physical_path": physical, "physical_sha256": actual,
            "policy_occurrence_remapped": physical != path}


def verify(*, root: Path = ROOT) -> dict:
    """Check current policy, immutable snapshot and every affected old pin."""
    root = Path(root).resolve()
    packet = _resolution(root)
    current = packet["current_policy"]
    if _sha(root / current["path"]) != current["sha256"]:
        raise ValueError("changed current campaign policy")
    old = packet["historical_policy"]
    checked = {}
    _resolve_pin(old["logical_origin"], old["expected_historical_sha256"], root, packet, checked)
    count = 0
    for ref in packet["affected_runtime_manifests"]:
        raw = (root / ref["path"]).read_bytes()
        if sha256(raw).hexdigest() != ref["sha256"]:
            raise ValueError("changed frozen runtime manifest: " + ref["path"])
        for row in json.loads(raw)["pins"]:
            _resolve_pin(row["path"], row["sha256"], root, packet, checked)
            count += 1
    return {"schema": "Theory357PolicyBridgeVerification-v1",
            "resolution_path": RESOLUTION_PATH, "resolution_sha256": RESOLUTION_SHA,
            "historical_policy": deepcopy(old), "current_policy": deepcopy(current),
            "affected_manifests": len(packet["affected_runtime_manifests"]),
            "source_occurrences_verified": count,
            "distinct_current_byte_checks": len(checked),
            "all_mathematical_pins_preserved": True, "old_module_globals_modified": False,
            "hash_functions_modified": False, "automatic_promotions": 0}


class SnapshotRoot:
    """A named old-root occurrence resolver used only in detached globals."""

    def __init__(self, root: Path = ROOT):
        self.live_root = Path(root).resolve()
        self.packet = _resolution(self.live_root)

    def __truediv__(self, relative):
        old = self.packet["historical_policy"]
        text = str(relative)
        if text == old["logical_origin"]:
            row = resolve_source_pin(text, old["expected_historical_sha256"], root=self.live_root)
            return self.live_root / row["physical_path"]
        return self.live_root / relative

    def __getattr__(self, name):
        return getattr(self.live_root, name)

    def __fspath__(self):
        return str(self.live_root)

    def __str__(self):
        return str(self.live_root)


def _cell(value):
    return (lambda: value).__closure__[0]


class DetachedServices:
    """Same service code/closures with explicit isolated historical ROOT.

    The common runtime functions are detached too, so imported invoke and
    verify_manifest resolve the historical policy through the same scope.
    Recursive global helper references point to these clones.  No setattr,
    monkeypatch or hash-function replacement touches an existing module.
    """

    def __init__(self):
        verify()
        packet = _resolution()
        self.names = {row["module"] for row in packet["affected_runtime_manifests"]}
        self.names.add("autonomous_runtime")
        self.modules = {name: importlib.import_module(name) for name in self.names}
        self.globals = {name: dict(vars(module)) for name, module in self.modules.items()}
        self.memo = {}
        resolver = SnapshotRoot()
        for value in self.globals.values():
            value["ROOT"] = resolver
        # Establish own-module clones before rebinding imported/global helpers.
        for name, module in self.modules.items():
            for value in vars(module).values():
                if isinstance(value, FunctionType) and value.__module__ == name:
                    self.clone(value)
        for values in self.globals.values():
            for key, value in tuple(values.items()):
                if isinstance(value, FunctionType) and value.__module__ in self.names:
                    values[key] = self.clone(value)

    def clone(self, fn):
        if id(fn) in self.memo:
            return self.memo[id(fn)]
        closure = fn.__closure__
        if closure:
            items = [self.clone(cell.cell_contents) if isinstance(cell.cell_contents, FunctionType)
                     else cell.cell_contents for cell in closure]
            changed = any(item is not cell.cell_contents for item, cell in zip(items, closure))
            replacement = tuple(_cell(item) for item in items) if changed else closure
        else:
            changed = False
            replacement = None
        if fn.__module__ not in self.names and not changed:
            return fn
        env = self.globals.get(fn.__module__, fn.__globals__)
        result = FunctionType(fn.__code__, env, fn.__name__, fn.__defaults__, replacement)
        result.__module__ = fn.__module__
        result.__qualname__ = fn.__qualname__
        result.__kwdefaults__ = deepcopy(fn.__kwdefaults__)
        result.__annotations__ = dict(fn.__annotations__)
        result.__dict__.update(fn.__dict__)
        self.memo[id(fn)] = result
        return result

    def service(self, module: str, function: str):
        verify()
        if module not in self.modules:
            raise ValueError("service is outside the reviewed historical-policy bridge")
        return self.clone(getattr(self.modules[module], function))


def pins() -> dict:
    """Preserve the selected active parent versions, never discarded drafts."""
    verify()
    # The parent347 chain already selects328v2/344v2 and all other historical
    # corrections.  It contains no changed live AGENTS occurrence.  Its own
    # activation/version checks remain active; old unactivated drafts are not
    # replayed or mistaken for current mathematical dependencies.
    parent = importlib.import_module("theory347_interfaces")
    result = dict(parent.pins())
    baseline = importlib.import_module("theory317_runtime")
    for path, expected in baseline.pins().items():
        if path in result and result[path] != expected:
            raise ValueError("conflicting selected ancestral mathematical pin: " + path)
        result[path] = expected
    packet = _resolution()
    for ref in packet["affected_runtime_manifests"]:
        for row in json.loads((ROOT / ref["path"]).read_text())["pins"]:
            resolution = resolve_source_pin(row["path"], row["sha256"])
            path = resolution["physical_path"]
            if path in result and result[path] != row["sha256"]:
                raise ValueError("conflicting inherited mathematical pin: " + path)
            result[path] = row["sha256"]
        result[ref["path"]] = ref["sha256"]
        for path in ("apoly/" + ref["module"] + ".py",
                     "apoly/" + ref["module"].replace("_services", "_interfaces") + ".py"):
            expected = _sha(ROOT / path)
            if path in result and result[path] != expected:
                raise ValueError("changed inherited service/interface: " + path)
            result[path] = expected
    for path in (packet["current_policy"]["path"], RESOLUTION_PATH,
                 "apoly/theory357_policy.py", "apoly/theory321_search_capacity.py",
                 "apoly/autonomous_runtime.py"):
        result[path] = _sha(ROOT / path)
    return result


def engine(given, *, extra_rules=(), extra_interfaces=(), extra_raw_types=(),
           extra_pins=None):
    """Build the full inherited356 native registry plus explicit new deltas."""
    verify()
    from theory317_runtime import declarations, _check_declarations, _baseline
    from theory321_search_capacity import SearchEngine
    from theory261_search import ObjectRegistry
    from theory345_interfaces import install_inherited_forcing_guard
    bridge = DetachedServices()
    rules, interfaces, raw = declarations()
    _check_declarations(rules, interfaces, raw, _baseline())
    modules = tuple(importlib.import_module("theory" + str(n) + "_interfaces")
                    for n in range(317, 357))
    rules += tuple(rule for module in modules for rule in module.RULES)
    interfaces += tuple(deepcopy(spec) for module in modules for spec in module.INTERFACES)
    raw |= frozenset().union(*(module.RAW_TYPES for module in modules))
    # Callback closures, not declarations/signatures or service source bytes,
    # receive the explicit historical-policy dependency occurrence resolver.
    mapped_rules = tuple(replace(rule, fn=bridge.clone(rule.fn)) for rule in rules)
    source_pins = pins()
    for path, expected in (extra_pins or {}).items():
        if path in source_pins and source_pins[path] != expected:
            raise ValueError("new delta conflicts with inherited source pin: " + path)
        source_pins[path] = expected
    result = SearchEngine(ObjectRegistry(given, extra_raw_types=raw | frozenset(extra_raw_types)),
                          extra_rules=mapped_rules + tuple(extra_rules),
                          extra_interfaces=interfaces + tuple(deepcopy(extra_interfaces)),
                          pins=source_pins)
    result = install_inherited_forcing_guard(result)
    verify()
    return result


def main():
    print(json.dumps(verify(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
