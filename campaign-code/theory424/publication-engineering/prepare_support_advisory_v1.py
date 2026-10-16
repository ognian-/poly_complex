#!/usr/bin/env python3
"""Derive compact capture/support proposals only inside this engineering directory.

Root adopts the support proposal by setting its two authority fields and saving
it under the explicit root role. This script never writes there or changes a
baseline, atlas, alias, ledger, goal, Git state or historical input.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,gzip,sys
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
D='campaign-code/theory424/'
E=D+'publication-engineering/'
sys.path.insert(0,str(ROOT/D/'publication-prep'))
from compact_questions_v1 import resolve_questions,current_contexts,context_inventory
from campaign_context_v1 import exact_pin,require,validate_baseline

def read(path):
    raw=(ROOT/path).read_bytes();return json.loads(gzip.decompress(raw)if path.endswith('.gz')else raw)
def pin(path):return exact_pin(ROOT,path)
def put(path,value):
    require(path.startswith(E),'Engineering advisory output boundary')
    raw=(json.dumps(value,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();target=ROOT/path
    require(not target.exists() or target.read_bytes()==raw,'Immutable advisory differs; use a new revision: '+path)
    target.write_bytes(raw);return pin(path)

def prepare_opening_review_qualification():
    official=read(D+'root/opening-canonical-check-v1.json');require(official['status']=='PASS' and official['all_pending_in_scope']is True,'Actual official opening check required')
    executed=read(D+'root/opening-validation-v1.json');require(executed['status']=='PASS' and executed['root_adjudicated'] is True and executed['execution_scope']==pin(D+'root/execution-scope-v1.json'),'Actual root opening execution differs')
    return put(E+'opening-review-provenance-qualification-v1.json',dict(schema='Theory424OpeningReviewProvenanceQualification-v1',status='EXPLICIT-NO-INDEPENDENT-OPENING-REVIEW-CLAIM',root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,independent_opening_review_performed=False,official_opening_check=pin(D+'root/opening-canonical-check-v1.json'),actual_opening_execution=pin(D+'root/opening-validation-v1.json'),root_opening_validation=pin(D+'root/opening-validation-v1.json'),root_opening_qualification=pin(D+'root/opening-qualification-v1.json'),root_helper_adoption=pin(D+'root/opening-qualification-v1.json'),implementation_lineage='The root adopted reviewed bounded opening adapters; that historical adapter review and current root/official checks do not constitute a fresh independent424 opening audit.',compatibility_role='The retained campaign_context_v1 opening_independent_review field pins this explicit qualification only. No independent-review status is inferred.',mathematical_execution_credit=0,source_execution_credit=0))

def build(scope_path,revision):
    prepare_opening_review_qualification()
    b=read('theory424-baseline.json');scope=read(scope_path);pointer_path=D+'root/predecessor-current-pointer-v1.json';pointer=read(pointer_path)
    questions=resolve_questions(scope);view=read(scope['operative_binding_view']['path'])
    pairs={tuple(p)for p in view['operative_pairs']};completed={tuple(p)for p in view['completed_local_pairs']}
    contexts=[(q['commitment_id'],row['facet_id'])for q in questions for row in current_contexts(q)]
    require(len(pairs)==len(view['operative_pairs']) and not pairs&completed,'Opening partition must be unique/disjoint')
    require(set(contexts)==pairs|completed,'Context occurrences do not exhaust opening exact pairs')
    portfolio=read(scope['current_execution_test_portfolio']['path']);tests=portfolio['tests']
    require(len({t['id']for t in tests})==len(tests),'Duplicate opening test')
    roles=read(pointer['root_input_versions']['path']);prior=read(roles['inputs']['successor_portfolio']['path']);sources=read(prior['source_followups']['path'])
    oldscope=read(b['predecessor_scope']['path']);oldtests=prior['tests']
    new_supplement_refs=scope['consumed_discussion_supplements'];historical_supplement_refs=scope['historical_consumed_discussion_supplements'];supplement_refs=new_supplement_refs+historical_supplement_refs;mandatory=[]
    for ref in supplement_refs:
        s=read(ref['path']);mandatory.extend(s.get('mandatory_question_ids',[r['persistent_question_id'] for r in s['commitments']]))
    # The root portfolio can rename scheduling IDs; every inherited/source test
    # must retain its exact semantic source pin, and each discussion ID occurs.
    oldmanifest=roles['inputs']['successor_portfolio']
    inherited=[t for t in tests if t.get('source',{}).get('manifest')==oldmanifest]
    require(len(inherited)==len(oldtests),'Inherited test source coverage differs')
    require({t['source']['json_pointer']for t in inherited}=={'/tests/'+str(i)for i in range(len(oldtests))},'Inherited test source pointer set differs')
    new=[t for t in tests if t not in inherited]
    require(not new,'Current424 opening conserves inherited tests; no added test slots')
    require(set(mandatory)==set(scope['mandatory_discussion_question_ids']),'Mandatory discussion identities differ')
    discussion_consumers=sum(len(c['consumer_test_ordinals']) for ref in supplement_refs for c in read(ref['path'])['commitments'])
    require(discussion_consumers>0,'Accepted discussion consumer set must be retained')
    previous_frontier=read(pointer['frontier_manifest']['path']);ledger=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes()
    prefix=dict(path='discovery-frontier/commitments-v1.jsonl',**scope['opening_prefix'])
    raw=ledger[:prefix['bytes']];require(sha256(raw).hexdigest()==prefix['sha256'],'Scope ledger prefix differs')
    suffix=raw[b['ledger_prefix']['bytes']:]
    search=pointer['operational_search'];manual=pointer['current_manual'];cfg=read(search['path'])
    workpath='theory423-work-evidence-manifest-v1.json';works=read(workpath)['works'];first=max(int(w['path'][5:-3])for w in works)+1
    counts=dict(parents=len(questions),bindings=len(pairs),facets=len({f for _,f in pairs}),completed_inputs=len(completed),contexts=len(contexts),pending_contexts=sum(p in pairs for p in contexts),completed_contexts=sum(p in completed for p in contexts),mandatory_tests=len(tests),source_actions=len(sources['source_actions']),additional_source_followups=len(sources['additional_source_followups']),inherited_clauses=len(prior.get('complete_consumption_mapping',[])))
    current_inputs=dict(scope['complete_current_inputs']);inputs=dict(current_root_roles=pointer['root_input_versions'],portfolio=roles['inputs']['successor_portfolio'],literal_and_supplemental_sources=prior['source_followups'],operative_binding_view=scope['operative_binding_view'],local_debt_lifecycle=roles['inputs']['local_debt_lifecycle'],full_scope=b['predecessor_scope'],current_coverage=pointer['current_receiver_coverage'])
    capture=dict(schema='Theory424PublicationOpeningCapture-v1',campaign=424,previous_campaign=423,successor_campaign=425,automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,repository_commit=b['repository_commit'],goal=b['goal'],baseline=pin('theory424-baseline.json'),execution_scope=pin(scope_path),opening_validation=pin(D+'root/opening-validation-v1.json'),opening_qualification=pin(D+'root/opening-qualification-v1.json'),predecessor_pointer=pin(pointer_path),complete_predecessor_scope=b['predecessor_scope'],accepted_discussion_supplements=new_supplement_refs,historical_consumed_discussion_supplements=historical_supplement_refs,prebaseline_pending_discussion_supplements=b['pending_discussion_supplements'],discussion_registration=scope['discussion_registration'],pre_opening_ledger_prefix=b['ledger_prefix'],ledger_prefix=prefix,ledger_events=scope['opening_event_count'],opening_ledger_suffix_events=len(suffix.splitlines()),opening_ledger_suffix_sha256=sha256(suffix).hexdigest(),previous_ledger_suffix_events=scope['opening_event_count']-previous_frontier['event_count'],previous_frontier_manifest=pointer['frontier_manifest'],checked_service_prefix=pointer['checked_source_services'],previous_checked_service_count=len(read(pointer['checked_source_services']['path'])['services']),previous_publication=pointer['active_publication'],previous_work_manifest=pin(workpath),actual_predecessor_closure=pointer['actual_clean_closure'],predecessor_clean_baseline_observation=b['baseline_observation'],current_search=search,current_manual=manual,written_atlas=cfg['current_written_atlas'],written_grammar=cfg['current_written_grammar'],coordinates=pin('theory423-coordinate-delta.json'),first_work_number=first,predecessor_root_inputs=roles['inputs'],inputs=inputs,counts=counts,current_execution_test_portfolio=scope['current_execution_test_portfolio'],mandatory_discussion_question_ids=mandatory,discussion_contexts=context_inventory(scope)['discussion_context_addendum'],source_obligations=prior['source_followups'])
    capture.update(opening_engineering_validation=pin(D+'root/opening-qualification-v1.json'), opening_independent_review=pin(E+'opening-review-provenance-qualification-v1.json'), actual_opening_execution=pin(D+'root/opening-validation-v1.json'), authoritative_opening_roles=pin(D+'root/opening/seal-v1.json'))
    capture.update(opening_independent_review_performed=False,opening_independent_review_role_semantics='Compatibility field pins the explicit no-independent-opening-review provenance qualification, not an independent audit.',official_opening_check=pin(D+'root/opening-canonical-check-v1.json'),discussion_consumer_pairs=discussion_consumers)
    capture.update(authorized_campaigns=b['authorized_campaigns'], requested_campaign_count=b['requested_campaign_count'], campaign_index=b['campaign_index'])
    from campaign_authorization_v1 import validate_batch_authorization
    validate_batch_authorization(scope,capture,b)
    validate_baseline(b,capture)
    require((capture['previous_campaign'],capture['campaign'],capture['successor_campaign'])==(423,424,425),'Exact predecessor/current/successor required')
    capture_ref=put(E+f'opening-capture-advisory-v{revision}.json',capture)
    support=dict(schema='Theory424PublicationSupport-v1',root_adjudicated=False,adjudicated_by=None,root_adoption_required=True,automatic_promotions=0,baseline=pin('theory424-baseline.json'),capture=capture_ref,implementation=pin(D+'publication-prep/campaign_context_v1.py'),intended_root_destination=D+'root/publication-support-v1.json',authority='Engineering recommendation only; root must explicitly adopt after review. No mathematics inferred.')
    support_ref=put(E+f'publication-support-proposal-v{revision}.json',support)
    import campaign_context_v1 as context
    original_loader=context.load_support
    try:
        context.load_support=lambda root=ROOT:dict(support,root_adjudicated=True,adjudicated_by='root',root_adoption_required=False)
        actual=context.load_capture(ROOT)
        require(actual['counts']==counts and actual['previous_checked_service_count']==capture['previous_checked_service_count'],'Virtual root-adoption operational view differs')
    finally:context.load_support=original_loader
    validation=put(E+'publication-support-validation-v'+str(revision)+'.json',dict(schema='Theory424PublicationSupportValidation-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,capture=capture_ref,support_proposal=support_ref,virtual_root_adoption_only=True,current_context_validator=pin(D+'publication-prep/campaign_context_v1.py'),actual_scope=pin(scope_path),opening_counts=counts,independent_opening_review_performed=False,no_authoritative_destination_written=True,mathematical_execution_credit=0,source_execution_credit=0))
    return dict(status='PASS-ADVISORY',capture=capture_ref,support_proposal=support_ref,validation=validation,counts=counts,authority_destinations_written=[],automatic_promotions=0)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--scope',default=D+'root/execution-scope-v1.json');p.add_argument('--revision',type=int,default=1);a=p.parse_args();require(a.revision>0,'Positive revision required');print(json.dumps(build(a.scope,a.revision),indent=2))
