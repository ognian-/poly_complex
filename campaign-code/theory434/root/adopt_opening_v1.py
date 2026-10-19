#!/usr/bin/env python3
"""Root-only reviewed opening; immutable ledger via the canonical adapter."""
import copy,json,sys
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[3]; D=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path.insert(0,str(R/'campaign-code/theory424/ledger-engineering'))
import segmented_ledger_v1 as L
import research_commitments_segmented_v1 as C

def read(p): return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return {'path':p,'bytes':len(b),'sha256':sha256(b).hexdigest()}
def write(p,d):
 b=L.encode(d); f=R/p
 if f.exists(): assert f.read_bytes()==b, 'Immutable conflict '+p
 else:f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
 return pin(p)
pbase='campaign-code/theory434/opening-continuity/prepared-v1/'
p=read(pbase+'proposal-v1.json'); old=read('campaign-code/theory434/root/pre-opening-frontier-v1.json')
for k in ['inventory','scope','suffix','staged_alias','configuration']:
 assert pin(p[k]['path'])==p[k]
assert pin('research-frontier-current.json')==pin('campaign-code/theory434/root/pre-opening-frontier-v1.json')|{'path':'research-frontier-current.json'}
snap=L.LedgerSnapshot(R); assert snap.manifest_ref==p['base_manifest']
plan=L.prepare_append(snap,(R/p['suffix']['path']).read_bytes())
assert plan.manifest_ref==p['proposed_manifest']
assert plan.alias==(R/p['staged_alias']['path']).read_bytes()
assert set(plan.outputs)==set(p['staged_outputs'])
for q,b in plan.outputs.items(): assert b==(R/p['staged_outputs'][q]['path']).read_bytes()
s=read(p['scope']['path']); inv=read(p['inventory']['path'])
assert len(inv['items'])==251 and len(inv['facets'])==270
assert len(s['carried_commitment_ids'])==len(set(s['carried_commitment_ids']))==314
for item in inv['items']:
 row=item['original_record']; assert row['id']==item['id'] and row['parent_commitment_ids']==item['parent_commitment_ids']
 assert row['completion_test'] and row['source_archive']['sha256'] and item['facet_ids']
 src=item['exact_item']; assert pin(src['manifest']['path'])==src['manifest']
 assert json.loads((R/src['manifest']['path']).read_text().splitlines()[src['line']-1])==row
# Preserve predecessor current headers separately rather than retroactively rewriting them.
headerkeys=['active_goal','campaign_goal','current_goal_authorization','authorized_campaigns','requested_campaign_count','campaign_index','completed_campaigns','completed_campaigns_in_batch','remaining_authorized_campaigns','execution_status','campaign_nonclaims','campaign_success_criteria','paper_to_execution_allocation','required_lanes','blind_halo','opening_completion','goal_continuation','goal_complete','goal_scope_achieved','campaign_scope_achieved','enclosing_goal_still_active','assignments']
s['historical_theory434_pre_authorization_headers']={k:copy.deepcopy(s.get(k)) for k in headerkeys}
goalpin=pin('campaign-code/theory434/root/goal-opening-v1.json'); goal=read(goalpin['path'])['goal']
contract=pin('campaign-code/theory434/root/prospective-contract-v1.json'); cp=read(contract['path'])
blind=pin('campaign-code/theory434/blind-halo/packet-v1.json')
s.update(campaign='Theory434',campaign_index=1,campaign_goal=goal['objective'],active_goal=goalpin,campaign_goal_status='active',authorized_campaigns=[434],requested_campaign_count=1,completed_campaigns=[],completed_campaigns_in_batch=[],remaining_authorized_campaigns=[434],campaign_opened=True,registration_preparation_only=False,root_adjudicated=True,adjudicated_by='root',root_adopted=True,root_adoption_required=False,root_finalization_pending=True,campaign_scope_achieved=False,goal_scope_achieved=False,goal_complete=False,enclosing_goal_still_active=True,complete_successor_freeze_pending=True,execution_status='Open: source-bound registration adopted; research and full continuity execution in progress.',closure_evidence_status='pending',successor_campaign=435,successor_after_batch=435,successor_opened=False,successor_after_batch_opened=False,successor_authorized_in_current_batch=False,successor_requires_new_authorization=True,successor_after_batch_requires_new_authorization=True,prospective_campaign_contract=contract,prospective_research_contract=contract,blind_halo=blind,immediate_predecessor_scope=old['scope'],pending_discussion_supplements=[],consumed_discussion_supplements=old['pending_discussion_supplements'],paper_to_execution_allocation=cp['paper_to_execution_allocation'],campaign_success_criteria=[cp['campaign_success_criteria']],campaign_nonclaims=['No general Hodge algebraicity or externally certified novelty.','Source claims, bounded calculations and agents cannot promote mathematics automatically.','Native composition, checked services, written proofs and candidates remain distinct.','Theory435 is unopened and requires new authorization.'],campaign_hostile_controls=['Actual marked receiver versus unmarked or rational replacement.','Multiplicity versus reduced support; generic local Segre versus global excess product.','Same nonzero perfect object versus a convenient vector bundle; one direction versus joint integration.','Integral versus field coefficients, correct branches/domains, trace versus spectrum, uniform bounds versus finite stages.'])
s['theory434_goal_binding']={'goal':goalpin,'tool_thread_id':goal['threadId'],'status':'active','authorized_campaigns':[434]}
s['current_goal_authorization']={'active_goal':goalpin,'authorized_campaigns':[434],'campaign_index':1,'completed_campaigns':[],'successor_after_batch':435,'successor_after_batch_opened':False,'eligible_for_tool_goal_completion':False}
s['required_lanes']['blind_benchmark_halo']['current_freeze']=blind
s['required_lanes']['corpus_observatory']['additional_source_obligations']=p['inventory']
s['assignments']=[{'role':'geometry-exact-source-adapter','agent':'t434_geometry','tests':[15,17,18,19,20,21,22,23,24,29,31,32,33,43,47,50,51,57,68,69,76,77,78,79,80,81,82,83,86,88,89]},{'role':'integral-original-lines-surprise','agent':'t434_integral_original','tests':[1,2,3,4,5,6,7,16,25,28,36,37,38,39,40,42,44,46,48,53,54,55,56,58,60,61,63,66,67,72,73,75]},{'role':'analytic-exact-source-adapter','agent':'t434_analysis','tests':[8,9,10,11,12,13,14,26,27,30,34,35,41,45,49,52,59,62,64,65,70,71,74,84,85]},{'role':'root-excess-C49-and-trajectory','agent':'root','tests':[77,79,83,87,88,89]},{'role':'source-facet-adjudication','agent':'root with fresh bounded source readers after research packets','additional_items':251,'additional_facets':270}]
s['opening_effective_counts']=copy.deepcopy(s['counts'])
s['opening_effective_counts'].update(total_canonical_commitments=329,pending_canonical_commitments=314,historical_broad_parents=63,new_source_items=251,new_source_facets=270)
s['opening_count_semantics']='Inherited portfolio counts retain their original meaning. Explicit additive canonical/source counts govern the new child scope.'
s['opening_evidence']={'baseline_commit':cp['baseline_commit'],'prospective':contract,'blind':blind,'registration_proposal':pin(pbase+'proposal-v1.json'),'source_inventory':p['inventory'],'paper_facet_gate':'campaign-code/theory434/opening-continuity/check_paper_coverage_v1.py','mathematical_execution_credit':0,'automatic_promotions':0}
canonical,_,_=C.load_canonical();canonical.validate_scope(list(plan.snapshot.iter_events()),s)
scopepin=write('campaign-code/theory434/root/execution-scope-v1.json',s)
with L.root_lock(R) as lock: L.install(plan,lock)
receipt=write('campaign-code/theory434/root/opening-adoption-v1.json',{'schema':'Theory434RootOpeningAdoption-v1','status':'PASS-OPENED','baseline_commit':cp['baseline_commit'],'scope':scopepin,'ledger_manifest':plan.manifest_ref,'registration':p['suffix'],'blind':blind,'goal':goalpin,'counts':s['wave46_registration']['counts'],'root_adjudicated':True,'automatic_promotions':0,'mathematical_execution_credit':0,'source_execution_credit':0})
f=copy.deepcopy(old);f.update(status='Theory434 open; both Wave46 supplements registered as source-bound commitments.',active_campaign=434,active_campaign_status='research-in-progress',current_execution_scope=scopepin,commitment_scope=scopepin,scope=scopepin,authorized_campaigns=[434],requested_campaign_count=1,completed_campaigns_in_batch=[],remaining_authorized_campaigns=[434],campaign_index=1,next_campaign=435,next_campaign_opened=False,next_campaign_authorized=False,current_logical_commitment_manifest=plan.manifest_ref,current_goal={'schema':'Theory434ActiveGoal-v1','tool_goal':goal,'snapshot':goalpin,'authorized_campaigns':[434],'completed_campaigns':[],'campaign':434},goal_complete=False,goal_scope_achieved=False,campaign_scope_achieved=False,enclosing_goal_still_active=True,protected_effort=cp['paper_to_execution_allocation'],historical_prior_pointer=pin('campaign-code/theory434/root/pre-opening-frontier-v1.json'),validate='python3 -B campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py validate --scope '+scopepin['path'],complete_successor_freeze_pending=True,prospective_contract=contract,opening_completion=receipt,pending_discussion_supplements=[],consumed_discussion_supplements=old['pending_discussion_supplements'],wave46_source_inventory=p['inventory'])
for k in ['batch_completion','batch_synthesis','aggregate_review','final_commit_and_live_remote_verification_pending_at_snapshot']:
 f.pop(k,None)
f['historical_complete_successor_scope']=old['complete_successor_scope'];f['complete_successor_scope']=None
(R/'research-frontier-current.json').write_bytes(L.encode(f))
print(json.dumps({'adoption':receipt,'scope':scopepin,'manifest':plan.manifest_ref,'pending':314},indent=2))
