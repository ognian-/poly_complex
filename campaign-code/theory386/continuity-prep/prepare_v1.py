"""Read-only predecessor capture and compact Theory386 addressing; no research authority."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import importlib.util
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
BASELINE = '1b5bec63bb3a65128ddc6cb0cf6b55350150dac1'
CAP = 100_000_000

def require(ok, msg):
    if not ok: raise ValueError(msg)

def canonical(v):
    return (json.dumps(v, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False)+'\n').encode()

def pin(path):
    p = (ROOT/path).resolve(); require(p.is_relative_to(ROOT), 'Uncontained pin')
    raw=p.read_bytes(); return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())

def read(ref):
    require(pin(ref['path']) == {k:ref[k] for k in ('path','bytes','sha256')}, 'Changed pin '+ref['path'])
    return json.loads((ROOT/ref['path']).read_bytes())

def baseline_bytes(path):
    return subprocess.check_output(['git','show',BASELINE+':'+path],cwd=ROOT)

def freeze_raw(name,raw):
    require(len(raw)<CAP,'Artifact exceeds Git cap')
    p=OUT/name; p.parent.mkdir(parents=True,exist_ok=True)
    require(not p.exists() or p.read_bytes()==raw,'Refusing frozen overwrite '+name)
    p.write_bytes(raw);return pin(str(p.relative_to(ROOT)))

def freeze(name,v): return freeze_raw(name,canonical(v))

def main():
    require(subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()==BASELINE,'Opening HEAD changed')
    pointer_raw=baseline_bytes('research-frontier-current.json')
    pointer=json.loads(pointer_raw)
    pointer_ref=freeze_raw('predecessor-pointer-at-baseline-v1.json',pointer_raw)
    require(pointer['active_campaign']==385 and pointer['active_campaign_status']=='actual-clean-closed','Wrong predecessor')
    completion_ref=pointer['chain_completion'];completion=read(completion_ref)
    require(completion['goal_scope_achieved'] is True and completion['next_campaign_executed'] is False,'Previous chain not completed')
    closure_ref=pointer['actual_clean_closure'];closure=read(closure_ref)
    require(closure['campaign']==385 and closure['clean_tree'] is True and closure['status_porcelain']=='','Predecessor closure not clean')
    subprocess.run(['git','merge-base','--is-ancestor',closure['synthesis_commit'],BASELINE],cwd=ROOT,check=True)
    scope_ref=pointer['commitment_scope'];scope=read(scope_ref)
    require((ROOT/scope_ref['path']).read_bytes()==baseline_bytes(scope_ref['path']),'Scope differs from baseline')
    require(scope_ref['bytes']<CAP,'Scope cap')
    view=read(scope['operative_binding_view']);life=read(scope['local_debt_lifecycle'])
    operative={tuple(x) for x in view['operative_pairs']};done={tuple(x) for x in view['completed_local_pairs']}
    historical={tuple(x) for x in view['all_historical_pairs']}
    require(len(operative)==len(view['operative_pairs']) and not operative&done and operative|done==historical,'Bad binding partition')
    require(done=={(x['commitment_id'],x['facet_id']) for x in life['completed_bindings']},'Completed input mismatch')
    qs=scope['questions'];parents={q['commitment_id'] for q in qs}
    require(parents==set(scope['must_attempt_commitment_ids'])==set(scope['carried_commitment_ids']),'Parent loss')
    pub_ref=pointer['active_publication'];pub=read(pub_ref)
    role_ref=pub['root_input_versions'];roles=read(role_ref)
    require(roles['root_adjudicated'] is True and roles['automatic_promotions']==0,'Role authority')
    for ref in roles['inputs'].values():read(ref)
    for role in ('selected_records','reviewed_mathematics','record_assembly'):
        require(roles['inputs'][role]['path'].endswith('-v2.json'),'Stale current role '+role)
    portfolio_ref=roles['inputs']['successor_portfolio'];portfolio=read(portfolio_ref)
    records=read(roles['inputs']['selected_records'])['records']
    published=read(pub['records']); published=published.get('records',published) if isinstance(published,dict) else published
    require({r['id'] for r in records}=={r['id'] for r in published},'Published/current IDs differ')
    coverage_ref=pointer['current_receiver_coverage'];coverage=read(coverage_ref)
    rows={(r['commitment_id'],r['facet_id']):r for r in coverage['rows']}
    require(coverage['root_adjudicated'] is True and set(rows)==operative,'Incomplete latest coverage')
    for row in rows.values():
        require(row['primary_binding_pass'] and row['primary_facet_pass'] and row['review_qualifications'] and row['current_residual'] is not None,'Missing pass/review/residual')
    ledger_raw=baseline_bytes('discovery-frontier/commitments-v1.jsonl')
    ledger_pin=dict(path='discovery-frontier/commitments-v1.jsonl',bytes=len(ledger_raw),sha256=sha256(ledger_raw).hexdigest())
    require((ROOT/ledger_pin['path']).read_bytes().startswith(ledger_raw),'Ledger lost baseline prefix')
    manifest_ref=pointer['frontier_manifest'];manifest=read(manifest_ref)
    require(manifest['event_count']==len(ledger_raw.splitlines())==scope['opening_event_count'],'Ledger count mismatch')
    require(manifest['event_prefix']==ledger_pin and manifest['successor']==scope_ref,'Ledger/successor pin mismatch')
    work_ref=pin('theory385-work-evidence-manifest-v1.json');works=read(work_ref)
    first_work=max(int(w['path'][5:-3]) for w in works['works'])+1
    registry=read(pub['checked_service_registry'])
    # Count all immutable reviewed libraries directly without invoking research search.
    library=read(pub['search_library']);allrecords=[]
    for item in library['libraries']:
        rr=read(item['records']);allrecords.extend(rr['records'] if isinstance(rr,dict) else rr)
    statuscounts=Counter(r.get('record_kind') for r in allrecords)
    counts=dict(parents=len(parents),facets=len({f for _,f in operative}),bindings=len(operative),completed_inputs=len(done),contexts=sum(len(q['current_facet_receiver_interpretations']) for q in qs),source_actions=sum(len(q.get('accepted_pending_source_actions_from_theory368',[])) for q in qs),new_prior_scoped_clauses=len(records),newest_root_successor_tests=len(portfolio['tests']))
    require(counts==dict(parents=63,facets=557,bindings=2298,completed_inputs=86,contexts=5307,source_actions=46,new_prior_scoped_clauses=37,newest_root_successor_tests=50),'Unexpected preserved counts')
    require(len(ledger_raw.splitlines())==2052 and first_work==42013 and len(registry['services'])==88,'Unexpected opening indices')
    require(len(allrecords)==755 and pub['cumulative_scoped']==510 and pub['cumulative_pending']==245,'Unexpected search split')
    old_bundle_pin=json.loads((ROOT/'campaign-code/theory385/continuity-prep/bundle-pin-v1.json').read_text());old_bundle=read(old_bundle_pin)
    assignment=read(next(iter(old_bundle['assignments'].values())))
    docs=dict(latest_complete_coverage=coverage_ref,latest_residual_decisions=roles['inputs']['residual_decisions'],latest_residual_handoff=roles['inputs']['residual_handoff'],latest_scoped_records=pub['records'],latest_successor_test_portfolio=portfolio_ref,latest_authoritative_input_roles=role_ref,latest_selected_input=roles['inputs']['selected_records'],latest_reviewed_mathematics=roles['inputs']['reviewed_mathematics'],latest_record_assembly=roles['inputs']['record_assembly'],latest_source_association_correction=pin('campaign-code/theory385/root/source-association-correction-v1.json'),latest_additive_analytic_qualifications=portfolio['additive_analytic_source_qualifications'],latest_additive_geometry_qualifications=portfolio['additive_geometry_review_qualifications'],latest_special_stein_qualification=portfolio['special_stein_facet_qualification'])
    spec=dict(campaign=386,predecessor_scope=scope_ref,execution_scope=scope_ref,previous_inventory=old_bundle['inventory'],ownership_crosswalk=assignment['assignment_crosswalk'],current_adjudication_documents=docs)
    capture=dict(schema='StandaloneCampaignPreparation-v1',campaign=386,previous_campaign=385,successor_campaign=387,automatic_promotions=0,root_opening_required=True,root_adjudicated=False,successor_opened=False,goal_complete=False,campaign_goal_artifact_required_before_root_opening=True,previous_chain_goal_complete=True,previous_chain_completion=completion_ref,repository_commit=BASELINE,actual_predecessor_closure=closure_ref,predecessor_pointer=pointer_ref,predecessor_pointer_original_path='research-frontier-current.json',historical_metadata_qualification='The predecessor enclosing_goal_still_active flag belongs to the completed381–385 chain. It is not operative goal state for standalone386. Current root role map takes precedence over stale selected-v1 inner references, under the pinned source-only correction.',complete_predecessor_scope=scope_ref,previous_bundle=old_bundle_pin,ledger_prefix=ledger_pin,ledger_events=len(ledger_raw.splitlines()),counts=counts,previous_publication=pub_ref,previous_work_manifest=work_ref,first_work_number=first_work,previous_checked_service_count=len(registry['services']),checked_service_prefix=pub['checked_service_registry'],previous_frontier_manifest=manifest_ref,next_manifest_version=52,current_manual=pointer['current_manual'],current_search=pointer['operational_search'],current_root_input_versions=role_ref,search_counts=dict(total=755,scoped=510,pending=245,native_rules=427,native_interfaces=439),inventory_spec=spec,opening_overlay=dict(campaign=386,root_adopted=False,opening_event_count=2052,opening_prefix={k:ledger_pin[k] for k in ('bytes','sha256')},full_question_scope=scope_ref,goal_complete=False,actual_research_review_publication_and_closure_required=True),blind_lane='Fresh four-client blind packet must freeze before expected conclusions, research search, or corpus roles.',paper_execution='At least one quarter of substantive effort; root declares and reconciles actual implementation.',preparation_scope='Evidence addressing only; no mathematical replay, source consumption, search, admission, ledger writes or goal transition.')
    capture_ref=freeze('predecessor-capture-v1.json',capture)
    freeze('input-spec-v1.json',spec)
    dep=json.loads((ROOT/'campaign-code/theory381-385/continuation-prep/dependencies-v1.json').read_text())
    for name in ('read_successor_inventory_draft_v1','build_successor_inventory_draft_v1'):
        ref=dep[name];require(pin(ref['path'])==ref,'Changed builder dependency')
        mspec=importlib.util.spec_from_file_location(name,ROOT/ref['path']);mod=importlib.util.module_from_spec(mspec);sys.modules[name]=mod;mspec.loader.exec_module(mod)
    bundle_pin=sys.modules['build_successor_inventory_draft_v1'].build_inventory(**spec,output_dir=OUT/'generated',repo_root=ROOT)
    freeze('bundle-pin-v1.json',bundle_pin)
    freeze('adapter-input-v1.json',dict(schema='CurrentCampaignInventoryAdapter-v1',campaign=386,previous_campaign=385,capture=capture_ref,bundle=bundle_pin,root_adjudicated=False,automatic_promotions=0))
    freeze('dependencies-v1.json',dep)
    freeze('opening-verification-v1.json',dict(schema='Theory386OpeningReadOnlyVerification-v1',baseline=BASELINE,counts=counts,ledger_events=2052,first_work_number=42013,next_manifest_version=52,checked_services=88,reviewed_records=len(allrecords),record_kind_counts=dict(statuscounts),current_authoritative_roles=role_ref,largest_referenced_artifact_bytes=scope_ref['bytes'],no_large_scope_copy=True,mathematics_executed=False,source_reads=0,search_queries=0,automatic_promotions=0))
    print(json.dumps(dict(capture=capture_ref,bundle=bundle_pin,counts=counts),sort_keys=True))

if __name__=='__main__':main()
