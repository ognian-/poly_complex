"""Frozen literal question/proposal/probe/feedback for the three new services."""
from copy import deepcopy
from theory257_adjudication import install, json_data
from theory303_interfaces import engine, coordinate_service, projective_service, curvature_service
from theory261_search import ObjectRegistry, SearchEngine


def fixtures():
    return [
        ('coordinate', 'factored-octic-cycle-coordinates', 'FactoredOcticCoordinateInput',
         'FactoredOcticCoordinateCertificate',
         {'receiver': 'standard-fermat-octic-intrinsic-orbit-pairings', 'coefficient': 'Q',
          'character': [6, 1, 5, 4], 'pairings': ['-16', '8', 0, '4/3'], 'membership': None}),
        ('projective', 'native-octic-projective-family', 'OcticProjectiveFamilyInput',
         'NativeOcticProjectiveFamily',
         {'receiver': 'fixed-fermat-octic-two-block-projective-family', 'coefficient': 'Q',
          'blocks': ['surface4', 'surface4'], 'chart': 'reciprocal', 'parameter': 0, 'component': 'minus'}),
        ('curvature', 'native-coefficient-curvature', 'NativeCoefficientCurvatureInput',
         'NativeCoefficientCurvatureCertificate',
         {'receiver': 'native-fixed-E-degree-two-prefix-corrections', 'coefficient': 'Q',
          'x': {'numerator': [], 'denominators': []},
          'y': {'numerator': [{'coefficient': '2/3', 'powers': [0, 0, -1, 1, 0]}],
                'denominators': [{'prefix': 1, 'source': [{'coefficient': 1, 'powers': [1, 0]}]}]}})]


def hostiles():
    a, b, c = [row[4] for row in fixtures()]
    cases = [
        ('coordinate', 'asserted-membership', coordinate_service, a, {'membership': True}),
        ('coordinate', 'wrong-native-pairings', coordinate_service, a,
         {'membership': {'receiver': 'native-orbit-cycle-combination', 'coefficients': [0, 0, 0, 0]}}),
        ('coordinate', 'non-Fermat-coordinate-cast', coordinate_service, a, {'receiver': 'arbitrary-projective-Hodge-class'}),
        ('coordinate', 'non-middle-unit-orbit', coordinate_service, a, {'character': [1]*8}),
        ('coordinate', 'approximate-pairing', coordinate_service, a, {'pairings': [-16.0, 8, 0, 0]}),
        ('coordinate', 'parser-pairing', coordinate_service, a, {'pairings': ['sqrt(2)', 0, 0, 0]}),
        ('projective', 'wrong-projective-chart', projective_service, b, {'chart': 'formal-infinity'}),
        ('projective', 'unknown-projective-block', projective_service, b, {'blocks': ['point2', 'surface4']}),
        ('projective', 'wrong-component', projective_service, b, {'component': 'third'}),
        ('projective', 'approximate-parameter', projective_service, b, {'parameter': 0.5}),
        ('projective', 'oversized-parameter', projective_service, b, {'parameter': 1000001}),
        ('projective', 'non-native-equations-cast', projective_service, b, {'source_record': 'unverified-Hilbert-cell'}),
        ('curvature', 'zero-source-denominator', curvature_service, c,
         {'y': {'numerator': [], 'denominators': [{'prefix': 1, 'source': []}]}}),
        ('curvature', 'source-record-cast', curvature_service, c, {'source_record': 'all-solid-sections'}),
        ('curvature', 'wrong-prefix', curvature_service, c,
         {'y': {'numerator': [], 'denominators': [{'prefix': 3, 'source': [{'coefficient': 1, 'powers': [1, 0]}]}]}}),
        ('curvature', 'illicit-incidence-denominator', curvature_service, c,
         {'y': {'numerator': [], 'denominators': [{'prefix': 1, 'source': [{'coefficient': 1, 'powers': [0, 0, 0, 1, 0]}]}]}}),
        ('curvature', 'wrong-coefficient-field', curvature_service, c, {'coefficient': 'H'}),
        ('curvature', 'approximate-correction', curvature_service, c,
         {'x': {'numerator': [{'coefficient': 0.25, 'powers': [0, 0, 0, 0, 0]}], 'denominators': []}}),
    ]
    return [(tag, name, fn, {**deepcopy(value), **deepcopy(update)})
            for tag, name, fn, value, update in cases]


def example_payloads(row, value=None):
    tag, name, ins, out, original = row
    value = original if value is None else value
    given = [{'id': 'input', 'type': ins, 'value': value}]
    request = {'interface': name, 'inputs': ['input']}
    goal = {'output_type': out, 'alternatives': [{'rule': name, 'inputs': [{'object': 'input'}]}],
            'accepted_statuses': ['constructed', 'obstructed'], 'label': name}
    return given, request, goal


def _execute(row, example_name, declarations, value=None):
    given, request, goal = example_payloads(row, value)
    for suffix, payload in [('inputs', given), ('request', request), ('goal', goal)]:
        install(f'search-examples/t303-{example_name}-{suffix}.json', json_data(payload))
    rules, interfaces, raw, pins = declarations
    # One inherited declaration initialization; every case still has its own
    # immutable registry, separately bound goal and exact execution receipt.
    runner = SearchEngine(ObjectRegistry(given, extra_raw_types=raw),
                          extra_rules=rules, extra_interfaces=interfaces, pins=pins)
    assert runner.translate(request)['goal'] == goal
    proposal = runner.plan(goal)
    result = runner.execute(proposal, goal=goal, reviewer='Theory303 main',
                            evidence='reviewed literal receiver with retained mathematical guard debts', checker_budget=1)
    return {'question': request, 'proposal': proposal, 'probe': result,
            'example_prefix': f'search-examples/t303-{example_name}'}


def build():
    template = engine([])
    base = SearchEngine(ObjectRegistry([]))
    declarations = (tuple(v for k, v in template._rules.items() if k not in base._rules),
                    tuple(v for k, v in template._interfaces.items() if k not in base._interfaces),
                    set(template.registry.raw_types), dict(template._pins))
    feedback = {
        'coordinate': 'conditional intrinsic orbit projection only; no external whole-class membership supplied',
        'projective': 'actual reciprocal-zero boundary equations on the other native Hilbert component',
        'curvature': 'constructed restricted no-correction certificate, not an executable coefficient section'}
    events = []
    for row in fixtures():
        event = _execute(row, row[0], declarations)
        assert event['probe']['status'] == 'constructed', event
        event['feedback'] = feedback[row[0]]
        events.append(event)
    controls = []
    hostile_events = []
    remaining = {tag: 2 for tag, *_ in fixtures()}
    indexed = {row[0]: row for row in fixtures()}
    for tag, name, fn, value in hostiles():
        try:
            fn(value)
        except ValueError as error:
            controls.append({'name': name, 'service': tag, 'rejected': str(error)})
        else:
            raise AssertionError(name)
        if remaining[tag]:
            event = _execute(indexed[tag], 'hostile-'+name, declarations, value)
            assert event['probe']['status'] == 'no-certificate', event
            assert len(event['probe']['events']) == 1
            assert event['probe']['events'][0]['result']['status'] == 'rejected'
            event['feedback'] = 'literal receiver guard rejected; no source promotion or bypass'
            hostile_events.append(event)
            remaining[tag] -= 1
    assert (len(template._rules), len(template._interfaces)) == (143, 149)
    install('theory303-native-probes.json', json_data({
        'schema': 'Theory303Probes-v1', 'events': events, 'hostile_events': hostile_events,
        'hostile_controls': controls, 'frozen_example_request_count': 9,
        'native_rules': 143, 'native_interfaces': 149, 'catalogue_objects': 54,
        'source_record_bindings': 0, 'origin': 'manual constructions and literal checks; not autonomous discovery',
        'development_harness_correction': 'raw guard failures return rejected events/no-certificate, not mathematical obstructed; initial in-flight harness stopped before receipt freeze',
        'automatic_promotions': 0}))
    print('PASS3 literal probes,6 engine guard rejections,18 hostile controls', flush=True)


if __name__ == '__main__':
    build()
