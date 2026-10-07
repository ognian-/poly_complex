"""Execute explicitly supplied ports against a campaign's actual current backend.

No atlas mutation or promotion occurs. Refuse to overwrite frozen receipts or
examples with different bytes. Call only for a new, activated campaign.
"""
import argparse
from hashlib import sha256
import importlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))


def freeze(path, data):
    raw = (json.dumps(data, indent=2, sort_keys=True) + '\n').encode()
    target = ROOT / path
    if target.exists() and target.read_bytes() != raw:
        raise ValueError('refuse changed frozen output ' + path)
    target.write_bytes(raw)


def probe(n, ports):
    backend = importlib.import_module(f'theory{n}_live_search_current')
    service = importlib.import_module(f'theory{n}_services')
    service.verify()
    rows = []
    for family, interface in ports:
        module = importlib.import_module(f'theory{n}_' + family)
        for mode in module.MODES:
            identifier = 'input_' + family + '_' + mode
            inputs = [{'id': identifier, 'type': module.INPUT_SORT,
                       'value': module.fixture(mode)}]
            request = {'interface': interface, 'inputs': [identifier]}
            goal = {'label': interface, 'output_type': module.OUTPUT_SORT,
                    'accepted_statuses': ['constructed', 'obstructed'],
                    'alternatives': [{'rule': interface,
                                      'inputs': [{'object': identifier}]}]}
            prefix = f'search-examples/t{n}-{family}-{mode}'
            for suffix, value in (('inputs', inputs), ('request', request), ('goal', goal)):
                freeze(prefix + '-' + suffix + '.json', value)
            rows.append((family, mode, inputs, request, goal))
    live = backend.AtlasObjectBoundSearch(
        given=[v for _, _, inputs, _, _ in rows for v in inputs],
        use_catalogue=False, config=backend.CURRENT)
    try:
        receipt = {'schema': f'Theory{n}NativeProbes-v1', 'automatic_promotions': 0,
                   'rules': len(live.native._rules), 'interfaces': len(live.native._interfaces),
                   'executions': [], 'producer': {'path': str(Path(__file__).relative_to(ROOT)),
                       'sha256': sha256(Path(__file__).read_bytes()).hexdigest()}}
        for family, mode, _, request, goal in rows:
            envelope = live.propose(request, max_steps=2)
            assert envelope['translation']['status'] == 'bound'
            result = live.run(envelope, goal=goal, reviewer=f'Theory{n} root',
                evidence='receiver-local proof, exact guards and independent review', checker_budget=1)
            assert result['status'] in ('constructed', 'obstructed'), result
            receipt['executions'].append({'family': family, 'mode': mode,
                'envelope': envelope, 'result': result, 'checker_budget': 1})
        try:
            live.native._rules['forcing-covariance'].fn([{'mode': 'chart-isometry'}])
        except Exception as error:
            assert 'no actual4D Abel chart binding' in str(error)
            receipt['inherited_forcing_chart_rejected'] = True
        else:
            raise AssertionError('inherited forcing chart guard lost')
        freeze(f'theory{n}-native-probes.json', receipt)
        print(f'PASS {len(rows)} actual current-backend modes; '
              f'{receipt["rules"]} rules/{receipt["interfaces"]} interfaces')
    finally:
        live.close()


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('theory', type=int)
    p.add_argument('ports', help='explicit JSON pairs [family, interface]')
    a = p.parse_args()
    probe(a.theory, json.loads(a.ports))
