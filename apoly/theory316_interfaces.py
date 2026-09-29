"""Eleven literal native services, exact315 inheritance, one composed path."""
import theory315_interfaces as old
from theory295_native import wrap, dependency_pins
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot
from theory257_adjudication import ROOT, file_sha
from theory316_services import (
    hodge, geometry, transfer, hom, metric_transport, metric_schur,
    rdic_fold, rdic_repair, rdic_spectrum, rdic_mellin, quotient,
)


SPECS = (
    ('common-field-cycle-descent', 'CommonFieldCycleInput', 'NativeCommonFieldCycleDescent', hodge),
    ('three-face-coherence', 'NativeThreeFaceChainInput', 'NativeThreeFaceCoherentComplex', geometry),
    ('differential-filtered-transfer', 'DifferentialFilteredTransferInput', 'NativeDifferentialFilteredTransfer', transfer),
    ('relative-higher-Hom', 'RelativeHigherHomInput', 'NativeRelativeHigherHom', hom),
    ('unimodular-lattice-transport', 'UnimodularLatticeTransportInput', 'NativeIntegralLatticeTransport', metric_transport),
    ('integral-Schur-minimum', 'IntegralSchurInput', 'NativeIntegralSchurMinimum', metric_schur),
    ('multiplicative-octonion-fold', 'OctonionFoldInput', 'NativeMultiplicativeFoldAnalysis', rdic_fold),
    ('local-octonion-repair', 'OctonionRepairInput', 'NativeLocalOctonionRepairBound', rdic_repair),
    ('diffuse-law-spectrum', 'DiffuseLawSpectrumInput', 'NativeDiffuseLawSpectrum', rdic_spectrum),
    ('diffuse-law-Mellin', 'NativeDiffuseLawSpectrum', 'NativeDiffuseLawMellin', rdic_mellin),
    ('invariant-polynomial-primitive', 'InvariantPolynomialFormInput', 'NativeInvariantPrimitiveAnalysis', quotient),
)
DERIVED_INPUT_TYPES = frozenset({'NativeDiffuseLawSpectrum'})
RAW_TYPES = frozenset(ins for _, ins, _, _ in SPECS if ins not in DERIVED_INPUT_TYPES)
RULES = tuple(Rule(name, (ins,), out, wrap(fn), 'T316-' + name + '-v1')
              for name, ins, out, fn in SPECS)
INTERFACES = tuple(InterfaceSpec(rule.name, rule.inputs, rule.output, (step(rule.name, slot(0)),))
                   for rule in RULES) + (
    InterfaceSpec('diffuse-law-to-Mellin', ('DiffuseLawSpectrumInput',), 'NativeDiffuseLawMellin',
                  (step('diffuse-law-Mellin', step('diffuse-law-spectrum', slot(0))),)),
)


def pins():
    return {**old.pins(), **dependency_pins(['apoly/theory316_services.py', 'apoly/theory316_interfaces.py']),
            'theory316-runtime-dependencies.json': file_sha(ROOT / 'theory316-runtime-dependencies.json')}


def engine(given, *, include_new=True):
    inherited = old.engine([])
    base = SearchEngine(ObjectRegistry([]))
    rules = tuple(value for key, value in inherited._rules.items() if key not in base._rules)
    interfaces = tuple(value for key, value in inherited._interfaces.items() if key not in base._interfaces)
    raw = set(inherited.registry.raw_types)
    if include_new:
        rules += RULES
        interfaces += INTERFACES
        raw |= RAW_TYPES
    return SearchEngine(ObjectRegistry(given, extra_raw_types=raw), extra_rules=rules,
                        extra_interfaces=interfaces, pins=pins())
