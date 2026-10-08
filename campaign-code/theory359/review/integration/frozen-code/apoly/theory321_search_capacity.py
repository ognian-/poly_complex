"""Versioned 512-entry capacity, unchanged Theory261 execution semantics.

Only __init__ is copied: both registry caps grow from256 to512 and this source
is pinned. Rule/interface validation and every operational method are retained.
No historical module, declaration or global is patched.
"""
import hashlib
import inspect
from pathlib import Path
from theory261_search import (SearchEngine as Previous, ObjectRegistry, Rule,
    InterfaceSpec, PARENT_RULES, _interfaces, _text, require, ROOT, SOURCE_FILES)

class SearchEngine(Previous):
    def __init__(self, registry, *, extra_rules=(), extra_interfaces=(), pins=None):
        require(isinstance(registry, ObjectRegistry), "explicit object registry required")
        self.registry = registry
        rules = [Rule(r.name, r.inputs, r.output, r.fn, "Theory260:" + r.name) for r in PARENT_RULES]
        rules.extend(extra_rules)
        require(len(rules) <= 512 and all(isinstance(r, Rule) for r in rules), "bounded Rule extensions required")
        require(len({r.name for r in rules}) == len(rules), "extensions cannot shadow receiver rules")
        for rule in rules:
            _text(rule.name, "rule name")
            _text(rule.output, "rule output")
            _text(rule.contract_id, "rule contract")
            require(type(rule.inputs) is tuple and 1 <= len(rule.inputs) <= 8
                    and all(type(t) is str and t for t in rule.inputs) and callable(rule.fn),
                    "bounded typed receiver signature required")
        self._rules = {r.name: r for r in rules}
        interfaces = list(_interfaces()) + list(extra_interfaces)
        require(len(interfaces) <= 512 and all(isinstance(s, InterfaceSpec) for s in interfaces),
                "bounded InterfaceSpec extensions required")
        for interface in interfaces:
            _text(interface.name, "interface name")
            _text(interface.output_type, "interface output sort")
            require(type(interface.input_types) is tuple and 1 <= len(interface.input_types) <= 8
                    and all(type(t) is str and t for t in interface.input_types), "bounded interface input signature")
            require(type(interface.templates) is tuple and 1 <= len(interface.templates) <= 32,
                    "bounded interface template alternatives")
            require(type(interface.question_patterns) is tuple
                    and all(type(p) is str and len(p) <= 4096 for p in interface.question_patterns),
                    "bounded reviewed question patterns")
        require(len({s.name for s in interfaces}) == len(interfaces), "extensions cannot shadow interfaces")
        self._interfaces = {s.name: s for s in interfaces}
        paths = {ROOT / "apoly" / name for name in SOURCE_FILES}
        paths.add(Path(__file__).resolve())
        for rule in rules:
            source = inspect.getsourcefile(rule.fn)
            if source and Path(source).is_file():
                paths.add(Path(source).resolve())
        self._pins = {str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p):
                      hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
        for path, expected in (pins or {}).items():
            require(type(path) is str and type(expected) is str, "source pin path/digest strings required")
            require(path not in self._pins or self._pins[path] == expected, "conflicting source pin")
            self._pins[path] = expected
        self._rules_digest = self._contract_digest()
        self._verify()
