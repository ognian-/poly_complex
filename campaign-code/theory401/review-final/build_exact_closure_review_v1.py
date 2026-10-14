"""Build advisory exact rows; root alone admits lifecycle changes."""
from copy import deepcopy
import gzip
import hashlib
import json
from pathlib import Path

BASE=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
def pin(path):
    data=(BASE/path).read_bytes()
    return dict(path=path,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
def read(path):
    p=BASE/path
    return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def write(name,value):
    (OUT/name).write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n')

selected=pin('campaign-code/theory401/root/selected-records-input-v4.json')
opening=pin('campaign-code/theory400/root/operative-successor-view-v1.json')
literal=pin('campaign-code/theory399/continuity-review/literal-producer-questions-v1.json.gz')
assert selected['sha256']=='d4b47d348285a6d79f0b7534dc282915f9b89fa4b1cbc31f95fc3c8e7ce55c8b'
assert opening['sha256']=='35362c8eca294430f334959bdfad08ee598dc1daef2f6a551dd14b6ebffe2981'
literal_rows=read(literal['path'])['rows']
records={r['ordinal']:r for r in read(selected['path'])['records']}
view=read(opening['path'])
operative={tuple(p) for p in view['operative_pairs']}
old_completed={tuple(p) for p in view['completed_local_pairs']}
own='campaign-code/theory401/review-final/'
common=own+'exact-literal-completion-review-v1.md'
plans=[
    ([194,1207],31,
     ['campaign-code/theory370/geometry/CM11-Hodge-marking-target-proof-v1.md'],
     ['campaign-code/theory370/root/selected-records-input-v2.json'],
     ['Reopen if the actual CM11 type, reflex kernel or source Hodge/divisor proof changes, or a concrete error is found. Prescribed KS/cubic target maps and CM15 exceptional cycles remain distinct pending parents.']),
    ([17,346,602,645,1288,1348,1449,1719],52,
     ['campaign-code/theory364/rdic-density/global-orientation-Nambu-proof-v1.md',own+'review-proofs-v1.md'],
     ['campaign-code/theory363/rdic-density/nambu-jet-proof-v1.md','campaign-code/theory364/rdic-density/exact-receipt-v1.json',own+'reopening-probes-output-v1.json'],
     ['Reopen after a change of dimension, density/local-system receiver, smoothness/compactness, printed generator span or jet precision convention, or a concrete error. Full invariant grammar and native object maps remain separately pending.']),
    ([18,349,603,646,1289,1349,1450,1722,1795],52,
     ['campaign-code/theory364/rdic-density/global-orientation-Nambu-proof-v1.md',own+'review-proofs-v1.md'],
     ['campaign-code/theory364/rdic-density/exact-receipt-v1.json',own+'reopening-probes-output-v1.json'],
     ['Reopen for a changed ordering, bimodule identity, cyclic/integrated observable, higher bracket or coefficient receiver, or a concrete error. These finite candidate counterexamples do not exclude other noncommutative constructions.']),
    ([541,817,898,957,1413,1610,1866,2152],34,
     ['campaign-code/theory401/continuity-review/literal-reopening-proofs-v1.md','campaign-code/theory401/root/marked-nielsen-observer-completion-v1.md'],
     ['campaign-code/theory401/continuity-review/free-nielsen-entropy-output-v1.json'],
     ['Reopen after a changed marked group, automorphism, normal observer, generator or domain, or a concrete error. Original initialized tapes, E81/state comparison and unchanged physical clock remain separate pending questions.']),
    ([1759,2281],56,
     ['campaign-code/theory401/root/literal-centering-period-proof-v1.md','campaign-code/theory401/root/NativePeriodAdapter401.lean'],
     ['campaign-code/theory401/root/literal-centering-period-output-v1.json','campaign-code/theory401/root/native-period-lean-run-v1.txt','campaign-code/theory401/root/native-period-formal-qualification-v1.json'],
     ['Reopen if native324 addressing, the cycle/translation action, integral invariance, literal period formula or Lean dependencies change, or a concrete error. External geometry and broader twisted or analytic claims remain pending.']),
]
rows=[]
for indices,ordinal,proofs,deps,reopening in plans:
    for i in indices:
        r=literal_rows[i]
        pair=(r['commitment_id'],r['facet_id'])
        assert pair in operative and pair not in old_completed
        rows.append(dict(commitment_id=pair[0],facet_id=pair[1],
            literal_reference=dict(**literal,json_pointer=f'/rows/{i}'),
            literal_facet_question=deepcopy(r['literal_facet_question']),
            literal_completion_test=deepcopy(r['literal_completion_test']),
            literal_guards=deepcopy(r['guards']),
            proof_evidence=[pin(p) for p in [common]+proofs],
            dependency_evidence=[pin(p) for p in deps],
            reopening_conditions=reopening,
            record_ids=[records[ordinal]['id']],
            full_literal_predicate_proved=True,full_parent_closed=False))
assert len(rows)==29 and len({(r['commitment_id'],r['facet_id']) for r in rows})==29
review=dict(schema='Theory401IndependentExactLiteralCompletionReview-v1',
    status='PASS-ADVISORY',independent_of_primary=True,
    recommendation='ACCEPT-EXACT-LITERAL-BINDINGS',automatic_promotions=0,
    root_sole_authority=True,advisory_only=True,
    selected_records=selected,opening_operative_view=opening,literal_questions=literal,
    accepted_bindings=rows,new_whole_binding_closures=29,broad_parent_closures=0,
    completed_prefix_exactly_preserved=True,
    do_not_rewrite_historical_record_or_contexts=True,
    preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,
    old_completed_inputs=len(old_completed),total_completed_inputs=len(old_completed)+len(rows),
    remaining_inherited_operative_bindings=len(operative)-len(rows),
    record_ids=sorted({v for r in rows for v in r['record_ids']}),
    review_method='Each exact question, completion test and full guard payload read against the actual mathematical proof; source-scoped, computational and formal premises remain distinct. Conservation fields describe the admissible append; the root must verify its realized lifecycle output.')
write('independent-exact-closure-review-v1.json',review)
write('admission-ready-bindings-v1.json',dict(schema='Theory401AdvisoryAdmissionReadyBindings-v1',automatic_promotions=0,root_admission_required=True,selected_records=selected,opening_operative_view=opening,literal_questions=literal,completed_bindings=rows))
print(json.dumps(dict(status='PASS-ADVISORY',bindings=len(rows),facets=len({r['facet_id'] for r in rows}),old_completed=len(old_completed),new_completed=review['total_completed_inputs'],review=pin(str((OUT/'independent-exact-closure-review-v1.json').relative_to(BASE)))),indent=2))
