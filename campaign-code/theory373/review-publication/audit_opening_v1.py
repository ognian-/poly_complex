"""Independent publication audit. Reads frozen records; writes only this directory."""
from pathlib import Path
import hashlib, json, subprocess, gzip

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent

def digest(b): return hashlib.sha256(b).hexdigest()
def canonical(x): return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()
def read(path):
    p = ROOT / path
    return json.loads(gzip.decompress(p.read_bytes()) if p.suffix == '.gz' else p.read_bytes())
def pin(path):
    b = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(b), sha256=digest(b))
def check_pin(p):
    actual = pin(p['path'])
    assert all(actual[k] == p[k] for k in ('bytes', 'sha256')), p['path']
    return actual
def resolve(doc, pointer):
    x = doc
    for a in pointer.split('/')[1:]:
        a = a.replace('~1', '/').replace('~0', '~')
        x = x[int(a)] if isinstance(x, list) else x[a]
    return x
def check_ref(ref, docs):
    x = resolve(docs[ref['document']], ref['json_pointer'])
    b = canonical(x)
    assert len(b) == ref['canonical_bytes'] and digest(b) == ref['canonical_sha256'], ref['json_pointer']
    assert ref['full_record_preserved']
    return x

def main():
    base = read('theory373-baseline.json')
    opening = 'bfc54767b57e077873990a7c90c3e30834abd118'
    predecessor = '9744d499119b551c02d90bdc1f50bb6d0bbc6ce8'
    assert base['repository_commit'] == predecessor
    assert subprocess.check_output(['git', 'show', '-s', '--format=%P', opening], cwd=ROOT, text=True).strip() == predecessor
    prior_clean = read('campaign-code/theory372/actual-clean-closure-v1.json')
    assert prior_clean['observed_git_status'] == ''
    assert base['clean_tree_observed_before_opening'] and base['automatic_promotions'] == 0
    baseline_pins = []
    for v in base.values():
        if isinstance(v, dict) and {'path','bytes','sha256'} <= v.keys(): baseline_pins.append(check_pin(v))
        if isinstance(v, list):
            for p in v:
                if isinstance(p, dict) and {'path','bytes','sha256'} <= p.keys(): baseline_pins.append(check_pin(p))
    opening_blob = subprocess.check_output(['git','show',opening+':theory373-baseline.json'],cwd=ROOT)
    assert opening_blob == (ROOT/'theory373-baseline.json').read_bytes()
    for p in baseline_pins:
        assert subprocess.check_output(['git','show',predecessor+':'+p['path']],cwd=ROOT) == (ROOT/p['path']).read_bytes(), p['path']
    ledger_prefix = base['ledger_prefix']
    ledger = (ROOT/ledger_prefix['path']).read_bytes()
    assert digest(ledger[:ledger_prefix['bytes']]) == ledger_prefix['sha256']
    assert len(ledger[:ledger_prefix['bytes']].splitlines()) == base['opening_event_count'] == 1219
    inv = read('campaign-code/theory373/continuity-prep/generated/operative-inventory-v1.json')
    docs = {k: read(check_pin(p)['path']) for k,p in inv['documents'].items()}
    scope = docs['opening_scope']; prior = docs['predecessor_scope']
    assert len(scope['questions']) == len(prior['questions']) == 63
    assert scope['questions'] == prior['questions'], 'Opening changed inherited literal questions'
    index = read(check_pin(inv['context_occurrences'])['path'])
    contexts = index['contexts']
    expected = []
    for qi,q in enumerate(scope['questions']):
        for fi,c in enumerate(q['current_facet_receiver_interpretations']):
            expected.append((q['commitment_id'],c['facet_id'],f'/questions/{qi}/current_facet_receiver_interpretations/{fi}',fi))
    actual = [(c['commitment_id'],c['facet_id'],c['json_pointer'],c['occurrence_index']) for c in contexts]
    assert actual == expected
    for c in contexts: check_ref(c,docs)
    historical = {(c,f) for c,f,_,_ in expected}
    lifecycle = docs['local_debt_lifecycle']
    completed = {(r['commitment_id'],r['facet_id']) for r in lifecycle['completed_bindings']}
    assert len(lifecycle['completed_bindings']) == len(completed) == 10
    assert completed <= historical
    assert all(r['broader_parent_closed'] is False for r in lifecycle['completed_bindings'])
    operative = historical - completed
    view = docs['operative_binding_view']
    assert {tuple(x) for x in view['all_historical_pairs']} == historical
    assert {tuple(x) for x in view['operative_pairs']} == operative
    assert {tuple(x) for x in view['completed_local_pairs']} == completed
    incidences = inv['incidences']
    assert {(r['commitment_id'],r['facet_id']) for r in incidences} == historical
    bypair = {}
    for i,c in enumerate(contexts): bypair.setdefault((c['commitment_id'],c['facet_id']),[]).append(i)
    for r in incidences:
        pair = r['commitment_id'],r['facet_id']
        assert r['context_indices'] == bypair[pair]
        assert r['operative_assignment_required'] == (pair in operative)
        assert r['completed_local_input_only'] == (pair in completed)
        check_ref(r['latest_context_ref'],docs)
        if r.get('inherited_operative_record') is not None: check_ref(r['inherited_operative_record'],docs)
    actions = read(check_pin(inv['literal_source_actions'])['path'])['source_actions']
    original_actions = [(q['commitment_id'],a) for q in scope['questions'] for a in q.get('accepted_pending_source_actions_from_theory368',[])]
    assert len(actions) == len(original_actions) == 46
    assert [(a['commitment_id'],a['literal_action']) for a in actions] == original_actions
    for a in actions: assert check_ref(a['full_action_ref'],docs) == a['literal_action']
    for parent in inv['parent_records']:
        q = check_ref(parent['question_record'],docs)
        assert parent['original_question'] == q['question'] and parent['original_completion_test'] == q['completion_test']
        assert parent['full_parent_closed'] is False
    refs = 0
    for field in ['literal_parent_fields','historical_question_test_action_fields']:
        d = read(check_pin(inv[field])['path'])
        for rows in d.values():
            if not isinstance(rows,list): continue
            for ref in rows:
                if isinstance(ref,dict) and {'document','json_pointer','canonical_sha256','canonical_bytes'} <= ref.keys(): check_ref(ref,docs); refs += 1
    counts = dict(parents=len(scope['questions']),historical_bindings=len(historical),historical_facets=len({f for c,f in historical}),operative_bindings=len(operative),operative_facets=len({f for c,f in operative}),historical_contexts=len(contexts),literal_actions=len(actions),completed_local_bindings=len(completed))
    assert counts == dict(parents=63,historical_bindings=1744,historical_facets=439,operative_bindings=1734,operative_facets=435,historical_contexts=4665,literal_actions=46,completed_local_bindings=10), counts
    receipt = dict(schema='Theory373IndependentOpeningPublicationAudit-v1',status='PASS',counts=counts,baseline_pins_verified=len(baseline_pins),literal_field_refs_verified=refs,context_refs_verified=len(contexts),opening_commit=opening,predecessor_commit=predecessor,historical_clean_observation_qualification='Independently verified frozen clean observation, exact opening parent and inherited commit blobs. A historical untracked working tree cannot be reconstructed from Git.',inventory_pin=pin('campaign-code/theory373/continuity-prep/generated/operative-inventory-v1.json'),automatic_promotions=0,authority='independent structural conservation audit; not mathematical constructor replay')
    (OUT/'opening-audit-v1.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
    print(json.dumps(receipt,sort_keys=True))

if __name__ == '__main__': main()
