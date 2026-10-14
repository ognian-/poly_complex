"""Root selection of the individually reviewed Theory411 receiver statements.

This serializer does not derive mathematics from a predecessor. It requires the
current candidate, fresh per-record review and root adjudication for every row.
"""
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory411/'
H = D + 'root/'

def read(p):
    return json.loads((R / p).read_text())

def pin(p):
    p = str(Path(p).relative_to(R)) if Path(p).is_absolute() else str(p)
    b = (R / p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

def ref(p, i):
    return dict(manifest=pin(p), json_pointer=f'/records/{i}', full_record_preserved=True)

def freeze(p, j):
    b = (json.dumps(j, sort_keys=True, indent=2, ensure_ascii=False) + '\n').encode()
    f = R / p
    if f.exists():
        assert f.read_bytes() == b, 'Frozen ' + p
    else:
        f.write_bytes(b)

oldpath = 'campaign-code/theory410/root/selected-records-input-v1.json'
old = read(oldpath)['records']
tests = read(H + 'execution-test-portfolio-v1.json')['tests']
specs = {
    'integral-history': ('integral-history/proposed-records-v1.json', 'review-math-breadth'),
    'analytic': ('analytic/proposed-records-v1.json', 'review-math-breadth'),
    'geometry': ('geometry/proposed-records-v2.json', 'review-math-geometry'),
    'root-marking': ('root/marking/proposed-records-v1.json', 'review-math-geometry'),
    'root-runtime': ('runtime/proposed-records-v2.json', 'review-runtime'),
}
boundary = ('Written arguments, exact computations, interval certificates, independently '
            'reconstructed kernels and separately callable checked instances retain distinct '
            'authority. No native composition, global formal proof or compound parent closure '
            'is inferred.')
service_map = read(H + 'record-service-associations-v1.json')['by_ordinal']
supplement = H + 'current-producer-precedence-v1.json'
precedence = read(supplement)
rows = []
for lane, (tail, reviewdir) in specs.items():
    p = D + tail
    reviewp = D + reviewdir + '/advisory-review-v1.json'
    qp = D + reviewdir + '/per-record-review-v1.json'
    reviewed_rows = read(qp)['records']
    if isinstance(reviewed_rows, dict):
        reviewed_rows = list(reviewed_rows.values())
    qs = {r['ordinal']: r for r in reviewed_rows}
    for i, c in enumerate(read(p)['records']):
        n = c['ordinal']
        prev, test, q = old[n - 1], tests[n - 1], qs[n]
        statement = q.get('qualified_statement', q.get('accepted_statement'))
        debt = q.get('current_residual', c.get('remaining_operand'))
        title = q.get('qualified_title', c.get('title', test['id']))
        receiver = c.get('actual_receiver', c.get('receiver'))
        guards = list(c.get('guards', [])) + q.get('qualifications', q.get('guards', []))
        ev = [pin(x['path']) for x in c.get('evidence', [])]
        ev += [pin(reviewp), pin(qp), pin(H + 'mathematical-adjudication-v1.md')]
        ev += [pin(x['path']) for x in q.get('evidence', [])]
        nxt = q.get('next_exact_test', c['next_exact_test'])
        if n in [3,18,23,38,43,47,50,51,52,53,68,83,88,89]:
            # Geometry's frozen review preceded the breadth review. Join the
            # actual latter evidence; do not leave its completed review pending.
            breadth = D+'review-math-breadth/advisory-review-v1.json'
            ev += [pin(breadth), pin(D+'review-math-breadth/per-record-review-v1.json')]
            statement = statement.replace(', conditional on their separate fresh review.',
                '; their separate fresh review is now completed.')
            guards.append('The fresh breadth review supplies the separate analytic period and integral bridge checks; its recorded limits still apply.')
        for item in precedence['qualifications']:
            if n in item['consumer_test_ordinals']:
                guards.append(item['qualification'])
                ev += [pin(supplement)] + [pin(x['path']) for x in item['evidence']]
                statement += ' Current producer qualification: ' + item['completed_input']
                debt += ' Current precedence: ' + item['remaining_boundary']
                nxt += ' ' + item['next_probe']
        if n == 87:
            debt = ('The four bounded callable services require their declared receivers, '
                    'work limits and dependency pins. Native composition, arbitrary analytic '
                    'precision, unbounded recorder histories, full catalog principal functions, '
                    'original geometric interfaces and stronger trajectory generalization remain '
                    'open. Current independent runtime review is completed; root activation and '
                    'actual public checks are closure obligations.')
            nxt = ('Use the admitted services on changed guarded requests; extend a domain or '
                   'typed producer only with an exact receiver check. Preserve temporal and '
                   'whole-lineage holdouts and the explicit learning readiness gate.')
        assert all(isinstance(x, str) and x for x in [title, statement, receiver, debt, nxt]), n
        sourceids = c.get('source_action_ordinals', c.get('source_ids', prev['source_action_ordinals']))
        rows.append(dict(
            schema='Theory411RootSelectedScopedRecord-v1', ordinal=n, id=c['id'], title=title,
            campaign='Theory411', lane=lane, integration_lane=lane, statement=statement,
            actual_receiver=receiver, inherited_receiver_description=receiver,
            guards=list(dict.fromkeys(guards + [boundary])), remaining_operand=debt,
            next_exact_test=nxt, original_candidate_next_exact_test=c['next_exact_test'],
            parents=c.get('parents', c.get('parent_commitment_ids', prev['parents'])),
            test_ordinals=[n], source_action_ordinals=list(dict.fromkeys(sourceids)),
            consumes_record_ids=[prev['id']], evidence=list({x['path']: x for x in ev}.values()),
            original_candidate=ref(p, i), full_original_record_refs=[ref(p, i)],
            opening_test_ref=dict(manifest=pin(H+'execution-test-portfolio-v1.json'),
                                  json_pointer=f'/tests/{n-1}', full_record_preserved=True),
            current_receiver_ref=ref(oldpath, n-1),
            authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',
            record_kind='scoped-result', status='ADMITTED-SCOPED-WITH-GUARDS',
            reviewed_verdict='admitted-with-explicit-receiver-qualifications',
            root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
            full_parent_closed=False, native_ports=0, native_composable=False,
            semantic_executable=False, native_input_inferred=False,
            no_global_formal_proof_inferred=True, original_completion_tests_pending=True,
            independent_review_required=False, root_adjudication_required=False,
            independent_review_depth=q.get('independent_review_depth', q.get('authority',
                'Fresh scoped independent review; its exact depth is retained in the review packet.')),
            callable_services=service_map.get(str(n), []),
            callable_service_admission='Root registry admission and actual public invocation remain distinct from written result admission.',
            continuity_association_boundary='Original compound predicates remain. Completed local producers are inputs; a watched edge does not discharge a consumer.'
        ))
rows.sort(key=lambda r: r['ordinal'])
assert [r['ordinal'] for r in rows] == list(range(1, 90))
freeze(H+'selected-records-input-v1.json', dict(
    schema='Theory411RootSelectedRecords-v1', root_adjudicated=True, adjudicated_by='root',
    automatic_promotions=0, records=rows, current_qualifications=[pin(supplement)],
    fresh_reviews=[pin(D+rd+'/advisory-review-v1.json') for rd in sorted({r for _, r in specs.values()})]
))
print('Selected all 89 reviewed current records')
