"""Advisory finite author adapters. No source card is a constructor input."""
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
import importlib.util
import json
import sys
from types import MappingProxyType, ModuleType

from theory257_adjudication import ROOT, file_sha
from theory316_services import literal

AUTHOR_CONTRACT_PATH = 'theory367-reviewed-author-port-contract-v1.json'
AUTHOR_CONTRACT_SHA = '63e38decff8e4723a921f0760fde13a06903d618bdc299d23c880f789940efb1'
PORTS = MappingProxyType({
    'moment_poly': ('MarkedMomentPolyInput367', 'MarkedMomentPolyConstruction367'),
    'nygaard': ('FiniteProjectiveNygaardInput367', 'FiniteProjectiveNygaardCones367'),
    'clock': ('OriginalWeightedAngularExactInput367', 'OriginalWeightedAngularExact367'),
    'reachability': ('InitializedReadyHistoryInput367', 'InitializedReadyHistoryReachability367'),
})
AUTHOR_NAMES = ('moment_poly', 'nygaard', 'clock', 'reachability')
_AUTHORS = None
_CONTRACT = None
_MODULES = None
_IDENTITIES = None
_CONSTANTS = None
_FUNCTION_CODES = None
_AUTHOR_FAILED = False


class FiniteBudgetStop(ValueError):
    """Declared bounded resource stop, carrying no obstruction conclusion."""


def canonical(value):
    """JSON wire normalization; integer map keys and tuple rows become JSON."""
    return json.loads(json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False))


def exact_equal(left, right):
    # JSON retains the int/bool distinction that Python dictionary equality loses.
    return (json.dumps(left, sort_keys=True, separators=(',', ':'), allow_nan=False)
            == json.dumps(right, sort_keys=True, separators=(',', ':'), allow_nan=False))


def _constant(value):
    if type(value) in (str, int, bool, type(None)):
        return (type(value).__name__, value)
    if type(value) is Fraction:
        return ('Fraction', value.numerator, value.denominator)
    if type(value) in (tuple, list, set, frozenset):
        items = [_constant(v) for v in value]
        if any(v is None for v in items): return None
        return (type(value).__name__, tuple(sorted(items, key=repr)) if type(value) in (set, frozenset) else tuple(items))
    if type(value) is dict:
        items = [(_constant(k), _constant(v)) for k, v in value.items()]
        if any(k is None or v is None for k, v in items): return None
        return ('dict', tuple(sorted(items, key=repr)))
    return None


def _contract():
    if AUTHOR_CONTRACT_SHA == 'PENDING' or file_sha(ROOT / AUTHOR_CONTRACT_PATH) != AUTHOR_CONTRACT_SHA:
        raise ValueError('unreviewed or changed finite author contract')
    data = json.loads((ROOT / AUTHOR_CONTRACT_PATH).read_text())
    if (data.get('root_review_accepted') is not True
            or type(data.get('automatic_promotions')) is not int
            or data['automatic_promotions'] != 0
            or tuple(data.get('author_order', ())) != AUTHOR_NAMES):
        raise ValueError('root-reviewed exact finite author contract required')
    for ref in data['pins']:
        if file_sha(ROOT / ref['path']) != ref['sha256']:
            raise ValueError('changed actual author import dependency: ' + ref['path'])
    return data


def _initialize():
    global _AUTHORS, _CONTRACT, _MODULES, _IDENTITIES, _CONSTANTS, _FUNCTION_CODES
    data = _contract()
    loaded = {}
    for name in AUTHOR_NAMES:
        ref = data['authors'][name]
        if file_sha(ROOT / ref['path']) != ref['sha256']:
            raise ValueError('changed authored callable source')
        spec = importlib.util.spec_from_file_location('_theory367_author_' + name, ROOT / ref['path'])
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        loaded[name] = module
    pinned = {str((ROOT / row['path']).resolve()) for row in data['pins'] if row['path'].endswith('.py')}
    modules = {name: module for name, module in sys.modules.copy().items()
               if isinstance(module, ModuleType) and getattr(module, '__file__', None)
               and str(__import__('pathlib').Path(module.__file__).resolve()) in pinned}
    for name, ref in data['authors'].items():
        if any(not callable(getattr(loaded[name], fn, None)) for fn in ref['callables']):
            raise ValueError('declared authored callable missing')
    identities = {}
    constants = {}
    for name, module in modules.items():
        identities[name] = {key: value for key, value in vars(module).items()
                            if not key.startswith('__') and (callable(value) or isinstance(value, ModuleType))}
        constants[name] = {key: frozen for key, value in vars(module).items()
                           if not key.startswith('__') and (frozen := _constant(value)) is not None}
    _AUTHORS, _CONTRACT = MappingProxyType(loaded), canonical(data)
    _MODULES, _IDENTITIES, _CONSTANTS = MappingProxyType(modules), identities, constants
    _FUNCTION_CODES = {(name,key):(getattr(fn,'__code__',None),getattr(fn,'__wrapped__',None),
            getattr(getattr(fn,'__wrapped__',None),'__code__',None))
        for name, values in identities.items() for key,fn in values.items() if callable(fn)}


def _author_memory_check():
    if _AUTHOR_FAILED: raise ValueError('failed authored runtime; fresh initialization required')
    if _AUTHORS is None: raise ValueError('authored runtime has not completed initialization')
    for name, module in _MODULES.items():
        if sys.modules.get(name) is not module:
            raise ValueError('actual author module identity changed: ' + name)
        for key, value in _IDENTITIES[name].items():
            if getattr(module, key, None) is not value:
                raise ValueError('actual author/helper callable identity changed: ' + name + '.' + key)
            if callable(value):
                frozen=_FUNCTION_CODES[(name,key)]
                if (getattr(value,'__code__',None) is not frozen[0]
                        or getattr(value,'__wrapped__',None) is not frozen[1]
                        or getattr(getattr(value,'__wrapped__',None),'__code__',None) is not frozen[2]):
                    raise ValueError('actual author/helper callable code changed: ' + name + '.' + key)
        actual = {key: frozen for key, value in vars(module).items()
                  if not key.startswith('__') and (frozen := _constant(value)) is not None}
        if actual != _CONSTANTS[name]:
            raise ValueError('actual mathematical constants changed: ' + name)


def author_invariants():
    """Cheap memory seal; the owner's authorized pin snapshot handles file checks."""
    global _AUTHOR_FAILED
    try:
        _author_memory_check()
    except BaseException:
        _AUTHOR_FAILED = True
        raise


def _verify_author():
    if _AUTHORS is None: _initialize()
    if not exact_equal(_contract(), _CONTRACT):
        raise ValueError('author contract identity changed')
    author_invariants()


def verify_author():
    global _AUTHOR_FAILED
    if _AUTHOR_FAILED: raise ValueError('failed authored runtime; fresh initialization required')
    try:
        _verify_author()
    except BaseException:
        _AUTHOR_FAILED = True
        raise


def integer(value, low, high, name):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(name + ' exact bounded integer required')
    return value


def rational(value, *, bits=8192):
    # Cap the raw parser BEFORE int/Fraction allocation, including leading zeros.
    if type(value) is not str or not 1 <= len(value) <= 4096:
        raise ValueError('bounded raw exact rational text required')
    parts = value.split('/')
    if len(parts) not in (1, 2): raise ValueError('integer or numerator/positive-denominator text required')
    for index, part in enumerate(parts):
        digits = part[1:] if index == 0 and part.startswith('-') else part
        if not digits or len(digits) > 2467 or any(ch < '0' or ch > '9' for ch in digits):
            raise ValueError('raw rational digit cap or exact syntax failed')
        if len(digits) > 1 and digits[0] == '0': raise ValueError('canonical decimal components required')
    if len(parts) == 2 and parts[1] == '0': raise ValueError('positive denominator required')
    value = Fraction(value)
    if max(abs(value.numerator).bit_length(), value.denominator.bit_length()) > bits:
        raise ValueError('exact rational bit cap exceeded')
    return value


def _keys(packet, expected):
    if type(packet) is not dict or set(packet) != set(expected):
        raise ValueError('exact declared packet field set required')
    if packet['source_card_cast'] is not False:
        raise ValueError('SourceCard is not a supplied literal finite operand')


def _compute(family, packet):
    if family == 'moment_poly':
        _keys(packet, ('permutation', 'orientation', 'root', 'parameters', 'source_card_cast'))
        # All finite sizes and numeric guards precede actual addressed work.
        _AUTHORS[family].guard(packet['permutation'], packet['orientation'], packet['root'], packet['parameters'])
        return _AUTHORS[family].construct(packet['permutation'], packet['orientation'], packet['root'], packet['parameters'])
    if family == 'nygaard':
        allowed = {'p', 'd', 'r', 's', 'source_card_cast'}
        if 'torsion_exponent' in packet: allowed.add('torsion_exponent')
        _keys(packet, allowed)
        _AUTHORS[family].guard(packet['p'], packet['d'], packet['r'], packet['s'])
        if 'torsion_exponent' in packet: integer(packet['torsion_exponent'], 1, 24, 'torsion exponent')
        if packet['s'] * packet['r'] * packet['p'].bit_length() > 512:
            raise FiniteBudgetStop('bounded native cone integer budget exceeded before exponentiation; no geometry conclusion')
        return _AUTHORS[family].construct(packet['p'], packet['d'], packet['r'], packet['s'], packet.get('torsion_exponent'))
    if family == 'clock':
        operation = packet.get('operation')
        if type(operation) is not str or operation not in ('normal_order_bound', 'invariant_ceiling', 'cosine_nonlumpability'):
            raise ValueError('declared finite clock operation required')
        fields = {'operation', 'r', 'source_card_cast'}
        if operation == 'normal_order_bound':
            fields |= {'branch', 'branch_producer', 'weight_min', 'weight_max', 'selection_scope'}
        _keys(packet, fields)
        r = rational(packet['r'], bits=512)
        if not 0 < r < Fraction(1, 3): raise ValueError('actual full graph domain 0<r<1/3 required')
        if operation == 'normal_order_bound':
            branch = packet['branch']
            if type(branch) is not str or branch not in ('anchored', 'uniform'):
                raise ValueError('literal anchored or uniform branch required')
            if packet['branch_producer'] != 'supplied-' + branch + '-normal-state':
                raise ValueError('separately declared branch producer required')
            if packet['selection_scope'] != 'global-positive-weight-bounds':
                raise ValueError('global weight floor required; event mass is not a global floor')
            lo, hi = rational(packet['weight_min'], bits=512), rational(packet['weight_max'], bits=512)
            if not 0 < lo <= hi: raise ValueError('strictly positive global weight bounds required')
            return _AUTHORS[family].normal_order_bound(r, branch, lo, hi)
        # Trial variance is local to invariant_ceiling; cosine/order remain independent.
        return getattr(_AUTHORS[family], operation)(r)
    if family == 'reachability':
        _keys(packet, ('point', 'expected_initial', 'budgets', 'source_card_cast'))
        budgets = packet['budgets']
        if type(budgets) is not dict or set(budgets) != {'rational_bits', 'prefix_cells', 'work_steps', 'microsteps'}:
            raise ValueError('four exact positive bounded reachability budgets required')
        for key, cap in (('rational_bits', 8192), ('prefix_cells', 1024), ('work_steps', 256), ('microsteps', 140000)):
            integer(budgets[key], 1, cap, key)
        for key in ('point', 'expected_initial'):
            if type(packet[key]) is not list or len(packet[key]) != 3:
                raise ValueError('three independently supplied raw rational coordinates required')
        point = tuple(rational(v, bits=budgets['rational_bits']) for v in packet['point'])
        initial = tuple(rational(v, bits=budgets['rational_bits']) for v in packet['expected_initial'])
        author = _AUTHORS[family]
        try:
            author.bounded_point_guard(point, budgets['prefix_cells'], budgets['rational_bits'])
            author.bounded_point_guard(initial, budgets['prefix_cells'], budgets['rational_bits'])
            return author.certify(point, expected_initial=initial,
                                  max_work_steps=budgets['work_steps'], max_microsteps=budgets['microsteps'])
        except author.BudgetStop as error:
            raise FiniteBudgetStop(str(error)) from error
    raise ValueError('undeclared finite port')


def receive(family, envelope):
    verify_author()
    literal(envelope)
    input_sort, output_sort = PORTS[family]
    if (type(envelope) is not dict or set(envelope) != {'input_sort', 'packet', 'expected_goal'}
            or type(envelope['input_sort']) is not str or envelope['input_sort'] != input_sort
            or type(envelope['packet']) is not dict or type(envelope['expected_goal']) is not dict):
        raise ValueError('exact declared input sort, packet and complete independent expected result required')
    result = canonical(_compute(family, deepcopy(envelope['packet'])))
    literal(result)
    if not exact_equal(result, envelope['expected_goal']):
        raise ValueError('complete type-sensitive independently supplied expected result differs')
    verify_author()
    return dict(accepted=True, status='constructed', input_sort=input_sort, output_sort=output_sort,
                computation=deepcopy(result), authority='exact bounded supplied-input computation only',
                automatic_promotions=0, analytic_proofs_executed=False, source_card_cast=False)


def moment_poly(packet): return receive('moment_poly', packet)
def nygaard(packet): return receive('nygaard', packet)
def clock(packet): return receive('clock', packet)
def reachability(packet): return receive('reachability', packet)
