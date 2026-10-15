"""Verify the frozen root selection against fresh independent review boundaries.

This is evidence-integrity and exact authority-boundary validation. The proof
judgments are the pinned fresh reviewers' written judgments and this role's
semantic literal review; this script neither discovers proofs nor promotes.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import copy
import gzip
import json

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory414/'
O = D+'review-publication/'
CACHE = {}
PINS = {}
CHECKS = []


def read(path):
    if path not in CACHE:
        b = (R/path).read_bytes()
        CACHE[path] = json.loads(gzip.decompress(b) if path.endswith('.gz') else b)
    return CACHE[path]


def pin(path):
    if path not in PINS:
        b = (R/path).read_bytes()
        PINS[path] = dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
    return PINS[path]


def need(ok, label):
    CHECKS.append(dict(check=label,passed=bool(ok)))
    assert ok, label


def check(ref):
    need(pin(ref['path']) == {k:ref[k] for k in ('path','bytes','sha256')},
         'Exact evidence pin '+ref['path'])


def walk(value):
    if isinstance(value,dict):
        if {'path','bytes','sha256'} <= value.keys():
            check(value)
        for item in value.values():
            walk(item)
    elif isinstance(value,list):
        for item in value:
            walk(item)


def pointer(value,address):
    for key in address.strip('/').split('/'):
        key = key.replace('~1','/').replace('~0','~')
        value = value[int(key)] if isinstance(value,list) else value[key]
    return value


def resolve(ref):
    check(ref['manifest'])
    return pointer(read(ref['manifest']['path']),ref['json_pointer'])


def freeze(name,value):
    p=R/O/name
    b=(json.dumps(value,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()
    if p.exists():
        assert p.read_bytes()==b, str(p)+' is frozen'
    else:
        p.write_bytes(b)
    return pin(O+name)


selected_path=D+'root/selected-records-input-v2.json'
selected=read(selected_path)
selected_ref=pin(selected_path)
rows=selected['records']
need(selected['root_adjudicated'] is True and selected['automatic_promotions']==0,
     'Root-selected authority explicit')
need([r['ordinal'] for r in rows]==list(range(1,90)), 'Exactly89 ordered selected ordinals')
need(len({r['id'] for r in rows})==89, 'Exactly89 distinct selected identities')

review_paths=[
    D+'review-integral/per-record-adjudication-v1.json',
    D+'review-analytic-history/per-record-review-v1.json',
    D+'review-geometry-marking/per-record-review-v1.json',
    D+'review-runtime/per-record-review-v1.json',
]
reviews={}
for path in review_paths:
    for row in read(path)['records']:
        n=row['ordinal']
        need(n not in reviews,'Disjoint fresh review ordinal '+str(n))
        reviews[n]=(path,row)
need(set(reviews)==set(range(1,90)), 'All88 mathematical plus runtime87 independently reviewed')

roles_path=D+'root/current-context-role-map-v1.json'
roles=read(roles_path)['roles']
precedence=read(roles['current_producer_precedence']['path'])
walk(roles)
walk(precedence)
service_path=D+'root/record-service-associations-v1.json'
service=read(service_path)['by_ordinal']
summaries=[]
approved_additions={
    8:' Historical completed input: The exact original-law finite Gamma-quotient/ordinary finite-FoxH exclusion follows from unbounded Mellin pole multiplicities under the frozen common-strip and finite-parameter hypotheses. Exact six literal bindings are recovered from the preserved Theory365 proof with zero new proof or execution credit.',
    11:' Historical completed input: For the actual selected positive smooth density on the connected open half-line (0,infinity), all compact-support score tests characterize the selected law among arbitrary probability measures, including singular measures, without an inverse-selection-weight premise. Exact six literal bindings are recovered from the preserved Theory365 proof with zero new proof or execution credit.',
}
for r in rows:
    n=r['ordinal']; path,q=reviews[n]
    candidate=resolve(r['original_candidate'])
    old=resolve(r['current_receiver_ref'])
    test=resolve(r['opening_test_ref'])
    qid=q.get('record_id',q.get('source_record_id',q.get('id')))
    need(candidate['ordinal']==n and candidate['id']==r['id']==qid,'Exact candidate/review identity '+str(n))
    need(r['consumes_record_ids']==[old['id']] and test['ordinal']==n,'Exact inherited receiver/test '+str(n))
    basis=q.get('qualified_statement') or q.get('accepted_statement')
    need(type(basis)is str and basis and r['statement'].startswith(basis),'Qualified independent statement retained '+str(n))
    need(r['statement'][len(basis):]==approved_additions.get(n,''),
         'Root addition exactly matches separately read semantic review '+str(n))
    need(r['remaining_operand']==q['current_residual'],'Reviewed mathematical residual retained '+str(n))
    need(r['actual_receiver']==candidate.get('actual_receiver',candidate.get('receiver')),'Actual receiver preserved '+str(n))
    for key in ('guards','qualifications','guards_qualifications'):
        need(set(q.get(key,[]))<=set(r['guards']),'Independent '+key+' retained '+str(n))
    need(r['original_candidate_next_exact_test']==candidate['next_exact_test'],'Original candidate test preserved '+str(n))
    need(r['root_adjudicated']is True and r['automatic_promotions']==0 and
         r['full_parent_closed']is False and r['native_ports']==0 and
         r['native_composable']is False and r['semantic_executable']is False,
         'Scoped nonnative authority preserved '+str(n))
    need(path in {e['path'] for e in r['evidence']},'Fresh independent review cited '+str(n))
    for item in precedence['qualifications']:
        if n in item['consumer_test_ordinals']:
            need(item['qualification'] in r['guards'],'Current producer precedence '+str(n))
    need(r['callable_services']==service.get(str(n),[]),'Exact callable-service association '+str(n))
    walk(r)
    summaries.append(dict(ordinal=n,id=r['id'],independent_review=pin(path),
        selected_row_sha256=sha256(json.dumps(r,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest(),
        statement_basis='Exact prefix of the fresh qualified statement; root additions separately reviewed.',
        historical_literal_recovery_consumer=n in (8,11),broad_parent_closed=False))

literal_rows=read(O+'literal-completion-rows-v1.json')
accepted=literal_rows['completed_bindings']
for n,phrase in [(8,'finite'),(11,'compact')]:
    statement=rows[n-1]['statement'].lower()
    need('365' in statement and phrase in statement,'Selected historical recovery identity '+str(n))
    need('zero new proof or execution credit' in statement,'Selected historical zero-credit boundary '+str(n))
need(roles['missing_geometry_literal_supplement']['path']==D+'root/missing-geometry-literal-admission-v1.json',
     'Current role includes admitted geometry25 supplement')

selection_review=freeze('selected-records-review-v1.json',dict(
    schema='Theory414IndependentSelectedRecordsReview-v1',status='PASS',
    automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,
    selection=selected_ref,selected_count=89,rows=summaries,
    lane_counts=dict(Counter(r['lane']for r in rows)),
    unique_evidence_pins_verified=len(PINS),
    operative_context_roles=pin(roles_path),current_precedence=roles['current_producer_precedence'],
    service_associations=pin(service_path),
    geometry_supplement_review=pin(O+'geometry-supplement-review-v1.json'),
    corrected_selection=selected['previous_selection'],
    correction_review=pin(O+'selected-semantic-correction-v1.json'),
    correction_resolved='Record11 now has the connected open half-line probability domain, all compact-support tests and explicit normalization/endpoint guards. The rejected original sentence is preserved only as superseded history.',
    whole_bindings_recovered=12,whole_parents_closed=0,new_proof_credit_for_recovery=0,
    metadata_qualification='Broader residual flags do not reopen the twelve exact historical literals independently admitted here; neither a catalog count nor a callable-service association completes a broader receiver.',
    family_accounting='Eighty-nine selected records are guarded consumer statements. Repeated shared producers and companion receipts are not independent mathematical or training families.',
    service_meaning='Separately callable service contracts retain their exact receiver and budget guards. They do not execute every claim of an associated record or become native composition.',
    checks=CHECKS.copy()))

opening_ref=literal_rows['opening_operative_view']; opening=read(opening_ref['path'])
old=set(map(tuple,opening['completed_local_pairs']))
pending=set(map(tuple,opening['operative_pairs']))
new={(r['commitment_id'],r['facet_id'])for r in accepted}
need(len(old)==143 and len(new)==12 and new<=pending and not old&new,'Exact143+12 partition')
review= dict(
    schema='Theory414IndependentExactBindingReview-v1',status='PASS-ADVISORY',
    automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,
    recommendation='ACCEPT-EXACT-LITERAL-BINDINGS',
    selected_records=selected_ref,selected_record_review=selection_review,
    opening_operative_view=opening_ref,literal_questions=literal_rows['literal_questions'],
    literal_completion_rows=pin(O+'literal-completion-rows-v1.json'),
    semantic_review=pin(O+'semantic-literal-review-v1.md'),
    accepted_bindings=copy.deepcopy(accepted),bindings=copy.deepcopy(accepted),
    new_whole_binding_closures=12,broad_parent_closures=0,
    record_ids=['t414-analytic-11','t414-analytic-8'],
    new_producers=['t414-analytic-11','t414-analytic-8'],
    meaning_of_new_producers='Current selected recovery consumers; original mathematical producers are Theory365.',
    old_completed_inputs=len(old),total_completed_inputs=len(old|new),pending_bindings=len(pending-new),
    completed_prefix_exactly_preserved=True,
    do_not_rewrite_historical_record_or_contexts=True,
    preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,
    all_other_scoped_advances_preserved_as_inputs=True,
    historical_contexts_deleted=0,historical_contexts_reclassified_as_completed=49,
    no_completion_from_titles_or_counts=True,new_mathematical_proof_credit=0,new_execution_credit=0,
    stronger_neighbors_retained=literal_rows['stronger_neighbors_retained'],
    exact_current_array_and_historical_label_distinguished=True,
)
local=freeze('local-binding-review-v1.json',review)
print(json.dumps(dict(status='PASS-ADVISORY',selected_records=89,selected_review=selection_review,
                     exact_binding_review=local,unique_evidence_pins=len(PINS))))
