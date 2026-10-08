"""Nine real native constructors on a one-pass exact Theory316 baseline."""
import json

import theory317_runtime as runtime
from theory295_native import wrap
from theory261_search import Rule, InterfaceSpec, step, slot
from theory257_adjudication import ROOT, file_sha
from theory317_services import hodge, geometry, transfer, hom, charts, metric, spectral, quotient, corner, verify


SPECS = (
    ('native-channel-cycle-descent', 'NativeChannelFieldInput', 'NativeChannelCycleDescent', hodge),
    ('transverse-three-graph-chains', 'TripleGraphInput', 'NativeTransverseTripleGraphChains', geometry),
    ('geometric-filtered-comparison', 'ProjectiveBundleFilteredComparisonInput',
     'NativeProjectiveBundleFilteredRealObstruction', transfer),
    ('singular-hom-comparison', 'SingularCoefficientHomInput', 'NativeSingularCoefficientHomComparison', hom),
    ('complex-projective-chart-transport', 'ProjectiveChartsInput', 'NativeProjectiveChartTransport', charts),
    ('iterated-integral-minimum', 'IteratedIntegralInput', 'NativeIteratedIntegralMinimum', metric),
    ('weight-law-spectral-family', 'WeightSpectralInput', 'NativeWeightSpectralFamily', spectral),
    ('invariant-Laurent-primitive', 'InvariantLaurentInput', 'NativeLaurentPrimitiveDescent', quotient),
    ('noncentral-corner-correspondence', 'BalancedCornerInput', 'NativeBalancedCornerCorrespondence', corner),
)
RAW_TYPES = frozenset(ins for _, ins, _, _ in SPECS)
RULES = tuple(Rule(name, (ins,), out, wrap(fn), 'T317-' + name + '-v1')
              for name, ins, out, fn in SPECS)
INTERFACES = tuple(InterfaceSpec(rule.name, rule.inputs, rule.output, (step(rule.name, slot(0)),))
                   for rule in RULES)


def pins():
    verify()
    path = 'theory317-runtime-dependencies.json'
    result = {row['path']: row['sha256'] for row in json.loads((ROOT / path).read_bytes())['pins']}
    for name in (path, 'apoly/theory317_services.py', 'apoly/theory317_interfaces.py'):
        result[name] = file_sha(ROOT / name)
    return result


def engine(given, *, include_new=True):
    """False retains the complete316 baseline, not an under-specified receiver."""
    return runtime.engine(given, extra_rules=RULES if include_new else (),
                          extra_interfaces=INTERFACES if include_new else (),
                          extra_raw_types=RAW_TYPES if include_new else (), extra_pins=pins())
