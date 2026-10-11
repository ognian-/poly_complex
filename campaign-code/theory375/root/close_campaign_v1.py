"""Freeze Theory375 closure from actual checks and append-only publications."""
from pathlib import Path
from hashlib import sha256
import copy,json,subprocess
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();f=R/p;assert len(b)<100_000_000
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
review_path='campaign-code/theory375/review-publication/finaladvisory-v1.json'
review=read(review_path);assert review['blocking_issues']==[] and review['status'].startswith('PASS')
official=read('campaign-code/theory375/root/official-closure-check-v1.json');assert official['status']=='PASS' and official['attempted']==63
assert read('campaign-code/theory375/root/official-successor-validation-v1.json')['status']=='PASS'
assert (R/'search-current.json').read_bytes()==(R/'theory375-search-current-v1.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory375-search-manual-v1.md').read_bytes()
phases=read('campaign-code/theory375/root/phase-commits-v1.json')['commits']
for c in phases:subprocess.run(['git','merge-base','--is-ancestor',c,'HEAD'],cwd=R,check=True)
counts=read('campaign-code/theory375/root/continuity-conservation-v1.json')
pub=read('theory375-scoped-math-publication-v1.json')
runtime=read('campaign-code/theory375/review-publication/manual-runtime-receipt-v1.json')
assert runtime['status']=='PASS'
sizes=read('campaign-code/theory375/review-publication/artifact-size-scan-v1.json');assert sizes['status']=='PASS' and not sizes['oversized']
assert read('campaign-code/theory375/review-publication/registry-audit-v1.json')['status']=='PASS'
for p in (R/'campaign-code/theory375').rglob('*'):
 if p.is_file():assert p.stat().st_size<100_000_000,p
validation=freeze('theory375-validation-v1.json',dict(schema='Theory375CampaignValidation-v1',status='PASS-WITH-EXACT-PRIMARY-PACKAGING-QUALIFICATION',root_mathematics=[pin('campaign-code/theory375/root/reviewed-mathematics-freeze-v1.json')],publication_review=pin(review_path),actual_manual_runtime=pin('campaign-code/theory375/review-publication/manual-runtime-receipt-v1.json'),actual_registry_audit=pin('campaign-code/theory375/review-publication/registry-audit-v1.json'),actual_size_scan=pin('campaign-code/theory375/review-publication/artifact-size-scan-v1.json'),official_coverage=pin('campaign-code/theory375/root/official-closure-check-v1.json'),official_successor=pin('campaign-code/theory375/root/official-successor-validation-v1.json'),full_coverage=pin('campaign-code/theory375/root/complete-receiver-coverage-v1.json'),conservation=pin('campaign-code/theory375/root/continuity-conservation-v1.json'),local_debt=pin('campaign-code/theory375/root/local-debt-lifecycle-v1.json'),residual_handoff=pin('campaign-code/theory375/root/residual-handoff-v1.json'),search=pin('theory375-search-current-v1.json'),manual=pin('theory375-search-manual-v1.md'),publication=[pin('theory375-scoped-math-publication-v1.json')],halo=pin('halo-deltas/theory375/manifest.json'),trajectory=pin('campaign-code/theory375/trajectory/manifest-v1.json'),source_context=pin('theory375-source-context-manifest-v1.json'),works=pin('theory375-work-evidence-manifest-v1.json'),packaging=pin('campaign-code/theory375/root/phase-packaging-qualification-v1.json'),cross_parent_precise_applicability=pin('campaign-code/theory375/root/cross-parent-local-applicability-v1.json'),independent_successor=pin('campaign-code/theory375/review-publication/successor-conservation-receipt-v1.json'),semantic_phase_commits=phases,scoped_records=pub['scoped_mathematical_records'],pending_new=pub['pending_new_questions'],current_library=pub['cumulative_reviewed_records'],current_scoped=pub['cumulative_scoped'],current_pending=pub['cumulative_pending'],parents_attempted=63,opening_facets=516,opening_bindings=2144,opening_contexts=5077,source_actions=46,successor_facets=counts['successor_facets'],successor_bindings=counts['successor_bindings'],successor_contexts=counts['successor_contexts'],new_local_discharges=26,historical_completed_local_bindings=36,ledger_events=counts['closing_events'],native_rules=427,native_interfaces=439,new_native_ports=0,hard_gates_open=15,training_ESS=0,readiness_gate=False,automatic_promotions=0,all_individual_artifacts_under100MB=True,actual_clean_tree_required=True))
closure=freeze('theory375-closure-v1.json',dict(schema='Theory375CampaignClosureGate-v1',adjudicated_by='root',status='Complete by enclosing synthesis commit; actual clean tree must be observed before376',complete_by_enclosing_synthesis_commit=True,actual_commit_and_clean_check_pending=True,validation=validation,synthesis=pin('theory375-synthesis-v1.md'),full_successor=pin('planning/after-theory375/scope-v1.json'),successor_instructions=pin('next-campaign-after-theory375.md'),semantic_phase_commits=phases,all_broad_original_parents_pending=True,automatic_promotions=0))
front=freeze('discovery-frontier/manifest-v29.json',dict(schema='ResearchFrontierManifest-v29',campaign='Theory375',parent_manifest=pin('discovery-frontier/manifest-v28.json'),event_count=counts['closing_events'],event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),questions=78,closed=15,pending=63,pending_source_followups=46,operative_facets=counts['successor_facets'],operative_bindings=counts['successor_bindings'],full_context_occurrences=counts['successor_contexts'],local_debt_lifecycle=pin('campaign-code/theory375/root/local-debt-lifecycle-v1.json'),scope=pin('planning/after-theory375/scope-v1.json'),publication=[pin('theory375-scoped-math-publication-v1.json')],root_adjudication=pin('theory375-commitment-adjudication-v1.json'),successor=pin('next-campaign-after-theory375.md'),closing_gate=closure,complete_by_enclosing_synthesis_commit=True,automatic_promotions=0))

progress=copy.deepcopy(read('theory372-375-progress-v10.json'))
progress.update(schema='FourConsecutiveCampaignProgress-v11',previous_progress=pin('theory372-375-progress-v10.json'),status='Theory372-374 actual-clean-closed;375 synthesis complete pending clean observation; four-campaign goal active',actual_completed_campaigns=3,current_campaign=375,complete_execution_scope=pin('campaign-code/theory375/execution-scope-v1.json'),current_closure_gate=closure,goal_complete=False)
progress['campaigns'][3].update(mathematical_publication=True,search_validation=True,coverage_pass=True,complete_successor=True,closure=closure,complete_by_enclosing_synthesis_commit=True,clean_tree=False,closed=False)
pr=freeze('theory372-375-progress-v11.json',progress)
pointer=read('research-frontier-current.json')
pointer.update(schema='ResearchFrontierCurrent-v29',active_campaign=375,active_execution_scope=pin('campaign-code/theory375/execution-scope-v1.json'),current_blind_adjudication=pin('campaign-code/theory375/blind/root-adjudication-v1.json'),active_campaign_status='synthesis-closing',status='Theory375 validated complete by enclosing synthesis commit; actual clean observation pending;376 unopened. Four-campaign goal active.',scope=pin('next-campaign-after-theory375.md'),commitment_scope=pin('planning/after-theory375/scope-v1.json'),frontier_manifest=front,active_publication=pin('theory375-scoped-math-publication-v1.json'),campaign_closure=closure,complete_new_discovery_frontier=pin('theory375-discovery-backlog-v1.json'),current_manual=pin('theory375-search-manual-v1.md'),operational_search=pin('theory375-search-current-v1.json'),final_root_adjudication=pin('campaign-code/theory375/root/complete-receiver-coverage-v1.json'),four_campaign_progress=pr,closure='python apoly/research_commitments.py closure --scope campaign-code/theory375/executed-scope-v1.json',validate='python apoly/research_commitments.py validate --scope planning/after-theory375/scope-v1.json',goal_complete=False)
(R/'research-frontier-current.json').write_text(json.dumps(pointer,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
road=R/'global-relation-complex-roadmap.md'
road.write_text(road.read_text()+(R/'campaign-code/theory375/root/roadmap-input-v1.md').read_text())
print(json.dumps(dict(status='SYNTHESIS-RECORDS-FROZEN',validation=validation,closure=closure,actual_completed=3)))
