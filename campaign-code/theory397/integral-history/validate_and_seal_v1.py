from pathlib import Path
from fractions import Fraction
import ast, gzip, hashlib, json

D = Path(__file__).parent
def read(p):
    return json.load(gzip.open(p, 'rt') if str(p).endswith('.gz') else open(p))
def pin(p):
    p = Path(p)
    b = p.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
def write(name, value):
    (D/name).write_text(json.dumps(value, indent=2, sort_keys=True)+'\n')

a = read('campaign-code/theory397/root/assignment-integral-history-v1.json')
t = read(D/'per-test-results-v1.json')['tests']
b = read(D/'complete-binding-handoff-v1.json.gz')['rows']
f = read(D/'facet-producer-guard-passes-v1.json')['profiles']
s = read(D/'literal-source-coverage-v1.json')['source_actions']
u = read(D/'supplemental-source-coverage-v1.json')['sources']
assert len(t) == 24 and {x['ordinal'] for x in t} == {x['ordinal'] for x in a['tests']}
assert len(b) == 750 and sorted((x['commitment_id'],x['facet_id']) for x in b) == sorted(map(tuple,a['binding_pairs']))
assert len(f) == 259 and len({x['facet_id'] for x in f}) == 259
assert len(s) == 22 and len(u) == 3
assert {x['id'] for x in u} == set(a['supplemental_source_ids'])
for x in t:
    assert x['evidence'] and x['guards'] and x['remaining_operand'] and x['next_exact_test']
    assert x['root_adopted'] is False and x['original_parent_closed'] is False
for x in b:
    assert x['original_predicate_satisfied'] is False and x['original_parent_closed'] is False
    assert x['literal_completion_test'] and x['new_substantive_producer_argument'] and x['receiver_specific_guards']
    assert x['evidence'] and x['automatic_promotions'] == 0
assert read(D/'advisory-packet-v1.json')['literal_whole_binding_closures_claimed'] == 0
e = read(D/'effort-accounting-v1.json')
assert e['substantive_work_units'] == 66 and e['paper_to_execution_units'] == 24
assert e['paper_to_execution_units'] >= 20 and 4*e['paper_to_execution_units'] >= e['substantive_work_units']

# Check every structured content pin, including inherited provenance, once.
pins = {}
json_count = 0
def walk(x):
    if isinstance(x, dict):
        if isinstance(x.get('path'), str) and isinstance(x.get('sha256'), str) and len(x['sha256']) == 64:
            key = (x['path'], x['sha256'])
            if key not in pins:
                p = Path(x['path'])
                assert p.exists(), ('missing pinned file', str(p))
                actual = pin(p)
                assert actual['sha256'] == x['sha256'], ('changed pin', str(p))
                if 'bytes' in x:
                    assert actual['bytes'] == x['bytes']
                pins[key] = actual
        if 'automatic_promotions' in x:
            assert x['automatic_promotions'] == 0
        for v in x.values():
            walk(v)
    elif isinstance(x, list):
        for v in x:
            walk(v)
for p in D.iterdir():
    if p.name in ('validation-v1.json', 'sealed-advisory-packet-v1.json'):
        continue
    if p.name.endswith(('.json', '.json.gz')):
        walk(read(p)); json_count += 1
for p in D.glob('*.py'):
    ast.parse(p.read_text(), filename=str(p))

assert read(D/'original-full-signed-powers-v1.json.gz')['all_signed_cell_boundary_checks'] == 77760
assert read(D/'signed-degree8-v1.json')['next_relation_rank'] == 112
assert read(D/'negative-mixed-original-marks-v1.json.gz')['nonzero_original_pair_coefficients'] == 67288
assert len(read(D/'two-independent-selectors-v1.json.gz')['rows']) == 2916
assert read(D/'s-integer-kernel-module-v1.json')['H2_rank'] == 9
assert read(D/'s-integer-full-fox-v1.json')['full_Fox_rows'] == 31
q = read(D/'quotient-boundary-decks-v1.json.gz')
assert q['paired_faces'] == 964 and q['local_coordinate_transport_checks'] == 6970
assert q['pair_triple_fourfold_checks'] == [28678,49072,58296]
w = read(D/'work2-next-wall-v1.json')
assert w['global_interval'][0] == '1367'
assert Fraction(w['global_interval'][1]) < Fraction(w['next_primal_boundary'])
assert len(w['all80_energy_gaps']) == 80 and len(w['all162_exclusions']) == 162
assert read(D/'central-separator-conditional-v1.json')['disjoint_slice_lower_bound'] == 3018752

validation = dict(schema='Theory397IntegralValidation-v1', status='passed',
    coverage=dict(tests=24, bindings=750, facets=259, literal_sources=22, supplements=3),
    parsed_json_artifacts=json_count, verified_unique_content_pins=len(pins),
    parsed_python_sources=len(list(D.glob('*.py'))), key_exact_receipt_assertions='passed',
    checked_authority_boundary='Advisory only, automatic promotions zero, no literal whole-binding or broader-parent closure.',
    substantive_units=66, protected_paper_execution_units=24,
    limitation='Packaging and consistency validation supplements existing constructor assertions and written proofs; it is not a replay or formal verification of those proofs.',
    automatic_promotions=0)
write('validation-v1.json', validation)
packet = read(D/'advisory-packet-v1.json')
packet['schema'] = 'Theory397IntegralSealedAdvisory-v1'
packet['validation'] = pin(D/'validation-v1.json')
packet['replay'] = pin(D/'REPLAY.md')
packet['files'] = [pin(p) for p in sorted(D.iterdir()) if p.is_file() and p.name != 'sealed-advisory-packet-v1.json']
packet['seal_scope'] = 'Exact bytes of every lane file listed; this seal is advisory and grants no atlas authority.'
write('sealed-advisory-packet-v1.json', packet)
print('Sealed:', validation['coverage'], 'pins:',len(pins),'files:',len(packet['files']))
