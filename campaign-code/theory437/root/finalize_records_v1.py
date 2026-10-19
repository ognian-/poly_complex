"""Record actual reviewed Theory437 closure; no inference about git/goal status."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
P='campaign-code/theory437/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,x):(R/p).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
F=lambda p:pin(P+p)
stage=read(P+'continuity/staged-v1/staging-manifest.json')
installation=read(P+'root/closure-installation-v1.json')
assert installation['status']=='INSTALLED'
assert read('discovery-frontier/commitments-current-v1.json')['manifest']==stage['proposed_manifest']
for path in ['review-math/synthesis-review-v1.json','review-math/closure-predicates-review-v1.json','review-runtime/public-review-v2.json','continuity/closure-review-v1.json']:
 assert read(P+path)['status'].startswith('PASS'),path
closure=dict(schema='Theory437RootCampaignClosure-v1',status='COMPLETE-SCOPED-CAMPAIGN',adjudicated_by='root',
 baseline_commit='b7f6a8ba2fc1936b68502fadd0a290aa470845cb',opening=F('root/opening-v1.json'),
 mathematical_admission=F('root/mathematical-admission-v1.json'),current_addendum=F('root/current-addendum-v2.json'),
 independent_mathematics=F('review-math/final-root-selection-review-v1.json'),
 paper=dict(manuscript=F('paper/manuscript-v2.md'),manifest=F('paper/draft-manifest-v2.json'),independent_review=F('review-math/paper-review-v2.json'),user_accepted=False,submitted=False,novelty_established=False),
 publication=pin('theory437-scoped-math-publication-v1.json'),runtime=F('review-runtime/public-review-v2.json'),search_activation=F('root/search-activation-v1.json'),
 continuity=dict(installation=F('root/closure-installation-v1.json'),gate=F('continuity/staged-v1/closure-gate-receipt.json'),
  independent_review=F('continuity/closure-review-v1.json'),mathematical_predicates=F('review-math/closure-predicates-review-v1.json'),
  executed_scope=stage['executed_scope'],successor_execution_scope=stage['successor_execution_scope'],successor_conservation_scope=stage['successor_conservation_scope'],
  event_count=6060,commitments=492,pending=279,active_partial=3,deferred=276,original_deferred=275,new_operational_deferred=1,
  exact_questions_closed=2,new_questions=3,inherited_watched=275,newly_affected_deferred=276,conserved_watched=276,deferred_execution_credit=0),
 lanes=F('root/campaign-lanes-final-v1.json'),protected_effort=F('root/effort-final-v1.json'),trajectory=F('root/trajectory-evaluation-v1.json'),
 synthesis=pin('theory437-synthesis-v1.md'),synthesis_review=F('review-math/synthesis-review-v1.json'),persistent_backlog=pin('theory437-discovery-backlog-v1.json'),
 successor_narrative=pin('planning/after-theory437/README.md'),counts=dict(new_written_records=10,total_reviewed_records=4351,new_checked_services=3,total_checked_services=435,new_native_rules=0,native_rules_declared=436,native_interfaces_declared=443),
 native_runtime=dict(status='inherited current-policy rejection',evidence=F('review-runtime/native-policy-role-review-v1.json'),migration_commitment='search-native-policy-migration-437',bypassed=False),
 remaining_debt=['Rank36 residual ambient saturation, arithmetic/full marked comparison and integral Chow descent',
  'Moving integral Betti comparison, realizable denominators, field/cover descent and broader domain',
  'Explicit quotient Kummer identification, abelian equations, degree3 donor gluing, marking and descent',
  'Versioned native current-policy admission migration; no current native execution success claim',
  'Further paper review and user satisfaction; no exhaustive novelty claim'],
 detour_continues=True,full_frontier_executed=False,user_paper_acceptance=False,next_campaign_opened=False,automatic_promotions=0,git_and_goal_tool_completion_not_inferred=True)
write(P+'root/campaign-close-v1.json',closure)
f=read('research-frontier-current.json')
f.update(active_campaign=None,active_campaign_status='closed-paper-detour-continuing',active_publication=pin('theory437-scoped-math-publication-v1.json'),
 authorized_campaigns=[437],campaign_index=1,campaign_scope_achieved=True,commitment_scope=stage['successor_conservation_scope'],complete_successor_scope=stage['successor_conservation_scope'],
 completed_campaigns_in_batch=[437],current_execution_scope=None,current_goal=None,current_logical_commitment_manifest=stage['proposed_manifest'],
 current_manual=pin('theory437-search-manual-v2.md'),frontier_manifest=pin('theory437-discovery-backlog-v1.json'),goal_scope_achieved=True,last_published_campaign=437,
 last_published_closure=F('root/campaign-close-v1.json'),next_campaign=438,next_campaign_authorized=False,next_campaign_opened=False,
 opening_completion=F('review-continuity/opening-check-output-v1.json'),operational_search=pin('theory437-search-current-v2.json'),prospective_contract=F('root/opening-v1.json'),
 scope=pin('planning/after-theory437/README.md'),status='Theory437 complete: exact moving marked-cycle recipes, ambient rank8 primitivity and rational descent, full K3 lattice and explicit quotient-side involution. Ten records and three services active; native runtime has a tracked inherited policy mismatch. Two exact questions closed with residual successors;275 original deferred plus one operational question conserved.',
 validate='python3 -B campaign-code/theory437/continuity/detour_gate_v1.py closure --scope campaign-code/theory437/continuity/staged-v1/executed-detour-scope.json',
 complete_successor_scope_semantics='Latest6060-event complete conservation view plus three-active/276-deferred schedule. Original275 deferred facets and full return frontier preserved; new operational native migration separately pending.',
 detour_execution_scope=stage['successor_execution_scope'],detour_successor_scope=stage['successor_execution_scope'],current_root_adjudication=F('root/mathematical-admission-v1.json'),current_qualification_addendum=F('root/current-addendum-v2.json'))
f['active_research_detour']['status']='continuing-after-theory437'
f['protected_effort']['actual_reconciliation']=F('root/effort-final-v1.json')
f['historical_theory436_final_frontier']=F('root/baseline-snapshots/research-frontier-current.json')
f['historical_theory437_opening']=F('root/opening-v1.json')
f['historical_theory437_execution_scope']=stage['executed_scope']
f['current_completion_qualification']=dict(schema='Theory437CurrentCompletionQualification-v1',campaign_closure=F('root/campaign-close-v1.json'),
 installed_runtime=F('review-runtime/public-review-v2.json'),installed_closure=F('root/closure-installation-v1.json'),final_synthesis=pin('theory437-synthesis-v1.md'),
 complete_unopened_successor=stage['successor_conservation_scope'],active_deferred_successor=stage['successor_execution_scope'],
 native_runtime_limitation=F('review-runtime/native-policy-role-review-v1.json'),does_not_claim_git_sync_or_goal_tool_completion=True,automatic_promotions=0)
write('research-frontier-current.json',f)
print('Reviewed actual closure recorded;438 remains unopened and native migration pending.')
