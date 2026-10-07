"""Fresh changed-runtime integrity audit of the two literal Theory353 ports.

Run only after root activation, with the externally supplied activation
manifest digest and pin count. No mathematical reconstruction, old constructor
census, benchmark replay or large six/seven-chain expansion occurs here.
Tampering is confined to disposable files; repository/mirror pins stay read-only.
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
import theory353_services as service
import theory353_geometry as geometry
import theory353_levy as levy
import theory353_interfaces as interfaces

MATH_SHA = '0ad3ad43969e01eaf0651f7d288535d94684b21f8bdd126f02f104c3fc1ea989'
REVIEWED_SERVICE_SHA = '1c5f6679285a91c9cc9b65770fe029c5f653844bcb86b05d0861cff570d983c0'
AUDIT_PATH = 'campaign-code/theory353/runtime-audit.py'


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


def audit(expected_manifest_sha, expected_pin_count):
    started = monotonic()
    assert re.fullmatch('[0-9a-f]{64}', expected_manifest_sha)
    assert type(expected_pin_count) is int and expected_pin_count > 0
    activation_path = ROOT/'theory353-runtime-activation.json'
    activation_digest = digest(activation_path)
    activation = json.loads(activation_path.read_text())
    assert activation['schema'] == 'Theory353RootRuntimeActivation-v1'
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
    service_path = ROOT/'apoly/theory353_services.py'
    source = service_path.read_text()
    active = "DEPENDENCY_SHA = '"+service.DEPENDENCY_SHA+"'"
    assert source.count(active) == 1
    assert activation['activated_service'] == pin('apoly/theory353_services.py')
    normalized = sha256(source.replace(active, "DEPENDENCY_SHA = 'PENDING'", 1).encode()).hexdigest()
    reviewed_service = dict(path='apoly/theory353_services.py', sha256=REVIEWED_SERVICE_SHA)
    assert manifest['reviewed_unactivated_service'] == activation['reviewed_unactivated_service'] == reviewed_service
    assert normalized == REVIEWED_SERVICE_SHA
    math_path = ROOT/'theory353-independent-review.json'
    assert digest(math_path) == activation['mathematical_review']['sha256'] == MATH_SHA
    assert manifest['independent_review'] == activation['mathematical_review'] == pin('theory353-independent-review.json')
    mathematical = json.loads(math_path.read_text())
    assert mathematical['status'] == 'PASS' and mathematical['check_count'] == 123
    zero_flag(mathematical['automatic_promotions'])
    assert len(manifest['pins']) == activation['pins_rehashed'] == expected_pin_count
    # Root froze this manifest before the fresh runtime-audit code was written.
    # The receipt self-pin and subsequent root binding cover this producer.
    audit_in_manifest = AUDIT_PATH in {row['path'] for row in manifest['pins']}
    if audit_in_manifest:
        assert {row['path']: row['sha256'] for row in manifest['pins']}[AUDIT_PATH] == digest(Path(__file__))
    verify_pins(manifest['pins'])
    verify_pins(mathematical['pins'])
    service.verify()

    calls = []
    for family, module, mode in (('geometry', geometry, 'global-potential-one-primitive'),
                                 ('levy', levy, 'normalized-law')):
        packet = json.loads(json.dumps(module.fixture(mode)))
        original = deepcopy(packet)
        output = getattr(service, family)(packet)
        assert output['accepted'] is True and packet == original
        assert output['analysis']['input'] == original
        result = output['analysis']['result']
        assert result['output_sort'] == module.OUTPUT_SORT and result['mode'] == mode
        assert type(result['construction']) is dict
        zero_flag(output['automatic_promotions'])
        zero_flag(result['automatic_promotions'])
        assert json.loads(json.dumps(output)) == output
        construction = result['construction']
        assert construction['formal_verification'] is False
        if family == 'geometry':
            assert 'higher_chains' not in construction
            assert construction['global_forms']['ddc_convention'] == geometry.DDC_CONVENTION
            assert construction['exact_local_check']['product_derivative_matches'] is True
            assert construction['exact_local_check']['composition_derivative_matches'] is True
            assert construction['global_forms']['metric']['positive_definite_on_whole_quadric'] is False
            assert construction['global_forms']['realization_guard'].startswith('actual smooth forms')
            assert construction['native_exact_jet_estimated_bit_budget'] == 12000
            kind = 'actual global Phi/U/W/T expression and exact local derivatives; no higher array'
        else:
            zero_flag(construction['automatic_promotions'])
            assert construction['normalized_law']['total_mass'] == '1'
            assert construction['normalized_law']['Laplace_at_zero'] == '1'
            assert construction['normalized_law']['supplied_Laplace'].startswith('exp(-(')
            assert construction['stieltjes']['thorin_total_mass'] == '1/2'
            assert construction['bounded_operator']['unbounded_Psi_A_domain_supplied'] is False
            for flag in ('numerical_Gamma_evaluation', 'numerical_quadrature_performed',
                         'certified_numerical_evaluation', 'sampler_supplied', 'numerical_CDF_supplied',
                         'heat_FoxH_formula', 'normalized_RDIC_identity', 'standing_hard_gate_discharged'):
                assert construction[flag] is False
            kind = 'actual normalized positive-law symbolic construction; no evaluator/sampler'
        calls.append(dict(family=family, mode=mode, output_sort=module.OUTPUT_SORT,
                          actual_activated_service=True, literal_input_unchanged=True,
                          native_json_roundtrip=True, integer_zero_promotion_flags=True,
                          construction_kind=kind))

    declared = {rule.name: (rule.inputs, rule.output, rule.contract_id) for rule in interfaces.RULES}
    expected = {'quadric-global-form-comparison': (geometry.INPUT_SORT, geometry.OUTPUT_SORT),
                'diffuse-thorin-levy-law': (levy.INPUT_SORT, levy.OUTPUT_SORT)}
    assert len(declared) == len(expected) == 2
    assert interfaces.RAW_TYPES == frozenset(row[0] for row in expected.values())
    for name, (input_sort, output_sort) in expected.items():
        assert declared[name] == ((input_sort,), output_sort, 'T353-'+name+'-v1')
    specification = json.loads((ROOT/'theory353-publication-spec.json').read_text())
    for schema in specification['schemas']:
        assert (tuple(schema['inputs']), schema['output']) == declared[schema['executor']][:2]
    assert {row['executor'] for row in specification['schemas']} == set(expected)
    engine = interfaces.engine([])
    inherited = engine._rules['forcing-covariance']
    assert inherited.contract_id == 'T344-inherited4D-chart-boundary-v1'
    forcing = rejected('inherited unbound forcing chart',
                       lambda: inherited.fn([{'mode': 'chart-isometry'}]),
                       'no actual4D Abel chart binding')
    engine._verify()

    hostile = []
    with TemporaryDirectory(prefix='poly-t353-runtime-audit-') as temporary:
        temporary_root = Path(temporary).resolve()
        isolated = temporary_root/'checkout'
        isolated.mkdir()
        # Relative mirror pins remain inside this disposable tree. A pinned
        # source is unlinked before writing its disposable replacement.
        for row in manifest['pins']:
            target = isolated/row['path']
            assert target.resolve().is_relative_to(temporary_root), row['path']
            target.parent.mkdir(parents=True, exist_ok=True)
            target.symlink_to((ROOT/row['path']).resolve())
        isolated_manifest = isolated/service.DEPENDENCY_PATH
        assert not isolated_manifest.exists()
        isolated_manifest.write_bytes(manifest_bytes)
        isolated_service = isolated/'apoly/theory353_services.py'
        assert not isolated_service.exists()
        isolated_service.write_text(source)
        with patch.object(runtime, 'ROOT', isolated), patch.object(service, 'ROOT', isolated):
            service.verify()
            isolated_manifest.write_bytes(manifest_bytes+b'\n')
            hostile.append(rejected('changed manifest bytes', service.verify, 'changed reviewed manifest'))
            isolated_manifest.write_bytes(manifest_bytes)
            native = isolated/'apoly/theory353_levy.py'
            native.unlink()
            native.write_bytes((ROOT/'apoly/theory353_levy.py').read_bytes()+b'\n# isolated tamper\n')
            hostile.append(rejected('changed pinned native source', service.verify, 'changed reviewed source'))
            native.unlink()
            native.symlink_to(ROOT/'apoly/theory353_levy.py')
            isolated_service.write_text(source+'\n'+active+'\n')
            hostile.append(rejected('extra activation assignment', service.verify, 'sole reviewed activation'))
            isolated_service.write_text(source+'\n# isolated service change\n')
            hostile.append(rejected('changed normalized service', service.verify, 'service changed beyond'))
            isolated_service.write_text(source)
            hostile.append(rejected('unactivated boundary',
                lambda: runtime.verify_manifest(service.DEPENDENCY_PATH, 'PENDING'), 'unreviewed dependency'))
            service.verify()

    # Disposable return envelopes test the service boundary. No fake return
    # value is used as mathematical evidence or written into the atlas.
    fake = dict(accepted=True, automatic_promotions=0,
                analysis=dict(result=dict(output_sort='SourceMetadata')))
    with patch.object(service, 'invoke', return_value=fake):
        hostile.append(rejected('source metadata output cast',
            lambda: service.levy(levy.fixture()), 'actual receiver output'))
    fake['analysis']['result']['output_sort'] = levy.OUTPUT_SORT
    for flag in (True, False):
        fake['automatic_promotions'] = flag
        with patch.object(service, 'invoke', return_value=fake):
            hostile.append(rejected('nonzero/noninteger promotion flag '+repr(flag),
                lambda: service.levy(levy.fixture()), 'automatic promotions forbidden'))
    fake['automatic_promotions'] = 0
    fake['accepted'] = 1
    with patch.object(service, 'invoke', return_value=fake):
        hostile.append(rejected('integer accepted flag cast',
            lambda: service.levy(levy.fixture()), 'receiver-local analysis required'))
    for family, module in (('geometry', geometry), ('levy', levy)):
        packet = module.fixture()
        packet['automatic_promotions'] = True
        hostile.append(rejected(family+' Boolean native promotion flag',
            lambda family=family, packet=packet: getattr(service, family)(packet),
            'realization guards' if family == 'geometry' else 'authority guard'))
    packet = levy.fixture(); packet['a'] = 1.0
    hostile.append(rejected('float literal native parameter',
        lambda: service.levy(packet), 'JSON literals only'))

    # Rehash everything independently after controls, including immutable math.
    verify_pins(manifest['pins'])
    verify_pins(mathematical['pins'])
    assert digest(math_path) == MATH_SHA
    assert digest(activation_path) == activation_digest
    service.verify()
    return dict(schema='Theory353ChangedRuntimeAudit-v1', status='PASS', decision='PASS',
        automatic_promotions=0, mathematical_replay=False, benchmark_replay=False,
        constructor_census_replayed=False, large_six_or_seven_filler_replayed=False,
        actual_native_modes_declared=len(geometry.MODES)+len(levy.MODES),
        actual_service_calls=calls, literal_input_sorts=[geometry.INPUT_SORT, levy.INPUT_SORT],
        literal_declarations_match_root_spec=True,
        pins_rehashed=expected_pin_count, mathematical_review_pins_rehashed=len(mathematical['pins']),
        manifest_sha256=expected_manifest_sha, mathematical_review_sha256=MATH_SHA,
        normalized_service_sha256=normalized, sole_activation_verified=True,
        audit_producer_in_runtime_manifest=audit_in_manifest,
        fresh_audit_producer_bound_by_receipt_self_pin=True,
        inherited_forcing_guard=forcing, isolated_hostile_guards=hostile,
        repository_and_mirror_pins_unchanged_after_tampering=True,
        elapsed_seconds=round(monotonic()-started, 3),
        authority_boundary='advisory changed-runtime integrity and literal service audit; root promotion only; no new mathematical or benchmark authority',
        producer_sha256=digest(Path(__file__)),
        pins=[pin(path) for path in (
            'theory353-runtime-activation.json', service.DEPENDENCY_PATH,
            'apoly/theory353_services.py', 'apoly/theory353_interfaces.py',
            'theory353-independent-review.json', 'theory353-publication-spec.json', AUDIT_PATH)])


def main():
    parser = ArgumentParser()
    parser.add_argument('--manifest-sha256', required=True)
    parser.add_argument('--pin-count', type=int, required=True)
    parser.add_argument('--output')
    arguments = parser.parse_args()
    rendered = json.dumps(audit(arguments.manifest_sha256, arguments.pin_count), indent=2, sort_keys=True)+'\n'
    if arguments.output:
        with Path(arguments.output).open('x') as target:
            target.write(rendered)
    else:
        print(rendered, end='')


if __name__ == '__main__':
    main()
