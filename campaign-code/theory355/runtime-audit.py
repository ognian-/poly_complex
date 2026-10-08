"""Fresh integrity audit of activated Theory355 literal receiver ports.

Freeze this producer before the runtime manifest. Execute only after root's
activation notice, against externally supplied expected digests and pin count.
No mathematical replay, benchmark replay, old incidence census, atlas mutation,
or mirror write occurs. All tamper controls use temporary isolated files.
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
AUDIT_PATH = 'campaign-code/theory355/runtime-audit.py'
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT/'apoly'))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def pin(path):
    return dict(path=path, sha256=digest(ROOT/path))


def zero(value):
    assert type(value) is int and value == 0


def reject(label, action, fragment=None):
    try:
        action()
    except ValueError as error:
        if fragment is not None:
            assert fragment in str(error), (label, str(error))
        return dict(case=label, rejected=True, reason=str(error))
    raise AssertionError('guard failed to reject '+label)


def verify_pins(rows):
    assert len({row['path'] for row in rows}) == len(rows)
    for row in rows:
        assert pin(row['path']) == row, row['path']


def service_call(service, family, module, packet):
    original = deepcopy(packet)
    output = getattr(service, family)(packet)
    assert output['accepted'] is True and packet == original
    assert output['analysis']['input'] == original
    result = output['analysis']['result']
    assert result['output_sort'] == module.OUTPUT_SORT and result['mode'] == packet['mode']
    zero(output['automatic_promotions']); zero(result['automatic_promotions'])
    assert json.loads(json.dumps(output)) == output
    return result


def audit(manifest_sha, pin_count, math_sha, reviewed_service_sha):
    started = monotonic()
    for expected in (manifest_sha, math_sha, reviewed_service_sha):
        assert re.fullmatch('[0-9a-f]{64}', expected)
    assert type(pin_count) is int and pin_count > 0
    import autonomous_runtime as runtime
    import theory355_services as service
    import theory355_geometry as geometry
    import theory355_entropy as entropy
    import theory355_interfaces as interfaces

    activation_path = ROOT/'theory355-runtime-activation.json'
    activation_digest = digest(activation_path)
    activation = json.loads(activation_path.read_text())
    assert activation['schema'] == 'Theory355RootRuntimeActivation-v1'
    zero(activation['automatic_promotions'])
    assert activation['decision'] == 'explicit root activation after frozen independent PASS and literal sort checks'
    assert activation['change'] == 'sole assignment PENDING to reviewed digest; remaining bytes identical'
    assert pin(activation['producer']['path']) == activation['producer']

    manifest_path = ROOT/service.DEPENDENCY_PATH
    manifest_bytes = manifest_path.read_bytes()
    manifest = json.loads(manifest_bytes)
    zero(manifest['automatic_promotions'])
    assert digest(manifest_path) == service.DEPENDENCY_SHA == manifest_sha
    assert activation['runtime_manifest'] == pin(service.DEPENDENCY_PATH)
    assert activation['runtime_manifest']['sha256'] == manifest_sha
    service_path = ROOT/'apoly/theory355_services.py'
    source = service_path.read_text()
    active = "DEPENDENCY_SHA = '"+manifest_sha+"'"
    assert source.count(active) == 1
    normalized = sha256(source.replace(active, "DEPENDENCY_SHA = 'PENDING'", 1).encode()).hexdigest()
    reviewed = dict(path='apoly/theory355_services.py', sha256=reviewed_service_sha)
    assert normalized == reviewed_service_sha
    assert manifest['reviewed_unactivated_service'] == activation['reviewed_unactivated_service'] == reviewed
    assert activation['activated_service'] == pin('apoly/theory355_services.py')

    math_path = ROOT/'theory355-independent-review.json'
    assert digest(math_path) == math_sha == activation['mathematical_review']['sha256']
    assert manifest['independent_review'] == activation['mathematical_review'] == pin('theory355-independent-review.json')
    mathematical = json.loads(math_path.read_text())
    assert mathematical['status'].startswith('PASS')
    zero(mathematical['automatic_promotions'])
    assert mathematical['runtime_audit'] is False and mathematical['formal_kernel_checked'] is False
    assert len(manifest['pins']) == activation['pins_rehashed'] == pin_count
    manifest_pins = {row['path']: row['sha256'] for row in manifest['pins']}
    assert manifest_pins[AUDIT_PATH] == digest(Path(__file__))
    verify_pins(manifest['pins']); verify_pins(mathematical['pins'])
    service.verify()

    # Two actual activated modes, plus the singular-time domain receipt.
    geo_packet = geometry.fixture('local-kernel-resolution')
    geo = service_call(service, 'geometry', geometry, geo_packet)
    resolution = geo['construction']['actual_local_kernel_resolution']
    assert resolution['scope'] == 'affine vertex chart x3=1 only; no global resolved P3 family'
    assert resolution['strict_transform_line_closures']['hyperplane']['generic_multiplicities_E_F'] == [1, 2]
    assert resolution['deck_nonlift']['distinct_target_limits'] == [[0, 1], [1, 2]]
    assert geo['construction']['formal_verification'] is False
    ent_packet = entropy.fixture('entropy-dissipation'); ent_packet['u'] = '0'
    ent = service_call(service, 'entropy', entropy, ent_packet)
    ent_construction = ent['construction']
    assert ent['actual_time'] == '0'
    assert ent_construction['fixed_dimension_at_supplied_single_channel'] == 6561
    assert ent_construction['semigroup_fixed_dimension'] == 81
    assert ent_construction['dissipation']['log_formula_admitted_at_supplied_time'] is True
    assert ent_construction['rates']['Doeblin_rate_rational_lower'] == '45619/1179648'
    for flag in ('numerical_Gamma_evaluation', 'matrix_log_numerical_evaluation',
                 'normalized_diffuse_RDIC_entropy_closure', 'formal_verification', 'standing_hard_gate_discharged'):
        assert ent[flag] is False
    singular = deepcopy(ent_packet); singular['factor']['epsilon'] = '0'
    singular_result = service_call(service, 'entropy', entropy, singular)['construction']
    assert singular_result['density']['rho_rank'] == 1 and singular_result['density']['E_rho_rank'] == 81
    assert singular_result['relative_entropy']['finite_for_every_admitted_density'] is True
    assert singular_result['dissipation']['log_formula_admitted_at_supplied_time'] is False
    assert singular_result['dissipation']['initial_witness'] is None
    calls = [dict(family='geometry', mode=geo_packet['mode'], output_sort=geometry.OUTPUT_SORT,
                  actual_activated_service=True, local_scope_and_E_plus_2F_retained=True),
             dict(family='entropy', mode=ent_packet['mode'], output_sort=entropy.OUTPUT_SORT,
                  actual_activated_service=True, faithful_zero_time_domain=True),
             dict(family='entropy', mode=singular['mode'], output_sort=entropy.OUTPUT_SORT,
                  actual_activated_service=True, singular_zero_time_finite_log_withheld=True)]
    for row in calls:
        row.update(literal_input_unchanged=True, native_json_roundtrip=True, integer_zero_promotion_flags=True)

    expected = {'relative-quadric-cycle-family': (geometry.INPUT_SORT, geometry.OUTPUT_SORT),
                'fixed-algebra-relative-entropy': (entropy.INPUT_SORT, entropy.OUTPUT_SORT)}
    declared = {rule.name: (rule.inputs, rule.output, rule.contract_id) for rule in interfaces.RULES}
    assert len(declared) == len(expected) == 2
    assert interfaces.RAW_TYPES == frozenset(row[0] for row in expected.values())
    for name, (input_sort, output_sort) in expected.items():
        assert declared[name] == ((input_sort,), output_sort, 'T355-'+name+'-v1')
    assert interfaces.SPECS[0][3] is service.geometry and interfaces.SPECS[1][3] is service.entropy
    assert len(geometry.MODES) == 4 and len(entropy.MODES) == 5
    specification = json.loads((ROOT/'theory355-publication-spec.json').read_text())
    assert {row['executor'] for row in specification['schemas']} == set(expected)
    for row in specification['schemas']:
        assert (tuple(row['inputs']), row['output']) == declared[row['executor']][:2]
    engine = interfaces.engine([])
    inherited = engine._rules['forcing-covariance']
    assert inherited.contract_id == 'T344-inherited4D-chart-boundary-v1'
    forcing = reject('inherited unbound forcing chart', lambda: inherited.fn([{'mode':'chart-isometry'}]),
                     'no actual4D Abel chart binding')
    engine._verify()

    hostile = []
    with TemporaryDirectory(prefix='poly-t355-runtime-audit-') as temporary:
        temporary_root = Path(temporary).resolve(); isolated = temporary_root/'checkout'; isolated.mkdir()
        for row in manifest['pins']:
            target = isolated/row['path']
            assert target.resolve().is_relative_to(temporary_root), row['path']
            target.parent.mkdir(parents=True, exist_ok=True)
            target.symlink_to((ROOT/row['path']).resolve())
        isolated_manifest = isolated/service.DEPENDENCY_PATH
        assert not isolated_manifest.exists(); isolated_manifest.write_bytes(manifest_bytes)
        isolated_service = isolated/'apoly/theory355_services.py'
        assert not isolated_service.exists(); isolated_service.write_text(source)
        with patch.object(runtime, 'ROOT', isolated), patch.object(service, 'ROOT', isolated):
            service.verify()
            isolated_manifest.write_bytes(manifest_bytes+b'\n')
            hostile.append(reject('changed manifest bytes', service.verify, 'changed reviewed manifest'))
            isolated_manifest.write_bytes(manifest_bytes)
            for relative in ('apoly/theory355_geometry.py', 'apoly/theory355_entropy.py'):
                target = isolated/relative; target.unlink()
                target.write_bytes((ROOT/relative).read_bytes()+b'\n# isolated tamper\n')
                hostile.append(reject('changed pinned source '+relative, service.verify, 'changed reviewed source'))
                target.unlink(); target.symlink_to(ROOT/relative)
            isolated_service.write_text(source+'\n'+active+'\n')
            hostile.append(reject('extra activation assignment', service.verify, 'sole reviewed activation'))
            isolated_service.write_text(source+'\n# isolated service change\n')
            hostile.append(reject('changed normalized service', service.verify, 'service changed beyond'))
            isolated_service.write_text(source)
            hostile.append(reject('unactivated boundary',
                lambda: runtime.verify_manifest(service.DEPENDENCY_PATH, 'PENDING'), 'unreviewed dependency'))
            service.verify()

    fake = dict(accepted=True, automatic_promotions=0, analysis=dict(result=dict(output_sort='SourceMetadata')))
    with patch.object(service, 'invoke', return_value=fake):
        hostile.append(reject('source metadata output cast', lambda: service.entropy(ent_packet), 'actual receiver output'))
    fake['analysis']['result']['output_sort'] = entropy.OUTPUT_SORT
    for flag in (True, False):
        fake['automatic_promotions'] = flag
        with patch.object(service, 'invoke', return_value=fake):
            hostile.append(reject('noninteger promotion flag '+repr(flag),
                lambda: service.entropy(ent_packet), 'automatic promotions forbidden'))
    fake['automatic_promotions'] = 0; fake['accepted'] = 1
    with patch.object(service, 'invoke', return_value=fake):
        hostile.append(reject('integer accepted flag cast', lambda: service.entropy(ent_packet), 'receiver-local analysis'))
    mutations = [('geometry', geo_packet, 'split_coordinate', '0'),
                 ('geometry', geo_packet, 'automatic_promotions', True),
                 ('geometry', geo_packet, 'coefficient', 'rational half-projectors as integral cycles'),
                 ('geometry', geo_packet, 'orientation', 'outward sphere without sign correction'),
                 ('entropy', ent_packet, 'u', 0.5),
                 ('entropy', ent_packet, 'trace', 'Tr81'),
                 ('entropy', ent_packet, 'reference', 'scalar-I'),
                 ('entropy', ent_packet, 'automatic_promotions', False),
                 ('entropy', ent_packet, 'extra', 'unnamed producer')]
    for family, packet, field, value in mutations:
        changed = deepcopy(packet); changed[field] = value
        hostile.append(reject(family+' changed '+field,
            lambda family=family, changed=changed: getattr(service, family)(changed)))
    hostile.append(reject('nonobject literal packet', lambda: service.entropy([]), 'supplied literal receiver packet'))

    verify_pins(manifest['pins']); verify_pins(mathematical['pins'])
    assert digest(math_path) == math_sha and digest(activation_path) == activation_digest
    service.verify()
    return dict(schema='Theory355ChangedRuntimeAudit-v1', status='PASS', decision='PASS',
        automatic_promotions=0, mathematical_replay=False, benchmark_replay=False,
        full_cochain_or_top_cycle_constructor_census_replayed=False, large_six_or_seven_filler_replayed=False,
        actual_native_modes_declared=9, actual_service_calls=calls,
        literal_input_sorts=[geometry.INPUT_SORT, entropy.INPUT_SORT], literal_declarations_match_root_spec=True,
        pins_rehashed=pin_count, mathematical_review_pins_rehashed=len(mathematical['pins']),
        manifest_sha256=manifest_sha, mathematical_review_sha256=math_sha,
        normalized_service_sha256=normalized, sole_activation_verified=True,
        audit_producer_frozen_before_runtime_manifest=True, inherited_forcing_guard=forcing,
        isolated_hostile_guards=hostile, repository_and_mirror_pins_unchanged_after_tampering=True,
        elapsed_seconds=round(monotonic()-started,3),
        authority_boundary='advisory changed-runtime integrity and literal service audit; root sole promotion; no mathematical or benchmark authority',
        producer=pin(AUDIT_PATH),
        pins=[pin(path) for path in ('theory355-runtime-activation.json', service.DEPENDENCY_PATH,
              'apoly/theory355_services.py','apoly/theory355_interfaces.py','theory355-independent-review.json',
              'theory355-publication-spec.json',AUDIT_PATH)])


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--manifest-sha256', required=True)
    parser.add_argument('--pin-count', required=True, type=int)
    parser.add_argument('--math-sha256', required=True)
    parser.add_argument('--reviewed-service-sha256', required=True)
    parser.add_argument('--output', default='theory355-runtime-review.json')
    args = parser.parse_args()
    rendered = json.dumps(audit(args.manifest_sha256,args.pin_count,args.math_sha256,args.reviewed_service_sha256),
                          indent=2,sort_keys=True)+'\n'
    with Path(args.output).open('x') as stream:
        stream.write(rendered)
    print('PASS Theory355 activated runtime integrity and literal receiver audit')
