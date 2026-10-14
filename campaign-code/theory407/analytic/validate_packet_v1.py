"""Read-only coverage, pin and syntax validation of the analytic advisory packet."""
from pathlib import Path
import gzip, hashlib, json

D = Path(__file__).resolve().parent
ROOT = D.parents[2]

def read(p):
    p = Path(p)
    p = p if p.is_absolute() else ROOT / p
    b = p.read_bytes()
    return json.loads(gzip.decompress(b) if p.suffix == '.gz' else b)

def check():
    opening = read('campaign-code/theory407/opening-inventory/analytic-portfolio-v1.json')
    tests = read(D / 'per-test-results-v1.json')['rows']
    literals = read(D / 'literal-results-v1.json.gz')['rows']
    sources = read(D / 'source-action-results-v1.json')['rows']
    discoveries = read(D / 'discovery-consumer-results-v1.json.gz')['rows']
    assert sorted(r['ordinal'] for r in tests) == sorted(opening['test_ordinals'])
    assert sorted(r['current_array_index'] for r in literals) == sorted(opening['owned_literal_binding_row_indices'])
    assert sorted(r['source_consumer_row_index'] for r in sources) == sorted(opening['source_consumer_row_indices'])
    assert sorted([r['discovery_question_index'],r['consumer_test_ordinal']] for r in discoveries) == sorted(opening['discovery_question_index_and_consumer_ordinal'])
    assert all(not r['full_parent_closed'] and not r['native_ports'] for r in tests)
    assert all(not r['literal_closed'] and not r['whole_binding_closed'] for r in literals)
    assert all(not r['original_source_predicate_closed'] for r in sources)
    assert all(not r['original_question_closed'] for r in discoveries)
    assert all(r['automatic_promotions'] == 0 for r in tests + literals + sources + discoveries)
    assert all(r['original_question'] and r['original_completion_test'] and r['new_receiver_local_attempts'] for r in literals)
    assert all(r['source_hypothesis_probe'] and r['exact_source_next_application'] for r in sources)
    assert all(r['exact_consumer_question'] and r['new_question_specific_mechanism_passes'] for r in discoveries)
    pins = {}
    def visit(x):
        if isinstance(x, dict):
            if 'path' in x and 'sha256' in x:
                p = Path(x['path']); p = p if p.is_absolute() else ROOT / p
                key = (str(p), x['sha256'])
                if key not in pins:
                    b = p.read_bytes()
                    assert hashlib.sha256(b).hexdigest() == x['sha256'], str(p)
                    if 'bytes' in x:
                        assert len(b) == x['bytes'], str(p)
                    pins[key] = True
            for v in x.values(): visit(v)
        elif isinstance(x,list):
            for v in x: visit(v)
    for p in D.iterdir():
        if p.name.endswith(('.json','.json.gz')) and p.name not in {'validation-v1.json','seal-v1.json'}:
            visit(read(p))
    for p in D.glob('*.py'):
        compile(p.read_text(), str(p), 'exec')
    for source in read(D / 'source-pins-v1.json'):
        lines = (ROOT / source['path']).read_text().splitlines()
        lo, hi = source['lines']
        numbered = [f'{i}: {lines[i-1]}' for i in range(lo,hi+1)]
        assert (ROOT / source['window']).read_text().splitlines() == numbered
    effort = read(D / 'effort-v1.json')
    assert effort['paper_to_execution_fraction'] >= 1/3
    assert read(D / 'service-tests-v1.json')['status'] == 'PASS'
    return {'schema':'Theory407AnalyticValidation-v1','status':'PASS',
            'tests':len(tests),'literal_rows':len(literals),'source_pairs':len(sources),
            'discovery_pairs':len(discoveries),'unique_discoveries':len({r['discovery_question_index'] for r in discoveries}),
            'distinct_pins_checked':len(pins),'python_syntax':'PASS',
            'source_windows':'All six exact read-only mirror windows checked',
            'paper_execution_fraction':effort['paper_to_execution_fraction'],
            'automatic_promotions':0,'full_parent_closures':0,
            'scope':'Coverage and artifact integrity, not independent mathematical review.'}

if __name__ == '__main__':
    print(json.dumps(check(), indent=2))
