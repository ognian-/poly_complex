#!/usr/bin/env python3
"""Generate incomplete root-admission templates inside owned preparation only."""
import argparse
from transport_v1 import (Store, pin, write, OWN, SELF, SOURCE_SCOPE, SEARCH_ADDENDUM,
    DISCUSSION_EXTENSION, merge_addenda, BASELINE, AUTHORIZED, DEPS)

def main(version):
    s=Store();old=s.checked(SOURCE_SCOPE);effective=merge_addenda(s,old,None,require_root=False)
    baseline=pin('campaign-code/theory428/root/baseline-observation-v1.json')
    goal=pin('campaign-code/theory428/root/goal-v1.json')
    blind=pin('campaign-code/theory428/root/blind-adjudication-v1.json')
    common=dict(root_adjudicated=False,adjudicated_by=None,automatic_promotions=0)
    registry=dict(common,schema='Theory428MandatoryOpeningAddenda-v1',
        completeness_adjudicated=False,mandatory_addenda=[SEARCH_ADDENDUM,DISCUSSION_EXTENSION],
        all_addenda_mandatory=True,discussion_extension_adopted_as_pending_existing_requirements=False)
    allocation=s.read(OWN+'paper-execution-allocation-proposal-v1.json')
    continuation=dict(campaign=428,campaign_index=1,goal_campaigns=AUTHORIZED,
        completed_campaigns=[],goal_complete=False,remaining_after_campaign=[429,430,431,432,433,
        'Independent aggregate428–433 review','Complete unopened434 successor',
        'Final clean HEAD=upstream=live remote'])
    contract=dict(common,schema='Theory428RootProspectiveContract-v1',campaign=428,campaign_index=1,
        authorized_campaigns=AUTHORIZED,completed_campaigns=[],goal_complete=False,goal_still_active=True,
        active_goal=goal,baseline=baseline,blind_admission=blind,complete_scope=SOURCE_SCOPE,
        mandatory_addenda=[SEARCH_ADDENDUM,DISCUSSION_EXTENSION],complete_counts=effective['counts'],
        current_search=old['current_search_configuration'],current_manual=old['current_manual'],
        current_qualifications=old['complete_current_inputs']['current_qualifications'],
        inherited_test_portfolio=old['current_execution_test_portfolio'],
        materializer=old['current_execution_test_materializer'],
        campaign_goal=s.checked(goal)['tool_goal']['objective'],campaign_goal_status='active',
        goal_continuation=continuation,paper_to_execution_allocation=allocation,
        mathematical_scope=dict(complete_frontier=SOURCE_SCOPE,
            campaign_plan=pin('campaign-code/theory428/root/campaign-plan-v1.md'),
            accepted_discussion_extension=DISCUSSION_EXTENSION,
            original_receiver_guard='Ordinary continuous U→C49 maps have H1 rank≤1; correspondences/derived transfers/changed sources require their own verified comparison.',
            completed_octic_input='Theory422 already supplies an effective saturated-ideal recipe on the declared whole smooth isogeny branch with degree896/support65536/denominator2^19D bounds and transported rank2 marking. New427 degree16 central supports require their own extension/comparison.'),
        primary_frontier=pin('campaign-code/theory428/root/campaign-plan-v1.md'),
        campaign_success_criteria=['New receiver-local constructions, obstructions or exact missing-producer advances on complete inherited questions',
            'Fresh blind halo, conditioned source/adapter/surprise lanes and trajectory evaluation',
            'At least25% actual substantive paper-to-execution effort with explicit native/callable/written authority',
            'Exact search and guard checks, root adjudication, typed publication and complete429 successor',
            'Validated coherent commits and regular pushes'],
        campaign_hostile_controls=['Equal rank or symplectic splitting claimed to identify original marking or Hodge factor',
            'Known literature method relabeled novel','Theory422 effective recipe described as missing',
            'Local Ext or one joint deformation claimed all-direction global semiregularity',
            'Exact-ID speed bypasses digest/authority/qualification checks','Local example closes its broader parent'],
        campaign_nonclaims=['No general Hodge solution or variety rationality claim',
            'No literature novelty without primary-source comparison','No original-line validation without essential actual maps',
            'No native execution or Lean authority inferred from separate checkers'],
        successor_campaign=429,successor_opened=False,complete_successor_freeze_pending=True,
        successor_authorized_in_current_batch=True,successor_requires_new_authorization=False,
        successor_after_batch=434,successor_after_batch_opened=False,
        successor_after_batch_requires_new_authorization=True)
    predecessors=[
        'campaign-code/theory427/root/campaign-close-v1.json',
        'campaign-code/theory427/root/canonical-closure-install-v1.json',
        'campaign-code/batch424-427-review/final-aggregate-review-v1.json',
        'campaign-code/batch424-427-review/root-final-adjudication-v1.json',
        'campaign-code/batch424-427-review/root-effort-reconciliation-v2.json',
        'theory424-427-batch-synthesis-v1.md']
    opening=dict(common,schema='Theory428OpeningAdmission-v1',implementation=pin(SELF),
        baseline_commit=BASELINE,baseline_observation=baseline,active_goal=goal,successor=SOURCE_SCOPE,
        clean_closure=pin('campaign-code/batch424-427-review/root-final-adjudication-v1.json'),
        blind_admission=blind,prospective_contract=None,helper_review=None,
        predecessor_pointer=pin('research-frontier-current.json'),
        predecessor_authority_inputs=[pin(p)for p in predecessors],
        predecessor_clean_push_verified=False,all_complete_successor_obligations_admitted=False,
        mandatory_addenda_registry=None,mandatory_addenda_complete=False,
        complete_counts=effective['counts'],completed_scoped_operands=75,
        completed_campaigns=[],authorized_campaigns=AUTHORIZED,goal_complete=False)
    install=dict(common,schema='Theory428OpeningInstallationAdmission-v1',stage=None,
        implementation=pin(SELF),opening_admission=None)
    review=dict(schema='Theory428OpeningHelperReview-v1',status='NOT-REVIEWED',
        implementation=pin(SELF),independent_of_implementation_author=False,
        exact_projection_reconstruction=None,hostile_admission_checks=None)
    outputs={name:write(OWN+f'{name}-v{version}.json',value)for name,value in [
        ('mandatory-addenda-template',registry),('prospective-contract-template',contract),
        ('admission-template',opening),('installation-admission-template',install),('helper-review-template',review)]}
    s.finish();return outputs

if __name__=='__main__':
    import json
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--version',type=int,default=1)
    print(json.dumps(main(p.parse_args().version),indent=2))
