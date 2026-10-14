"""Root-only selection of Theory402 fields; preserve every original candidate.

Run only after reading the explicitly named independent reviews. The arguments
pin the reviews and mathematical decision; no latest-version lookup is used.
"""
from pathlib import Path
from hashlib import sha256
import argparse, copy, json

R = Path(__file__).resolve().parents[3]
D = R / 'campaign-code/theory402'
H = D / 'root'

def read(p):
    return json.loads(Path(p).read_bytes())

def pin(p):
    p = Path(p)
    p = p if p.is_absolute() else R / p
    b = p.read_bytes()
    return dict(path=str(p.relative_to(R)), bytes=len(b), sha256=sha256(b).hexdigest())

def relative(x):
    if isinstance(x, dict):
        return {k: (str(Path(v).relative_to(R)) if k == 'path' and isinstance(v, str)
                    and v.startswith(str(R) + '/') else relative(v)) for k, v in x.items()}
    if isinstance(x, list):
        return [relative(v) for v in x]
    return x

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    for k in ('analytic-review', 'integral-review', 'mathematics', 'qualifications'):
        ap.add_argument('--' + k, required=True)
    ap.add_argument('--root-adjudicated', action='store_true')
    a = ap.parse_args()
    assert a.root_adjudicated
    prior_path = R / 'campaign-code/theory401/root/selected-records-input-v4.json'
    prior_rows = read(prior_path)['records']
    old = {r['ordinal']: r for r in prior_rows}
    prior_index = {r['ordinal']: i for i, r in enumerate(prior_rows)}
    math = pin(a.mathematics)
    qr = pin(a.qualifications)
    qualifications = read(R / a.qualifications)
    assert qualifications['root_adjudicated'] is True
    assert qualifications['automatic_promotions'] == 0
    patches = {r['ordinal']: r for r in qualifications['records']}
    assert set(patches) == set(range(1, 76))
    reviews = {
        'analytic': pin(a.analytic_review),
        'root-cantor': pin(a.analytic_review),
        'integral-history': pin(a.integral_review),
        'geometry': pin(D / 'review-geometry/review-packet-v1.json'),
    }
    paths = [
        ('analytic', D / 'analytic/per-test-results-v1.json'),
        ('geometry', D / 'geometry/per-test-results-v1.json'),
        ('integral-history', D / 'integral-history/proposed-records-v1.json'),
        ('root-cantor', H / 'cantor-candidate-results-v1.json'),
    ]
    rows = []
    for lane, path in paths:
        for i, candidate in enumerate(read(path)['records']):
            n = candidate['ordinal']
            previous = old[n]
            if lane == 'analytic':
                statement = candidate['changed_receiver_local_result']
                remaining = candidate['new_remaining_operand']
                next_test = candidate['next_falsifiable_probe']
                evidence = [pin(p) for p in candidate['evidence_paths']]
                guards = list(candidate.get('complete_current_residuals', []))
                receiver = candidate['actual_receiver']
            elif lane == 'geometry':
                statement = candidate['new_result']
                remaining = candidate['remaining_exact_operand']
                next_test = candidate['next_exact_test']
                evidence = relative(candidate['evidence'])
                guards = list(candidate['guards'])
                receiver = candidate['actual_receiver']
            else:
                statement = candidate['statement']
                remaining = candidate['remaining_operand']
                next_test = candidate['next_exact_test']
                evidence = relative(candidate['evidence'])
                guards = list(candidate.get('guards', []))
                receiver = candidate.get('actual_receiver', candidate.get('receiver'))
            # Root's explicit adjudication supplies all amended current fields.
            patch = patches[n]
            fields = dict(statement=statement, remaining_operand=remaining,
                          next_exact_test=next_test, actual_receiver=receiver)
            assert set(patch.get('replace', {})) <= set(fields)
            fields.update(copy.deepcopy(patch.get('replace', {})))
            guards = [g for g in guards if g not in patch.get('superseded_guard_text', [])]
            guards += patch['guards']
            guards += [fields['remaining_operand'],
                       'Written derivations, exact computations, separately callable checked instances and native composition retain distinct authority. No whole-parent closure or automatic promotion.']
            guards = list(dict.fromkeys(guards))
            evidence += [pin(p) if isinstance(p, str) else relative(p)
                         for p in patch.get('additional_evidence', [])]
            evidence += [reviews[lane], math, qr]
            if n in (60, 73):
                evidence.append(reviews['integral-history'])
            original = dict(manifest=pin(path), json_pointer=f'/records/{i}',
                            full_record_preserved=True)
            row = dict(
                schema='Theory402RootSelectedScopedRecord-v1', id=candidate['id'],
                ordinal=n, title=patch['title'], campaign='Theory402', lane=lane,
                integration_lane=lane, record_kind='scoped-result', **fields,
                guards=guards, parents=previous['parents'],
                source_action_ordinals=previous.get('source_action_ordinals', []),
                test_ordinals=[n], consumes_record_ids=[previous['id']],
                full_original_record_refs=[original], original_candidate=original,
                inherited_receiver_description=previous['actual_receiver'],
                current_receiver_ref=dict(manifest=pin(prior_path),
                    json_pointer=f'/records/{prior_index[n]}', full_record_preserved=True),
                evidence=evidence, written_proof=math, current_guard_adjudication=qr,
                authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',
                reviewed_verdict='admitted-with-explicit-receiver-qualifications',
                root_adjudicated=True, adjudicated_by='root',
                root_adjudication_required=False, independent_review_required=False,
                independent_review_depth='Fresh family-specific reconstruction and source review are identified by the exact packets. No blanket independent-computation or formal authority is inferred.',
                automatic_promotions=0, full_parent_closed=False,
                original_completion_tests_pending=True, native_composable=False,
                native_input_inferred=False, native_ports=0, semantic_executable=False,
                callable_services=([dict(id='t402-work2-retained-conditional-law')]
                                   if n == 56 else []),
                callable_service_admission='Root registry admission and actual public invocation are separate from this written-result selection.',
                no_global_formal_proof_inferred=True,
                status='ADMITTED-SCOPED-WITH-GUARDS',
                superseded_candidate_guard_text=patch.get('superseded_guard_text', []),
                current_field_qualification=qr,
                continuity_association_boundary='Historical ordinal, shared producer and source association do not establish original-predicate completion. Complete literal receiver adjudication is separately pinned before closure.')
            assert all(isinstance(fields[k], str) and fields[k] for k in fields)
            rows.append(row)
    assert len(rows) == 75 and {r['ordinal'] for r in rows} == set(range(1, 76))
    rows.sort(key=lambda r: r['ordinal'])
    out = dict(schema='Theory402RootSelectedRecords-v1', root_adjudicated=True,
               adjudicated_by='root', automatic_promotions=0, root_decisions=math,
               current_qualifications=qr, fresh_reviews=list(reviews.values()), records=rows)
    p = H / 'selected-records-input-v1.json'
    assert not p.exists()
    p.write_text(json.dumps(out, indent=2, sort_keys=True, ensure_ascii=False) + '\n')
    print(json.dumps(pin(p)))

if __name__ == '__main__':
    main()
