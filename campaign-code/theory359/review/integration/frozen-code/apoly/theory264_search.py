"""New bound constructors and exact-context missing-coinput resolution.

Source cards never supply operands. The resolver returns choices or debts,
and native execution still rechecks the actual pair.
"""
from dataclasses import asdict, is_dataclass
from fractions import Fraction
from theory258_constructors import GuardError, require
from theory260_planner import out
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot
from theory261_extensions import RULES as R261, INTERFACES as I261, RAW as T261
from theory262_search import RULES as R262, INTERFACES as I262, RAW as T262
from theory263_search import RULES as R263, INTERFACES as I263, RAW as T263
from theory264_fisher import fold_information
from theory264_plane_cover import boundary_transport
from theory264_transport import coherence, compact
from theory264_ac_receiver import replay

RAW = ('PositiveFeatureMeasure', 'FiniteStatistic', 'PlaneCoverTransportInput',
       'CoherentRoosInput', 'ACReplayInput')


def clean(x):
    if isinstance(x, Fraction): return str(x)
    if is_dataclass(x): return clean(asdict(x))
    if isinstance(x, dict): return {k: clean(v) for k, v in x.items()}
    if isinstance(x, (tuple, list)): return [clean(v) for v in x]
    return x


def support(value, fields):
    require(type(value) is dict and set(value) == set(fields), 'exact supplied operand fields required')
    require(type(value['carrier_id']) is str and bool(value['carrier_id']), 'named carrier required')
    ids = value['support_ids']
    require(type(ids) is list and 0 < len(ids) <= 4096 and
            all(type(i) is str and i for i in ids) and len(set(ids)) == len(ids), 'distinct ordered support IDs required')
    return value['carrier_id'], ids


def fisher_pair(values):
    measure, statistic = values
    m = support(measure, ('carrier_id', 'support_ids', 'masses', 'features'))
    s = support(statistic, ('carrier_id', 'support_ids', 'labels'))
    require(m == s, 'statistic carrier or ordered support does not match measure')
    require(type(measure['masses']) is list and len(measure['masses']) == len(m[1]), 'support and mass count differ')
    try:
        return out(clean(fold_information(measure['masses'], measure['features'], statistic['labels'])))
    except ValueError as error:
        raise GuardError(str(error)) from error


def plane(values):
    packet = values[0]
    require(type(packet) is dict and set(packet) == {'unit_exponent','central_t','reduced_source','family'},
            'explicit plane-cover family and scheme-fibre input required')
    try: return out(boundary_transport(**packet))
    except ValueError as error: raise GuardError(str(error)) from error


def higher(values):
    try: return out(compact(coherence(values[0])))
    except ValueError as error: raise GuardError(str(error)) from error


def ac_replay(values):
    packet = values[0]
    require(type(packet) is dict and set(packet) == {'source','moves','spec','target'}, 'exact replay fields required')
    require(type(packet['source']) is list and type(packet['target']) is list and
            all(type(w) is list for w in packet['source']+packet['target']) and type(packet['moves']) is list,
            'word tuples encoded by lists required')
    try:
        certificate = replay(tuple(map(tuple, packet['source'])), packet['moves'], spec=packet['spec'],
                             target=tuple(map(tuple, packet['target'])))
        return out(clean(certificate))
    except ValueError as error: raise GuardError(str(error)) from error


RULES = (
    Rule('statistical-fold', ('PositiveFeatureMeasure','FiniteStatistic'), 'FisherFoldResidual', fisher_pair, 'T264-statistical-fold-v1'),
    Rule('plane-cover-transport', ('PlaneCoverTransportInput',), 'PlaneCoverBoundaryTransport', plane, 'T264-plane-cover-v1'),
    Rule('coherent-roos', ('CoherentRoosInput',), 'RoosTriangleCoherence', higher, 'T264-roos-v1'),
    Rule('ac-replay', ('ACReplayInput',), 'ACMoveCertificate', ac_replay, 'T264-AC-replay-v1'),
)
INTERFACES = tuple(InterfaceSpec(r.name, r.inputs, r.output,
    (step(r.name, *(slot(i) for i in range(len(r.inputs)))),), (pat,)) for r, pat in zip(RULES, (
    r'Fold statistical measure (.+?) by (.+?)[.?]?',
    r'Transport the plane cover (.+?)[.?]?',
    r'Check the coherent Roos packet (.+?)[.?]?',
    r'Replay the AC certificate (.+?)[.?]?')))


def engine(given):
    return SearchEngine(ObjectRegistry(given, extra_raw_types=T261+T262+T263+RAW),
        extra_rules=R261+R262+R263+RULES, extra_interfaces=I261+I262+I263+INTERFACES)


def resolve_statistic(search, measure_name):
    measure = search.registry.get(search.registry.resolve(measure_name))
    require(measure['type'] == 'PositiveFeatureMeasure', 'measure sort mismatch')
    context = support(measure['value'], ('carrier_id','support_ids','masses','features'))
    choices, rejected = [], []
    for candidate in search.registry.snapshot()['objects'].values():
        if candidate['type'] != 'FiniteStatistic': continue
        try:
            other = support(candidate['value'], ('carrier_id','support_ids','labels'))
            require(other == context, 'different carrier/order')
        except GuardError as error:
            rejected.append({'id':candidate['id'], 'reason':str(error)}); continue
        choices.append(candidate['id'])
    return {'status': 'resolved-input' if len(choices)==1 else 'ambiguous-input' if choices else 'missing-input',
            'measure': measure['id'], 'choices': choices, 'rejected': rejected,
            'guard_debt': 'native pair validation still required', 'automatic_promotions': 0,
            'mathematical_map_inferred_from_source_cards': False}


def family_portfolio(candidates, family_by_id, budget=4, family_cap=1):
    """Explicit curator-family diversification; no inferred lineage labels.

    Deferred alternatives remain in the return value. Unknowns are singleton
    families, not silently lumped together. Scores/order are otherwise kept.
    """
    require(type(budget) is int and budget >= 0 and type(family_cap) is int and family_cap >= 1, 'positive review caps')
    counts, selected, deferred = {}, [], []
    for candidate in candidates:
        rid = candidate['id']; family = family_by_id.get(rid, 'unclassified:'+rid)
        if len(selected) < budget and counts.get(family, 0) < family_cap:
            selected.append(candidate); counts[family] = counts.get(family, 0)+1
        else: deferred.append(candidate)
    return {'selected': selected, 'deferred': deferred, 'family_counts': counts,
            'scope': 'review allocation only; no mathematical equivalence or deletion'}
