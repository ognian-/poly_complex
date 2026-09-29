"""Post-proof literal service demonstrations; never source-record bindings."""
from copy import deepcopy

from theory257_adjudication import ROOT, install, json_data
from theory303_probe import example_payloads
from theory317_interfaces import engine, SPECS
from theory317_services import verify


def fixtures(*, include_hodge=True):
    from theory317_geometry import fixture as graph
    from theory317_transfer import example_packet as transfer, example_hom_packet as hom
    from theory317_charts import fixture as charts
    from theory317_metric import fixture as metric
    from theory317_spectral import fixture as spectral
    from theory317_quotient import fixture as quotient
    from theory317_corner import fixture as corner
    values = {
        'transverse-three-graph-chains': ('Work2', graph()),
        'geometric-filtered-comparison': ('transfer', transfer()),
        'singular-hom-comparison': ('Hom', hom()),
        'complex-projective-chart-transport': ('charts', charts()),
        'iterated-integral-minimum': ('metric', metric()),
        'weight-law-spectral-family': ('spectral', spectral()),
        'invariant-Laurent-primitive': ('quotient', quotient()),
        'noncentral-corner-correspondence': ('RDIC', corner()),
    }
    if include_hodge:
        from theory317_hodge import example_packet
        values['native-channel-cycle-descent'] = ('Hodge', example_packet())
    return [(family, name, ins, out, value) for name, ins, out, _ in SPECS
            if name in values for family, value in [values[name]]]


def hostiles(rows):
    result = []
    for row in rows:
        extra = deepcopy(row[4]); extra['source_record'] = 'unbound-theorem-label'
        result.append((row, 'unbound-source-field', extra))
        bad = deepcopy(row[4]); name = row[1]
        if name == 'native-channel-cycle-descent':
            bad['coefficient'] = 'Z'
        elif name == 'transverse-three-graph-chains':
            bad['endpoints'][0] = [1, 1]
        elif name == 'geometric-filtered-comparison':
            bad['fiber_norm_squared'] = '-1'
        elif name == 'singular-hom-comparison':
            bad['right'] = 'arbitrary-S,T-element'
        elif name == 'complex-projective-chart-transport':
            bad['homogeneous'][0] = ['0', '0']
        elif name == 'iterated-integral-minimum':
            bad['boundary'] = True
        elif name == 'weight-law-spectral-family':
            bad['exponent'] = '-1'
        elif name == 'invariant-Laurent-primitive':
            bad['basis'] = [[1, 2], [2, 4]]
        elif name == 'noncentral-corner-correspondence':
            bad['frame'] = [[1, 2], [2, 4]]
        result.append((row, 'domain-guard', bad))
    return result


def negative_fixtures(rows):
    lookup = {row[1]: row for row in rows}
    value = deepcopy(lookup['weight-law-spectral-family'][4])
    value.update(family='flat', exponent='1')
    result = [(lookup['weight-law-spectral-family'], 'flat-nondeterminant-class', value,
               'determinant_class', False)]
    value = deepcopy(lookup['invariant-Laurent-primitive'][4])
    value['terms'] = [{'exponent': [0, 0], 'coefficients': [1, 0]}]
    result.append((lookup['invariant-Laurent-primitive'], 'Laurent-period-obstruction', value,
                   'global_primitive_exists', False))
    value = deepcopy(lookup['complex-projective-chart-transport'][4])
    value['tangent_projections'][1] = [[['0','0'],['0','0']],[['0','0'],['0','0']]]
    result.append((lookup['complex-projective-chart-transport'], 'incompatible-fibre-projections', value,
                   'positive_orthogonal_fibre_projection', False))
    return result


def _publish_once(path, data):
    raw = json_data(data); target = ROOT / path
    if target.exists():
        if target.read_bytes() != raw:
            raise ValueError('refuse to overwrite frozen example/receipt: ' + path)
    else:
        install(path, raw)


def build():
    verify()
    rows = fixtures(); examples = {}; events = []; controls = []
    def run(row, label, value=None, budget=1):
        given, request, goal = example_payloads(row, deepcopy(row[4] if value is None else value))
        native = engine(given)
        assert native.translate(request)['goal'] == goal
        plan = native.plan(goal)
        probe = native.execute(plan, goal=goal, reviewer='Theory317 integration',
            evidence='reviewed literal native packet; negative analysis flags do not assert positive realizability',
            checker_budget=budget)
        for suffix, payload in [('inputs', given), ('request', request), ('goal', goal)]:
            examples[f'search-examples/t317-{label}-{suffix}.json'] = payload
        return {'origin_family': row[0], 'question': request, 'proposal': plan, 'probe': probe,
                'example_prefix': f'search-examples/t317-{label}',
                'chronology': 'post-proof supplied-input execution; not first-origin discovery',
                'feedback': 'read native inner positivity, obstruction, receiver and comparison fields'}
    for row in rows:
        event = run(row, row[1]); assert event['probe']['status'] == 'constructed', event
        events.append(event)
        print('native', row[1], flush=True)
    for row, kind, value in hostiles(rows):
        event = run(row, 'hostile-' + row[1] + '-' + kind, value)
        assert event['probe']['status'] == 'no-certificate', event
        event['feedback'] = 'literal/native guard rejection, not universal mathematical impossibility'
        controls.append(event)
    for row, label, value, field, expected in negative_fixtures(rows):
        event = run(row, label, value)
        assert event['probe']['status'] == 'constructed', event
        assert event['probe']['result'][field] is expected, event
        event['feedback'] = 'constructed analysis with ' + field + '=false, not a positive realization'
        events.append(event)
    indexed = {event['question']['interface']: event for event in events[:len(rows)]}
    assert indexed['geometric-filtered-comparison']['probe']['result']['strict_real_filtered_map_exists'] is False
    assert indexed['transverse-three-graph-chains']['probe']['result']['nested_exact_cochain_pullback_comparison_exists'] is False
    assert indexed['noncentral-corner-correspondence']['probe']['result']['same_object_product_on_pM_supplied'] is False
    assert indexed['complex-projective-chart-transport']['probe']['result']['law_bundle']['same_fixed_law_glues'] is False
    row = next(row for row in rows if row[1] == 'iterated-integral-minimum')
    stopped = run(row, 'zero-checker-budget', budget=0)
    assert stopped['probe']['status'] == 'budget-stop'
    controls.append(stopped)
    native = engine([])
    assert (len(native._rules),len(native._interfaces)) == (221,233)
    receipt = {'schema': 'Theory317NativeProbes-v1', 'events': events, 'hostile_events': controls,
               'native_rules': 221, 'native_interfaces': 233, 'catalogue_objects': 54,
               'new_primitives': 9, 'new_interfaces': 9, 'source_record_bindings': 0,
               'automatic_promotions': 0, 'first_origin_discoveries_from_these_executions': 0}
    for path, payload in examples.items():
        _publish_once(path, payload)
    _publish_once('theory317-native-probes.json', receipt)
    print('PASS',len(events),'native results',len(controls),'hostile/budget events',flush=True)
    return receipt


if __name__ == '__main__':
    build()
