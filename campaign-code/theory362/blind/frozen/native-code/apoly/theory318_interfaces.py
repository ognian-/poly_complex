"""Eight cohomology/metric/geometry receivers, preserving all inherited rules."""
import json
import theory317_runtime as runtime
import theory317_interfaces as parent
from theory295_native import wrap
from theory261_search import Rule, InterfaceSpec, step, slot
from theory257_adjudication import ROOT, file_sha
from theory318_services import rdic, ruler, hodge, geometry, transfer, metric, overlap, corner, verify

SPECS = (
 ('native-von-Neumann-cohomology', 'ModuleCohomologyInput', 'NativeModuleCohomology', rdic),
 ('sharp-ruler-quartic', 'RulerQuarticInput', 'NativeRulerQuarticCertificate', ruler),
 ('branch-permutation-cycle-descent', 'NativeBranchPermutationInput', 'NativeBranchPermutationDescent', hodge),
 ('supported-nonproduct-Thom-comparison', 'SupportedGraphInput', 'NativeSupportedGraphComparison', geometry),
 ('terminating-higher-projection', 'TerminatingProjectionInput', 'NativeTerminatingHigherProjection', transfer),
 ('two-boundary-integral-response', 'TwoBoundaryIntegralInput', 'NativeTwoBoundaryIntegralResponse', metric),
 ('logarithm-Cech-projection', 'CechProjectionInput', 'NativeCechProjectionObstruction', overlap),
 ('four-corner-graded-coherence', 'FourCornerInput', 'NativeFourCornerCoherence', corner),
)
RAW_TYPES = frozenset(i for _, i, _, _ in SPECS)
RULES = tuple(Rule(n, (i,), o, wrap(fn), 'T318-' + n + '-v1') for n, i, o, fn in SPECS)
INTERFACES = tuple(InterfaceSpec(r.name, r.inputs, r.output, (step(r.name, slot(0)),)) for r in RULES)

def pins():
    verify(); result = parent.pins()
    path = 'theory318-runtime-dependencies.json'
    result.update({r['path']: r['sha256'] for r in json.loads((ROOT / path).read_bytes())['pins']})
    for name in (path, 'apoly/theory318_services.py', 'apoly/theory318_interfaces.py'):
        result[name] = file_sha(ROOT / name)
    return result

def engine(given, *, include_new=True):
    return runtime.engine(given, extra_rules=parent.RULES + (RULES if include_new else ()),
      extra_interfaces=parent.INTERFACES + (INTERFACES if include_new else ()),
      extra_raw_types=parent.RAW_TYPES | (RAW_TYPES if include_new else frozenset()), extra_pins=pins())
