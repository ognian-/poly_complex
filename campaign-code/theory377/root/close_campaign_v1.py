"""Freeze one-campaign closure from actual independent results; no replay."""
from pathlib import Path
from hashlib import sha256
import json, subprocess
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory377/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
    b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();assert len(b)<100_000_000
    f=R/p;assert not f.exists();f.write_bytes(b);return pin(p)
review=D+'review-publication/final-advisory-v1.json'
assert read(review)['status']=='PASS' and read(review)['blocking_issues']==[]
seal=read(D+'review-publication/seal-v1.json')
for x in seal['files']+[seal['advisory']]:
    y=pin(x['path']);assert y['bytes']==x['bytes'] and y['sha256']==x['sha256']
receipt_paths=[D+'review-publication/'+x for x in ['registry-publication-receipt-v1.json','successor-conservation-receipt-v1.json','companion-publication-receipt-v1.json','actual-trajectory-export-receipt-v1.json','manual-and-official-runtime-receipt-v1.json']]
for p in receipt_paths:assert read(p)['status']=='PASS',p
runtime=read(receipt_paths[-1]);assert len(runtime['manual_recipes'])==12 and len(runtime['official_checks'])==2 and runtime['all_inputs_unchanged']
for c in runtime['official_checks']:assert c['exit_code']==0 and c['result']['status']=='PASS'
assert (R/'search-current.json').read_bytes()==(R/'theory377-search-current-v1.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory377-search-manual-v1.md').read_bytes()
phases=read(D+'root/phase-commits-v1.json')['commits']
for c in phases:subprocess.run(['git','merge-base','--is-ancestor',c,'HEAD'],cwd=R,check=True)
pub=read('theory377-scoped-math-publication-v1.json');counts=read(D+'root/continuity-conservation-v1.json')
assert (pub['scoped_mathematical_records'],pub['pending_new_questions'],pub['cumulative_reviewed_records'])==(20,0,526)
assert (counts['successor_facets'],counts['successor_bindings'],counts['successor_contexts'],counts['closing_events'],counts['completed_local_bindings'])==(557,2298,5307,1539,86)
paths=[p for p in (R/D).rglob('*') if p.is_file()]
paths += [R/'planning/after-theory377/scope-v1.json',R/'discovery-frontier/commitments-v1.jsonl']
for p in paths:assert p.stat().st_size<100_000_000,p
sizes=freeze(D+'root/final-artifact-size-check-v1.json',dict(status='PASS',files_checked=len(paths),maximum_bytes=max(p.stat().st_size for p in paths),oversized=[],threshold_bytes=100_000_000,authority='Actual final phase filesystem sizes; no mathematical implication.'))
validation=freeze('theory377-validation-v1.json',dict(schema='Theory377CampaignValidation-v1',status='PASS-WITH-FROZEN-PRIMARY-BYTES',
    root_mathematics=pin(D+'root/reviewed-mathematics-freeze-v1.json'),publication_review=pin(review),review_seal=pin(D+'review-publication/seal-v1.json'),actual_independent_checks=[pin(p) for p in receipt_paths],
    actual_official_checks=[c['stdout'] for c in runtime['official_checks']],official_checks_executed_once=True,
    full_coverage=pin(D+'root/complete-receiver-coverage-v1.json'),conservation=pin(D+'root/continuity-conservation-v1.json'),local_debt=pin(D+'root/local-debt-lifecycle-v1.json'),residual_handoff=pin(D+'root/residual-handoff-v1.json'),
    search=pin('theory377-search-current-v1.json'),manual=pin('theory377-search-manual-v1.md'),publication=pin('theory377-scoped-math-publication-v1.json'),halo=pin('halo-deltas/theory377/manifest.json'),trajectory=pin(D+'trajectory/manifest-v2.json'),source_context=pin('theory377-source-context-manifest-v1.json'),works=pin('theory377-work-evidence-manifest-v1.json'),
    packaging=pin(D+'root/phase-packaging-qualification-v1.json'),final_size_check=sizes,semantic_phase_commits=phases,
    scoped_records=20,pending_new=0,current_library=526,current_scoped=281,current_pending=245,parents_attempted=63,opening_facets=574,opening_bindings=2339,opening_contexts=5307,source_actions=46,
    successor_facets=557,successor_bindings=2298,successor_contexts=5307,new_local_discharges=41,historical_completed_local_bindings=86,ledger_events=1539,
    native_rules=427,native_interfaces=439,new_native_ports=0,hard_gates_open=15,training_ESS=0,readiness_gate=False,automatic_promotions=0,all_individual_artifacts_under100MB=True,actual_clean_tree_required=True))
closure=freeze('theory377-closure-v1.json',dict(schema='Theory377CampaignClosureGate-v1',adjudicated_by='root',status='Complete by enclosing synthesis commit; actual clean observation still required',complete_by_enclosing_synthesis_commit=True,actual_commit_and_clean_check_pending=True,validation=validation,synthesis=pin('theory377-synthesis-v1.md'),full_successor=pin('planning/after-theory377/scope-v1.json'),successor_instructions=pin('next-campaign-after-theory377.md'),semantic_phase_commits=phases,all_broad_original_parents_pending=True,automatic_promotions=0))
front=freeze('discovery-frontier/manifest-v33.json',dict(schema='ResearchFrontierManifest-v33',campaign='Theory377',parent_manifest=pin('discovery-frontier/manifest-v32.json'),event_count=1539,event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),questions=78,closed=15,pending=63,pending_source_followups=46,operative_facets=557,operative_bindings=2298,full_context_occurrences=5307,local_debt_lifecycle=pin(D+'root/local-debt-lifecycle-v1.json'),scope=pin('planning/after-theory377/scope-v1.json'),publication=[pin('theory377-scoped-math-publication-v1.json')],root_adjudication=pin('theory377-commitment-adjudication-v1.json'),successor=pin('next-campaign-after-theory377.md'),closing_gate=closure,complete_by_enclosing_synthesis_commit=True,automatic_promotions=0))
pointer=read('research-frontier-current.json')
pointer.update(current_manual=pin('theory377-search-manual-v1.md'),operational_search=pin('theory377-search-current-v1.json'),commitment_scope=pin('planning/after-theory377/scope-v1.json'),scope=pin('next-campaign-after-theory377.md'),active_publication=pin('theory377-scoped-math-publication-v1.json'),complete_new_discovery_frontier=pin('theory377-discovery-backlog-v1.json'),final_root_adjudication=pin('theory377-commitment-adjudication-v1.json'),current_trajectory=pin(D+'trajectory/manifest-v2.json'),current_local_debt_lifecycle=pin(D+'root/local-debt-lifecycle-v1.json'),current_residual_handoff=pin(D+'root/residual-handoff-v1.json'))
pointer.update(schema='ResearchFrontierCurrent-v33',active_campaign_status='synthesis-closing',status='Theory377 validated and complete by enclosing synthesis commit; actual clean observation pending. One-campaign goal active; Theory378 unopened.',frontier_manifest=front,campaign_closure=closure,closure='python apoly/research_commitments.py closure --scope campaign-code/theory377/executed-scope-v1.json',validate='python apoly/research_commitments.py validate --scope planning/after-theory377/scope-v1.json',goal_complete=False,goal_scope_achieved=False,next_campaign_opened=False)
(R/'research-frontier-current.json').write_text(json.dumps(pointer,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
road=R/'global-relation-complex-roadmap.md';text=road.read_text();addition=(R/(D+'root/roadmap-input-v1.md')).read_text();assert addition not in text;road.write_text(text+addition)
print(json.dumps(dict(status='SYNTHESIS-CLOSURE-FROZEN',validation=validation,closure=closure,actual_clean_observation_pending=True)))
