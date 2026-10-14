"""Read-only postactivation probes, with incremental append-only receipts.

Version 1 completed nine service calls before a later retrieval failure. This
version checks retrieval first and retains each call receipt before proceeding.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import gzip
import json
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
D = ROOT / 'campaign-code/theory410/runtime'


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(data), sha256=sha256(data).hexdigest())


def save(path, data):
    if path.exists():
        assert path.read_bytes() == data, 'Append-only receipt differs: ' + str(path)
    else:
        path.write_bytes(data)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', required=True)
    parser.add_argument('--output-dir', required=True)
    args = parser.parse_args()
    out = ROOT / args.output_dir
    out.mkdir(exist_ok=True, parents=True)
    cfgpin = pin(args.config)
    configuration = json.loads((ROOT / args.config).read_bytes())
    registry = json.loads((ROOT / configuration['checked_source_services']['manifest']['path']).read_bytes())
    oldconfig = json.loads((ROOT / 'theory409-search-current-v1.json').read_bytes())
    old = json.loads((ROOT / oldconfig['checked_source_services']['manifest']['path']).read_bytes())
    assert registry['services'][:241] == old['services'] and len(registry['services']) == 244

    def configuration_unchanged():
        assert pin(args.config) == cfgpin
        assert (ROOT / 'search-current.json').read_bytes() == (ROOT / args.config).read_bytes()

    def invoke(name, command, expected=0, timeout=60, **metadata):
        configuration_unchanged()
        receipt_path = out / (name + '-receipt-v1.json')
        if receipt_path.exists():
            receipt = json.loads(receipt_path.read_bytes())
            assert receipt['command'] == command and receipt['configuration'] == cfgpin
            assert receipt['exit_code'] == expected
            assert pin(receipt['output']['path']) == receipt['output']
            assert pin(receipt['stderr']['path']) == receipt['stderr']
            result = json.loads(gzip.decompress((ROOT / receipt['output']['path']).read_bytes()))
            return receipt, result
        start = time.monotonic()
        process = subprocess.run(command, cwd=ROOT, capture_output=True, timeout=timeout)
        stdout, stderr = out / (name + '.json.gz'), out / (name + '-stderr.txt.gz')
        save(stdout, gzip.compress(process.stdout, mtime=0))
        save(stderr, gzip.compress(process.stderr, mtime=0))
        receipt = dict(command=command, configuration=cfgpin, exit_code=process.returncode,
                       output=pin(stdout), stderr=pin(stderr),
                       wall_seconds=time.monotonic() - start, **metadata)
        save(receipt_path, (json.dumps(receipt, indent=2, sort_keys=True) + '\n').encode())
        print(name + ': exit ' + str(process.returncode), flush=True)
        assert process.returncode == expected, process.stderr.decode(errors='replace')
        configuration_unchanged()
        return receipt, json.loads(process.stdout)

    rows = []
    for name, command in [
        ('runtime-current-address', ['./campaign-code/theory361/run-python.sh',
            'apoly/current_atlas_search_389.py', '--config', args.config, 'query',
            't410-discussion-source-execution-and-retrieval', '--reviewed-only', '--limit', '1']),
        ('service-list', ['python3', '-B', 'apoly/checked_source_service_qualified.py',
                         '--config', args.config, 'list', '--query', 't410'])
    ]:
        receipt, result = invoke(name, command, timeout=120)
        rows.append(receipt)
    contracts = json.loads((D / 'candidate-service-contract-proposals-v3.json').read_bytes())['services']
    for family, contract in zip(['chow', 'density', 'uniform'], contracts):
        actual = next(service for service in registry['services'] if service['id'] == contract['id'])
        assert all(actual[key] == value for key, value in contract.items())
        for kind in ['positive', 'changed', 'hostile']:
            command = ['python3', '-B', 'apoly/checked_source_service_qualified.py']
            if kind != 'positive':
                command += ['--config', args.config]
            command += ['execute', contract['id'], '--input',
                        str((D / 'inputs' / (family + '-' + kind + '.json')).relative_to(ROOT))]
            expected = 2 if kind == 'hostile' else 0
            receipt, result = invoke(family + '-' + kind, command, expected,
                                     contract['timeout_seconds'] + 60, family=family, kind=kind)
            status = 'guard-rejected' if expected else 'checked'
            assert result['status'] == status and result['automatic_promotions'] == 0
            assert result['configuration']['sha256'] == cfgpin['sha256']
            assert result['service'] == contract['id']
            assert result['native_source_port'] is False and result['atlas_mutated'] is False
            rows.append(dict(receipt, status=status))
    configuration_unchanged()
    result = dict(schema='Theory410PublicRuntimeValidation-v1', status='PASS',
                  automatic_promotions=0, configuration=cfgpin,
                  existing241_services_preserved=True, public_invocations=rows,
                  source_of_request_contracts=pin(D / 'candidate-service-contract-proposals-v3.json'),
                  implementation=pin(__file__), native_ports=0,
                  prior_failed_activation_evidence=pin('campaign-code/theory410/review-publication/initial-activation-pin-failure-v1.json'),
                  repetition_reason='The current configuration changed after a verified backend pin failure; these calls bind the repaired configuration.')
    save(out / 'review-v1.json', (json.dumps(result, indent=2, sort_keys=True) + '\n').encode())
    print('PASS 9 public service probes and 2 search recipes')


if __name__ == '__main__':
    main()
