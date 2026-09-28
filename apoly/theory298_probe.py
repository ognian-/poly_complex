"""Authored supplied-input probes; freeze only after receiver code is stable."""
from copy import deepcopy
from theory257_adjudication import install, json_data
from theory298_interfaces import engine, nested_service, relative_service, overlap_service


def fixtures():
    return [
        ('nested', 'nested-coisometry-exact', 'NestedCoisometryInput', 'NestedCoisometryCertificate',
         {'d1': [[1, 1, 0], [0, 0, 0]], 'd2': [[1], [-1], [0]],
          'w0': [[1, 0], [0, 1]], 'w1': [[1, 0, 0]], 'w2': [[1]],
          'v0': [[0, 1]], 'v1': [[1]], 'v2': [[1]],
          'coefficient': 'Q', 'receiver': 'finite-rational-nested-coisometry'}),
        ('relative', 'relative-gauge-moment-exact', 'RelativeGaugeMomentInput', 'RelativeGaugeMomentCertificate',
         {'a': [[1, 0], [0, 0]],
          'blocks': [[[0, '3/5'], ['3/5', 0]], [['4/5', 0], [0, '-4/5']]],
          'coefficient': 'Q', 'receiver': 'finite-rational-relative-gauge'}),
        ('overlap', 'overlap-circulation-response-exact', 'OverlapCirculationResponseInput', 'OverlapCirculationResponseCertificate',
         {'weights': [2, 3], 'coefficient': 'Q', 'receiver': 'addressed-two-triangle-response'})]


def hostile_cases():
    nested, relative, overlap = [r[4] for r in fixtures()]
    rows = [
        ('floating-entry', nested_service, nested, 'd1', [[1.0, 1, 0], [0, 0, 0]]),
        ('formula-entry', relative_service, relative, 'a', [['sqrt(2)', 0], [0, 0]]),
        ('noncoisometry', nested_service, nested, 'w1', [[2, 0, 0]]),
        ('source-not-chain', nested_service, nested, 'd2', [[1], [1], [0]]),
        ('nested-target-mismatch', nested_service, nested, 'v1', [[1, 0]]),
        ('integral-cast', nested_service, nested, 'coefficient', 'Z'),
        ('real-trace-cast', nested_service, nested, 'receiver', 'arbitrary-real-trace-module'),
        ('frame-mass-not-one', relative_service, relative, 'blocks', [[[1, 0], [0, 2]]]),
        ('full-gauge-cast', relative_service, relative, 'receiver', 'full-U(n)-presentation'),
        ('nonsquare-loop', relative_service, relative, 'a', [[1, 0]]),
        ('too-many-blocks', relative_service, relative, 'blocks', [[[1]]] * 9),
        ('boolean-weight', overlap_service, overlap, 'weights', [True, 3]),
        ('nonpositive-weight', overlap_service, overlap, 'weights', [0, 3]),
        ('unbounded-weight', overlap_service, overlap, 'weights', ['1000001', 3]),
        ('symbolic-weight', overlap_service, overlap, 'weights', ['2+1', 3]),
        ('wrong-face-arity', overlap_service, overlap, 'weights', [2, 3, 4]),
        ('arbitrary-filler-cast', overlap_service, overlap, 'receiver', 'arbitrary-native-two-complex')]
    out = []
    for label, fn, base, key, val in rows:
        value = deepcopy(base)
        value[key] = val
        out.append((label, fn, value))
    value = deepcopy(overlap)
    value['source_record'] = 'arbitrary-record'
    out.append(('arbitrary-record-field', overlap_service, value))
    return out


def build():
    events = []
    feedback = {
        'nested': 'Intermediate curvature is nonzero but final curvature vanishes; Betti vectors differ, so no quasi-isomorphism is inferred.',
        'relative': 'The specified commutant relative moment is preserved; the full matrix moment residual is nonzero.',
        'overlap': 'The actual012/123 complex gives the addressed Q(z) response; poles and cross-block data are retained.'}
    for tag, name, ins, out, value in fixtures():
        given = [{'id': 'input', 'type': ins, 'value': value}]
        req = {'interface': name, 'inputs': ['input']}
        goal = {'output_type': out, 'alternatives': [{'rule': name, 'inputs': [{'object': 'input'}]}],
                'accepted_statuses': ['constructed', 'obstructed'], 'label': name}
        for suffix, payload in [('inputs', given), ('request', req), ('goal', goal)]:
            install(f'search-examples/t298-{tag}-{suffix}.json', json_data(payload))
        e = engine(given)
        assert e.translate(req)['goal'] == goal
        plan = e.plan(goal)
        result = e.execute(plan, goal=goal, reviewer='Theory298 main',
                           evidence='authored literal capability probe after local proofs; no source-to-port cast', checker_budget=1)
        assert result['status'] == 'constructed', result
        events.append({'question': req, 'proposal': plan, 'probe': result, 'feedback': feedback[tag]})
    hostiles = []
    for label, fn, value in hostile_cases():
        try:
            fn(value)
        except ValueError as exc:
            hostiles.append({'name': label, 'rejection': str(exc)})
        else:
            raise AssertionError(label)
    from theory269_live_search import catalogue
    e = engine([])
    counts = {'rules': len(e._rules), 'interfaces': len(e._interfaces), 'catalogue': len(catalogue())}
    assert counts == {'rules': 128, 'interfaces': 134, 'catalogue': 54}, counts
    install('theory298-native-probes-reviewed.json', json_data({
        'schema': 'Theory298NativeProbes-v1', 'events': events, 'hostile_controls': hostiles,
        'counts': counts, 'source_record_bindings': 0,
        'origin': 'authored capability probes after manual mathematics; not blind discovery',
        'outer_constructed_means_certificate_computed_not_all_conditions_zero': True,
        'automatic_promotions': 0}))
    print('PASS three certificate probes, %d hostile rejections, counts %s' % (len(hostiles), counts))


if __name__ == '__main__':
    build()
