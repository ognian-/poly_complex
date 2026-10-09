"""Prepared finite arithmetic adapters; analytic written claims stay separate."""
from copy import deepcopy
import importlib.util
from types import MappingProxyType

from theory257_adjudication import ROOT, file_sha
from theory316_services import literal

AUTHOR_PATH = 'campaign-code/theory365/clock-object/exact_local_ports.py'
AUTHOR_SHA = '5d5c6f5705b110fbeb55c198c6865f7a3b5f974b84f27582e10dc868692678bd'
PORTS = MappingProxyType({
    'marked_sampling': ('MarkedSamplingArithmeticInput365', 'MarkedGEMMapMetricArithmetic365'),
    'graph_metric': ('OriginalGraphLocalMetricArithmeticInput365', 'OriginalGraphLocalMetricArithmetic365'),
    'variational_arguments': ('OriginalClockVariationalArgumentsInput365', 'OriginalClockVariationalArguments365'),
})


def _load_author():
    if file_sha(ROOT / AUTHOR_PATH) != AUTHOR_SHA:
        raise ValueError('changed authored finite arithmetic receiver')
    spec = importlib.util.spec_from_file_location('_theory365_authored_exact_ports', ROOT / AUTHOR_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


_AUTHOR = _load_author()
_AUTHORED_CALLABLES = MappingProxyType({name: getattr(_AUTHOR, name) for name in PORTS})


def verify_author():
    if file_sha(ROOT / AUTHOR_PATH) != AUTHOR_SHA:
        raise ValueError('changed authored finite arithmetic receiver')
    if any(getattr(_AUTHOR, name) is not fn for name, fn in _AUTHORED_CALLABLES.items()):
        raise ValueError('authored receiver callable identity changed')


def _exact_literals(value, *, source_cast=False):
    # bool compares equal to integers in Python: forbid that alias in goals,
    # coefficients, addresses and numeric operands. The explicit false flag
    # is the only Boolean input in the authored packet schema.
    if type(value) is dict:
        for key, item in value.items():
            if source_cast and key == 'source_card_cast':
                if item is not False:
                    raise ValueError('SourceCard is not a literal arithmetic operand')
            else:
                _exact_literals(item)
    elif type(value) is list:
        for item in value:
            _exact_literals(item)
    elif type(value) not in (str, int):
        raise ValueError('strict exact literals; no bool, float, null or symbolic objects')


def receive(family, envelope):
    verify_author()
    literal(envelope)
    input_sort, output_sort = PORTS[family]
    if (type(envelope) is not dict
            or set(envelope) != {'input_sort', 'packet', 'expected_goal'}
            or type(envelope['input_sort']) is not str
            or envelope['input_sort'] != input_sort
            or type(envelope['packet']) is not dict
            or type(envelope['expected_goal']) is not dict):
        raise ValueError('exact input sort, literal packet and independently declared goal required')
    _exact_literals(envelope['packet'], source_cast=True)
    _exact_literals(envelope['expected_goal'])
    out = deepcopy(_AUTHORED_CALLABLES[family](
        deepcopy(envelope['packet']), deepcopy(envelope['expected_goal'])))
    if (type(out) is not dict
            or set(out) != {'status', 'arithmetic', 'authority', 'automatic_promotions',
                           'analytic_proofs_executed', 'original_poly_cast'}
            or out['status'] != 'constructed'
            or type(out['arithmetic']) is not dict
            or out['arithmetic'].get('output_sort') != output_sort
            or out['arithmetic'] != envelope['expected_goal']
            or out['authority'] != 'exact finite arithmetic only'
            or type(out['automatic_promotions']) is not int
            or out['automatic_promotions'] != 0
            or out['analytic_proofs_executed'] is not False
            or out['original_poly_cast'] is not False):
        raise ValueError('strict declared arithmetic output boundary required')
    verify_author()
    return dict(out, accepted=True, input_sort=input_sort, output_sort=output_sort)


def marked_sampling(packet): return receive('marked_sampling', packet)
def graph_metric(packet): return receive('graph_metric', packet)
def variational_arguments(packet): return receive('variational_arguments', packet)
