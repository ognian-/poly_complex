"""Independent documentary/authority review; writes only this review directory.

This verifies current selection and exact historical partition, not the full
mathematical proofs or campaign closure. Historical stale pins are observations,
never silently substituted by this reviewer.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import gzip
import json

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory409/'
O = D + 'review-publication/'
S = D + 'root/selected-records-input-v1.json'
CACHE = {}


def read(path):
    if path not in CACHE:
        raw = (R/path).read_bytes()
        CACHE[path] = json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)
    return CACHE[path]


def pin(path):
    raw = (R/path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def need(value, message):
    if not value:
        raise ValueError(message)


def write(name, data):
    path = R/O/name
    raw = (json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False)+'\n').encode()
    if path.exists():
        need(path.read_bytes() == raw, 'Refuse to rewrite frozen review: '+str(path))
    else:
        path.write_bytes(raw)
    return pin(str(path.relative_to(R)))


def refs(value, location=''):
    if isinstance(value, dict):
        if {'path', 'bytes', 'sha256'} <= set(value) and isinstance(value['path'], str):
            yield location, {k:value[k] for k in ('path','bytes','sha256')}
        for key, item in value.items():
            yield from refs(item, location+'/'+key)
    elif isinstance(value, list):
        for i, item in enumerate(value):
            yield from refs(item, location+'/'+str(i))


def resolve(ref):
    need(pin(ref['manifest']['path']) == ref['manifest'], 'Changed referenced manifest')
    value = read(ref['manifest']['path'])
    for part in ref['json_pointer'].strip('/').split('/'):
        value = value[int(part)] if isinstance(value,list) else value[part.replace('~1','/').replace('~0','~')]
    return value


def pairset(rows):
    result = {tuple(row) for row in rows}
    need(len(result) == len(rows), 'Duplicate exact binding pair')
    return result


def main():
    selection = read(S)
    records = selection['records']
    need(type(selection['automatic_promotions']) is int and selection['automatic_promotions']==0, 'Selection promotion boundary')
    need(selection['root_adjudicated'] is True and selection['adjudicated_by']=='root', 'Root selection authority')
    need([r['ordinal'] for r in records] == list(range(1,90)), 'Selected ordinal identities')
    byid = {r['id']:r for r in records}
    need(len(byid)==89, 'Duplicate selected identity')
    review_paths = [D+'review-geometry/per-record-review-v1.json',D+'review-breadth/per-record-review-v1.json']
    reviews = {r['record_id']:r for p in review_paths for r in read(p)['records']}
    need(len(reviews)==88 and set(byid)-set(reviews)=={'t409-discussion-source-execution-and-retrieval'}, 'Fresh review coverage')
    examined = []
    for row in records:
        need(row['automatic_promotions']==0 and row['root_adjudicated'] is True and row['full_parent_closed'] is False, 'Record authority: '+row['id'])
        need(row['native_ports']==0 and row['native_composable'] is False and row['native_input_inferred'] is False, 'Native authority: '+row['id'])
        need(row['original_completion_tests_pending'] is True, 'Compound predicate dropped: '+row['id'])
        candidate = resolve(row['original_candidate'])
        old = resolve(row['current_receiver_ref'])
        opening = resolve(row['opening_test_ref'])
        need(candidate['id']==row['id'] and opening['ordinal']==row['ordinal'], 'Original candidate/test reference')
        need(old['id'] in row['consumes_record_ids'], 'Original receiver association')
        need(row['original_candidate'] in row['full_original_record_refs'] and row['current_receiver_ref']['full_record_preserved'] is True, 'History reference erased')
        reviewed = reviews.get(row['id'])
        qualifiers = reviewed['qualifications'] if reviewed else read(D+'review-runtime/proposed-records-v1.json')['records'][0]['guards']
        need(all(q in row['guards'] for q in qualifiers), 'Missing independent qualification: '+row['id'])
        examined.append(dict(id=row['id'], ordinal=row['ordinal'], fresh_required_qualifications=len(qualifiers), original_candidate=row['original_candidate'], original_receiver=row['current_receiver_ref'], original_question_preserved=True, full_parent_closed=False))

    strict_ids = sorted({v for r in records for v in r['callable_services']})
    services = read(D+'review-runtime/candidate-service-contract-proposals-v1.json')['services']
    need(strict_ids == sorted(r['id'] for r in services) and len(strict_ids)==4, 'Four service identity mismatch')
    control_ordinals = [40,44,56,63,75]
    for ordinal in control_ordinals:
        r=records[ordinal-1]
        need('specialized to the partition and history' in r['statement'], 'Uniform-control overclaim')
        need(any('K=82+number_of_blocks' in q for q in r['guards']), 'Missing width guard')
    for ordinal in [30,62,65,70]:
        r=records[ordinal-1]
        need('standard GKSL generator -Q' in r['statement'], 'PF semigroup sign')
        need(any('Q itself is not' in q for q in r['guards']), 'PF CP guard')
    need('original open cubical3skeleton' in records[52]['statement'] and 'surjective on H1' in records[52]['statement'], 'Positive original open curve comparison missing')
    need('reducing the equation lattice index4 to1' in records[87]['statement'], 'Primitive NS completion missing')
    need('entire fixed Hodge40 lattice' in records[88]['statement'], 'Fixed integral40 completion missing')

    historical_path='campaign-code/theory408/root/reviewed-record-receiver-qualifications-v2.json'
    historical=read(historical_path)
    need(len(historical['qualifications'])==26 and len({q['record_id'] for q in historical['qualifications']})==26, 'Historical qualification identities')
    inherited_review=read(D+'review-geometry/inherited-qualifications-v1.json')
    need(inherited_review['manifest']==pin(historical_path) and inherited_review['all_preserved'] is True, 'Historical qualification review')
    oldrecords=read('campaign-code/theory408/root/selected-records-input-v1.json')['records']
    for ordinal in control_ordinals:
        need(any('Partition/history determine' in q for q in oldrecords[ordinal-1]['guards']), 'Old control domain missing')
    historical_findings=[
        dict(topic='primitive-NS-and-fixed-integral40', disposition='new-completed-producer-with-historical-domain-preserved', reason='The old162-divisor index4 callable remains a bounded historical service. New174 actual divisors establish index1 and full fixed Hodge40; the old service is not retroactively enlarged. No additional correction to the old scoped claim is required.'),
        dict(topic='same-W-stalks', disposition='new-charts-no-old-claim-correction', reason='The old four regular u=0,t=±1,±2 charts explicitly excluded uncomputed Eomega-infinity charts. The new six Eomega=O normalization-module calculations address different stalks and do not make a global Ext-dimension claim.'),
        dict(topic='finite-control', disposition='current409-statement-qualified-old-domain-already-explicit', ordinals=control_ordinals, reason='The old408 selected-pair claim already states partition/history determine its program. Current409 all-pair controls and width become count-independent only after that specialization. No single dispatcher taking arbitrary partition/history on tape is supplied.'),
        dict(topic='PF-quantum-sign', disposition='current409-explicit-sign-qualification', reason='The current statements assert e^(-tQ) is the quantum Markov semigroup and -Q its standard GKSL generator; Q is not asserted CP. Old408 uses a positive-generator convention for literal L81 and makes no claim that Q itself is CP.'),
        dict(topic='positive-open-curve-map', disposition='completed-local-map-retained', reason='Actual original-open-carrier continuous nonequivariant H1-surjective map is a positive result. The strict-equivariance obstruction applies only to the specified puncture-preserving affine action; cup/deRham/Work2 P and all84 marks are separate.'),
    ]
    runtime_paths=[D+'root/runtime87/policy-v1.json',D+'root/runtime87/frozen-cases-v1.json',D+'root/runtime87/evaluation-v1.json',D+'review-runtime/router-independent-review-v1.json',D+'review-runtime/read-consistency-review-v1.json',D+'review-runtime/candidate-service-contract-proposals-v1.json']
    evaluation=read(runtime_paths[2]);router=read(runtime_paths[3])
    need(evaluation['status']=='PASS' and router['status']=='PASS' and len(evaluation['rows'])==len(router['rows'])==34, 'Runtime87 rows')
    need(evaluation['counts_per_policy']==router['counts_per_policy'], 'Runtime87 independent count mismatch')
    need(router['old_six_contracts_exact_prefix_preserved'] and evaluation['training_effective_sample_size']==0 and not evaluation['training_performed'] and not evaluation['reinforcement_learning'], 'Runtime authority')
    current_review=dict(schema='Theory409IndependentCurrentSelectionReview-v1', status='PASS-ADVISORY', automatic_promotions=0, independent_of_primary=True, selected_records=pin(S), root_mathematics=pin(D+'root/mathematical-adjudication-v1.md'), records=len(records), reviewed_lane_counts=dict(Counter(r['integration_lane'] for r in records)), fresh_review_inputs=[pin(p) for p in review_paths], runtime87_inputs=[pin(p) for p in runtime_paths], all_independent_per_record_qualifications_retained=True, original_candidate_and_receiver_history_preserved=True, reviewed_records=examined, checked_service_ids=strict_ids, historical_qualification_manifest=pin(historical_path), effective_unique_historical_qualification_count=26, historical_current_qualification_review=historical_findings, public_activation_claimed=False, limitation='Exact selected-record, qualification, pointer and authority audit; not89 new independent mathematical proofs, public activation, source verification or whole-binding completion.')
    selected_review=write('current-selection-review-v1.json',current_review)

    scope=read(D+'root/execution-scope-v1.json');opening_ref=scope['operative_binding_view'];opening=read(opening_ref['path'])
    need(pin(opening_ref['path'])==opening_ref, 'Opening view changed')
    completed=pairset(opening['completed_local_pairs']);pending=pairset(opening['operative_pairs']);allpairs=pairset(opening['all_historical_pairs'])
    need(not completed&pending and completed|pending==allpairs, 'Exact opening partition')
    old_lifecycle=read(scope['local_debt_lifecycle']['path'])
    need({(r['commitment_id'],r['facet_id']) for r in old_lifecycle['completed_bindings']}==completed, 'Completed evidence identities differ')
    context_path='campaign-code/theory408/review-continuity/complete-context-inventory-v1.json'
    contexts=read(context_path)['contexts']
    need({(r['commitment_id'],r['facet_id']) for r in contexts}==allpairs, 'Historical context identity coverage')
    context_counts=Counter('completed' if (r['commitment_id'],r['facet_id']) in completed else 'pending' for r in contexts)
    local=dict(schema='Theory409IndependentExactBindingReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,opening_operative_view=opening_ref,selected_records=pin(S),recommendation='RETAIN-ALL-COMPOUND-BINDINGS-WITH-COMPLETED-SUBCLAUSE-INPUTS',new_whole_binding_closures=0,broad_parent_closures=0,accepted_bindings=[],bindings=[],record_ids=[],new_producers=[],old_completed_inputs=len(completed),total_completed_inputs=len(completed),pending_bindings=len(pending),pending_facets=len({f for _,f in pending}),broad_parents_pending=len({p for p,_ in pending}),all_historical_contexts=len(contexts),active_contexts=context_counts['pending'],completed_contexts=context_counts['completed'],completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,opening_lifecycle=scope['local_debt_lifecycle'],historical_context_inventory=pin(context_path),review_evidence=[selected_review],scientific_adjudication='Primitive NS equations index1, full fixed integralHodge40 equations, positive original-open curve map, actual same-W stalks and the other89 scoped clauses are completed local inputs. None is admitted here as proof of an entire original compound literal binding. Broader family/cochain/cup/deRham/native/physical and same-W global obstruction consumers remain pending.',review_scope='Independent selected-record and exact opening partition review. Current campaign all-consumer/substantive coverage and successor preservation are separately required from fresh continuity review and root closure; this review does not claim2299 independent experiments.',public_activation_claimed=False,remote_state_claimed=False)
    local_ref=write('local-binding-review-v1.json',local)

    inputs=[S,*review_paths,*runtime_paths,D+'review-geometry/inherited-qualifications-v1.json',historical_path,D+'integral-history/seal-v1.json',D+'analytic/seal-v1.json',D+'geometry/seal-v1.json',D+'root/marking/seal-v1.json']
    exact_refs={}
    occurrences=0
    for path in inputs:
        for location,ref in refs(read(path),path):
            occurrences+=1;exact_refs[tuple(ref[k] for k in ('path','bytes','sha256'))]=ref
    mismatches=[]
    for ref in exact_refs.values():
        actual=pin(ref['path'])
        if actual!=ref:mismatches.append(dict(expected=ref,actual=actual))
    need(not mismatches,'Current input pin mismatch: '+str(mismatches))
    historical_handoff=D+'integral-history/historical-crosslane-peer-handoff-v1.json.gz'
    stale={};stale_occurrences=0
    for location,ref in refs(read(historical_handoff),historical_handoff):
        actual=pin(ref['path'])
        if actual!=ref:
            stale_occurrences+=1;stale[tuple(ref[k] for k in ('path','bytes','sha256'))]=dict(historical_reference=ref,current_reference=actual)
    need(len(stale)==1 and next(iter(stale.values()))['current_reference']['path']==D+'analytic/primary-proofs-v1.md','Unexpected historical stale reference')
    stale_rows=[]
    for item in stale.values():
        stale_rows.append(dict(historical_reference_values=[item['historical_reference'][k] for k in ('path','bytes','sha256')], current_reference=item['current_reference'], occurrences=stale_occurrences))
    evidence=dict(schema='Theory409IndependentEvidenceIntegrityReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,selected_records=pin(S),current_selection_review=selected_review,local_binding_review=local_ref,root_mathematics=pin(D+'root/mathematical-adjudication-v1.md'),reviewed_documents=[pin(p) for p in inputs],unique_current_pins_checked=len(exact_refs),current_pin_occurrences_checked=occurrences,current_pin_mismatches=[],historical_crosslane_handoff=pin(historical_handoff),historical_stale_reference_observations=stale_rows,historical_stale_reference_disposition='Frozen packet remains unchanged and is not a current exact proof pin. Fresh continuity/root qualification must explicitly retain old reference values, pin the current analytic proof and explain the change before authoritative publication/closure.',effective_unique_historical_qualification_count=26,mathematical_promotion=False,pending=['Fresh continuity qualification of the historical analytic-proof pin before authoritative coverage adoption.','Independent after-publication check of exact record delta, historical qualifications,241 services and zero new native ports.','Actual public recipes/service calls, official closure/successor validation and clean pushed state remain root closure obligations.'],scope='Pins in listed current documents checked exactly; frozen historical crosslane stale reference reported explicitly. No transitive universal archive audit, unchanged expensive mathematical replay or campaign closure claimed.')
    evidence_ref=write('evidence-review-v1.json',evidence)
    print(json.dumps(dict(status='PASS-ADVISORY',selection=selected_review,local_binding=local_ref,evidence=evidence_ref,current_pins=len(exact_refs),historical_stale_pin_occurrences=stale_occurrences)))


if __name__=='__main__':
    main()
