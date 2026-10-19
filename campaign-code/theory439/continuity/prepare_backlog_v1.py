#!/usr/bin/env python3
"""Build the complete post-closure backlog from the actual staged successor."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[3];B=Path('campaign-code/theory439');D=B/'continuity';S=D/'staged-v1'
def load(p):return json.loads((R/p).read_text())
def pin(p):
 p=Path(p);raw=(R/p).read_bytes();return dict(path=str(p),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def write(p,value):
 raw=(json.dumps(value,indent=2,ensure_ascii=False)+'\n').encode();q=R/p
 if q.exists() and q.read_bytes()!=raw:raise ValueError('Choose a new immutable version: '+str(q))
 q.write_bytes(raw);return pin(p)
succ=load(S/'successor-execution-scope.json');conserve=load(S/'successor-conservation-scope.json');staging=load(S/'staging-manifest.json');executed=load(S/'executed-detour-scope.json');math=load(D/'successor-mathematical-scope-v1.json');old=load('theory438-discovery-backlog-v1.json');opening=load(D/'execution-scope-v1.json');receipt=load(S/'closure-gate-receipt.json')
assert staging['status']=='STAGED-CLOSURE-GATE-PASS' and receipt['status']=='PASS'
assert len(succ['active_commitment_ids'])==3 and len(succ['deferred_commitment_ids'])==275
assert set(succ['active_commitment_ids'])=={x['commitment_id'] for x in math['active']}
assert len(conserve['carried_commitment_ids'])==278
assert set(conserve['carried_commitment_ids'])==set(succ['active_commitment_ids'])|set(succ['deferred_commitment_ids'])
assert succ['activated_from_deferred_watch_changes']=={'search-native-policy-migration-437':[6055]}
assert sum(len(x['facets']) for x in math['active'])==19
fresh=executed['closure']['new_deferred_watch_changes']
for cid,seq in opening['inherited_deferred_watch_changes'].items():
 assert succ['inherited_deferred_watch_changes'][cid]==seq+fresh.get(cid,[])
backlog=dict(schema='Theory439PersistentFrontier-v1',primary_deliverable='searchable typed atlas',paper_detour=True,user_acceptance=False,full_frontier_execution_claimed=False,active=math['active'],facet_handoff=pin(B/'root/facet-handoff-v1.json'),closed_exact_questions=old['closed_exact_questions'],new_parent_closures=0,new_registrations=0,original_deferred_count=275,original_deferred_ids=opening['deferred_commitment_ids'],original_watch_handoff=opening['inherited_deferred_watch_changes'],current_deferred_watch_handoff=succ['inherited_deferred_watch_changes'],watch_handoff_source=pin(S/'successor-execution-scope.json'),new_deferred_watch_changes=fresh,activated_operational_watch=succ['activated_from_deferred_watch_changes'],total_deferred=275,complete_pending_count=278,complete_pending_view=str(S/'successor-conservation-scope.json'),successor_execution_view=str(S/'successor-execution-scope.json'),inherited_full_return_scope=opening['inherited_complete_scope'],return_condition=opening['return_condition'],source_to_execution_budget=pin(B/'root/effort-v1.json'),trajectory=pin(D/'trajectory-evaluation-v2.json'),mathematical_admission=pin(B/'root/mathematical-adjudication-v1.json'),scoped_publication=pin('theory439-scoped-math-publication-v1.json'),closure_staging=pin(S/'staging-manifest.json'),mathematical_successor=pin(D/'successor-mathematical-scope-v1.json'),paper_review=pin(B/'review-paper/manifest-v1.json'),paper_acceptance_boundary='A reviewed draft is available. No satisfactory-paper acceptance by the user is recorded; all pending detour and deferred commitments persist.',novelty='Receiver-specific root-admitted results with bounded primary-source comparison; not exhaustive novelty or general Hodge.',authority='Prepared from root-approved closure plan and actual staging; canonical manifest/current-frontier installation remains root-only.',deferred_execution_credit=0,automatic_promotions=0)
bref=write(D/'discovery-backlog-v1.json',backlog)
watchsummary=dict(schema='Theory439SuccessorCoverageSummary-v1',status='STAGED-COMPLETE-HANDOFF',opening_events=6065,proposed_events=succ['opening_event_count'],total_commitments=492,closed=214,pending=278,active=3,deferred=275,facets=19,new_events=4,new_registrations=0,new_closures=0,inherited_watched=275,newly_watched=len(fresh),conserved_watch_sets=len(succ['inherited_deferred_watch_changes']),new_watch_sequences=sorted({n for rows in fresh.values() for n in rows}),activated_closed_operational_watch=succ['activated_from_deferred_watch_changes'],backlog=bref,successor_scope=pin(S/'successor-execution-scope.json'),conservation_scope=pin(S/'successor-conservation-scope.json'),closure_gate=pin(S/'closure-gate-receipt.json'),canonical_installed_by_this_preparation=False,full_frontier_execution_claimed=False,user_acceptance_recorded=False,deferred_execution_credit=0,automatic_promotions=0)
wref=write(D/'successor-coverage-summary-v1.json',watchsummary)
print(json.dumps(dict(backlog=bref,coverage=wref,proposed_events=succ['opening_event_count'],newly_watched=len(fresh),new_watch_sequences=watchsummary['new_watch_sequences'],installed=False),indent=2))
