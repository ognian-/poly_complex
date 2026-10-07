"""Changed-runtime-only audit; isolated tampering never edits repository pins."""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'apoly'))
import autonomous_runtime as runtime
import theory350_services as service
import theory350_period as period
import theory350_geometry as geometry


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def rejected(label, action, expected_fragment):
    try:
        action()
    except ValueError as error:
        assert expected_fragment in str(error), (label, str(error))
        return {'case': label, 'rejected': True, 'reason': str(error)}
    raise AssertionError('guard failed to reject '+label)


def audit():
    activation = json.loads((ROOT/'theory350-runtime-activation.json').read_text())
    manifest_path = ROOT/service.DEPENDENCY_PATH
    manifest_bytes = manifest_path.read_bytes()
    manifest = json.loads(manifest_bytes)
    service_path = ROOT/'apoly/theory350_services.py'
    source = service_path.read_text()
    active = "DEPENDENCY_SHA = '"+service.DEPENDENCY_SHA+"'"
    assert source.count(active) == 1
    assert sha256(manifest_bytes).hexdigest() == service.DEPENDENCY_SHA
    assert activation['runtime_manifest']['sha256'] == service.DEPENDENCY_SHA
    assert digest(service_path) == activation['activated_service']['sha256']
    draft_digest = sha256(source.replace(active, "DEPENDENCY_SHA = 'PENDING'", 1).encode()).hexdigest()
    assert draft_digest == manifest['reviewed_unactivated_service']['sha256']
    assert draft_digest == activation['reviewed_unactivated_service']['sha256']
    assert digest(ROOT/'theory350-independent-review.json') == activation['mathematical_review']['sha256']
    service.verify()
    assert len(manifest['pins']) == activation['pins_rehashed'] == 1477
    calls = []
    for family, module, mode in (('period', period, period.MODES[0]),
                                 ('geometry', geometry, 'composition-coherence')):
        packet = json.loads(json.dumps(module.fixture(mode)))
        output = getattr(service, family)(packet)
        result = output['analysis']['result']
        assert output['accepted'] is True and type(output['automatic_promotions']) is int
        assert output['automatic_promotions'] == 0
        assert result['output_sort'] == module.OUTPUT_SORT and result['mode'] == mode
        assert type(result['construction']) is dict
        assert output['analysis']['input'] == packet
        assert json.loads(json.dumps(output)) == output
        calls.append({'family': family, 'mode': mode, 'output_sort': module.OUTPUT_SORT,
                      'actual_activated_service': True, 'native_json_roundtrip': True})

    hostile = []
    with TemporaryDirectory(prefix='poly-t350-runtime-review-') as temporary:
        temporary_root = Path(temporary).resolve()
        isolated = temporary_root/'checkout'
        isolated.mkdir()
        # Symlinks expose unmodified pins read-only; each changed test unlinks
        # its isolated symlink before writing a disposable replacement.
        for row in manifest['pins']:
            target = isolated/row['path']
            assert target.resolve().is_relative_to(temporary_root)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.symlink_to((ROOT/row['path']).resolve())
        isolated_manifest = isolated/service.DEPENDENCY_PATH
        assert not isolated_manifest.exists()
        isolated_manifest.write_bytes(manifest_bytes)
        isolated_service = isolated/'apoly/theory350_services.py'
        assert not isolated_service.exists()
        isolated_service.write_text(source)
        with patch.object(runtime, 'ROOT', isolated), patch.object(service, 'ROOT', isolated):
            service.verify()
            isolated_manifest.write_bytes(manifest_bytes+b'\n')
            hostile.append(rejected('changed manifest bytes', service.verify, 'changed reviewed manifest'))
            isolated_manifest.write_bytes(manifest_bytes)
            native = isolated/'apoly/theory350_period.py'
            native.unlink()
            native.write_bytes((ROOT/'apoly/theory350_period.py').read_bytes()+b'\n# disposable tamper\n')
            hostile.append(rejected('changed pinned native source', service.verify, 'changed reviewed source'))
            native.unlink()
            native.symlink_to(ROOT/'apoly/theory350_period.py')
            isolated_service.write_text(source+'\n'+active+'\n')
            hostile.append(rejected('extra activation assignment', service.verify, 'sole reviewed activation'))
            isolated_service.write_text(source+'\n# disposable service change\n')
            hostile.append(rejected('changed normalized service', service.verify, 'service changed beyond'))
            isolated_service.write_text(source)
            hostile.append(rejected('unactivated boundary',
                lambda: runtime.verify_manifest(service.DEPENDENCY_PATH, 'PENDING'), 'unreviewed dependency'))
            service.verify()
    # Mocking this call tests only service output-envelope guards. It neither
    # promotes an invented construction nor changes the pinned receiver code.
    fake = {'accepted': True, 'automatic_promotions': 0,
            'analysis': {'result': {'output_sort': 'SourceMetadata'}}}
    with patch.object(service, 'invoke', return_value=fake):
        hostile.append(rejected('wrong receiver output sort',
            lambda: service.period(period.fixture()), 'actual receiver output'))
    fake['analysis']['result']['output_sort'] = period.OUTPUT_SORT
    fake['automatic_promotions'] = True
    with patch.object(service, 'invoke', return_value=fake):
        hostile.append(rejected('Boolean promotion flag',
            lambda: service.period(period.fixture()), 'automatic promotions forbidden'))

    baseline = json.loads((ROOT/'theory350-baseline.json').read_text())['commit']
    clients = json.loads((ROOT/'benchmark-clients/manifest-v31.json').read_text())
    gate_count = 0
    for row in clients['clients']:
        historical = subprocess.check_output(['git', 'show', baseline+':'+row['path']], cwd=ROOT)
        assert historical == (ROOT/row['path']).read_bytes()
        gate_count += len(json.loads(historical)['hard_obligations'])
    assert len(clients['clients']) == 4 and gate_count == 15 and clients['hard_discharge_count'] == 0
    # Rehash after every isolated test to demonstrate that no pinned file was
    # accidentally overwritten through a symlink.
    service.verify()
    return {'schema': 'Theory350ChangedRuntimeAudit-v1', 'decision': 'PASS',
            'automatic_promotions': 0, 'mathematical_replay': False,
            'actual_native_modes': len(period.MODES)+len(geometry.MODES),
            'literal_input_sorts': [period.INPUT_SORT, geometry.INPUT_SORT],
            'actual_service_calls': calls, 'pins_rehashed': 1477,
            'manifest_sha256': service.DEPENDENCY_SHA, 'normalized_service_sha256': draft_digest,
            'isolated_hostile_guards': hostile, 'repository_pins_unchanged_after_tampering': True,
            'benchmark_receipt': {'clients': 4, 'hard_gates': 15, 'hard_discharge_count': 0,
                                  'client_bytes_equal_pinned_baseline': True},
            'authority_boundary': 'typed proposals and exact receiver-local construction checks; no automatic promotion, kernel proof or global benchmark discharge',
            'producer_sha256': digest(Path(__file__)),
            'pins': [{'path': path, 'sha256': digest(ROOT/path)} for path in
                ('theory350-runtime-activation.json', service.DEPENDENCY_PATH,
                 'apoly/theory350_services.py', 'apoly/theory350_interfaces.py',
                 'theory350-independent-review.json', 'campaign-code/theory350/runtime-audit.py')]}


def main():
    parser = ArgumentParser()
    parser.add_argument('--output')
    arguments = parser.parse_args()
    rendered = json.dumps(audit(), indent=2, sort_keys=True)+'\n'
    if arguments.output:
        target = Path(arguments.output)
        if target.exists():
            raise SystemExit('refusing to overwrite frozen runtime audit')
        target.write_text(rendered)
    else:
        print(rendered, end='')


if __name__ == '__main__':
    main()
