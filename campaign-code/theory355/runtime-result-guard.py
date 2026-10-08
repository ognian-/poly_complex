"""Frozen adjunct to the runtime audit for nested authority-flag hardening.

Execute only after root activation. Temporary patched return envelopes never
become mathematical evidence or atlas constructions.
"""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT/'apoly'))


def pin(path):
    return dict(path=path, sha256=sha256((ROOT/path).read_bytes()).hexdigest())


def audit(expected_manifest, expected_math):
    import theory355_services as service
    import theory355_entropy as entropy
    activation = json.loads((ROOT/'theory355-runtime-activation.json').read_text())
    assert activation['runtime_manifest'] == pin(service.DEPENDENCY_PATH)
    assert activation['runtime_manifest']['sha256'] == service.DEPENDENCY_SHA == expected_manifest
    assert activation['mathematical_review'] == pin('theory355-independent-review.json')
    assert activation['mathematical_review']['sha256'] == expected_math
    assert activation['activated_service'] == pin('apoly/theory355_services.py')
    service.verify()
    packet = entropy.fixture('conditional-expectation')
    base = dict(accepted=True, automatic_promotions=0,
                analysis=dict(result=dict(output_sort=entropy.OUTPUT_SORT, automatic_promotions=0)))
    controls = []
    for location in ('envelope', 'result'):
        for flag in (True, False, 1, -1, '0', None):
            fake = deepcopy(base)
            destination = fake if location == 'envelope' else fake['analysis']['result']
            destination['automatic_promotions'] = flag
            with patch.object(service, 'invoke', return_value=fake):
                try:
                    service.entropy(packet)
                except ValueError as error:
                    assert str(error) == ('automatic promotions forbidden' if location == 'envelope'
                                          else 'receiver automatic promotions forbidden')
                    controls.append(dict(location=location, value=flag, rejected=True, reason=str(error)))
                else:
                    raise AssertionError('accepted nonzero/noninteger '+location+' authority flag')
    service.verify()
    assert activation['activated_service'] == pin('apoly/theory355_services.py')
    return dict(schema='Theory355RuntimeNestedAuthorityGuard-v1', status='PASS',
                automatic_promotions=0, mathematical_replay=False, benchmark_replay=False,
                root_only_adjudication=True, controls=controls,
                pins=[pin(path) for path in ('campaign-code/theory355/runtime-result-guard.py',
                      'apoly/theory355_services.py',service.DEPENDENCY_PATH,
                      'theory355-runtime-activation.json','theory355-independent-review.json')])


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--manifest-sha256', required=True)
    parser.add_argument('--math-sha256', required=True)
    parser.add_argument('--output', default='theory355-runtime-result-guard.json')
    args = parser.parse_args()
    output = json.dumps(audit(args.manifest_sha256,args.math_sha256),indent=2,sort_keys=True)+'\n'
    with Path(args.output).open('x') as stream:
        stream.write(output)
    print('PASS nested runtime authority flags')
