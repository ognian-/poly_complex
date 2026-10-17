"""Reconcile exact public receipts without replaying mathematical work."""
from pathlib import Path
from hashlib import sha256
import json

ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
def load(path):return json.loads((ROOT/path if isinstance(path,str)else path).read_bytes())
def pin(path):
    p=ROOT/path if isinstance(path,str)else path;b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(name,value):
    p=OWN/name;b=(json.dumps(value,sort_keys=True,indent=2)+'\n').encode()
    assert not p.exists()or p.read_bytes()==b
    p.write_bytes(b);return pin(p)

inputs=[
 'campaign-code/theory429/public-execution/review-v1.json',
 'campaign-code/theory429/public-execution/seal-v1.json',
 'campaign-code/theory429/public-execution/services-v1/service-review.json',
 'campaign-code/theory429/public-execution/search-v1/search-review.json',
 'campaign-code/theory429/public-execution/manual-v1/review.json',
 'campaign-code/theory429/public-execution/context-delta-inspection-v1.json',
 'campaign-code/theory429/review-publication/context-probes-v1/validation-v1.json',
 'campaign-code/theory429/root/context-frontend-admission-v1.json',
 'campaign-code/theory429/root/current-alias-activation-v1.json',
 'campaign-code/theory429/root/public-validation/native-review-v1.json',
 'campaign-code/theory429/review-publication/installed-byte-review-v1.json']
checked={}
def verify_refs(x):
    if isinstance(x,dict):
        if {'path','bytes','sha256'}<=x.keys()and not Path(x['path']).is_absolute():
            p={k:x[k]for k in ['path','bytes','sha256']}
            if p['path']not in checked:assert pin(p['path'])==p,p['path'];checked[p['path']]=p
            else:assert checked[p['path']]==p
        for key,v in x.items():
            if key=='previous_aliases':
                for name,old in v.items():
                    previous='theory428-search-current-v1.json'if name=='search-current.json'else'theory428-search-manual-v1.md'
                    historical=pin(previous)
                    assert all(old[k]==historical[k]for k in ['bytes','sha256'])
            else:verify_refs(v)
    elif isinstance(x,list):
        for v in x:verify_refs(v)
for path in inputs:verify_refs(load(path))

services=load(inputs[2]);search=load(inputs[3]);manual=load(inputs[4]);context=load(inputs[6]);native=load(inputs[9])
assert services['status']=='PASS'and services['positive_changed_cases']==28 and services['hostile_cases']==48
assert len(services['cases'])==76 and all(c['pass_check']for c in services['cases'])
for c in services['cases']:
    stdout=(ROOT/c['stdout']['path']).read_bytes();stderr=(ROOT/c['stderr']['path']).read_bytes()
    q=json.loads(stdout or stderr)
    if c['case']in ['positive','changed']:
        assert c['exit_code']==0 and q['status']=='checked'and q['output']['child_output']['status']=='PASS'
    else:assert c['exit_code']==2 and q['status']in ['guard-rejected','rejected']
assert search['status']=='PASS-WITH-EXPLICIT-GUARDS'and search['measured_new_records']==35 and search['measured_cumulative_records']==4134
batch=load(search['persistent_full_backend_query_batch']['stdout']['path'])
assert batch['status']=='PASS'and batch['exact_query_count']==35
selection=load('atlas-deltas/theory429/reviewed-records-v1.json')['records'];byid={r['id']:r for r in selection}
assert {x['question']for x in batch['queries']}==set(byid)
for q in batch['queries']:
    assert q['passed']and all(q['field_checks'].values())
    found=q['result']['matches'][0];assert found['id']==q['question']and found['exact_address']
    r=found['record'];base=byid[r['id']]
    for k in ['actual_receiver','statement','remaining_operand','next_exact_test','callable_services','authority_class']:assert r.get(k)==base.get(k)
    assert r['automatic_promotions']==0 and r['semantic_executable']is False and r['full_parent_closed']is False
assert manual['status']=='PASS'and all(c['pass_check']for c in manual['commands'])
assert context['status']=='PASS'and context['actual_cli_checks']==13
assert native['status']=='PASS'and all(c['exit_code']==0 for c in native['rows'])
n=load(native['rows'][1]['stdout']['path'])
assert n['current_native_admission_checked_before_and_after']and n['historical_verifiers_unmodified']and n['automatic_promotions']==0
assert n['result']['result']['result']['status']=='constructed'and n['result']['result']['result']['checker_calls']==2
cfg=pin('theory429-search-current-v2.json');man=pin('theory429-search-manual-v2.md')
assert native['current_configuration']==context['configuration']==cfg and native['current_manual']==context['manual']==man
assert(ROOT/'search-current.json').read_bytes()==(ROOT/cfg['path']).read_bytes()
assert(ROOT/'search-manual.md').read_bytes()==(ROOT/man['path']).read_bytes()
assert load(inputs[7])['status']=='ADMITTED-CONTEXT-ONLY'
previous=load('theory429-search-current-v1.json');current=load(cfg['path'])
for field in ['reviewed_frontier','current_written_atlas','current_written_grammar','current_written_coordinates','data','backend','entrypoint','runtime_revision']:assert previous[field]==current[field]
for field in ['manifest','admission','services','native_ports','registry_version']:assert previous['checked_source_services'][field]==current['checked_source_services'][field]

report=dict(schema='Theory429CurrentPublicExecutionIndependentReview-v1',status='PASS-WITH-EXPLICIT-GUARDS',
 current_configuration=cfg,current_manual=man,root_adjudicated=False,automatic_promotions=0,
 review_scope='Installed publication, actual public evidence and the additive current-v2 contract-context frontend. Mathematical admission and canonical campaign closure remain distinct.',
 inputs=[pin(p)for p in inputs],current_aliases_match_immutable_v2=True,root_context_admission_verified=True,
 verified_evidence_pin_count=len(checked),historical_alias_pins_checked_against_immutable428_snapshots=True,
 findings=[
  dict(id='installed-byte-and-admission-integrity',status='PASS',result='All36 installed outputs equal the root-admitted stage.35 current records and all368 service decisions match exact hashes. The entropy contract removes the obsolete PF/Hilbert guard.'),
  dict(id='actual-public-written-and-service-execution',status='PASS',result='All35 new IDs return exact current receiver, statement, residual, next-test, authority and callable-service fields.14 new services are discoverable and linked;28 positive/changed and48 hostile calls pass.4134 written records and368 services are measured.'),
  dict(id='current-v2-metadata-transfer',status='PASS',result='V1 public written and arithmetic evidence remains applicable: atlas, grammar, coordinates, reviewed loader specification, service registry/admission and native data are exactly unchanged in v2. Only service receipt context and documentation/pins change.'),
  dict(id='context-frontend-current-execution',status='PASS',result='13 CLI checks establish verbatim admitted guards/evidence, raw entropy output preservation, exact status/exit behavior, malformed-input and cross-operation rejection, helper-pin and unknown-ID rejection, and unchanged t384-angular qualification. The sole harness difference is an explicitly retained interpreter alias resolving to the same executable.'),
  dict(id='documented-native-and-manual-entrypoints',status='PASS',result='Actual corpus and logical-ledger recipes pass. The current-v2 native policy view constructs the inherited target with2 checker calls, pre/post admission checks and unchanged historical verifiers. There are0 new native constructors.'),
  dict(id='entropy-output-visibility',status='RESOLVED',result='The ordinary-head-trace versus normalized-M81 correction now appears directly in admitted_service_context beside the preserved historical child density prose. No numerical value is relabelled.'),
  dict(id='successor-lifecycle',status='RETAINED-ROOT-OBLIGATION',result='The complete430 successor must project lifecycle fields directly for all8575 consumers, including5 consumers of2 completed local questions. The advisory fixture and root addendum are retained; no430 opening or broader parent closure is inferred.')],
 current_counts=dict(written_records=4134,scoped_written=3888,pending_written=246,new_written_records=35,checked_services=368,new_checked_services=14,actual_new_service_cases=76,new_exact_ID_queries=35,current_context_cli_cases=13,new_native_rules=0,new_native_interfaces=0),
 successor_fixture=pin('campaign-code/theory429/review-publication/successor-lifecycle-expectations-v1.json'),
 remaining=['Root canonical segmented campaign closure, complete unopened430 successor, final reconciled effort, coherent commit and push.','Finish authorized430–433 and the six-campaign aggregate review before completing the enclosing goal.'],
 limits=['Written retrieval is not a new executable constructor. Separately callable checks do not supply missing original geometric receivers.','Historical Source queries still refuse changed live AGENTS.md as documented. No-hit is bounded by its frozen library/query/display scope.','Pre/post dependency checks are not atomic snapshots or A-B-A mutation-history guarantees.','This software/publication review does not independently reprove mathematical source results or certify novelty.'])
rr=put('public-execution-review-v1.json',report)
er=put('effort-supplement-v2.json',dict(schema='Theory429AdvisoryEffortSupplement-v2',incremental_substantive_attention_minute_equivalents=10,previous_attention_minute_equivalents=23,current_total_attention_minute_equivalents=33,uncertainty_fraction=0.35,paper_to_execution_minute_equivalents=0,role='Installed-byte review, bounded public-context checks, receipt/code review and final reconciliation; source-free.',waiting_and_subprocess_runtime_not_counted=True,arithmetic_or_source_consumer_multiplication_credit=0,automatic_promotions=0))
files=[pin(p)for p in sorted(OWN.rglob('*'))if p.is_file()and p.name!='seal-supplement-v2.json']
sr=put('seal-supplement-v2.json',dict(schema='Theory429ReviewPublicationSupplementSeal-v2',previous_seals=[pin('campaign-code/theory429/review-publication/seal-v1.json'),pin('campaign-code/theory429/review-publication/seal-supplement-v1.json')],files=files,public_execution_review=rr,effort=er,automatic_promotions=0,canonical_closure_and_clean_push_not_inferred=True))
print(json.dumps(dict(status=report['status'],review=rr,seal=sr,effort=er,verified_evidence_pins=len(checked)),indent=2))
