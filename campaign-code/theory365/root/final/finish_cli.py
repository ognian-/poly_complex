"""Conserve successful prefix and append actual corrected CLI executions; no replay."""
from pathlib import Path
from hashlib import sha256
import json

R = Path(__file__).resolve().parents[4]
OUT = R / 'campaign-code/theory365/root/cli'
def pin(p):
    b = (R / p).read_bytes()
    return dict(path=p, sha256=sha256(b).hexdigest(), bytes=len(b))
def read(p): return json.loads((R / p).read_text())
rows = []
for i in range(11):
    name = f'campaign-code/theory365/root/cli/{i}.json' if i < 7 else f'campaign-code/theory365/root/cli/continuation-v2/{i}.json'
    raw = read(name)
    assert raw['exit_code'] == 0
    value = json.loads(raw['stdout'])
    assert value['automatic_promotions'] == 0 and value['atlas_mutated'] is False
    config = 'theory365-search-current-v2.json' if i < 7 else 'theory365-search-current-v3.json'
    assert value['configuration']['sha256'] == pin(config)['sha256']
    if i != 10: assert value['backend'] == 'theory365_live_search_current'
    if i >= 7:
        accepted = read(f'campaign-code/theory365/root/cli/continuation-v2/{i}.receipt.json')
        assert accepted['status'] == 'PASS' and accepted['raw'] == pin(name)
    if i in (4, 5): assert len(value['result']['matches']) == 1
    if i in (7, 8, 9): assert value['result']['result']['status'] == 'constructed' and value['result']['result']['checker_calls'] == 1
    rows.append(dict(arguments=raw['arguments'], exit_code=0, raw=pin(name), frozen_configuration=pin(config), automatic_promotions=0))
old = read('theory365-search-current-v2.json'); new = read('theory365-search-current-v3.json')
for k in ('backend', 'data', 'runtime_revision', 'explicit_literal_arithmetic_ports'): assert old[k] == new[k]
failure = read('campaign-code/theory365/root/cli/7.json')
assert failure['exit_code'] != 0 and 'question and independently requested goal differ' in failure['stderr']
target = OUT / 'receipt-v2.json'
assert not target.exists()
target.write_text(json.dumps(dict(status='PASS', actual_documented_recipes=11, actual_recipe_calls=12, rows=rows,
    configuration=pin('theory365-search-current-v3.json'), manual=pin('theory365-search-manual-v3.md'),
    entrypoint=pin('apoly/theory365_search.py'), operator_qualification=pin('theory365-operator-examples-qualification-v1.json'),
    preserved_prior_goal_shape_rejection=pin('campaign-code/theory365/root/cli/7.json'),
    successful_prefix_replayed=False, semantic_backend_data_service_and_arithmetic_unchanged=True,
    corrected_examples_positive_status_required='constructed', substituted_dispatch=False,
    automatic_promotions=0), indent=2, sort_keys=True) + '\n')
print('PASS all eleven actual documented CLI recipes; successful prefix reused, failed goal shape preserved')
