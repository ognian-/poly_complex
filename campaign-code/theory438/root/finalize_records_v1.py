"""Publish reviewed scope closure and the complete unopened successor."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[3];P='campaign-code/theory438/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(p,v,raw=False,mutable=False):
 b=v.encode() if raw else (json.dumps(v,indent=2,ensure_ascii=False)+'\n').encode();f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
 assert mutable or not f.exists() or f.read_bytes()==b,p
 f.write_bytes(b);return pin(p)
F=lambda p:pin(P+p)
s=read(P+'continuity/staged-v2/staging-manifest.json')
assert read(P+'root/closure-installation-v1.json')['status']=='INSTALLED'
assert read('discovery-frontier/commitments-current-v1.json')['manifest']==s['proposed_manifest']
for p in ['review-runtime/public-review-v2.json','review-closure/closure-review-v1.json','review-math-octic/synthesis-math-review-v1.json']:
 assert read(P+p)['status'].startswith('PASS')
nexttext='''# Successor after Theory438: abelian identification and integral cycle deformation

Theory438 is closed. This is the complete recommended successor, not an opened
or authorized new campaign. The user-authorized paper detour continues until a
paper the user considers satisfactory; publication and internal review do not
supply that acceptance.

The [persistent backlog](../../theory438-discovery-backlog-v1.json) carries the
three active mathematical questions, all19 explicit facets, and all275 original
deferred commitments. Its
[conservation scope](../../campaign-code/theory438/continuity/staged-v2/successor-conservation-scope.json)
and [execution scope](../../campaign-code/theory438/continuity/staged-v2/successor-execution-scope.json)
are pinned to6065 events and492 commitments:214 closed and278 pending. The
operational native-policy migration is closed against actual reviewed execution;
its historical watch6055 remains archived with the activated dependency. All275
original deferred watch sets are conserved and augmented without execution credit.

1. **Actual K3 abelian carrier.** Identify or distinguish the candidate
   (Eplus×E0)/<(P,(0,i))> from the abelian surface whose Kummer is the now identified
   Y_a. The explicit degree-three isogeny and kernel are available. Compare actual
   Kummer function fields or construct an integral Hodge correspondence, then
   recover the old H1 marking and arithmetic descent. Retain individual CM
   rank-jump lattices and primary-source/object-priority comparison; the all-smooth
   SI theorem does not give a fixed rank-four Gram at those points.
2. **Full residual octic sector.** Use the primitive rank36/rank37 integral basis
   and eight actual arithmetic maps. Construct smaller-field integral cycles for
   invariant classes; the norm index256 leaves the full integral Chow descent
   image unknown. Keep Chow equivalence, geometric continuation, singular Segre
   and refined-intersection comparisons, other character sectors and independent
   octic prior-art comparison active. No all-Hodge exhaustion is inferred.
3. **Integral moving cycles.** Test deformation of the explicit central integral
   combinations C1,C2 representing8v1,8v2, or compute an actual obstruction. This
   connects the central optimum8 with the moving bound16384. Retain integral Chow
   descent, actual marking on the other seven cover components, singular models
   and specialization, and the distinct degree64 inverse's exceptional cycles.
   Existing rational existence and the exact moving recipe are inputs, not new
   targets to reopen.

Sequence these tests without dropping any active facet. Record actual failed
attempts, useful alternate proofs, source guards and reopening producers.
Use the new equations and exact checkers to test candidates; a matched Gram,
invariant cohomology class or search hit alone does not identify a geometric
object or prove Chow descent. The
[reviewed draft](../../campaign-code/theory438/paper/manuscript-v2.md) and
[synthesis](../../theory438-synthesis-v2.md) separate the proved claims and debt.

Reserve at least25% of substantive effort for primary papers adapted into actual
receiver execution. Run fresh blind four-client sentinels, conditioned exact-source
and adapter readers, an orthogonal surprise role, and independent skeptical review.
Evaluate the verifier-constrained trajectory lane honestly, without counting
companion receipts as independent families or assigning unsupported holdout scores.
Maintain current search/manual and test actual dispatch after changed dependencies.
The atlas remains the primary deliverable. Restore the complete inherited frontier,
including all unfinished detour facets and new discoveries, after user satisfaction.
'''
nextref=put('planning/after-theory438/README.md',nexttext,raw=True)
benchmark=put('theory438-benchmark-receipts-v1.json',dict(schema='Theory438BenchmarkReceipts-v1',standing_client_manifest=pin('benchmark-clients/manifest-v31.json'),blind=F('blind-halo/advisory-v1.json'),conditioned=F('root/conditioned-halo-v1.json'),new_hard_discharges=0,clients={'classical-hodge':'Explicit target-specific Kummer/integral-sector/marked-cycle advances; general Hodge and full benchmark remain open.','categorical-kahler':'No new actual Floer or same-object semiregularity adapter; no-change.','discrete-lie':'No new standing boundary/building producer; no-change.','condensed-perfectoid':'No new filtered Nygaard or solid-limit adapter; no-change.'},standing_client_definitions_unchanged=True,automatic_promotions=0))
closure=dict(schema='Theory438RootCampaignClosure-v1',status='COMPLETE-SCOPED-CAMPAIGN',adjudicated_by='root',baseline_commit='509623ec07e4bd5775a7d947eafb429886b69513',opening=F('root/opening-v1.json'),mathematical_admission=F('root/mathematical-admission-v2.json'),current_addendum=F('root/current-addendum-v2.json'),independent_mathematics=F('publication/root-selection-review-v1.json'),paper=dict(manuscript=F('paper/manuscript-v2.md'),manifest=F('paper/draft-manifest-v2.json'),admission=F('root/paper-admission-v1.json'),independent_review=F('review-math-octic/paper-review-v2.json'),user_accepted=False,submitted=False,novelty_established=False),publication=pin('theory438-scoped-math-publication-v1.json'),runtime=F('review-runtime/public-review-v2.json'),search_activation=F('root/search-activation-v1.json'),continuity=dict(installation=F('root/closure-installation-v1.json'),gate=F('continuity/staged-v2/closure-gate-receipt.json'),independent_review=F('review-closure/closure-review-v1.json'),executed_scope=s['executed_scope'],successor_execution_scope=s['successor_execution_scope'],successor_conservation_scope=s['successor_conservation_scope'],event_count=6065,commitments=492,closed=214,pending=278,active_partial=3,deferred=275,original_deferred=275,exact_mathematical_questions_closed=0,operational_questions_closed=1,new_questions=0,inherited_watched=275,newly_affected_deferred=s['newly_watched'],conserved_watched=s['conserved_watched'],activated_historical_watch6055_preserved=True,deferred_execution_credit=0),lanes=F('root/campaign-lanes-final-v1.json'),protected_effort=F('root/effort-final-v1.json'),trajectory=F('root/trajectory-evaluation-v1.json'),benchmarks=benchmark,synthesis=pin('theory438-synthesis-v2.md'),synthesis_math_review=F('review-math-octic/synthesis-math-review-v1.json'),persistent_backlog=pin('theory438-discovery-backlog-v1.json'),successor_narrative=nextref,counts=dict(new_written_records=8,total_reviewed_records=4359,new_checked_services=4,total_checked_services=439,new_native_rules=0,native_rules=436,native_interfaces=443),native_runtime=dict(status='reviewed-versioned-live-policy-migration-resolved',actual_execution=F('review-runtime/public-review-v1.json'),final_metadata_readiness=F('review-runtime/public-review-v2.json'),archived_policy_substitution=False),remaining_debt=['Actual abelian gluing/Kummer comparison, old integral donor marking, arithmetic descent and individual CM lattices','Integral Chow descent/equivalence and continuation of the full octic sector; singular and other-character facets','Deformation of central integral cycles, moving optimum, integral descent, other branches, singular specialization and inverse exceptional corrections','Object-level primary-source comparisons and user satisfaction with the paper'],detour_continues=True,full_frontier_executed=False,user_paper_acceptance=False,next_campaign_opened=False,automatic_promotions=0,git_and_goal_tool_completion_not_inferred=True)
cl=put(P+'root/campaign-close-v1.json',closure)
f=read('research-frontier-current.json')
f.update(active_campaign=None,active_campaign_status='closed-paper-detour-continuing',active_publication=pin('theory438-scoped-math-publication-v1.json'),authorized_campaigns=[438],campaign_index=1,campaign_scope_achieved=True,canonical_commitment_counts=dict(events=6065,total=492,closed=214,unfinished=278,active=3,mathematical_active=3,operational_active=0,original_deferred=275,source='Exact independently reconstructed canonical6065event projection.'),commitment_scope=s['successor_conservation_scope'],complete_successor_scope=s['successor_conservation_scope'],completed_campaigns_in_batch=[438],current_execution_scope=None,current_goal=None,current_logical_commitment_manifest=s['proposed_manifest'],current_manual=pin('theory438-search-manual-v2.md'),frontier_manifest=pin('theory438-discovery-backlog-v1.json'),goal_scope_achieved=True,last_published_campaign=438,last_published_closure=cl,next_campaign=439,next_campaign_authorized=False,next_campaign_opened=False,successor_requires_new_authorization=True,opening_completion=F('review-continuity/opening-check-output-v1.json'),operational_search=pin('theory438-search-current-v2.json'),prospective_contract=F('root/opening-v1.json'),scope=nextref,status='Theory438 complete: actual all-smooth quotient Kummer, explicit degree3 isogeny, primitive rank37 integral octic cycle sector, integral original marking, sharp central coefficients and moving rational field descent. Eight records/four services active; native policy migration resolved. Three mathematical parents remain partial;275 original deferred questions conserved.',validate='python3 -B campaign-code/theory438/continuity/detour_closure_gate_v2.py closure --scope campaign-code/theory438/continuity/staged-v2/executed-detour-scope.json',complete_successor_scope_semantics='Complete6065event conservation view plus three-active/275-deferred schedule. All inherited facets and original full return frontier preserved;439 unopened.',detour_execution_scope=s['successor_execution_scope'],detour_successor_scope=s['successor_execution_scope'],current_root_adjudication=F('root/mathematical-admission-v2.json'),current_qualification_addendum=F('root/current-addendum-v2.json'))
f['active_research_detour']['status']='continuing-after-theory438'
f['protected_effort']['actual_reconciliation']=F('root/effort-final-v1.json')
f['historical_theory438_opening']=F('root/opening-v1.json');f['historical_theory438_execution_scope']=s['executed_scope']
f['current_completion_qualification']=dict(schema='Theory438CurrentCompletionQualification-v1',campaign_closure=cl,installed_runtime=F('review-runtime/public-review-v2.json'),installed_closure=F('root/closure-installation-v1.json'),final_synthesis=pin('theory438-synthesis-v2.md'),complete_unopened_successor=s['successor_conservation_scope'],active_deferred_successor=s['successor_execution_scope'],does_not_claim_git_sync_or_goal_tool_completion=True,automatic_promotions=0)
put('research-frontier-current.json',f,mutable=True)
road=R/'global-relation-complex-roadmap.md'
addition='''\n## Theory438: actual Kummer quotient and integral octic sector\n\nThe explicit quotient of Q_a is now identified as Kummer for every smooth\nparameter, with an explicit degree-three donor isogeny and kernel. The proposed\nabelian gluing, old integral H1 marking and descent remain active. Actual full36\nPham duals and a degree-one plane give a primitive rank37 residual/hyperplane\nsector whose integral classes have integral cycle representatives. Original\nmarked periods yield8Z², and central integral residual combinations attain the\nsharp basis denominator8. Their deformation is open; the existing moving\nrational recipe retains bound16384 and now has genuine quadratic-field descent.\n\nSee the [reviewed synthesis](theory438-synthesis-v2.md),\n[paper](campaign-code/theory438/paper/manuscript-v2.md) and\n[complete successor](planning/after-theory438/README.md). Eight written records\nand four checked services enrich the atlas; native mathematical contracts remain\nunchanged and the live-policy migration is resolved. All three mathematical\nparents,19 explicit facets and275 deferred commitments remain conserved, including\nseparate octic and K3 prior-art comparison. The paper detour continues without\ninferred novelty, general Hodge resolution or user acceptance.\n'''
if '## Theory438:' not in road.read_text():road.write_text(road.read_text()+addition)
print('Reviewed closure recorded;439 remainsunopened;214closed+278pending.')
