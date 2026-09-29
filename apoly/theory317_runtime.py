"""Fresh Theory316 native registries without recursively discarded engines.

Only immutable declarations are memoized. Objects, interface template dicts,
source verification, plans and execution certificates are never shared. The
frozen baseline is checked on every build and the unchanged SearchEngine
rehashes its full source boundary on every public operation.

Later campaigns can pass explicit extra_rules/interfaces/raw_types/pins. This
module itself adds no mathematical rules, catalogue entries, or default modes.
"""
from copy import deepcopy
from dataclasses import replace
from functools import lru_cache
from hashlib import sha256
import importlib
import json
from types import SimpleNamespace

from theory257_adjudication import ROOT, file_sha
from theory261_search import (
    ObjectRegistry, SearchEngine, Rule, InterfaceSpec, PARENT_RULES,
    RAW_TYPES, _interfaces, digest,
)
from theory294_native import inherited_declarations


BASELINE_PATH = 'theory317-runtime-baseline.json'
BASELINE_SHA = '4746b474adfdfd2c66ecb1fca214c82bd509247d945bbd3a4f137eede6e569e3'
RUNTIME_PATH = 'apoly/theory317_runtime.py'
_MODULES = tuple('theory%d_%s' % (n, 'native' if n <= 296 else 'interfaces')
                 for n in range(294, 317))


def _baseline():
    """Re-read the small frozen boundary, never cache a successful hash check."""
    raw = (ROOT / BASELINE_PATH).read_bytes()
    if sha256(raw).hexdigest() != BASELINE_SHA:
        raise ValueError('changed Theory317 runtime baseline')
    return json.loads(raw)


def _freeze_interface(spec):
    # Frozen dataclasses alone do not freeze their nested expression dicts.
    return (spec.name, spec.input_types, spec.output_type,
            json.dumps(spec.templates, sort_keys=True, separators=(',', ':')),
            spec.question_patterns)


def _thaw_interface(row):
    name, inputs, output, templates, patterns = row
    return InterfaceSpec(name, inputs, output, tuple(json.loads(templates)), patterns)


@lru_cache(maxsize=1)
def _declaration_cache():
    """Collect each historical delta once; never call a historical engine/pins."""
    inherited_rules, inherited_interfaces, inherited_raw = inherited_declarations()
    rules, interfaces, raw = list(inherited_rules), list(inherited_interfaces), set(inherited_raw)
    for name in _MODULES:
        module = importlib.import_module(name)
        rules.extend(module.RULES)
        interfaces.extend(module.INTERFACES)
        if name == 'theory313_interfaces':
            raw.update(('NonTateCrosswiseInput', 'NonminimalHomInput', 'CoupledIntegralSpectralInput'))
        elif name == 'theory314_interfaces':
            raw.update(('DegreeTwoNonTateInput', 'NonminimalHomFiveInput', 'IntegralBoundaryDatum',
                        'FilteredBracketInput', 'FiniteCompletenessInput', 'QuotientDifferentialInput'))
        elif name == 'theory315_interfaces':
            raw.update(ins for _, ins, _, _ in module.SPECS
                       if ins not in ('NativePrimitiveIntegralFamily', 'NativeOctonionicTraceModule'))
        elif name == 'theory316_interfaces':
            raw.update(module.RAW_TYPES)
        else:
            raw.update(rule.inputs[0] for rule in module.RULES)
    return tuple(rules), tuple(_freeze_interface(spec) for spec in interfaces), frozenset(raw)


def declarations():
    """Return detached extensions of the unchanged Theory261 base declarations."""
    rules, frozen_interfaces, raw = _declaration_cache()
    return tuple(replace(rule) for rule in rules), tuple(map(_thaw_interface, frozen_interfaces)), raw


def _check_declarations(rules, interfaces, raw, baseline):
    all_rules = [Rule(r.name, r.inputs, r.output, r.fn, 'Theory260:' + r.name)
                 for r in PARENT_RULES] + list(rules)
    all_interfaces = list(_interfaces()) + list(interfaces)
    state = SimpleNamespace(_rules={r.name: r for r in all_rules},
                            _interfaces={s.name: s for s in all_interfaces})
    if (len(all_rules) != baseline['rule_count']
            or len(state._rules) != len(all_rules)
            or len(all_interfaces) != baseline['interface_count']
            or len(state._interfaces) != len(all_interfaces)
            or declaration_digest(state) != baseline['portable_declarations_digest']
            or RAW_TYPES | raw != frozenset(baseline['raw_types'])):
        raise ValueError('inherited Theory316 declarations differ from frozen baseline')


def declaration_digest(state):
    """Source-pinned signatures independent of the interpreter's bytecode ABI.

    The engine ALSO retains its unchanged bytecode fingerprint at construction
    and per-operation verification. An archived bytecode fingerprint cannot be
    used as a portable source digest: identical frozen sources produced a
    different fingerprint in the present interpreter, for both constructors.
    """
    return digest({
        'rules': [{'name': r.name, 'inputs': list(r.inputs), 'output': r.output,
                   'contract_id': r.contract_id,
                   'callable': r.fn.__module__ + ':' + r.fn.__qualname__}
                  for r in state._rules.values()],
        'interfaces': [{'name': s.name, 'input_types': list(s.input_types),
                        'output_type': s.output_type, 'templates': list(s.templates),
                        'question_patterns': list(s.question_patterns)}
                       for s in state._interfaces.values()],
    })


def pins():
    """Preserve every old pin and add this constructor and its frozen manifest."""
    baseline = _baseline()
    result = dict(baseline['source_pins'])
    for path, expected in result.items():
        if file_sha(ROOT / path) != expected:
            raise ValueError('changed inherited runtime dependency: ' + path)
    result[BASELINE_PATH] = BASELINE_SHA
    result[RUNTIME_PATH] = file_sha(ROOT / RUNTIME_PATH)
    return result


def engine(given, *, extra_rules=(), extra_interfaces=(), extra_raw_types=(), extra_pins=None):
    """Build fresh isolated state; extensions still pass every original guard.

    Unlike historical include_new=False switches, this API always includes the
    complete Theory316 baseline. Supplying no extensions is exactly that rule,
    interface and raw-sort set, with two additional infrastructure source pins.
    """
    rules, interfaces, raw = declarations()
    _check_declarations(rules, interfaces, raw, _baseline())
    source_pins = pins()
    for path, expected in (extra_pins or {}).items():
        if path in source_pins and source_pins[path] != expected:
            raise ValueError('extension conflicts with inherited source pin: ' + path)
        source_pins[path] = expected
    return SearchEngine(
        ObjectRegistry(given, extra_raw_types=raw | frozenset(extra_raw_types)),
        extra_rules=rules + tuple(replace(rule) for rule in extra_rules),
        extra_interfaces=interfaces + tuple(deepcopy(spec) for spec in extra_interfaces),
        pins=source_pins,
    )
