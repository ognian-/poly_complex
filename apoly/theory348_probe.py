"""Actual current-backend executions of the seven source mechanism tests."""
from copy import deepcopy
from hashlib import sha256
import importlib
import json
from pathlib import Path
from time import monotonic
from theory348_live_search_current import AtlasObjectBoundSearch, CURRENT
from theory348_services import verify

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = (
    ('integral', 'primitive-integral-top-transfer'),
    ('metric', 'actual-cell-metric-attachment'),
    ('semantics', 'polynomial-and-whole-diagram-choices'),
    ('diffuse', 'noncentral-diffuse-Gamma-response'),
)


def examples():
    rows = []
    for family, interface in FAMILIES:
        module = importlib.import_module('theory348_'+family)
        for mode in module.MODES:
            identifier = 'input_'+family+'_'+mode
            packet = module.fixture(mode)
            inputs = [{'id': identifier, 'type': module.INPUT_SORT, 'value': packet}]
            request = {'interface': interface, 'inputs': [identifier]}
            goal = {'label': interface, 'output_type': module.OUTPUT_SORT,
                    'accepted_statuses': ['constructed', 'obstructed'],
                    'alternatives': [{'rule': interface, 'inputs': [{'object': identifier}]}]}
            prefix = ROOT/'search-examples'/('t348-'+family+'-'+mode)
            for suffix, data in (('inputs', inputs), ('request', request), ('goal', goal)):
                Path(str(prefix)+'-'+suffix+'.json').write_text(json.dumps(data, indent=2, sort_keys=True)+'\n')
            rows.append((family, mode, inputs, request, goal))
    return rows


def run():
    verify()
    rows = examples()
    live = AtlasObjectBoundSearch(given=[v for _, _, inputs, _, _ in rows for v in inputs],
                                  use_catalogue=False, config=CURRENT)
    try:
        receipt = {'schema': 'Theory348NativeProbes-v1', 'automatic_promotions': 0,
                   'rules': len(live.native._rules), 'interfaces': len(live.native._interfaces),
                   'executions': [], 'hostile_rejections': []}
        for family, mode, _, request, goal in rows:
            started = monotonic()
            envelope = live.propose(request, max_steps=2)
            assert envelope['translation']['status'] == 'bound'
            out = live.run(envelope, goal=goal, reviewer='Theory348 root',
                           evidence='receiver-local written proof, exact guards and independent review', checker_budget=1)
            receipt['executions'].append({'family': family, 'mode': mode,
                                          'envelope': envelope, 'result': out,
                                          'seconds': monotonic()-started, 'checker_budget': 1})
        for family, interface in FAMILIES:
            module = importlib.import_module('theory348_'+family)
            bad = deepcopy(module.fixture())
            if family == 'integral': bad['coefficient'] = 'F2'
            elif family == 'metric': bad['trace'] = 'normalized von Neumann trace'
            elif family == 'semantics': bad['orientation'] = 'unsigned'
            else: bad['automatic_promotions'] = 1
            try:
                live.native._rules[interface].fn([bad])
            except Exception as error:
                receipt['hostile_rejections'].append({'family': family, 'error': str(error),
                                                       'guard': 'coefficient/label/sign/branch mutation rejected'})
            else:
                raise AssertionError('activated scope guard lost: '+family)
        try:
            live.native._rules['forcing-covariance'].fn([{'mode': 'chart-isometry'}])
        except Exception as error:
            assert 'no actual4D Abel chart binding' in str(error)
            receipt['inherited_forcing_chart_rejected'] = True
        else:
            raise AssertionError('inherited chart guard lost')
        assert receipt['rules'] == 364 and receipt['interfaces'] == 376
        receipt['probe_source_sha256'] = sha256(Path(__file__).read_bytes()).hexdigest()
        return receipt
    finally:
        live.close()


if __name__ == '__main__':
    (ROOT/'theory348-native-probes.json').write_text(json.dumps(run(), sort_keys=True, indent=2)+'\n')
    print('Native348 executions and activated hostile receipts frozen')
