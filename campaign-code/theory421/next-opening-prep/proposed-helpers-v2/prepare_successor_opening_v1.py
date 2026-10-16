#!/usr/bin/env python3
'Read-only422 opening/role-routing proposal from actual clean closed421.\n\nNo --apply, no output files, no goal mutation, no blind/source work. Root can\nadopt the generated views after fresh422 blind and mathematical adjudication.\nNo input PASS or authority flag is recast as a new execution result.\n'
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
from functools import lru_cache
import argparse,copy,gzip,importlib.util,json,re,subprocess,sys
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir())
E=Path(__file__).resolve().parent
sys.path.insert(0,str(E))
from opening_completeness_v1 import literal_role_views,discovery_role_views

def need(ok,message):
 if not ok:raise ValueError(message)
def raw(path):
 need(type(path)is str and not Path(path).is_absolute()and '..'not in Path(path).parts and str(Path(path))==path,'Canonical repository input required')
 p=R/path;need(p.resolve()==p and not p.is_symlink(),'Symlinked input');return p.read_bytes()
def pin(path):
 b=raw(path);return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):
 b=raw(path);return json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
@lru_cache(maxsize=None)
def verified(path,size,digest):
 need(pin(path)==dict(path=path,bytes=size,sha256=digest),'Exact input pin changed');return read(path)
def checked(ref):
 need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact input pin required')
 return verified(ref['path'],ref['bytes'],ref['sha256'])
def same_goal(old,new):
 need(old.get('status')==new.get('status')=='active','Enclosing goal must remain active')
 need(all(old[k]==new[k]for k in ('threadId','createdAt','objective')),'Different enclosing goal')
 need('418'in old['objective']and'422'in old['objective'],'Wrong five-campaign objective')
def validate_ready(pointer,ready,head):
 need(pointer.get('active_campaign')=='Theory421'and pointer.get('active_campaign_status')=='actual-clean-closed','Theory421 is not actually closed')
 need(pointer.get('authorized_campaigns')==[418,419,420,421,422]and pointer.get('campaign_index')==4,'Wrong enclosing batch/index')
 need(pointer.get('goal_complete')is False and pointer.get('enclosing_goal_still_active')is True,'Enclosing goal must remain active')
 need(ready.get('status')=='PASS'and(ready.get('campaign'),ready.get('successor_campaign'))==(421,422),'Exact421 final readiness required')
 for k in ('clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor'):
  need(ready.get(k)is True,'Unmet final closure gate: '+k)
 need(ready.get('head')==ready.get('upstream_head')==ready.get('remote_head')==head,'Head/upstream/live remote differ')
 need(ready.get('goal_complete')is False and ready.get('enclosing_goal_still_active')is True,'Final readiness closed the enclosing goal')
 need(ready.get('automatic_promotions')==0 and ready.get('repository_writes')==0,'Final readiness boundary')
 need(ready.get('actual_clean_receipt')==pointer.get('actual_clean_closure'),'Readiness and current closure pins differ')

def carry_discussions(scope):
 historical=copy.deepcopy(scope.get('historical_consumed_discussion_supplements',[]))
 current=copy.deepcopy(scope.get('consumed_discussion_supplements',[]))
 pending=copy.deepcopy(scope.get('pending_discussion_supplements',[]))
 need(not pending,'Pending discussion leads require explicit root intake before this bounded adapter')
 merged=[];seen={}
 for ref in historical+current:
  need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact discussion pin required')
  if ref['path']in seen:need(seen[ref['path']]==ref,'Conflicting discussion history')
  else:seen[ref['path']]=ref;merged.append(copy.deepcopy(ref))
 return dict(predecessor_historical_consumed_discussion_supplements=historical,
  predecessor_current_consumed_discussion_supplements=current,
  historical_consumed_discussion_supplements=merged,consumed_discussion_supplements=[],pending_discussion_supplements=[])

def checked_semantic(ref):
 need(ref.get('full_record_preserved')is True,'Full semantic record required')
 node=checked(ref['manifest'])
 for key in ref['json_pointer'].strip('/').split('/'):
  key=key.replace('~1','/').replace('~0','~');node=node[int(key)]if type(node)is list else node[key]
 return node

def role_views(portfolio,portfolio_ref,contract,check=checked,semantic=checked_semantic):
 need(portfolio==check(portfolio_ref),'Exact complete portfolio payload differs, including inherited full views')
 tests=portfolio['tests'];need([t['ordinal']for t in tests]==list(range(1,90)),'Complete ordered89 required')
 routing=contract['role_test_ordinals'];flat=[n for ns in routing.values()for n in ns]
 need(len(flat)==89 and set(flat)==set(range(1,90))and all(type(n)is int for n in flat),'Exact89 role partition required')
 need(all(type(role)is str and re.fullmatch(r'[a-z][a-z0-9-]*',role)for role in routing),'Literal role names required')
 effort=contract['planned_effort'];total=effort['total_substantive_units'];protected=effort['protected_implementation_units']
 need(type(total)is int and type(protected)is int and total>0,'Prospective effort units required')
 need(Fraction(35,100)<=Fraction(protected,total)<=Fraction(40,100),'Reserve35–40 percent prospectively; actual floor remains25 percent')
 refs={k:portfolio[k]for k in ('complete_binding_handoff','complete_receiver_routing','new_discovery_handoff','source_followups','source_consumer_probes','current_root_qualified_records','inherited_discovery_complete_consumers','mandatory_discussion_supplement','mandatory_discussion_consumer_results')}
 docs={k:check(v)for k,v in refs.items()}
 bindings=docs['complete_binding_handoff']['rows'];route_rows=docs['complete_receiver_routing']['rows']
 literal=literal_role_views(routing,tests,bindings,route_rows,refs['complete_binding_handoff'],refs['complete_receiver_routing'],portfolio_ref,contract.get('historical_owner_roles'))
 discoveries=discovery_role_views(routing,tests,docs['new_discovery_handoff'],refs['new_discovery_handoff'])
 source_rows=docs['source_consumer_probes']['rows'];spairs={(x['source_kind'],x['source_id'],x['consumer_test_ordinal'])for x in source_rows}
 need(len(spairs)==len(source_rows),'Duplicate source consumer identity')
 expected=set()
 for test in tests:
  for item in test['source_specific_consumer_followups']:
   node=semantic(item['current_result'])
   ident=(item['source_kind'],item['source_id'],test['ordinal'])
   need(ident==(node['source_kind'],node['source_id'],node['consumer_test_ordinal']),'Source consumer pointer differs')
   expected.add(ident)
 need(spairs==expected,'Complete source consumer identity loss')
 sf=docs['source_followups'];sources={('literal',i)for i in range(len(sf['source_actions']))}|{('supplemental',s['id'])for s in sf['additional_source_followups']}
 need({(k,s)for k,s,n in spairs}==sources,'Source identities differ from full source inventory')
 discussions=docs['mandatory_discussion_supplement']['commitments']
 dpairs={(q['persistent_question_id'],n)for q in discussions for n in q['consumer_test_ordinals']}
 observed=set()
 for test in tests:
  for ref in test['mandatory_discussion_consumer_followups']:
   node=semantic(ref);need(node['consumer_test_ordinal']==test['ordinal'],'Discussion consumer pointer differs')
   observed.add((node['persistent_question_id'],test['ordinal']))
 need(observed==dpairs,'Inherited discussion consumer identity loss')
 result={}
 for role,ns in routing.items():
  result[role]=dict(role=role,ordinal_list=ns,
   tests=[dict(manifest=portfolio_ref,json_pointer='/tests/'+str(n-1),full_record_preserved=True)for n in ns],
   complete_inputs=refs,literal_binding_obligations=literal[role],complete_current_discovery_consumers=discoveries[role],
   complete_source_consumers=[dict(source_kind=x['source_kind'],source_id=x['source_id'],consumer_test_ordinal=x['consumer_test_ordinal'],full_record=dict(manifest=refs['source_consumer_probes'],json_pointer='/rows/'+str(i),full_record_preserved=True))for i,x in enumerate(source_rows)if x['consumer_test_ordinal']in ns],
   complete_discussion_consumers=[dict(test_ordinal=t['ordinal'],full_record=ref)for t in tests if t['ordinal']in ns for ref in t['mandatory_discussion_consumer_followups']],
   root_adjudicated=False,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)
 counts=dict(tests=89,literal_bindings=len(bindings),source_identities=len(sources),source_consumer_pairs=len(spairs),discovery_identities=len(docs['new_discovery_handoff']['questions']),discovery_consumer_pairs=sum(map(len,discoveries.values())),discussion_identities=len(discussions),discussion_consumer_pairs=len(dpairs))
 need(counts['tests']==89 and counts['literal_bindings']==portfolio['counts']['bindings']==2272 and counts['source_identities']==portfolio['counts']['literal_source_actions']+portfolio['counts']['supplemental_sources'] and counts['discussion_identities']==5 and counts['discussion_consumer_pairs']==54,'Changed exact final421 portfolio partition requires explicit adapter review')
 anomaly=[(i,x)for i,x in enumerate(source_rows)if x['source_kind']=='literal'and str(x['source_id'])=='4'and x['consumer_test_ordinal']==87]
 need(len(anomaly)==1,'Inherited literal-source4/runtime87 anomaly must be retained exactly')
 i,row=anomaly[0]
 need(row['independent_execution_credit']==0 and row['original_source_predicate_closed']is False,'Metadata anomaly cannot earn execution or closure credit')
 anomaly_guard=dict(source_kind='literal',source_id=4,consumer_test_ordinal=87,full_record=dict(manifest=refs['source_consumer_probes'],json_pointer='/rows/'+str(i),full_record_preserved=True),qualification='Preserve this inherited service-count metadata consumer and its exact provenance; do not reinterpret it as an application of literal paper4 to runtime87.',independent_execution_credit=0,source_execution_credit=0,original_source_predicate_closed=False)
 return dict(counts=counts,roles=result,complete_inputs=refs,source4_runtime87_anomaly_guard=anomaly_guard)

def actual_plan(goal_path,contract_path,continuity_path):
 pointer=read('research-frontier-current.json')
 # Reject before subprocess or input generation if421 has not closed.
 need(pointer.get('active_campaign_status')=='actual-clean-closed'and pointer.get('active_campaign')=='Theory421','Theory421 is not actually closed')
 head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
 qualification=checked(pointer['current_count_semantics_qualification'])
 closure_helper_ref=qualification['qualified_helper']
 need(re.fullmatch(r'campaign-code/theory421/publication-engineering/finish_campaign_v[1-9][0-9]*\.py',closure_helper_ref['path'])is not None and pin(closure_helper_ref['path'])==closure_helper_ref,'Exact published421 closure implementation required')
 closure_adoption_ref=pin('campaign-code/theory421/root/closure-helper-adoption-v1.json')
 closure_adoption=checked(closure_adoption_ref)
 need(closure_adoption['root_adjudicated']is True and closure_adoption['automatic_promotions']==0 and closure_helper_ref in closure_adoption['implementations'],'Closure helper lacks exact root adoption')
 closure_helper=closure_helper_ref['path']
 ready=json.loads(subprocess.check_output([sys.executable,str(R/closure_helper),'verify-final'],cwd=R,text=True))
 validate_ready(pointer,ready,head)
 need(ready['final_check_implementation']==closure_helper_ref,'Readiness implementation differs from actual published helper')
 closure=checked(pointer['actual_clean_closure']);need(closure['campaign']==421 and closure['clean_tree']is True,'Actual421 closure required')
 scope=checked(pointer['commitment_scope']);root_roles=checked(pointer['root_input_versions'])['inputs']
 portfolio_ref=root_roles['successor_portfolio'];portfolio=checked(portfolio_ref)
 need(portfolio['root_adjudicated']is True and portfolio['successor_campaign']==422 and portfolio['successor_opened']is False,'Root-adopted unopened422 portfolio required')
 need(scope['complete_current_inputs']['portfolio']==portfolio_ref,'Scope/current portfolio differ')
 continuity_ref=pin(continuity_path);continuity=checked(continuity_ref)
 need(continuity['status']=='PASS-ADVISORY'and continuity['root_selected']==root_roles['selected_records'],'Current continuity role map differs')
 prior_goal=checked(pointer['active_goal'])['goal'];same_goal(prior_goal,read(goal_path)['goal'])
 contract=read(contract_path);need(contract['campaign']==422 and contract['campaign_index']==5 and contract['authorized_campaigns']==[418,419,420,421,422],'Explicit422 prospective routing contract required')
 views=role_views(portfolio,portfolio_ref,contract)
 discussions=carry_discussions(scope)
 for ref in discussions['historical_consumed_discussion_supplements']:checked(ref)
 need(portfolio['mandatory_discussion_supplement']in discussions['historical_consumed_discussion_supplements'],'Mandatory discussion history missing')
 cfg=checked(pointer['operational_search']);need(cfg['entrypoint']=='apoly/current_atlas_search_417.py','Preserve actual417 native frontend; no numeral replacement')
 preservation=checked(continuity['successor_preservation']);contexts=checked(preservation['all_historical_contexts'])
 resolver=scope['question_resolver'];need(pin(resolver['path'])==resolver,'Changed actual scope resolver');sys.path.insert(0,str((R/resolver['path']).parent))
 spec=importlib.util.spec_from_file_location('current421questions',R/resolver['path']);q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)
 need(contexts['contexts']==q.context_inventory(scope)['contexts'],'Full context identity differs')
 validation=checked(pointer['current_validation']);publication_contract=checked(validation['publication_contract'])
 decision_ref=publication_contract['root_publication_decisions'];decisions=checked(decision_ref)
 need(decisions['root_adjudicated']is True,'Exact published root decision required')
 refs=dict(current_pointer=pin('research-frontier-current.json'),complete_scope=pointer['commitment_scope'],current_root_roles=pointer['root_input_versions'],current_configuration=pointer['operational_search'],current_manual=pointer['current_manual'],goal=pin(goal_path),routing_contract=pin(contract_path),continuity=continuity_ref,actual_clean_closure=pointer['actual_clean_closure'],final_closure_helper=pin(closure_helper),current_publication_decisions=decision_ref,current_evidence_adoption=decisions['publication_evidence_adoption'],complete_context_inventory=preservation['all_historical_contexts'],current_producer_precedence=continuity['current_producer_precedence'],current_crosslane_donor_joins=continuity['current_crosslane_donor_joins'],source_identity_merge_audit=continuity['source_identity_merge_audit'],current_qualifications=pointer['current_qualified_record_manifest'])
 refs.update(views['complete_inputs'])
 refs['actual_closure_helper_adoption']=closure_adoption_ref
 # Every selected baseline input must be part of the exact clean commit.
 for ref in refs.values():
  content=subprocess.check_output(['git','show',head+':'+ref['path']],cwd=R)
  need(content==raw(ref['path']),'Input absent or changed from actual clean baseline: '+ref['path'])
 need(subprocess.check_output(['git','status','--porcelain'],cwd=R)==b'','Working tree changed during capture')
 need(subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==head,'Baseline moved during capture')
 return dict(schema='Theory422OpeningRoutingAdvisory-v1',status='ADVISORY-ONLY',campaign=422,previous_campaign=421,campaign_index=5,authorized_campaigns=[418,419,420,421,422],requested_campaign_count=5,repository_commit=head,actual_final_readiness=ready,inputs=refs,inherited_counts=views['counts'],source4_runtime87_anomaly_guard=views['source4_runtime87_anomaly_guard'],role_views=views['roles'],discussion_carry=discussions,root_input_roles=root_roles,planned_effort=contract['planned_effort'],actual_effort_floor='1/4',actual_effort_estimates_must_include_substantive_independent_reviews=True,goal_complete=False,enclosing_goal_still_active=True,same_active_goal_retained=True,successor_opened=False,root_adjudicated=False,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0,repository_writes=0,source_reads=0,blind_work_started=False,remaining_root_obligations=['Fresh422 blind four-client/orthogonal packet before source work','Explicit root422 mathematical scope, success criteria, hostile controls and nonclaims','Review/adopt exact role views with all full source/discovery/discussion obligations','Use reviewed current421 opening publisher with explicit422 identities and historical-plus-current discussion carry; no global numeral replacement','Only root may append opening ledger and update global pointers'])

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--goal',required=True);p.add_argument('--routing-contract',required=True);p.add_argument('--continuity',required=True)
 a=p.parse_args();print(json.dumps(actual_plan(a.goal,a.routing_contract,a.continuity),sort_keys=True,indent=2))
if __name__=='__main__':main()
