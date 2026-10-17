"""Root admission of the reviewed complete430 opening; no mathematical promotion."""
import json, hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[3]
D=R/'campaign-code/theory430/root'
def read(p): return json.loads((R/p).read_text())
def pin(p):
    b=(R/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,o):
    p=D/name; assert not p.exists(); p.write_text(json.dumps(o,indent=2)+'\n'); return pin(str(p.relative_to(R)))
scope=read('planning/after-theory429/scope-v1.json')
base=read('campaign-code/theory430/root/baseline-observation-v1.json')
freeze=read('campaign-code/theory430/blind-halo/frozen-input-manifest-v1.json')
owned=read('campaign-code/theory430/blind-halo/artifact-manifest-v1.json')
artifacts=[]
for p in owned['artifacts']:
    q=pin(p['path']); assert q==p,(p,q); artifacts.append(q)
original=write('original-blind-evidence-manifest-v1.json',dict(schema='Theory430RootOriginalBlindEvidenceView-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,repository_commit=freeze['repository_commit'],client_count=4,corpus_read_before_freeze=False,artifacts=artifacts,derivation='Later root view of the frozen original packet, not a new or backdated blind pass.'))
A=read('theory429-search-current-v1.json');B=read('theory429-search-current-v2.json')
changed={k:dict(before=A.get(k),after=B.get(k)) for k in sorted(A.keys()|B.keys()) if A.get(k)!=B.get(k)}
checks=[]
for p in freeze['inputs']:
    snapshot='campaign-code/theory430/blind-halo/snapshots/'+p['path']
    sp=pin(snapshot); assert (sp['bytes'],sp['sha256'])==(p['bytes'],p['sha256'])
    if p['path']=='search-manual.md':
        cp=pin('theory428-search-manual-v1.md');assert cp['sha256']==sp['sha256']
        reason='Historical live alias now equals immutable428 manual; current alias advanced to429v2.'
    else:
        cp=pin(p['path']);assert cp==p;reason='Unchanged frozen mathematical/input dependency.'
    checks.append(dict(original=p,snapshot=sp,current_or_historical_immutable=cp,reason=reason))
comparison=write('blind-dependency-comparison-v1.json',dict(schema='Theory430BlindDependencyComparison-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,original_exposure_commit=freeze['repository_commit'],current_commit=base['baseline_commit'],inputs=checks,configuration_changes=changed,mathematical_publication_unchanged=True,benchmark_predicates_unchanged=True,admitted_context_frontend=pin('campaign-code/theory429/root/context-frontend-admission-v1.json'),current_public_execution_review=pin('campaign-code/theory429/review-publication/public-execution-review-v1.json'),conclusion='Conditioned rebase preserves original blind findings. Current v2 exposes previously admitted contract guards; no new benchmark discharge.'))
rebase=write('conditioned-blind-rebase-v1.json',dict(schema='Theory430ConditionedBlindRebase-v1',freeze_kind='conditioned-dependency-rebase',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,this_is_not_a_new_blind_pass=True,original_blind_history_preserved=True,corpus_read_before_rebase=False,repository_commit=base['baseline_commit'],client_count=4,original_blind_manifest=original,original_blind_advisory=pin('campaign-code/theory430/blind-halo/advisory-v1.json'),original_exposure_commit=freeze['repository_commit'],dependency_comparison=comparison,artifacts=[comparison,pin('campaign-code/theory430/root/baseline-observation-v1.json')]))
blind=write('blind-adjudication-v2.json',dict(schema='Theory430BlindRootAdjudication-v2',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,campaign=430,four_clients=True,corpus_may_now_be_read=True,manifest=rebase,advisory=pin('campaign-code/theory430/blind-halo/advisory-v1.json'),prior_preparation=pin('campaign-code/theory430/root/blind-adjudication-v1.json'),root_decision='Preserve all15 open broad predicates; use typed octic/original-marking and actual boundary/operator triggers; perfect cotangent double has changed receiver and condensed no-change.'))
c=read('campaign-code/theory430/opening-engineering/prospective-contract-template-v1.json')
prior=read('campaign-code/theory429/root/prospective-contract-v1.json')
c.update(root_adjudicated=True,adjudicated_by='root',active_goal=pin('campaign-code/theory430/root/goal-v1.json'),baseline=pin('campaign-code/theory430/root/baseline-observation-v1.json'),blind_admission=blind,complete_scope=pin('planning/after-theory429/scope-v1.json'),complete_counts=scope['counts'],current_search=scope['current_search_configuration'],current_manual=scope['current_manual'],current_qualifications=scope['complete_current_inputs']['current_qualifications'],inherited_test_portfolio=scope['current_execution_test_portfolio'],materializer=scope['current_execution_test_materializer'],mandatory_addenda=scope['mandatory_successor_addenda'],campaign_goal='Advance complete430 frontier: full octic plane-span inverse and original CM-carrier/marking comparisons, global same-object deformation, and all integral/analytic/categorical facets; extend the six-campaign chain.',campaign_success_criteria=[x.replace('429','430').replace('complete430 handoff','complete431 handoff') for x in prior['campaign_success_criteria']],campaign_hostile_controls=prior['campaign_hostile_controls']+['Rational CM-character span mistaken for integral H1 realization or primitive-fourfold surface map.','Doubled compact original carrier mistaken for original open product without divisor comparison.'],campaign_nonclaims=prior['campaign_nonclaims'],goal_continuation=dict(campaign=430,campaign_index=3,completed_campaigns=[428,429],goal_campaigns=list(range(428,434)),goal_complete=False,remaining_after_campaign=[431,432,433,'Independent aggregate428–433 review','Complete unopened434','Final clean local/upstream/live remote']),primary_frontier=pin('campaign-code/theory430/root/campaign-plan-v1.md'))
c['paper_to_execution_allocation']=prior['paper_to_execution_allocation']
c['mathematical_scope']=dict(campaign_plan=pin('campaign-code/theory430/root/campaign-plan-v1.md'),complete_frontier=c['complete_scope'],complete_projection=pin('campaign-code/theory430/opening-engineering/projection-v1/coverage-v1.json'),independent_projection_review=pin('campaign-code/theory430/review-opening/actual-projection-review-v1.json'),prospective_questions=pin('campaign-code/theory430/root/prospective-questions-draft-v1.json'),accepted_discussion_supplements=[pin('campaign-code/theory430/root/accepted-prospective-extension-v1.json')],supplement_consumers=[dict(question='t430-original-doubled-carrier-CM15-direction',test_ordinal=n,status='pending-substantive-pass',mathematical_claim_admitted=False) for n in [17,38,60,68,83,88,89]],supplement_roles=['root','geometry','integral-history','analytic'],supplement_must_enter_complete431=True,inherited_projection_counts_exclude_new_supplement=True)
contract=write('prospective-contract-v1.json',c)
a=read('campaign-code/theory430/opening-engineering/opening-admission-template-v1.json')
a.update(root_adjudicated=True,adjudicated_by='root',all_complete_successor_obligations_admitted=True,mandatory_addenda_complete=True,predecessor_clean_push_verified=True,baseline_commit=base['baseline_commit'],baseline_observation=c['baseline'],active_goal=c['active_goal'],blind_admission=blind,clean_closure=pin('campaign-code/theory429/root/campaign-close-v1.json'),complete_counts=scope['counts'],predecessor_pointer=pin('campaign-code/theory430/root/preopening-frontier-pointer-v1.json'),projection_coverage=c['mathematical_scope']['complete_projection'],prospective_contract=contract,helper_review=pin('campaign-code/theory430/review-opening/helper-review-v1.json'),successor=c['complete_scope'],independent_actual_projection=c['mathematical_scope']['independent_projection_review'])
print(write('opening-admission-v1.json',a))
