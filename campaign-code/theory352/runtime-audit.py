"""Fresh Theory352 changed-runtime audit with isolated disposable tampering.

No mathematical reconstruction or historical constructor/benchmark census.
The independent mathematical evidence, source mirrors and pinned files stay
unchanged. Adapted from the retained351 audit pattern, without importing it.
"""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import json
import sys
from time import monotonic

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'apoly'))
import autonomous_runtime as runtime
import theory352_services as service
import theory352_geometry as geometry
import theory352_gamma as gamma
import theory352_interfaces as interfaces

MANIFEST_SHA = '1fa22f29eac15f36aca1dba79dcd0fa075906790a5759ea022aca0ba8dd1555a'
MATH_SHA = 'af98eb30ba5f6b526cd2fb089b95e78e435c56fdd9385a9474f345cfc08e9207'
PIN_COUNT = 1552


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def rejected(label, action, expected_fragment):
    try:
        action()
    except ValueError as error:
        assert expected_fragment in str(error), (label, str(error))
        return dict(case=label, rejected=True, reason=str(error))
    raise AssertionError('guard failed to reject ' + label)


def verify_pins(pins):
    assert len({row['path'] for row in pins}) == len(pins)
    for row in pins:
        assert digest(ROOT/row['path']) == row['sha256'], row['path']


def zero_flag(value):
    assert type(value) is int and value == 0


def audit():
    started = monotonic()
    activation_path = ROOT/'theory352-runtime-activation.json'
    activation_digest = digest(activation_path)
    activation = json.loads(activation_path.read_text())
    manifest_path = ROOT/service.DEPENDENCY_PATH
    manifest_bytes = manifest_path.read_bytes()
    manifest = json.loads(manifest_bytes)
    assert digest(manifest_path) == service.DEPENDENCY_SHA == MANIFEST_SHA
    assert activation['runtime_manifest']['sha256'] == MANIFEST_SHA
    service_path = ROOT/'apoly/theory352_services.py'
    source = service_path.read_text()
    active = "DEPENDENCY_SHA = '" + service.DEPENDENCY_SHA + "'"
    assert source.count(active) == 1
    assert digest(service_path) == activation['activated_service']['sha256']
    normalized = sha256(source.replace(active, "DEPENDENCY_SHA = 'PENDING'", 1).encode()).hexdigest()
    assert normalized == manifest['reviewed_unactivated_service']['sha256']
    assert normalized == activation['reviewed_unactivated_service']['sha256']
    math_path = ROOT/'theory352-independent-review.json'
    assert digest(math_path) == activation['mathematical_review']['sha256'] == MATH_SHA
    assert manifest['independent_review']['sha256'] == MATH_SHA
    mathematical = json.loads(math_path.read_text())
    assert mathematical['status'].startswith('PASS')
    zero_flag(mathematical['automatic_promotions'])
    assert len(manifest['pins']) == activation['pins_rehashed'] == PIN_COUNT
    verify_pins(manifest['pins'])
    verify_pins(mathematical['pins'])
    service.verify()

    calls = []
    for family, module, mode in (('geometry', geometry, 'whole-carrier-five-correction'),
                                 ('gamma', gamma, 'principal-determinant')):
        packet = json.loads(json.dumps(module.fixture(mode)))
        original = deepcopy(packet)
        output = getattr(service, family)(packet)
        result = output['analysis']['result']
        assert output['accepted'] is True and packet == original
        assert output['analysis']['input'] == original
        assert result['output_sort'] == module.OUTPUT_SORT and result['mode'] == mode
        assert type(result['construction']) is dict
        zero_flag(output['automatic_promotions'])
        zero_flag(result['automatic_promotions'])
        assert json.loads(json.dumps(output)) == output
        construction = result['construction']
        assert construction['formal_verification'] is False
        if family == 'geometry':
            assert packet['powers'] == [2, 3]
            assert construction['five_simplex_count'] == 2080
            assert construction['complete_map_boundary_verified'] is True
            assert len(construction['actual_integral_five_chain']) == 2080
        else:
            zero_flag(construction['automatic_promotions'])
            assert 'Gamma(0,i*(1))' in construction['determinant']['F']
            for flag in ('numerical_Gamma_evaluation', 'numerical_quadrature_performed',
                         'certified_numerical_evaluation', 'heat_FoxH_formula',
                         'normalized_RDIC_identity', 'standing_hard_gate_discharged'):
                assert construction[flag] is False
        calls.append(dict(family=family, mode=mode, output_sort=module.OUTPUT_SORT,
                          actual_activated_service=True, literal_input_unchanged=True,
                          native_json_roundtrip=True, integer_zero_promotion_flags=True,
                          construction_kind='actual integral E_(2,3)' if family=='geometry'
                          else 'principal Gamma analytic expression; no numerical evaluator'))

    declared = {rule.name: (rule.inputs, rule.output, rule.contract_id) for rule in interfaces.RULES}
    assert declared['whole-quadric-integral-transport'][:2] == ((geometry.INPUT_SORT,), geometry.OUTPUT_SORT)
    assert declared['diffuse-principal-gamma-determinant'][:2] == ((gamma.INPUT_SORT,), gamma.OUTPUT_SORT)
    engine = interfaces.engine([])
    inherited = engine._rules['forcing-covariance']
    assert inherited.contract_id == 'T344-inherited4D-chart-boundary-v1'
    forcing = rejected('inherited unbound forcing chart',
                       lambda: inherited.fn([{'mode': 'chart-isometry'}]),
                       'no actual4D Abel chart binding')
    engine._verify()

    hostile = []
    with TemporaryDirectory(prefix='poly-t352-runtime-audit-') as temporary:
        temporary_root = Path(temporary).resolve()
        isolated = temporary_root/'checkout'
        isolated.mkdir()
        # Relative ../mirror pins are recreated inside the disposable tree.
        # No mutation is ever written through a symlink to repository/mirror.
        for row in manifest['pins']:
            target = isolated/row['path']
            assert target.resolve().is_relative_to(temporary_root), row['path']
            target.parent.mkdir(parents=True, exist_ok=True)
            target.symlink_to((ROOT/row['path']).resolve())
        isolated_manifest = isolated/service.DEPENDENCY_PATH
        assert not isolated_manifest.exists()
        isolated_manifest.write_bytes(manifest_bytes)
        isolated_service = isolated/'apoly/theory352_services.py'
        assert not isolated_service.exists()
        isolated_service.write_text(source)
        with patch.object(runtime, 'ROOT', isolated), patch.object(service, 'ROOT', isolated):
            service.verify()
            isolated_manifest.write_bytes(manifest_bytes+b'\n')
            hostile.append(rejected('changed manifest bytes', service.verify, 'changed reviewed manifest'))
            isolated_manifest.write_bytes(manifest_bytes)
            native = isolated/'apoly/theory352_gamma.py'
            native.unlink()
            native.write_bytes((ROOT/'apoly/theory352_gamma.py').read_bytes()+b'\n# isolated tamper\n')
            hostile.append(rejected('changed pinned native source', service.verify, 'changed reviewed source'))
            native.unlink()
            native.symlink_to(ROOT/'apoly/theory352_gamma.py')
            isolated_service.write_text(source+'\n'+active+'\n')
            hostile.append(rejected('extra activation assignment', service.verify, 'sole reviewed activation'))
            isolated_service.write_text(source+'\n# isolated service change\n')
            hostile.append(rejected('changed normalized service', service.verify, 'service changed beyond'))
            isolated_service.write_text(source)
            hostile.append(rejected('unactivated boundary',
                lambda: runtime.verify_manifest(service.DEPENDENCY_PATH, 'PENDING'), 'unreviewed dependency'))
            service.verify()

    # These disposable return values probe only output-envelope guards. They
    # cannot become source-backed constructions or mathematical evidence.
    fake = dict(accepted=True, automatic_promotions=0,
                analysis=dict(result=dict(output_sort='SourceMetadata')))
    with patch.object(service, 'invoke', return_value=fake):
        hostile.append(rejected('source metadata output cast',
            lambda: service.gamma(gamma.fixture()), 'actual receiver output'))
    fake['analysis']['result']['output_sort'] = gamma.OUTPUT_SORT
    for flag in (True, False):
        fake['automatic_promotions'] = flag
        with patch.object(service, 'invoke', return_value=fake):
            hostile.append(rejected('Boolean promotion flag '+str(flag),
                lambda: service.gamma(gamma.fixture()), 'automatic promotions forbidden'))
    fake['automatic_promotions'] = 0
    fake['accepted'] = 1
    with patch.object(service, 'invoke', return_value=fake):
        hostile.append(rejected('integer accepted flag cast',
            lambda: service.gamma(gamma.fixture()), 'receiver-local analysis required'))
    for family, module in (('geometry', geometry), ('gamma', gamma)):
        packet = module.fixture()
        packet['automatic_promotions'] = True
        hostile.append(rejected(family+' Boolean native promotion flag',
            lambda family=family, packet=packet: getattr(service, family)(packet),
            'changed fields' if family=='geometry' else 'authority guard'))
    packet = gamma.fixture()
    packet['parameter'] = 1.0
    hostile.append(rejected('float literal native parameter',
        lambda: service.gamma(packet), 'JSON literals only'))

    # Independent final rehash, beyond calling the shared verifier, proves
    # the isolated controls did not change any frozen repository/mirror pin.
    verify_pins(manifest['pins'])
    verify_pins(mathematical['pins'])
    assert digest(math_path) == MATH_SHA
    assert digest(activation_path) == activation_digest
    service.verify()
    return dict(schema='Theory352ChangedRuntimeAudit-v1', status='PASS', decision='PASS',
        automatic_promotions=0, mathematical_replay=False, benchmark_replay=False,
        constructor_census_replayed=False, large_six_filler_replayed=False,
        actual_native_modes_declared=len(geometry.MODES)+len(gamma.MODES),
        actual_service_calls=calls, literal_input_sorts=[geometry.INPUT_SORT, gamma.INPUT_SORT],
        pins_rehashed=PIN_COUNT, mathematical_review_pins_rehashed=len(mathematical['pins']),
        manifest_sha256=MANIFEST_SHA, mathematical_review_sha256=MATH_SHA,
        normalized_service_sha256=normalized, sole_activation_verified=True,
        inherited_forcing_guard=forcing, isolated_hostile_guards=hostile,
        repository_and_mirror_pins_unchanged_after_tampering=True,
        elapsed_seconds=round(monotonic()-started, 3),
        authority_boundary='advisory changed-runtime integrity and literal service audit; root promotion only; no new mathematical or benchmark authority',
        producer_sha256=digest(Path(__file__)),
        pins=[dict(path=path,sha256=digest(ROOT/path)) for path in (
            'theory352-runtime-activation.json', service.DEPENDENCY_PATH,
            'apoly/theory352_services.py','apoly/theory352_interfaces.py',
            'theory352-independent-review.json','campaign-code/theory352/runtime-audit.py',
            'theory352-runtime-review.md')])


def main():
    parser = ArgumentParser()
    parser.add_argument('--output')
    arguments = parser.parse_args()
    rendered = json.dumps(audit(), indent=2, sort_keys=True)+'\n'
    if arguments.output:
        with Path(arguments.output).open('x') as target:
            target.write(rendered)
    else:
        print(rendered, end='')


if __name__ == '__main__':
    main()
