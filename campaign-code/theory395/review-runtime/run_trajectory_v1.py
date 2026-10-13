from common_v1 import *
from collections import Counter
import math
import os
import re
import subprocess
import sys
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as dispatch
import checked_source_service_qualified as qualified
os.environ['OPENBLAS_NUM_THREADS']='1'

contracts=[read(str((D/(name+'-service-contract-v1.json')).relative_to(R)))for name in ['beta','square']]
actions=[dict(action_id=c['id'],source_interface=c['input_schema'],target_interface=c['output_schema'],statement=c['name']+' '+' '.join(c['guards']),family=f,contract=pin(D/(name+'-service-contract-v1.json')),native=False)for c,name,f in zip(contracts,['beta','square'],['shared-beta-ratio-law','integral-concurrent-word-transfer'])]
def question(case,text,kind,input_name,expected,missing=None,mask=None):
    if kind in ('beta','square'):
        a=actions[0 if kind=='beta'else 1];interface=a['source_interface'];family=a['family']
    else:interface=kind;family=kind
    return dict(case=case,question=text,source_interface=interface,family=family,input=pin(D/'inputs'/(input_name+'-v1.json'))if input_name else None,expected=expected,remaining_operand=missing,withheld_family=mask)
qs=[
 question('beta-law','Compute exact beta moments and a size biased shifted shape from independent common rate Gamma primitives.','beta','beta-positive','validated'),
 question('beta-changed','Retain denominator and total dependence for a new rational Gamma shape.','beta','beta-changed','validated'),
 question('beta-physical','Construct the original physical Gamma stream and its ratio law.','beta','beta-positive','useful-partial','Original physical primitive map and verified independence on that receiver.'),
 question('beta-unequal-rate','Use distinct Gamma rates in the ratio factorization.','beta','beta-unequal-rate','invalid'),
 question('square-positive','Retain integral torsion and the mod2 cup detector under a word power attachment.','square','square-2','validated'),
 question('square-negative','Transfer a reversed signed attaching word with its integral loop and face.','square','square-minus-2','validated'),
 question('square-zero','Retain both loop and face when the attaching degree vanishes.','square','square-0','validated'),
 question('square-single-recorder','Realize a primitive original single recorder two cell from the concurrent square.','square','square-1','useful-partial','Primitive single-recorder two cell and original differential-equation realization.'),
 question('square-global85','Extend the local integral retract to all original marked85 attachments.','square','square-2','useful-partial','Every original85/95 attachment, marking, metric and gluing comparison.'),
 question('square-wrong-receiver','Substitute the original all85 receiver for the explicitly named concurrent cell.','square','square-other','invalid'),
 question('original-h1','Produce original CM15 rational surface H1 maps and cup compatible cycle.','OriginalCM15H1Map-v1',None,'bounded-no-path','Original marked rational surface maps with characteristic-zero comparison.'),
 question('full-w3','Construct the full initial Witt W3 differential forms and Nygaard comparison.','InitialW3NygaardComparison-v1',None,'bounded-no-path','Full V squared and dV squared presentation and matching source hypotheses.'),
 question('masked-beta','Recover independent common rate Gamma ratio moments with that entire mechanism family omitted.','beta','beta-positive','bounded-no-path',mask='shared-beta-ratio-law'),
 question('masked-square','Retain integral word attachment torsion while withholding its entire transfer family.','square','square-2','bounded-no-path',mask='integral-concurrent-word-transfer')]
suite=dict(schema='Theory395ProspectiveTrajectorySuite-v1',actions=actions,questions=qs,policies=['typed-literal-overlap','statement-idf'],checker_budget_per_question=1,freeze_before_calls=True,context_informed=True,blind=False,automatic_promotions=0)
save('trajectory/frozen-suite-v1.json',suite)
baseline=dict(schema='Theory395RuntimeBaseline-v1',campaign='Theory395',frozen_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),campaign_baseline='85c642d686c19d411b3c3d464a3ed0ca7cc70ce0',configuration=pin('theory394-search-current-v1.json'),atlas=pin('atlas-deltas/theory394/atlas/manifest.json'),grammar=pin('atlas-deltas/theory394/grammar-manifest.json'),coordinates=pin('theory394-coordinate-delta.json'),benchmarks=[pin('benchmark-clients/'+name+'-v31.json')for name in ['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']],current_registry=pin('atlas-deltas/theory394/checked-source-services-v1.json'),environment=[pin('apoly/checked_source_service.py'),pin('apoly/checked_source_service_qualified.py')],suite=pin(D/'trajectory/frozen-suite-v1.json'),public_service_admission_pending=True,automatic_promotions=0)
save('trajectory/baseline-v1.json',baseline)
old=read(baseline['current_registry']['path']);assert len(old['services'])==190
assert not set(a['action_id']for a in actions)&set(s['id']for s in old['services'])
tokenize=lambda s:set(re.findall(r'[a-z]+',s.casefold()))
docs=[tokenize(a['statement'])for a in actions];df=Counter(t for d in docs for t in d)
results={};alltraces=[]
for policy in suite['policies']:
    outcomes=[]
    for q in qs:
        words=tokenize(q['question'])
        legal=[a for a in actions if a['source_interface']==q['source_interface'] and a['family']!=q['withheld_family']]
        def score(a):
            shared=words&tokenize(a['statement'])
            return len(shared)if policy=='typed-literal-overlap'else sum(1+math.log(3/(1+df[w]))for w in shared)
        ranked=sorted(legal,key=lambda a:(-score(a),a['statement']))
        before=dict(source_interface=q['source_interface'],question=q['question'],visible_actions=[a['action_id']for a in legal],family_mask=q['withheld_family'],checker_budget=1,remaining_operand=q['remaining_operand'])
        steps=[]
        if ranked:
            a=ranked[0];c=next(c for c in contracts if c['id']==a['action_id'])
            out,code=dispatch.execute(c,qualified.strict_input((R/q['input']['path']).read_bytes()))
            output=save('trajectory/'+policy+'-'+q['case']+'-output-v1.json',out)
            if out['status']=='guard-rejected':terminal='invalid'
            else:
                assert out['status']=='checked'
                terminal='useful-partial'if q['remaining_operand']else'validated'
            after=dict(status=out['status'],output=output,checker_budget=0,remaining_operand=q['remaining_operand'],authority='advisory-only')
            steps=[dict(state_before_sha256=digest(before),action=dict(kind='checked-instance',operation=a['action_id'],input=q['input'],source_interface=a['source_interface'],target_interface=a['target_interface']),substitution={'literal_receiver_only':True},guards=c['guards'],result=output,state_after=after,state_after_sha256=digest(after),checker_calls=1)]
        else:terminal='bounded-no-path'
        assert terminal==q['expected'],(q['case'],terminal)
        trace=dict(schema='AtlasTrajectory-v1',trajectory_id=policy+'-'+q['case'],campaign='Theory395',origin_class='context-informed-prospective-runtime-review',frozen_commit=baseline['frozen_commit'],baseline=pin(D/'trajectory/baseline-v1.json'),source_interface=q['source_interface'],target_interface='receiver-local result with explicit residual',visible_slice=pin(D/'trajectory/frozen-suite-v1.json'),initial_state=before,initial_state_sha256=digest(before),construction_ast=dict(kind='sequence',steps=[s['action']for s in steps]),dependency_partial_order=[],steps=steps,terminal_class=terminal,authority_before='candidate',authority_after='advisory-only',manual_adjudication_required=True,automatic_promotions=0,blind=False,retrieval=False,model='none',policy=policy,decoding_budget=1,mathematical_family=q['family'],residual_ast=dict(op='missing-operand'if q['remaining_operand']else'outside-visible-family'if not steps else'none-within-declared-source-law',operand=q['remaining_operand'],withheld_family=q['withheld_family']),native_realization_debt='No native composition or unsupplied receiver realization.',guard_retention=True)
        ref=save('trajectory/'+policy+'-'+q['case']+'-trace-v1.json',trace);alltraces.append(ref)
        outcomes.append(dict(case=q['case'],family=q['family'],checker_budget=1,checker_calls=len(steps),eligible_actions=len(legal),terminal_class=terminal,first_useful_result_checker_call=1 if terminal in ('validated','useful-partial')else None,trace=ref))
    results[policy]=dict(outcomes=outcomes,allocated_checker_budget=len(qs),actual_checker_calls=sum(x['checker_calls']for x in outcomes),terminal_counts=dict(Counter(x['terminal_class']for x in outcomes)))
    print(policy,results[policy]['terminal_counts'],flush=True)
canonical=[]
for i,q in enumerate(qs):canonical.append(dict(case=q['case'],family=q['family'],companions=[r['outcomes'][i]['trace']for r in results.values()],one_question_not_two_independent_examples=True))
save('trajectory/canonical-traces-v1.json',dict(schema='Theory395CanonicalTrajectories-v1',records=canonical,canonical_records=14,raw_records=28,mathematical_families=4,executed_mechanism_families=2,companion_policies_quotiented=True,automatic_promotions=0))
evaluation=dict(schema='Theory395TrajectoryEvaluation-v1',status='PASS',policy_results=results,baseline=pin(D/'trajectory/baseline-v1.json'),case_freeze=pin(D/'trajectory/frozen-suite-v1.json'),canonical_trace_quotient=pin(D/'trajectory/canonical-traces-v1.json'),raw_trajectory_records=28,canonical_cases=14,canonical_records=14,canonical_mathematical_families=4,new_mathematical_example_family_labels=2,executed_families=2,training_performed=False,learned_model_used=False,training_effective_sample_size=0,admissible_training_ESS=0,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,automatic_promotions=0,atlas_mutated=False,new_native_rules=0,new_native_interfaces=0,inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,local_Euler_supporting_engine_rules=25,local_Euler_supporting_engine_interfaces=33,
 leakage_audit=dict(companion_receipts_grouped=True,first_origin_claim=False,blind=False,ranking_tuned_after_results=False,labels_excluded_from_ranking=True,ids_paths_work_numbers_excluded_from_features=True,known_campaign_context=True,no_fitting=True),
 temporal_holdout=dict(status='Two new candidate contract identities and exact request schemas absent from the frozen190-service394 prefix; fresh prospective instances execute through the common dispatcher.',genuine_unseen_generalization=False,limit='Version split and exact source-law availability only. The historical missing beta target was broader than these bounded rational monomial identities, so its physical realization remains open.'),
 whole_lineage_holdout=dict(status='Both entire action families separately removed before ranking',cases=['masked-beta','masked-square'],result='bounded-no-path',genuine_unseen_generalization=False,limit='Checks abstention in the frozen two-contract slice, not learned recovery.'),
 bounded_no_path=dict(cases=['original-h1','full-w3','masked-beta','masked-square'],budget=1,used_calls=0,visible_slice=pin(D/'trajectory/frozen-suite-v1.json'),frozen_atlas=baseline['atlas'],frozen_grammar=baseline['grammar'],model='none',reopening='Supply admitted original H1/full W3 producers or restore a masked source family with exact guards.'),
 metrics=dict(equal_allocated_and_used_per_case=True,validated='5/5 each policy',useful_partials='3/3 each policy',hostile_abstention='2/2 each policy',missing_or_withheld_action_abstention='4/4 each policy',ranking_gain_claimed=False,guard_retention='Exact dependency, rate, coefficient, attachment, word orientation, original-receiver and native boundaries retained.'),
 comparison_limit='Every exact input schema has at most one eligible action; scores are actually computed but tie by the eligibility filter. This is dispatch and guard evidence, not policy ranking superiority.',public_admission_pending=True)
save('trajectory/evaluation-v1.json',evaluation)
save('trajectory/model-card-v1.json',dict(schema='Theory395UntrainedPolicyCard-v1',model='none',policies=suite['policies'],raw_records=28,canonical_records=14,executed_families=2,missing_receiver_question_families=2,training_examples=0,training_ESS=0,readiness_gate=False,reason='No learned improvement or statistical holdout generalization has been shown.',feature_scope='Question and action statement words only after exact source-interface and family-mask filtering.',automatic_promotions=0))
print('PASS equal14 allocated and10 actual checker calls per policy; no training or automatic promotion')
