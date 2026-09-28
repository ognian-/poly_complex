"""Three literal rational certificates; no arbitrary source-record constructors."""
import theory297_interfaces as old
from theory295_native import matrix, bounded_rational, wrap, dependency_pins
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot
from theory298_rdic import chain, moment, serialize
from theory298_circulation import packet
from theory257_adjudication import ROOT, file_sha


def _fields(value, names, receiver):
    if type(value) is not dict or set(value) != set(names) | {'coefficient', 'receiver'}:
        raise ValueError('exact literal fields required: ' + ','.join(names))
    if value['coefficient'] != 'Q' or value['receiver'] != receiver:
        raise ValueError('named finite rational receiver required; no coefficient or realization cast')


def nested_service(value):
    names = ('d1', 'd2', 'w0', 'w1', 'w2', 'v0', 'v1', 'v2')
    _fields(value, names, 'finite-rational-nested-coisometry')
    result = chain(*(matrix(value[k]) for k in names))
    return {'schema': 'Theory298NestedCoisometryCertificate-v1', 'input': value,
            'result': serialize(result),
            'intermediate_curvature_zero': bool(result['intermediate_curvature'].is_zero_matrix),
            'final_curvature_zero': bool(result['final_curvature'].is_zero_matrix),
            'quasi_isomorphism_inferred': False, 'kernel_acyclicity_verified': False,
            'module_trace_rank_inferred': False, 'automatic_promotions': 0}


def relative_service(value):
    _fields(value, ('a', 'blocks'), 'finite-rational-relative-gauge')
    if type(value['blocks']) is not list or not 1 <= len(value['blocks']) <= 8:
        raise ValueError('one to eight literal coefficient matrices required')
    result = moment(matrix(value['a']), [matrix(c) for c in value['blocks']])
    return {'schema': 'Theory298RelativeGaugeMomentCertificate-v1', 'input': value,
            'result': serialize(result),
            'dependency_image': 'b_i = sum_j c_i c_j^T b_j',
            'gauge': 'unitaries commuting with every c_i and c_i^T',
            'full_unitary_gauge_equivalence_inferred': False,
            'smooth_reduction_stratum_exists_inferred': False, 'automatic_promotions': 0}


def overlap_service(value):
    _fields(value, ('weights',), 'addressed-two-triangle-response')
    weights = value['weights']
    if type(weights) is not list or len(weights) != 2:
        raise ValueError('exactly two positive bounded literal rational face weights required')
    weights = [bounded_rational(w) for w in weights]
    if any(w <= 0 or abs(w.numerator) > 1000000 or w.denominator > 1000000 for w in weights):
        raise ValueError('positive rational face weights with numerator and denominator at most10^6')
    return {'schema': 'Theory298OverlapCirculationResponseCertificate-v1', 'input': value,
            'result': serialize(packet(*weights)),
            'native_receiver': 'ordered vertices0123, edges01,02,12,13,23, faces012,123',
            'response_domain': 'Q(z); poles need not be full-complex eigenvalues',
            'arbitrary_native_filler_inferred': False, 'group_or_tube_binding': False,
            'automatic_promotions': 0}


RULES = (
    Rule('nested-coisometry-exact', ('NestedCoisometryInput',), 'NestedCoisometryCertificate',
         wrap(nested_service), 'T298-nested-coisometry-v1'),
    Rule('relative-gauge-moment-exact', ('RelativeGaugeMomentInput',), 'RelativeGaugeMomentCertificate',
         wrap(relative_service), 'T298-relative-gauge-moment-v1'),
    Rule('overlap-circulation-response-exact', ('OverlapCirculationResponseInput',), 'OverlapCirculationResponseCertificate',
         wrap(overlap_service), 'T298-overlap-circulation-response-v1'))
INTERFACES = tuple(InterfaceSpec(r.name, r.inputs, r.output, (step(r.name, slot(0)),)) for r in RULES)


def pins():
    return {**old.pins(),
            **dependency_pins(['apoly/theory298_interfaces.py', 'apoly/theory298_live_search_current.py']),
            **{p: file_sha(ROOT / p) for p in ('theory298-rdic.md', 'theory298-circulation.md')}}


def engine(given, *, include_new=True):
    # One declaration build: retain T294, T295, T296 and T297, then add exactly three.
    base = old.old.old
    rules, interfaces, raw = base.inherited_declarations()
    for rs, ins in ((base.OLD_RULES, base.OLD_INTERFACES), (base.RULES, base.INTERFACES),
                    (old.old.RULES, old.old.INTERFACES), (old.RULES, old.INTERFACES)):
        rules += rs
        interfaces += ins
        raw |= {r.inputs[0] for r in rs}
    if include_new:
        rules += RULES
        interfaces += INTERFACES
        raw |= {r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given, extra_raw_types=raw),
                        extra_rules=rules, extra_interfaces=interfaces, pins=pins())
