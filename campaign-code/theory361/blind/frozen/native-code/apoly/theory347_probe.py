"""Actual current-backend executions of the seven source mechanism tests."""
from copy import deepcopy
from hashlib import sha256
import importlib
import json
from pathlib import Path
from time import monotonic
from theory347_live_search_current import AtlasObjectBoundSearch, CURRENT
from theory347_services import verify

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = (
    ('primary', 'integral-exterior-chosen-projectors'),
    ('hodge', 'rational-cm-surface-switch'),
    ('actions', 'moment-and-twisted-lattice-correspondence'),
    ('specialization', 'finite-thickened-divisor-specialization'),
)


def examples():
    rows = []
    for family, interface in FAMILIES:
        module = importlib.import_module('theory347_'+family)
        for mode in module.MODES:
            identifier = 'input_'+family+'_'+mode
            packet = module.fixture(mode)
            inputs = [{'id': identifier, 'type': module.INPUT_SORT, 'value': packet}]
            request = {'interface': interface, 'inputs': [identifier]}
            goal = {'label': interface, 'output_type': module.OUTPUT_SORT,
                    'accepted_statuses': ['constructed', 'obstructed'],
                    'alternatives': [{'rule': interface, 'inputs': [{'object': identifier}]}]}
            prefix = ROOT/'search-examples'/('t347-'+family+'-'+mode)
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
        receipt = {'schema': 'Theory347NativeProbes-v1', 'automatic_promotions': 0,
                   'rules': len(live.native._rules), 'interfaces': len(live.native._interfaces),
                   'executions': [], 'hostile_rejections': []}
        for family, mode, _, request, goal in rows:
            started = monotonic()
            envelope = live.propose(request, max_steps=2)
            assert envelope['translation']['status'] == 'bound'
            out = live.run(envelope, goal=goal, reviewer='Theory347 root',
                           evidence='receiver-local written proof, exact guards and independent review', checker_budget=1)
            receipt['executions'].append({'family': family, 'mode': mode,
                                          'envelope': envelope, 'result': out,
                                          'seconds': monotonic()-started, 'checker_budget': 1})
        for family, interface in FAMILIES:
            module = importlib.import_module('theory347_'+family)
            bad = deepcopy(module.fixture())
            if family == 'primary': bad['coefficient'] = 'Z'
            elif family == 'hodge': bad['labels'] = ['1', 'c', '1', 'c']
            elif family == 'actions': bad['moment'] = 'plus-height'
            else: bad['specialization'] = 'xi1=xi2=p'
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
        assert receipt['rules'] == 360 and receipt['interfaces'] == 372
        receipt['probe_source_sha256'] = sha256(Path(__file__).read_bytes()).hexdigest()
        return receipt
    finally:
        live.close()


if __name__ == '__main__':
    (ROOT/'theory347-native-probes.json').write_text(json.dumps(run(), sort_keys=True, indent=2)+'\n')
    print('Native347 executions and activated hostile receipts frozen')
