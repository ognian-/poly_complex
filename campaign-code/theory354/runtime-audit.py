"""Fresh integrity audit of the activated Theory354 literal ports.

This producer is frozen before activation. Run only on root's activation
notice, with the externally supplied manifest digest and pin count.
Mathematical review stays frozen; no full cochain or top-cycle proof census,
benchmark replay, old chain expansion, atlas mutation, or mirror write occurs.
Every tamper control uses disposable files or temporary return envelopes.
"""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic
from unittest.mock import patch
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT/'apoly'))
import autonomous_runtime as runtime
import theory354_services as service
import theory354_geometry_v2 as geometry
import theory354_clock as clock
import theory354_interfaces as interfaces

MATH_SHA = 'bc37fa90d64f88037ef1c41c7d1e76b1e1ef561d1331d72b2311deed8e2ebd2a'
REVIEWED_SERVICE_SHA = '1409b940bfbe08aee8297debdb66267dd48b711f874b45633016c0a2dd7f12ce'
AUDIT_PATH = 'campaign-code/theory354/runtime-audit.py'


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def pin(path):
    return dict(path=path, sha256=digest(ROOT/path))


def zero_flag(value):
    assert type(value) is int and value == 0


def rejected(label, action, expected_fragment):
    try:
        action()
    except ValueError as error:
        assert expected_fragment in str(error), (label, str(error))
        return dict(case=label, rejected=True, reason=str(error))
    raise AssertionError('guard failed to reject '+label)


def verify_pins(rows):
    assert len({row['path'] for row in rows}) == len(rows)
    for row in rows:
        assert pin(row['path']) == row, row['path']


def service_call(family, module, packet):
    original = deepcopy(packet)
    output = getattr(service, family)(packet)
    assert output['accepted'] is True and packet == original
    assert output['analysis']['input'] == original
    result = output['analysis']['result']
    assert result['output_sort'] == module.OUTPUT_SORT
    assert result['mode'] == packet['mode']
    zero_flag(output['automatic_promotions'])
    zero_flag(result['automatic_promotions'])
    assert json.loads(json.dumps(output)) == output
    assert type(result['construction']) is dict
    return result


def audit(expected_manifest_sha, expected_pin_count):
    started = monotonic()
    assert re.fullmatch('[0-9a-f]{64}', expected_manifest_sha)
    assert type(expected_pin_count) is int and expected_pin_count > 0
    activation_path = ROOT/'theory354-runtime-activation.json'
    activation_digest = digest(activation_path)
    activation = json.loads(activation_path.read_text())
    assert activation['schema'] == 'Theory354RootRuntimeActivation-v1'
    zero_flag(activation['automatic_promotions'])
    assert activation['decision'] == 'explicit root activation after frozen independent PASS and literal sort checks'
    assert activation['change'] == 'sole assignment PENDING to reviewed digest; remaining bytes identical'
    assert pin(activation['producer']['path']) == activation['producer']

    manifest_path = ROOT/service.DEPENDENCY_PATH
    manifest_bytes = manifest_path.read_bytes()
    manifest = json.loads(manifest_bytes)
    zero_flag(manifest['automatic_promotions'])
    assert digest(manifest_path) == service.DEPENDENCY_SHA == expected_manifest_sha
    assert activation['runtime_manifest'] == pin(service.DEPENDENCY_PATH)
    assert activation['runtime_manifest']['sha256'] == expected_manifest_sha
    service_path = ROOT/'apoly/theory354_services.py'
    source = service_path.read_text()
    active = "DEPENDENCY_SHA = '"+service.DEPENDENCY_SHA+"'"
    assert source.count(active) == 1
    assert activation['activated_service'] == pin('apoly/theory354_services.py')
    normalized = sha256(source.replace(active, "DEPENDENCY_SHA = 'PENDING'", 1).encode()).hexdigest()
    reviewed = dict(path='apoly/theory354_services.py', sha256=REVIEWED_SERVICE_SHA)
    assert manifest['reviewed_unactivated_service'] == activation['reviewed_unactivated_service'] == reviewed
    assert normalized == REVIEWED_SERVICE_SHA

    mathematical_path = ROOT/'theory354-independent-review.json'
    assert digest(mathematical_path) == activation['mathematical_review']['sha256'] == MATH_SHA
    assert manifest['independent_review'] == activation['mathematical_review'] == pin('theory354-independent-review.json')
    mathematical = json.loads(mathematical_path.read_text())
    assert mathematical['status'] == 'PASS'
    zero_flag(mathematical['automatic_promotions'])
    assert mathematical['runtime_audit'] is False and mathematical['formal_kernel_checked'] is False
    assert set(mathematical['reconstruction']) == {'clock', 'radial', 'quantum', 'geometry'}
    assert len(manifest['pins']) == activation['pins_rehashed'] == expected_pin_count
    manifest_pins = {row['path']: row['sha256'] for row in manifest['pins']}
    assert manifest_pins[AUDIT_PATH] == digest(Path(__file__))
    verify_pins(manifest['pins'])
    verify_pins(mathematical['pins'])
    correction = json.loads((ROOT/'theory354-geometry-correction.json').read_text())
    zero_flag(correction['automatic_promotions'])
    assert correction['initial_artifacts_preserved_byte_exact'] is True
    verify_pins(correction['initial_advisory_artifacts'])
    verify_pins(correction['current_reviewed_candidate_artifacts'])
    service.verify()

    # Two actual activated calls: corrected identity scheme and zero-time
    # vertex law. These avoid the large retained cochain/top-cycle census.
    geo_packet = json.loads(json.dumps(geometry.fixture('actual-scheme-fibers', powers=[1, 1], after_powers=[1, 1])))
    geo_result = service_call('geometry_v2', geometry, geo_packet)
    geo_construction = geo_result['construction']
    unit = geo_construction['scheme_fibers']['unramified_unit_fiber']
    assert unit['length'] == unit['geometric_support_count'] == 1
    assert unit['local'] is True and unit['reduced'] is True
    assert unit['multiplication_matrices']['z'] == unit['multiplication_matrices']['w'] == [[0, 0, 1]]
    assert geo_construction['formal_verification'] is False
    assert geo_construction['native_budgets']['scheme_dimension_max'] == 64
    clock_packet = clock.fixture('vertex-law')
    clock_packet['u'] = '0'
    clock_result = service_call('clock', clock, json.loads(json.dumps(clock_packet)))
    clock_construction = clock_result['construction']
    assert clock_result['actual_time'] == '0'
    assert clock_construction['u_zero_law'] == 'delta_0'
    assert clock_construction['validation']['zero_time_law_coefficients'] == ['1']+['0']*80
    assert clock_construction['validation']['scalar_diagonal_fixed_dimension'] == 1
    assert len(clock_construction['actual_vertex_law']) == 81
    for flag in ('numerical_Gamma_evaluation', 'sampler_supplied', 'normalized_diffuse_RDIC_entropy_closure',
                 'formal_verification', 'standing_hard_gate_discharged'):
        assert clock_result[flag] is False
    assert clock_construction['strict_positive_time_guard'] == 'u>0; at u=0 p is supported at identity'
    calls = [dict(family='geometry_v2', mode=geo_packet['mode'], output_sort=geometry.OUTPUT_SORT,
                  actual_activated_service=True, corrected_identity_unit_fiber_local=True,
                  literal_input_unchanged=True, native_json_roundtrip=True, integer_zero_promotion_flags=True),
             dict(family='clock', mode=clock_packet['mode'], output_sort=clock.OUTPUT_SORT,
                  actual_activated_service=True, zero_time_actual_vertex_law=True,
                  literal_input_unchanged=True, native_json_roundtrip=True, integer_zero_promotion_flags=True)]

    declared = {rule.name: (rule.inputs, rule.output, rule.contract_id) for rule in interfaces.RULES}
    expected = {'fixed-quadric-filtered-cycle-period': (geometry.INPUT_SORT, geometry.OUTPUT_SORT),
                'gamma-clock-finite-carrier': (clock.INPUT_SORT, clock.OUTPUT_SORT)}
    assert len(declared) == len(expected) == 2
    assert interfaces.RAW_TYPES == frozenset(row[0] for row in expected.values())
    for name, (input_sort, output_sort) in expected.items():
        assert declared[name] == ((input_sort,), output_sort, 'T354-'+name+'-v1')
    assert interfaces.SPECS[0][3] is service.geometry_v2
    assert interfaces.SPECS[1][3] is service.clock
    assert len(geometry.MODES) == 3 and len(clock.MODES) == 5
    specification = json.loads((ROOT/'theory354-publication-spec.json').read_text())
    assert {row['executor'] for row in specification['schemas']} == set(expected)
    for schema in specification['schemas']:
        assert (tuple(schema['inputs']), schema['output']) == declared[schema['executor']][:2]
        if schema['executor'] == 'fixed-quadric-filtered-cycle-period':
            assert schema['proof'] == 'theory354-geometry_v2.md'
    engine = interfaces.engine([])
    inherited = engine._rules['forcing-covariance']
    assert inherited.contract_id == 'T344-inherited4D-chart-boundary-v1'
    forcing = rejected('inherited unbound forcing chart',
        lambda: inherited.fn([{'mode': 'chart-isometry'}]), 'no actual4D Abel chart binding')
    engine._verify()

    hostile = []
    with TemporaryDirectory(prefix='poly-t354-runtime-audit-') as temporary:
        temporary_root = Path(temporary).resolve()
        isolated = temporary_root/'checkout'
        isolated.mkdir()
        for row in manifest['pins']:
            target = isolated/row['path']
            assert target.resolve().is_relative_to(temporary_root), row['path']
            target.parent.mkdir(parents=True, exist_ok=True)
            target.symlink_to((ROOT/row['path']).resolve())
        isolated_manifest = isolated/service.DEPENDENCY_PATH
        assert not isolated_manifest.exists()
        isolated_manifest.write_bytes(manifest_bytes)
        isolated_service = isolated/'apoly/theory354_services.py'
        assert not isolated_service.exists()
        isolated_service.write_text(source)
        with patch.object(runtime, 'ROOT', isolated), patch.object(service, 'ROOT', isolated):
            service.verify()
            isolated_manifest.write_bytes(manifest_bytes+b'\n')
            hostile.append(rejected('changed manifest bytes', service.verify, 'changed reviewed manifest'))
            isolated_manifest.write_bytes(manifest_bytes)
            for relative in ('apoly/theory354_clock.py', 'apoly/theory354_geometry_v2.py'):
                native = isolated/relative
                native.unlink()
                native.write_bytes((ROOT/relative).read_bytes()+b'\n# isolated tamper\n')
                hostile.append(rejected('changed pinned source '+relative, service.verify, 'changed reviewed source'))
                native.unlink()
                native.symlink_to(ROOT/relative)
            isolated_service.write_text(source+'\n'+active+'\n')
            hostile.append(rejected('extra activation assignment', service.verify, 'sole reviewed activation'))
            isolated_service.write_text(source+'\n# isolated service change\n')
            hostile.append(rejected('changed normalized service', service.verify, 'service changed beyond'))
            isolated_service.write_text(source)
            hostile.append(rejected('unactivated boundary',
                lambda: runtime.verify_manifest(service.DEPENDENCY_PATH, 'PENDING'), 'unreviewed dependency'))
            service.verify()

    # Temporary fake envelopes are hostile service inputs, not mathematical
    # outputs. They never become atlas/evidence construction claims.
    fake = dict(accepted=True, automatic_promotions=0,
                analysis=dict(result=dict(output_sort='SourceMetadata')))
    with patch.object(service, 'invoke', return_value=fake):
        hostile.append(rejected('source metadata output cast',
            lambda: service.clock(clock_packet), 'actual receiver output'))
    fake['analysis']['result']['output_sort'] = clock.OUTPUT_SORT
    for flag in (True, False):
        fake['automatic_promotions'] = flag
        with patch.object(service, 'invoke', return_value=fake):
            hostile.append(rejected('noninteger promotion flag '+repr(flag),
                lambda: service.clock(clock_packet), 'automatic promotions forbidden'))
    fake['automatic_promotions'] = 0
    fake['accepted'] = 1
    with patch.object(service, 'invoke', return_value=fake):
        hostile.append(rejected('integer accepted flag cast',
            lambda: service.clock(clock_packet), 'receiver-local analysis required'))
    for family, packet in (('geometry_v2', geo_packet), ('clock', clock_packet)):
        mutation = deepcopy(packet)
        mutation['automatic_promotions'] = True
        hostile.append(rejected(family+' Boolean native promotion flag',
            lambda family=family, mutation=mutation: getattr(service, family)(mutation),
            'realization guards' if family == 'geometry_v2' else 'changed actual carrier'))
    mutation = deepcopy(geo_packet)
    mutation['powers'] = [True, 1]
    hostile.append(rejected('Boolean power cast', lambda: service.geometry_v2(mutation), 'positive exact integer powers'))
    mutation = deepcopy(clock_packet)
    mutation['u'] = 0.5
    hostile.append(rejected('float literal native time', lambda: service.clock(mutation), 'JSON literals only'))
    mutation = deepcopy(clock_packet)
    mutation['trace'] = 'Tr81'
    hostile.append(rejected('changed normalized trace', lambda: service.clock(mutation), 'changed actual carrier'))
    mutation = deepcopy(geo_packet)
    mutation['fiber_targets'] = ['reduced-zero', 'unit']
    hostile.append(rejected('reduced-support scheme cast', lambda: service.geometry_v2(mutation), 'realization guards'))
    mutation = deepcopy(clock_packet)
    mutation['extra'] = 'unnamed producer'
    hostile.append(rejected('unknown literal field', lambda: service.clock(mutation), 'exact Gamma clock packet fields'))
    hostile.append(rejected('nonobject literal packet', lambda: service.clock([]), 'supplied literal receiver packet'))
    assert len(hostile) >= 12

    verify_pins(manifest['pins'])
    verify_pins(mathematical['pins'])
    verify_pins(correction['initial_advisory_artifacts'])
    verify_pins(correction['current_reviewed_candidate_artifacts'])
    assert digest(mathematical_path) == MATH_SHA
    assert digest(activation_path) == activation_digest
    service.verify()
    return dict(schema='Theory354ChangedRuntimeAudit-v1', status='PASS', decision='PASS',
        automatic_promotions=0, mathematical_replay=False, benchmark_replay=False,
        full_cochain_or_top_cycle_constructor_census_replayed=False,
        large_six_or_seven_filler_replayed=False, actual_native_modes_declared=8,
        actual_service_calls=calls, literal_input_sorts=[geometry.INPUT_SORT, clock.INPUT_SORT],
        literal_declarations_match_root_spec=True,
        pins_rehashed=expected_pin_count, mathematical_review_pins_rehashed=len(mathematical['pins']),
        original_and_corrected_geometry_history_rehashed=True,
        manifest_sha256=expected_manifest_sha, mathematical_review_sha256=MATH_SHA,
        normalized_service_sha256=normalized, sole_activation_verified=True,
        audit_producer_frozen_before_runtime_manifest=True,
        inherited_forcing_guard=forcing, isolated_hostile_guards=hostile,
        repository_and_mirror_pins_unchanged_after_tampering=True,
        elapsed_seconds=round(monotonic()-started, 3),
        authority_boundary='advisory changed-runtime integrity and literal service audit; root sole promotion; no new mathematical or benchmark authority',
        producer={'path': AUDIT_PATH, 'sha256': digest(Path(__file__))},
        pins=[pin(path) for path in ('theory354-runtime-activation.json', service.DEPENDENCY_PATH,
            'apoly/theory354_services.py', 'apoly/theory354_interfaces.py',
            'theory354-independent-review.json', 'theory354-publication-spec.json',
            'theory354-geometry-correction.json', AUDIT_PATH)])


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--manifest-sha256', required=True)
    parser.add_argument('--pin-count', type=int, required=True)
    parser.add_argument('--output')
    args = parser.parse_args()
    rendered = json.dumps(audit(args.manifest_sha256, args.pin_count), indent=2, sort_keys=True)+'\n'
    if args.output:
        with Path(args.output).open('x') as stream:
            stream.write(rendered)
    else:
        print(rendered, end='')
