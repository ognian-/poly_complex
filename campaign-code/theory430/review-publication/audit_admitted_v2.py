"""Independent admitted-data continuity and runtime-policy audit.

Only this review directory is writable. This does not install or promote data.
"""
from pathlib import Path
from hashlib import sha256
import argparse, gzip, json, sys

ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
checks=[]; pins={}; cache={}
def check(name,ok,detail=None): checks.append(dict(name=name,passed=bool(ok),detail=detail))
def pin(path):
    p=Path(path);p=p if p.is_absolute() else ROOT/p
    b=p.read_bytes();r=dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest());pins[r['path']]=r;return r
def read(path):
    p=Path(path);p=p if p.is_absolute() else ROOT/p
    if p not in cache:
        pin(p);b=p.read_bytes();cache[p]=json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
    return cache[p]
def checked(p):
    check('pin:'+p['path'],pin(p['path'])==p);return read(p['path'])
def resolve(r):
    j=checked(r['manifest'])
    for t in r['json_pointer'].split('/')[1:]:
        t=t.replace('~1','/').replace('~0','~');j=j[int(t)] if isinstance(j,list) else j[t]
    return j
def byid(rows,key='id'):return {r[key]:r for r in rows}

p=argparse.ArgumentParser();p.add_argument('--root-report',required=True);p.add_argument('--source-report',required=True);p.add_argument('--assembly',required=True);p.add_argument('--config');p.add_argument('--successor');p.add_argument('--version',type=int,required=True);a=p.parse_args()
scope=read('campaign-code/theory430/opening-engineering/scope-v1.json');rr=read(a.root_report);sr=read(a.source_report);ar=read(a.assembly)
check('root-admitted-normalization',rr['status']=='ROOT-ADMITTED-NORMALIZATION')
sel=checked(rr['outputs']['selected-records-input']);records=sel['records'];ids={r['id'] for r in records}
check('39-records-explicit-families',len(records)==len(ids)==39 and all(r['canonical_family_id'] and r['family_kind'] in ['software','mathematical'] for r in records))
check('record-authority',all(r['root_adjudicated'] is True and r['semantic_executable'] is False and r['native_ports']==0 and r['automatic_promotions']==0 and r['full_parent_closed'] is False for r in records))
check('root-family-counts',len({r['canonical_family_id'] for r in records})==sel['canonical_family_clusters'])
oldc=checked(scope['completed_scoped_operand_metadata'])['rows'];completed=checked(rr['outputs']['completed-scoped-operands'])['rows']
check('145-completed-prefix-exact-39-added',len(oldc)==145 and completed[:145]==oldc and len(completed)==184)
q=checked(rr['outputs']['reviewed-record-receiver-qualifications'])['qualifications'];oldq=checked(scope['complete_current_inputs']['current_qualifications'])['qualifications'];qb=byid(q,'record_id')
check('949-qualifications-preserved-39-added',len(oldq)==949 and len(q)==988 and len(qb)==988 and set(byid(oldq,'record_id'))<=set(qb) and ids<=set(qb))
check('all-old-qualification-guards-retained',all(set(r.get('current_guards',[]))<=set(qb[r['record_id']]['current_guards']) for r in oldq))
for r in records:
    qual=qb[r['id']]
    check('current-qualified-fields:'+r['id'],qual['current_statement']==r['statement'] and qual['current_actual_receiver']==r['actual_receiver'] and qual['current_guards']==r['guards'] and qual['current_remaining_operand']==r['remaining_operand'] and qual['current_next_exact_test']==r['next_exact_test'])
services=read('campaign-code/theory430/publication-engineering/service-inputs-v1/candidate-service-contracts.json')['services'];serviceids={r['id'] for r in services};linked={s for r in records for s in r.get('callable_services',[])}
check('all18-services-discoverable-from-written-records',linked==serviceids,dict(linked=sorted(linked),missing=sorted(serviceids-linked),unknown=sorted(linked-serviceids)))
check('source-normalization-root-admitted',sr['status']=='ROOT-ADMITTED-NORMALIZATION' and sr['selected_records']==rr['outputs']['selected-records-input'])
alias=checked(sr['identity_admission'])['aliases'];oldalias=read('campaign-code/theory429/publication-engineering/source-inputs-v1/source-identity-adjudication.json')['aliases']
check('old-source-alias-prefix-preserved',all(alias.get(k)==v for k,v in oldalias.items()))
apps=checked(sr['applications'])['rows'];rb=byid(records)
check('26-source-classifications-explicit',len(apps)==26 and all(type(r['new_execution']) is bool for r in apps))
for r in apps:
    ns=sorted({n for k in r['record_ids'] for n in rb[k]['consumer_test_ordinals']})
    families=sorted({rb[k]['canonical_family_id'] for k in r['record_ids']})
    check('source-map:'+r['application_id'],r['consumer_test_ordinals']==ns and r['canonical_receiver_families']==families and (not r['new_execution'] or bool(r['record_ids'])) and r['per_consumer_execution_credit']==0)
check('complete-advisory-continuity-not-autoauthority',ar['status']=='COMPLETE-ADVISORY-ROOT-ADMISSION-REQUIRED' and not ar['blockers'] and ar['structural_coverage_only'] is True)
inp=checked(ar['input_manifest']);check('assembly-exact-admitted-selection',inp['root_selection']==rr['outputs']['selected-records-input'])
dh=checked(ar['outputs']['complete-discovery-handoff']);qs=dh['questions'];check('unique-complete-discoveries',len(qs)==len({r['id'] for r in qs}) and sum(len(r['tests']) for r in qs)==dh['current_consumer_pairs'])
closed=[r for r in qs if r['question_closed']]
check('exact3-local-completions8-consumers',len(closed)==3 and sum(len(r['tests']) for r in closed)==8 and all(r['full_parent_closed'] is False and r['broader_parent_closed'] is False for r in closed),[r['id'] for r in closed])
check('third-completion-exact-question',any(r['id']=='t429-root-original-quaternion-polarized-carrier-next' and r['tests']==[83,88,89] for r in closed))
supp=next(r for r in qs if r['id']=='t430-original-doubled-carrier-CM15-direction');check('CM15-supplement-pending-all7',supp['tests']==[17,38,60,68,83,88,89] and supp['question_closed'] is False)
check('all63-parents-2272bindings89tests-retained',ar['counts']['parents']==63 and ar['counts']['pending_bindings']==2272 and ar['counts']['tests']==89)
newq=[r for p in inp['extras']['discovery'] for r in checked(p)['questions']]
check('all-admitted-new-discoveries-carried',set(r['id'] for r in newq)<=set(r['id'] for r in qs))
check('DGR-persistent-question',any('dgr' in r['id'].lower() for r in newq))

if a.config:
    cfg=read(a.config);oldcfg=checked(scope['current_search_configuration']);spec=cfg['checked_source_services'];olds=oldcfg['checked_source_services']
    check('native-data-and-runtime-unchanged',all(cfg[k]==oldcfg[k] for k in ['data','runtime_revision','entrypoint']))
    check('actual-context-dispatcher-retained',spec['entrypoint']=='apoly/checked_source_service_context_429.py' and spec['dispatcher']==olds['dispatcher'] and spec['context_frontend_dependencies']==olds['context_frontend_dependencies'] and spec['admitted_context_in_execute'] is True)
    check('actual-current-qualifications',cfg['reviewed_frontier']['current_receiver_qualifications']==rr['outputs']['reviewed-record-receiver-qualifications'])
    reg=checked(spec['manifest']);oldreg=checked(olds['manifest']);check('386-services368-exact-prefix18added',len(reg['services'])==386 and reg['services'][:368]==oldreg['services'] and {r['id'] for r in reg['services'][368:]}==serviceids)
    serviceq=checked(reg['receiver_qualifications'])['qualifications'];servicebyid=byid(reg['services'])
    check('service-qualified-loader-exact-schema',all({'service_id','service_record_sha256','current_receiver_scope','affected_output_fields','historical_output_requires_qualification','original_cyclic_same_reference_claim_valid','evidence'}<=set(r) for r in serviceq))
    check('service-required-qualifications-exact-set',len(serviceq)==len({r['service_id'] for r in serviceq}) and {r['service_id'] for r in serviceq}==set(reg['required_qualification_service_ids']))
    for r in serviceq:
        body=json.dumps(servicebyid[r['service_id']],sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
        check('service-qualification-hash:'+r['service_id'],r.get('service_record_sha256')==sha256(body).hexdigest())
    check('installed39records-exact',read('atlas-deltas/theory430/reviewed-records-v1.json')['records']==records)
    written=[json.loads(line)['payload'] for line in (ROOT/'atlas-deltas/theory430/grammar.jsonl').read_text().splitlines()]
    check('grammar-service-links-exact',all(r.get('callable_services',[])==rb[r['receiver_record_id']].get('callable_services',[]) for r in written) and len(written)==39)
    check('manual-immutable-path',cfg['immutable_manual'].startswith('theory430-search-manual-v') and cfg['immutable_manual'].endswith('.md') and (ROOT/cfg['immutable_manual']).is_file())
    if (ROOT/'search-current.json').read_bytes()==(ROOT/a.config).read_bytes():
        check('active-manual-alias-exact',(ROOT/'search-manual.md').read_bytes()==(ROOT/cfg['immutable_manual']).read_bytes())

if a.successor:
    suc=read(a.successor)
    check('successor431-unopened-goal-active',suc['campaign']=='Theory431' and suc['campaign_opened'] is False and suc['successor_opened'] is False and suc['goal_complete'] is False and suc['enclosing_goal_still_active'] is True and suc['completed_campaigns']==[428,429,430] and suc['remaining_authorized_campaigns']==[431,432,433])
    check('successor-discovery-exact',suc['complete_current_inputs']['new_discovery_handoff']==ar['outputs']['complete-discovery-handoff'])
    check('successor-qualified-current-records-exact',suc['complete_current_inputs']['current_qualifications']==rr['outputs']['reviewed-record-receiver-qualifications'])
    check('successor-no-pending-addendum-loss',suc['counts']['current_discoveries']==len(qs) and suc['counts']['discovery_consumer_pairs']==dh['current_consumer_pairs'])
    oldledger=read('discovery-frontier/commitment-segments/manifest-v000012.json')
    pointer=read('discovery-frontier/commitments-current-v1.json');ledger=checked(pointer['manifest'])
    check('segmented-exact-prefix-and64-new-events',ledger['segments'][:-1]==oldledger['segments'] and ledger['logical']['events']==oldledger['logical']['events']+64)
    last=ledger['segments'][-1];check('new-segment-physical-size',last['events']==64 and last['bytes']<100_000_000 and pin(last['path'])=={k:last[k] for k in ['path','bytes','sha256']})
    events=[json.loads(line) for line in (ROOT/last['path']).read_text().splitlines()]
    check('one-change63-partial-attempts',len(events)==64 and events[0]['event']=='change' and all(r['event']=='attempt' and r['outcome']=='partial' and r['full_parent_closed'] is False for r in events[1:]))
    legacy=oldledger['segments'][0];check('legacy-ledger-exact-and-below100MB',pin(legacy['path'])=={k:legacy[k] for k in ['path','bytes','sha256']} and legacy['bytes']==99_934_546)

result=dict(schema='Theory430IndependentAdmittedPublicationReview-v1',status='PASS-WITH-EXPLICIT-GUARDS' if all(r['passed'] for r in checks) else 'FAIL',checks=len(checks),rows=checks,implementation=pin(__file__),inputs=list(pins.values()),configuration=pin(a.config) if a.config else None,successor=pin(a.successor) if a.successor else None,authority='Independent structural and authority-boundary review, not root mathematical admission. CLI execution reviewed separately.',automatic_promotions=0)
dest=OWN/f'admitted-review-v{a.version}.json';assert not dest.exists();dest.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(status=result['status'],checks=len(checks),failures=[r for r in checks if not r['passed']],output=pin(dest))))
