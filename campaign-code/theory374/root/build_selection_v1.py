"""Root-only selection of the explicitly reviewed whitelist; no automatic admission."""
from pathlib import Path
from hashlib import sha256
import copy, json

R = Path(__file__).resolve().parents[3]
def read(p):
    return json.loads((R / p).read_bytes())
def pin(p):
    p = str(Path(p).relative_to(R)) if Path(p).is_absolute() else p
    b = (R / p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())
def freeze(p, x):
    b = (json.dumps(x, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()
    f = R / p
    f.parent.mkdir(parents=True, exist_ok=True)
    if f.exists():
        assert f.read_bytes() == b, p
    else:
        f.write_bytes(b)
    return pin(p)

review = read('campaign-code/theory374/root/reviewed-mathematics-freeze-v1.json')
assert review['root_adjudicated'] and not review['unresolved_blocking_issues']
whitelist = read('campaign-code/theory374/root/explicit-root-whitelist-v1.json')
allowed = set(whitelist['accepted_record_ids'])
assert len(allowed) == len(whitelist['accepted_record_ids'])
note = pin('campaign-code/theory374/root/mathematical-adjudication-v1.md')
parents = {q['commitment_id'] for q in read('campaign-code/theory374/execution-scope-v1.json')['questions']}
assert len(parents) == 63
records = []

def add(x, lane, origin, kind='scoped-result'):
    x = copy.deepcopy(x)
    ident = x.get('id', x.get('candidate_id', x.get('pending_id')))
    if ident not in allowed:
        return
    statement = x.get('statement', x.get('claim', x.get('conclusion', x.get('question'))))
    remaining = (x.get('question', statement) if kind == 'pending-question' else
                 x.get('remaining_operand', x.get('residual', x.get('required_producer', x.get('residuals', x.get('question'))))))
    if isinstance(remaining, list):
        remaining = ' '.join(remaining)
    assert isinstance(statement, str) and isinstance(remaining, str), ident
    guards = copy.deepcopy(x.get('guards', x.get('domain_guards', [])))
    if lane == 'analytic' and kind == 'pending-question' and x.get('scoped_candidate_ref'):
        ref = x['scoped_candidate_ref']
        candidate = (read(ref['manifest']['path'])['candidates'][int(ref['json_pointer'].split('/')[-1])]
                     if isinstance(ref, dict) else next((c for c in read('campaign-code/theory374/analytic/candidate-records-v1.json')['candidates']
                          if c['candidate_id'] == ref), None))
        if candidate:
            guards += copy.deepcopy(candidate['domain_guards'])
    evidence = copy.deepcopy(x.get('evidence', []))
    if not evidence:
        evidence = [pin(origin)]
    for p in evidence:
        assert pin(p['path'])['sha256'] == p['sha256'], (ident, p)
        p['path'] = pin(p['path'])['path']
    evidence += [pin(origin), note] + review['reviews']
    original_authority = x.get('advisory_authority_class', x.get('authority_class', 'prospective-question'))
    authority = ('accepted-research-question' if kind == 'pending-question' else
                 whitelist['authority_by_id'][ident])
    overrides = whitelist.get('operative_record_qualifications', {}).get(ident, {})
    x['parents'] = overrides.get('parents', x.get('parents', []))
    guards = [overrides.get('guard_replacements', {}).get(g, g) for g in guards]
    guards += overrides.get('additional_guards', [])
    guards += ['All receiver, source-import, coefficient, variance and domain qualifications in the root adjudication remain operative; broader original completion tests stay pending.']
    statement = overrides.get('statement', statement)
    remaining = overrides.get('remaining_operand', remaining)
    for p in overrides.get('additional_evidence_paths', []):
        evidence.append(pin(p))
    r = dict(schema='ReviewedTypedMathematics-v1', id=ident, campaign='Theory374',
             integration_lane=lane, record_kind=kind, parents=x['parents'],
             statement=statement, remaining_operand=remaining, guards=guards,
             evidence=evidence, status='pending' if kind == 'pending-question' else 'scoped-accepted',
             authority_class=authority, original_advisory_authority=original_authority,
             original_advisory_record=x, origin='Explicit root receiver-local decision after fresh independent review; no first-origin claim.',
             root_adjudication_required=False, full_parent_closed=False,
             original_completion_tests_pending=True, semantic_executable=False,
             native_ports=0, receiver_scope_binding=False, native_input_inferred=False,
             automatic_promotions=0)
    assert set(r['parents']) <= parents and r['parents'], ident
    records.append(r)

p = 'campaign-code/theory374/analytic/candidate-records-v1.json'
for x in read(p)['candidates']:
    add(x, 'analytic', p)
p = 'campaign-code/theory374/analytic/pending-records-v1.json'
for x in read(p)['records']:
    add(x, 'analytic', p, 'pending-question')
p = 'campaign-code/theory374/integral-history/scoped-mathematical-candidate-records-v1.json'
for x in read(p)['records']:
    add(x, 'integral-history', p)
p = 'campaign-code/theory374/integral-history/successor-question-candidates-v2.json'
for x in read(p)['rows']:
    add(x, 'integral-history', p, 'pending-question')
for spec in whitelist['geometry_candidate_sources']:
    for x in read(spec['path'])[spec['key']]:
        kind = spec['record_kind']
        if kind == 'from-record':
            kind = 'pending-question' if x['record_kind'] == 'pending-question' else 'scoped-result'
        add(x, 'geometry', spec['path'], kind)
for p in whitelist['root_question_paths']:
    x = read(p)
    x.setdefault('statement', x['question'])
    x.setdefault('remaining_operand', x.get('required_producer', x['question']))
    add(x, x.get('integration_lane', 'integral-history'), p, 'pending-question')
assert {r['id'] for r in records} == allowed
assert len(records) == len(allowed)

# Each scoped record's literal remaining operand gets its own persistent binding.
# Shared broad frontier questions may also occur; they never replace local debt.
links = []
for r in list(records):
    if r['record_kind'] != 'scoped-result':
        continue
    ident = r['id'] + '-remaining-operand'
    q = copy.deepcopy(r)
    q.update(id=ident, record_kind='pending-question', status='pending',
             authority_class='accepted-research-question', statement=r['remaining_operand'],
             parent_scoped_record=r['id'], origin='Literal residual of root-adjudicated scoped result; retained for successor execution.')
    assert ident not in allowed
    records.append(q)
    links.append(dict(scoped_record=r['id'], pending_record=ident,
                      literal_remaining_operand=r['remaining_operand'], full_parent_closed=False))
freeze('campaign-code/theory374/root/selected-records-input-v2.json',
       dict(explicit_root_whitelist=whitelist, records=records, automatic_promotions=0))
lifecycle = copy.deepcopy(read('campaign-code/theory373/root/local-debt-lifecycle-v1.json'))
lifecycle.update(current_campaign='Theory374', new_exact_local_discharges=0)
freeze('campaign-code/theory374/root/local-debt-lifecycle-v1.json', lifecycle)
freeze('campaign-code/theory374/root/local-discharge-relations-v1.json', dict(rows=[], automatic_promotions=0))
freeze('campaign-code/theory374/root/residual-handoff-v1.json',
       dict(rows=links, standalone_pending=[r['id'] for r in records
            if r['record_kind'] == 'pending-question' and r['id'] not in {z['pending_record'] for z in links}],
            inherited_completed_local_bindings=10, all_original_parents_pending=True, automatic_promotions=0))
coords = [[r['id'], r['id'], dict(actual_receiver=r['statement'], open_comparison=r['remaining_operand'])]
          for r in records if r['record_kind'] == 'scoped-result']
freeze('campaign-code/theory374/root/coordinate-specs-v1.json', dict(coordinates=coords, automatic_promotions=0))
print(json.dumps(dict(status='ROOT-SELECTION-FROZEN', records=len(records), scoped=len(coords),
                      pending=len(records) - len(coords), automatic_promotions=0)))
