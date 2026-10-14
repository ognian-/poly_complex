"""Independent coverage/reference audit; does not rerun unchanged mathematics."""
from pathlib import Path
import gzip, hashlib, json, subprocess

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
ORDINALS = [8,9,10,11,12,13,14,26,27,30,34,35,41,45,49,52,59,62,64,65,70,71,74,84,85]
objects = {}
digests = {}
pins = set()
pointers = set()

def read(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    if path not in objects:
        raw = path.read_bytes()
        objects[path] = json.loads(gzip.decompress(raw) if path.suffix == '.gz' else raw)
    return objects[path]

def resolve(ref):
    obj = read(ref['manifest']['path'])
    for part in ref['json_pointer'].split('/')[1:]:
        part = part.replace('~1', '/').replace('~0', '~')
        obj = obj[int(part)] if isinstance(obj, list) else obj[part]
    return obj

def walk(obj):
    if isinstance(obj, dict):
        if all(k in obj for k in ['path', 'sha256']):
            path = Path(obj['path'])
            if not path.is_absolute():
                path = ROOT / path
            if path not in digests:
                raw = path.read_bytes()
                digests[path] = (hashlib.sha256(raw).hexdigest(), len(raw))
            assert digests[path][0] == obj['sha256'], ('stale digest', str(path))
            if 'bytes' in obj:
                assert digests[path][1] == obj['bytes'], ('stale size', str(path))
            pins.add(str(path))
        if 'json_pointer' in obj and 'manifest' in obj:
            resolve(obj)
            pointers.add((obj['manifest']['path'], obj['json_pointer']))
        if 'automatic_promotions' in obj:
            assert obj['automatic_promotions'] == 0
        for value in obj.values():
            walk(value)
    elif isinstance(obj, list):
        for value in obj:
            walk(value)

role = read('campaign-code/theory411/opening-continuity/analytic-portfolio-v1.json')
tests = {n: resolve(r) for n,r in zip(role['ordinal_list'], role['tests'])}
assert sorted(tests) == ORDINALS
results = read(D/'per-test-results-v1.json')['rows']
assert sorted(r['ordinal'] for r in results) == ORDINALS
assert all(not r['full_parent_closed'] and not r['authority']['native_composable'] and not r['root_adjudicated'] for r in results)
literal = read(D/'literal-results-v1.json.gz')['rows']
watched = read(D/'watched-producer-results-v1.json.gz')['rows']
expected = {r['json_pointer'] for t in tests.values() for r in t['complete_literal_binding_obligations']}
assert expected == {r['inherited_exact_binding']['json_pointer'] for r in literal+watched}
assert len(literal+watched) == len(expected) == 1443
assert all(not r['whole_binding_closed'] and r['independent_experiment_credit'] == 0 for r in literal+watched)
sources = read(D/'source-action-results-v1.json')['rows']
assert {(str(r['source_id']),r['consumer_test_ordinal']) for r in sources} == {(str(s['source_id']),n) for n,t in tests.items() for s in t['source_specific_consumer_followups']}
discoveries = read(D/'discovery-consumer-results-v1.json.gz')['rows']
expected_d = {(q['discovery_id'],n) for n,t in tests.items() for q in t['inherited_discovery_consumer_followups']} | {(q['id'],n) for n,t in tests.items() for q in t['additional_discovery_questions']}
assert expected_d == {(r['discovery_id'],r['consumer_test_ordinal']) for r in discoveries}
effort = read(D/'effort-v1.json')
assert sum(r['substantive_units'] for r in effort['rows']) == effort['denominator'] == 90
assert sum(r['paper_execution_units'] for r in effort['rows']) == effort['paper_to_execution_numerator'] == 40
assert effort['paper_to_execution_numerator'] >= effort['protected_minimum'] == 32
for name in ['elliptic-betti-output-v1.json','elliptic-gluing-output-v1.json','normalizer-positive-output-v1.json','normalizer-changed-output-v1.json','normalizer-validation-v1.json','state-correction-output-v1.json','coupled-entropy-output-v1.json','af-boundary-output-v1.json','nygaard-product-output-v1.json','thorin-orbit-output-v1.json','npt-population-output-v1.json']:
    assert read(D/name)['status'] == 'PASS', name

# These exercise the actual external command boundary, not only evaluate().
cli = []
for name in ['normalizer-hostile-a-input-v1.json','normalizer-hostile-receiver-input-v1.json']:
    run = subprocess.run(['./campaign-code/theory361/run-python.sh', str(D/'selected_normalizer_v1.py'), str(D/name)], cwd=ROOT, capture_output=True, text=True)
    result = json.loads(run.stdout)
    assert run.returncode == 2 and result['status'] == 'REJECT'
    cli.append(dict(input=name, exit_code=run.returncode, result=result))
for path in sorted(D.iterdir()):
    if path.name in ['packet-validation-v1.json','seal-v1.json']:
        continue
    if path.name.endswith('.json') or path.name.endswith('.json.gz'):
        walk(read(path))
out = dict(schema='Theory411AnalyticPacketValidation-v1', status='PASS',
           exact_ordinals=ORDINALS, counts=dict(tests=len(results), owned_literals=len(literal), watched_literals=len(watched), source_consumers=len(sources), discovery_consumers=len(discoveries)),
           unique_digest_pins_verified=len(pins), unique_json_pointers_resolved=len(pointers),
           external_cli_hostiles=cli, paper_execution_units=40, substantive_units=90,
           historical_qualifications_preserved=38, automatic_promotions=0,
           root_adjudication_required=True, native_composable=False,
           scope='Coverage, provenance and recorded execution audit. Mathematical independent review remains required.')
(D/'packet-validation-v1.json').write_text(json.dumps(out, indent=2)+'\n')
print(json.dumps(out, indent=2))
