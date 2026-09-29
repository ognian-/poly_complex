"""Frozen native questions/proposals/probes; no automatic source bindings.

Examples are published only after every check passes. Build is explicit and
requires the production runtime closure; importing fixtures never runs it.
"""
from copy import deepcopy
import json
from theory257_adjudication import ROOT, install, json_data
from theory261_search import ObjectRegistry, SearchEngine
from theory303_probe import example_payloads
from theory316_interfaces import engine, SPECS
from theory316_services import verify


def _identity(scale='1'):
    return [[scale if i == j else '0' for j in range(8)] for i in range(8)]


def fixtures(*, include_hodge=True):
    """Ten raw native fixtures; Mellin consumes the spectrum, never raw JSON."""
    from theory316_geometry import fixture as geometry_fixture
    from theory316_transfer import fixture as transfer_fixture
    from theory316_hom import fixture as hom_fixture
    from theory316_metric import fixture as metric_fixture
    from theory316_quotient import fixture as quotient_fixture
    payloads = {
        'three-face-coherence': ('Work2', geometry_fixture()),
        'differential-filtered-transfer': ('transfer', transfer_fixture()),
        'relative-higher-Hom': ('Hom', hom_fixture()),
        'unimodular-lattice-transport': ('metric', metric_fixture()),
        'integral-Schur-minimum': ('metric', {'coefficient': 'Z',
            'receiver': 'native-first-coordinate-integral-Schur', 'retained': [1, 0]}),
        'multiplicative-octonion-fold': ('RDIC', {'coefficient': 'R',
            'receiver': 'real-octonion-componentwise-fold', 'blocks': [_identity()]}),
        'local-octonion-repair': ('RDIC', {'coefficient': 'R', 'receiver': 'local-real-octonion-repair',
            'matrix': _identity('17/16'), 'anchor': _identity()}),
        'diffuse-law-spectrum': ('RDIC', {'coefficient': 'C', 'receiver': 'central-weighted-real-law-spectrum',
            'trace_parameter': '2/3'}),
        'invariant-polynomial-primitive': ('quotient', quotient_fixture()),
    }
    if include_hodge:
        from theory316_hodge import example_packet
        payloads['common-field-cycle-descent'] = ('Hodge', example_packet('shared-degree1'))
    return [(family, name, ins, out, value) for name, ins, out, _ in SPECS
            if name in payloads for family, value in [payloads[name]]]


def composed_fixture():
    return ('RDIC', 'diffuse-law-to-Mellin', 'DiffuseLawSpectrumInput', 'NativeDiffuseLawMellin',
            {'coefficient': 'C', 'receiver': 'central-weighted-real-law-spectrum', 'trace_parameter': '2/3'})


def hostiles(rows):
    """Wrong fields plus a genuine domain/budget counterexample per raw service."""
    result = []
    for row in rows:
        value = deepcopy(row[4])
        value['source_record'] = 'unbound-atlas-record'
        result.append((row, 'extra-record-field', value))
        bad = deepcopy(row[4])
        name = row[1]
        if name == 'common-field-cycle-descent':
            bad['coefficient'] = 'Z'
        elif name == 'three-face-coherence':
            bad['relative_subcomplex'] = 'unidentified'
        elif name == 'differential-filtered-transfer':
            bad['word'] = [True]
        elif name == 'relative-higher-Hom':
            from theory316_hom import encode
            from theory315_hom import dilation_formula
            bad['first'] = encode(dilation_formula(2, 0, bad['through']))
        elif name == 'unimodular-lattice-transport':
            bad['basis'] = [[2, 0, 0], [0, 1, 0], [0, 0, 1]]
        elif name == 'integral-Schur-minimum':
            bad['retained'] = [True, 0]
        elif name == 'multiplicative-octonion-fold':
            bad['coefficient'] = 'C'
        elif name == 'local-octonion-repair':
            bad['matrix'] = _identity('2')
        elif name == 'diffuse-law-spectrum':
            bad['trace_parameter'] = '0'
        elif name == 'invariant-polynomial-primitive':
            bad['form'] = [[[-1, 0, '1']], []]
        result.append((row, 'domain-guard', bad))
    return result


def _composed_payloads():
    row = composed_fixture()
    given = [{'id': 'input', 'type': row[2], 'value': deepcopy(row[4])}]
    request = {'interface': row[1], 'inputs': ['input']}
    return given, request


def _publish_once(path, data):
    """Idempotent reruns preserve frozen examples; changed content needs a v2."""
    target = ROOT / path
    text = json_data(data)
    if target.exists():
        if target.read_bytes() != text:
            raise ValueError('refuse to overwrite frozen example/receipt: ' + path)
    else:
        install(path, text)


def build():
    verify()
    template = engine([])
    base = SearchEngine(ObjectRegistry([]))
    rules = tuple(v for k, v in template._rules.items() if k not in base._rules)
    interfaces = tuple(v for k, v in template._interfaces.items() if k not in base._interfaces)
    def runner(given):
        return SearchEngine(ObjectRegistry(given, extra_raw_types=set(template.registry.raw_types)),
                            extra_rules=rules, extra_interfaces=interfaces, pins=dict(template._pins))
    examples = {}
    def execute(row, name, value=None):
        given, request, goal = example_payloads(row, value)
        r = runner(given)
        assert r.translate(request)['goal'] == goal
        plan = r.plan(goal)
        probe = r.execute(plan, goal=goal, reviewer='Theory316 main',
                          evidence='reviewed literal receiver; result may be an analysis rather than a positive realization',
                          checker_budget=1)
        for suffix, payload in [('inputs', given), ('request', request), ('goal', goal)]:
            examples[f'search-examples/t316-{name}-{suffix}.json'] = payload
        return {'origin_family': row[0], 'question': request, 'proposal': plan, 'probe': probe,
                'feedback': 'native scoped certificate; read internal positivity, descent and obstruction fields',
                'example_prefix': f'search-examples/t316-{name}'}
    rows = fixtures()
    events, controls = [], []
    for row in rows:
        event = execute(row, row[1])
        assert event['probe']['status'] == 'constructed', event
        events.append(event)
    for row, kind, value in hostiles(rows):
        event = execute(row, 'hostile-' + row[1] + '-' + kind, value)
        assert event['probe']['status'] == 'no-certificate', event
        event['feedback'] = 'native/literal guard rejection, not a theorem of mathematical impossibility'
        controls.append(event)
    # Legitimately negative analyses still construct their declared analysis sort.
    indexed = {row[1]: row for row in rows}
    row = indexed['multiplicative-octonion-fold']
    mixed = deepcopy(row[4]); mixed['blocks'] = [_identity('3/5'), _identity('4/5')]
    event = execute(row, 'coisometric-nonmultiplicative-analysis', mixed)
    assert event['probe']['status'] == 'constructed', event
    event['feedback'] = 'constructed analysis: coisometry true, multiplicativity false; not a positive fold'
    events.append(event)
    row = indexed['invariant-polynomial-primitive']
    nonclosed = deepcopy(row[4]); nonclosed['form'] = [[], [[2, 1, '2']]]
    event = execute(row, 'nonclosed-Kahler-image-analysis', nonclosed)
    assert event['probe']['status'] == 'constructed', event
    event['feedback'] = 'constructed nonclosed analysis; primitive absent, Kahler realization not decided by this test'
    events.append(event)
    # Genuine two-constructor path; no supplied raw spectrum is admitted.
    given, request = _composed_payloads()
    r = runner(given); goal = r.translate(request)['goal']
    plan = r.plan(goal, max_steps=2, max_nodes=24, max_candidates=3)
    probe = r.execute(plan, goal=goal, reviewer='Theory316 main',
                      evidence='actual native spectrum reconstructed then consumed by guarded Mellin constructor', checker_budget=2)
    assert probe['status'] == 'constructed', probe
    for suffix, payload in [('inputs', given), ('request', request), ('goal', goal)]:
        examples[f'search-examples/t316-diffuse-law-to-Mellin-{suffix}.json'] = payload
    events.append({'origin_family': 'RDIC', 'question': request, 'proposal': plan, 'probe': probe,
                   'feedback': 'two checked constructors; inherited spectrum is not an unverified record binding',
                   'example_prefix': 'search-examples/t316-diffuse-law-to-Mellin',
                   'chronology': 'post-proof literal execution demonstration, not prospective discovery'})
    limited = runner(given)
    plan = limited.plan(goal, max_steps=2, max_nodes=24, max_candidates=3)
    partial = limited.execute(plan, goal=goal, reviewer='Theory316 main',
                              evidence='one-constructor budget retains a genuine missing consumer', checker_budget=1)
    assert partial['status'] != 'constructed', partial
    controls.append({'origin_family': 'RDIC', 'question': request, 'proposal': plan, 'probe': partial,
                     'feedback': 'budget one cannot silently execute both spectrum and Mellin constructors'})
    assert (len(template._rules), len(template._interfaces)) == (212, 224)
    receipt = {'schema': 'Theory316NativeProbes-v1', 'events': events, 'hostile_events': controls,
               'native_rules': 212, 'native_interfaces': 224, 'catalogue_objects': 54,
               'new_primitives': 11, 'new_interfaces': 12, 'raw_native_examples': len(rows),
               'source_record_bindings': 0, 'automatic_promotions': 0,
               'discovery_origin': 'manual/source/independent mathematics; these probes execute supplied inputs'}
    # All assertions have passed before any example or receipt is published.
    for path, payload in examples.items():
        _publish_once(path, payload)
    _publish_once('theory316-native-probes.json', receipt)
    print('PASS', len(events), 'native results', len(controls), 'hostile/budget events', flush=True)
    return receipt


if __name__ == '__main__':
    build()
