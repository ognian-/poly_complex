"""Independent, bounded review of the zero-closure display-schema projection.

All hostile fixtures are in memory. The original review/public evidence is
read-only; the only output is the separately versioned advisory in this lane.
"""
from copy import deepcopy
from hashlib import sha256
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from audit_support_v1 import ROOT, D, OUT, pin, read, check, freeze
sys.path.insert(0, str(ROOT / D / 'publication-engineering'))
import finish_campaign_v4 as finalizer
from review_count_view_v2 import review_count_view
from whole_binding_closure_v1 import exact_partition
from inherited_logic_v1 import SOURCES

review_path = OUT + 'local-binding-review-v1.json'
original = read(review_path)
original_ref = pin(review_path)
opening_ref = original['opening_operative_view']
selected_ref = original['selected_records']
before_public = {name: pin(OUT + 'public/' + name) for name in
                 ('review-advisory-v1.json', 'seal-public-review-v1.json')}
rows = []

def reject(label, operation):
    try:
        operation()
    except (ValueError, AssertionError, KeyError, TypeError) as exc:
        rows.append(dict(case=label, status='PASS', result='REJECTED',
                         reason=str(exc)))
    else:
        raise AssertionError('Hostile fixture accepted: ' + label)

def fixture_review(changes=None, opening_change=None):
    """Repin intentional fixtures so rejection reaches semantic guards."""
    candidate = deepcopy(original)
    if changes:
        changes(candidate)
    fixture_opening = deepcopy(read(opening_ref['path']))
    if opening_change:
        opening_change(fixture_opening)
    objects = {review_path: candidate, opening_ref['path']: fixture_opening,
               selected_ref['path']: read(selected_ref['path'])}
    def fixture_pin(path):
        if path in objects:
            raw = json.dumps(objects[path], sort_keys=True).encode()
            return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())
        return pin(path)
    oref, sref = fixture_pin(opening_ref['path']), fixture_pin(selected_ref['path'])
    candidate['opening_operative_view'] = oref
    candidate['selected_records'] = sref
    return review_count_view(candidate, fixture_pin(review_path), oref, sref,
                             lambda path: objects[path], fixture_pin)

view, projection = review_count_view(original, original_ref, opening_ref,
                                     selected_ref, read, pin)
assert view['recommendation'] == 'PRESERVE-EXACT-COMPLETED-PREFIX'
assert view['new_producers'] == []
assert {k: v for k, v in view.items() if k not in ('recommendation', 'new_producers')} == {
    k: v for k, v in original.items() if k not in ('recommendation', 'new_producers')}
assert projection['original_review'] == original_ref
assert projection['original_review_bytes_unchanged'] is True
assert projection['mathematical_authority_expansion'] is False
assert projection['mathematical_claims_and_exact_binding_partition_unchanged'] is True
assert view['old_completed_inputs'] == view['total_completed_inputs'] == 131
assert view['pending_bindings'] == 2299
rows.append(dict(case='actual-sealed-review-projection', status='PASS',
                 result='ONLY-TWO-DECLARED-METADATA-FIELDS-DIFFER'))

fixture_review(lambda x: x.update(new_producers=[]))
rows.append(dict(case='explicit-empty-whole-binding-producers', status='PASS',
                 result='SAME-ZERO-CLOSURE-PROJECTION'))

hostiles = [
    ('nonzero-whole-closure', lambda x: x.update(new_whole_binding_closures=1)),
    ('boolean-whole-closure', lambda x: x.update(new_whole_binding_closures=False)),
    ('accepted-whole-binding', lambda x: x.update(accepted_bindings=[{'commitment_id':'x','facet_id':'y'}])),
    ('nonempty-bindings', lambda x: x.update(bindings=[{'commitment_id':'x','facet_id':'y'}])),
    ('closure-record-id', lambda x: x.update(record_ids=['not-a-closure'])),
    ('hidden-whole-producer', lambda x: x.update(new_producers=['not-a-closure'])),
    ('false-whole-producer-list', lambda x: x.update(new_producers=False)),
    ('nonzero-promotion', lambda x: x.update(automatic_promotions=1)),
    ('boolean-promotion', lambda x: x.update(automatic_promotions=False)),
    ('non-independent-authority', lambda x: x.update(independent_of_primary=False)),
    ('broad-parent-closure', lambda x: x.update(broad_parent_closures=1)),
    ('boolean-parent-closure', lambda x: x.update(broad_parent_closures=False)),
    ('changed-completed-prefix-flag', lambda x: x.update(completed_prefix_exactly_preserved=False)),
    ('rewrite-history-authority', lambda x: x.update(do_not_rewrite_historical_record_or_contexts=False)),
    ('erase-completed-input-reopening', lambda x: x.update(preserve_completed_binding_as_input_and_reopen_after_dependency_change=False)),
    ('changed-old-count', lambda x: x.update(old_completed_inputs=132)),
    ('changed-completed-count', lambda x: x.update(total_completed_inputs=132)),
    ('changed-pending-count', lambda x: x.update(pending_bindings=2298)),
    ('wrong-schema', lambda x: x.update(schema='Unreviewed')),
    ('wrong-status', lambda x: x.update(status='PENDING')),
    ('unknown-recommendation', lambda x: x.update(recommendation='ACCEPT-ALL')),
]
for label, mutate in hostiles:
    reject(label, lambda mutate=mutate: fixture_review(mutate))
reject('opening-overlapping-partition', lambda: fixture_review(opening_change=lambda x:
       x['operative_pairs'].append(x['completed_local_pairs'][0])))
reject('opening-dropped-pending-pair', lambda: fixture_review(opening_change=lambda x:
       x['operative_pairs'].pop()))
reject('opening-duplicate-completed-pair', lambda: fixture_review(opening_change=lambda x:
       x['completed_local_pairs'].append(x['completed_local_pairs'][0])))
reject('opening-promotion-authority', lambda: fixture_review(opening_change=lambda x:
       x.update(automatic_promotions=1)))
reject('original-review-pin-mismatch', lambda: review_count_view(original,
       dict(original_ref, sha256='0'*64), opening_ref, selected_ref, read, pin))
reject('selected-records-pin-mismatch', lambda: review_count_view(original,
       original_ref, opening_ref, dict(selected_ref, sha256='0'*64), read, pin))
changed_input = deepcopy(original); changed_input['independent_of_primary'] = False
reject('unsealed-review-object', lambda: review_count_view(changed_input,
       original_ref, opening_ref, selected_ref, read, pin))

scope_ref = finalizer.load_baseline()['execution_scope']
scope = read(scope_ref)
roles = read(D + 'root/input-versions-v1.json')['inputs']
continuity = read(D + 'root/continuity-conservation-v1.json')
partition_refs = [scope['local_debt_lifecycle'], roles['local_debt_lifecycle'],
                  opening_ref, continuity['operative_view'],
                  pin(D+'root/local-binding-completion-v1.json'),
                  roles['residual_decisions']]
for ref in partition_refs:
    check(ref)
old, lifecycle, opening, successor, local, residual = map(read, partition_refs)
arguments = [old, lifecycle, opening, successor, local, view, residual]
partition = exact_partition(*arguments)
assert partition == dict(parents=63, facets=562, bindings=2299,
                         completed_inputs=131, new_whole_binding_closures=0)
rows.append(dict(case='actual-inherited-exact-partition', status='PASS',
                 result=partition))

def partition_fixture(mutate):
    values = deepcopy(arguments)
    mutate(values)
    return exact_partition(*values)

reject('exact-partition-completed-evidence-rewrite', lambda: partition_fixture(
    lambda a: a[1]['completed_bindings'][0].update(unapproved_evidence=True)))
reject('exact-partition-successor-drops-pending', lambda: partition_fixture(
    lambda a: a[3]['operative_pairs'].pop()))
reject('exact-partition-root-closes-broad-parent', lambda: partition_fixture(
    lambda a: a[4].update(full_parent_closed=True)))

def add_unreviewed_closure(a):
    commitment, facet = a[2]['operative_pairs'][0]
    row = dict(commitment_id=commitment, facet_id=facet, record_ids=['unreviewed'])
    a[1]['completed_bindings'].append(row)
    a[4].update(completed_bindings=[row], new_whole_binding_closures=1,
                record_ids=['unreviewed'])
reject('exact-partition-nonzero-closure-with-zero-projection', lambda:
       partition_fixture(add_unreviewed_closure))

assert pin(review_path) == original_ref
assert all(pin(OUT+'public/'+name) == ref for name, ref in before_public.items())
helper = D + 'publication-engineering/review_count_view_v2.py'
finalizer_path = D + 'publication-engineering/finish_campaign_v4.py'
freeze('closure-schema-review-v1.json', dict(
    schema='Theory408IndependentClosureSchemaReview-v1', status='PASS-ADVISORY',
    automatic_promotions=0, independent_of_primary=True,
    scope='Narrow zero-whole-binding closure metadata compatibility; no replay or change of mathematical claims.',
    original_review=original_ref, helper=pin(helper), finalizer=pin(finalizer_path),
    inherited_exact_partition_source=SOURCES['publication-engineering/whole_binding_closure_v1.py'],
    inherited_source_loader=pin(D+'publication-engineering/inherited_logic_v1.py'),
    original_public_packet=list(before_public.values()),
    inputs=partition_refs, selected_records=selected_ref,
    independent_test_implementation=pin(OUT+'review_closure_schema_v1.py'),
    test_count=len(rows), hostile_rejections=sum(r['result']=='REJECTED' for r in rows),
    cases=rows, actual_partition=partition, projection=projection,
    original_review_and_public_bytes_unchanged=True,
    original_proof_evidence_guards_and_subclause_producers_preserved=True,
    only_metadata_changes=['recommendation', 'new_producers'],
    semantics='new_producers=[] is the inherited checker list of witnesses for newly closed whole bindings. It does not remove the 89 current scoped records, their producers, or any completed-subclause evidence.',
    applicability='Only the new retained-subclause recommendation receives this projection, after exact pinned zero closures, empty closure identities, unchanged completed set, exact pending count and all independent authority/history guards pass. Nonzero closures remain subject to their separate exact admission path.',
    nonclaims=['No new whole-binding closure', 'No broad-parent closure',
               'No new mathematical authority', 'No mutation of sealed review or public evidence',
               'No full finalizer or global goal-completion claim']))
print(json.dumps(dict(status='PASS-ADVISORY', tests=len(rows),
    hostile_rejections=sum(r['result']=='REJECTED' for r in rows),
    advisory=pin(OUT+'closure-schema-review-v1.json')), sort_keys=True))
