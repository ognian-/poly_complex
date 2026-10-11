from pathlib import Path
import hashlib, json
R=Path(__file__).resolve().parents[3]
def read(p): return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,d):
 b=(json.dumps(d,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n').encode()
 assert len(b)<100_000_000
 f=R/p; assert not f.exists(); f.write_bytes(b); return pin(p)
overlay=read('campaign-code/theory381/continuity-prep/opening-scope-draft-v1.json')
prior=overlay['shared_complete_question_scope'];assert pin(prior['path'])==prior
s=read(prior['path']);questions=s['questions'];s.update(overlay['scope_updates']);assert s['questions']==questions
s.update(scope_id='theory381-complete-execution-scope-v1',root_adopted=True,root_finalization_pending=False,
 execution_status='Opening adopted; actual research, review, publication and closure required',
 opening_campaign_baseline=pin('theory381-baseline.json'),
 current_manual=pin('theory380-search-manual-v1.md'),
 current_search_configuration=pin('theory380-search-current-v1.json'),
 mathematical_scope=pin('campaign-code/theory381/root/mathematical-scope-v1.md'),
 blind_packet=pin('campaign-code/theory381/blind/seal-v1.json'),
 paper_to_execution_allocation=dict(unit='predeclared bounded substantive tasks; estimates not instrumented time',
 primary_units=12,protected_implementation_units=6,fresh_review_units=3,root_crossline_trajectory_units=1,
 initial_total=16,initial_fraction='6/16',required_minimum_fraction='1/4',
 extra_work_reconciliation_required=True,admin_excluded=True,prefer_unconverted_mechanisms=True))
raw=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes()
assert len(raw.splitlines())==1732 and hashlib.sha256(raw).hexdigest()==s['opening_prefix']['sha256']
ref=freeze('campaign-code/theory381/execution-scope-v1.json',s)
m=freeze('discovery-frontier/manifest-v42.json',dict(schema='ResearchFrontierManifest-v42',
 parent_manifest=pin('discovery-frontier/manifest-v41.json'),campaign='Theory381',event_count=1732,
 event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),scope=ref,baseline=pin('theory381-baseline.json'),
 parents=63,operative_facets=557,operative_bindings=2298,source_actions=46,completed_inputs=86,
 prior_completed_scoped_clauses=25,status='Complete campaign opening; research and publication pending',
 complete_campaign_claimed=False,automatic_promotions=0))
p=read('research-frontier-current.json')
p['historical_theory380_closure_fields']={k:p[k] for k in ['active_campaign','active_campaign_status',
 'status','scope','commitment_scope','campaign_closure','actual_clean_closure',
 'current_validation','current_synthesis','current_goal'] if k in p}
p.update(active_campaign=381,active_campaign_status='opened',enclosing_five_campaign_goal=pin('theory381-385-goal-v1.json'),five_campaign_ordinal=1,
 status='Theory381 complete frontier opened; mathematical execution, review and publication underway.',
 active_execution_scope=ref,commitment_scope=ref,scope=pin('campaign-code/theory381/root/mathematical-scope-v1.md'),
 active_baseline=pin('theory381-baseline.json'),current_goal=pin('theory381-goal-v1.json'),
 current_blind_adjudication=pin('campaign-code/theory381/blind/root-adjudication-v1.json'),
 frontier_manifest=m,next_campaign_opened=True,goal_complete=False,goal_scope_achieved=False,
 validate='python3 apoly/research_commitments.py validate --scope campaign-code/theory381/execution-scope-v1.json')
for k in ['actual_clean_closure','campaign_closure','current_validation','current_synthesis','tool_goal_completion_boundary']:
 p.pop(k,None)
(R/'research-frontier-current.json').write_text(json.dumps(p,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status='OPENED',scope=ref,automatic_promotions=0)))
