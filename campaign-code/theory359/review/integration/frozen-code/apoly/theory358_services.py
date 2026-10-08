"""Root-reviewed literal native ports; one frozen activation boundary."""
from hashlib import sha256
import importlib
import importlib.util
import json
import sys
from autonomous_runtime import verify_manifest
from theory257_adjudication import ROOT, file_sha
from theory316_services import literal

DEPENDENCY_PATH = 'theory358-runtime-dependencies.json'
DEPENDENCY_SHA = '020e39beb680f1cac00cf20731f6d97c7d57f1580c0ac7cecd5ab7fc0402844a'

MODULES = {
    'phase': 'apoly/theory358_phase.py',
    'flow': 'apoly/theory358_flow.py',
    'geometry': 'apoly/theory358_geometry.py',
    'forcing': 'apoly/theory358_forcing.py',
    'thorin': 'apoly/theory358_thorin.py',
    'sparse': 'campaign-code/theory358/gamma-sparse/producer.py',
    'cosine': 'campaign-code/theory358/search/cosine_constructor.py',
    'odd': 'campaign-code/theory358/search/odd_inverse_constructor.py',
    'chebyshev': 'campaign-code/theory358/search/chebyshev_constructor.py',
    'periods': 'apoly/theory358_periods.py',
}
OUTPUTS = {
    'phase': 'Theory358AffinePhaseConstruction',
    'flow': 'Theory358NativeFlowConstruction',
    'geometry': 'Theory358GeometricReceiverConstruction',
    'forcing': 'ActualFiniteTableSide6SmoothForcingOutput358',
    'thorin': 'Theory358ThorinQuadratureConstruction',
    'sparse': 'Theory358SparseAncillaConstruction',
    'cosine': 'Theory358StrictCosinePrimitiveConstruction',
    'odd': 'Theory358OddInversePrimitiveConstruction',
    'chebyshev': 'Theory358ChebyshevMetricReceiverConstruction',
    'periods': 'ActualSNCTripleTorusConstruction358',
}


def verify():
    verify_manifest(DEPENDENCY_PATH, DEPENDENCY_SHA)
    manifest = json.loads((ROOT/DEPENDENCY_PATH).read_text())
    source = (ROOT/'apoly/theory358_services.py').read_text()
    active = "DEPENDENCY_SHA = '" + DEPENDENCY_SHA + "'"
    if source.count(active) != 1:
        raise ValueError('sole reviewed activation literal required')
    draft = source.replace(active, "DEPENDENCY_SHA = 'PENDING'", 1)
    ref = manifest['reviewed_unactivated_service']
    if ref['path'] != 'apoly/theory358_services.py' or sha256(draft.encode()).hexdigest() != ref['sha256']:
        raise ValueError('service changed beyond reviewed activation')


def pins():
    verify()
    result = {r['path']: r['sha256'] for r in json.loads((ROOT/DEPENDENCY_PATH).read_text())['pins']}
    for p in (DEPENDENCY_PATH, 'apoly/theory358_services.py', 'apoly/theory358_interfaces.py'):
        result[p] = file_sha(ROOT/p)
    return result


def _load(family):
    path = MODULES[family]
    if path.startswith('apoly/'):
        return importlib.import_module('theory358_'+family)
    name = 'theory358_native_'+family
    if name not in sys.modules:
        spec = importlib.util.spec_from_file_location(name, ROOT/path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
    return sys.modules[name]


def _call(family, packet):
    verify()
    literal(packet)
    out = _load(family).receive_packet(packet)
    if type(out) is not dict or out.get('accepted') is not True:
        raise ValueError('actual accepted native receiver required')
    if type(out.get('automatic_promotions')) is not int or out['automatic_promotions'] != 0:
        raise ValueError('strict zero automatic promotions')
    # Normalize only the service envelope. Scoped mathematical fields survive.
    if 'output_sort' in out:
        out = dict(accepted=True, automatic_promotions=0, analysis=dict(result=out))
    result = out.get('analysis', {}).get('result')
    if type(result) is not dict or result.get('output_sort') != OUTPUTS[family]:
        raise ValueError('exact declared family output sort required')
    if 'automatic_promotions' not in result:
        result['automatic_promotions'] = 0
    if type(result['automatic_promotions']) is not int or result['automatic_promotions'] != 0:
        raise ValueError('strict zero result promotion')
    verify()
    return out


def phase(packet): return _call('phase', packet)
def flow(packet): return _call('flow', packet)
def geometry(packet): return _call('geometry', packet)
def forcing(packet): return _call('forcing', packet)
def thorin(packet): return _call('thorin', packet)
def sparse(packet): return _call('sparse', packet)
def cosine(packet): return _call('cosine', packet)
def odd(packet): return _call('odd', packet)
def chebyshev(packet): return _call('chebyshev', packet)
def periods(packet): return _call('periods', packet)
