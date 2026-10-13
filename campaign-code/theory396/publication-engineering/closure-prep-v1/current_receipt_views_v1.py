"""Pure current-schema closure views; preserve raw receipts and authority classes."""
from copy import deepcopy

def need(ok,message):
 if not ok:raise ValueError(message)

def zero(value,label):
 need(type(value.get('automatic_promotions'))is int and value['automatic_promotions']==0,label+' promotion boundary')

def current_runtime_counts(review,native,proposed_rows,admitted_rows):
 zero(review,'runtime');zero(native,'native display')
 need(review['schema']=='Theory396CandidateRuntimeAdmissionReview-v2' and review['status']=='PASS','Wrong actual runtime schema/status')
 need(review['public_admission_performed']is False and review['registry_mutated']is False and review['admitted_native_ports']==0,'Prospective review authority differs')
 need(native['schema']=='Theory396CurrentNativeBoundaryDisplayReview-v1'and native['status']=='PASS','Wrong native display review')
 need(admitted_rows==proposed_rows and len(admitted_rows)==len({r['id']for r in admitted_rows})==review['proposed_service_count'],'Runtime proposal differs from actually admitted rows')
 old=review['inherited_service_count'];total=review['proposed_service_count']
 need(type(old)is int and type(total)is int and 0<=old<=total,'Invalid actual runtime counts')
 keys=('inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union','new_native_rules','new_native_interfaces')
 need(all(type(native[k])is int and native[k]>=0 for k in keys),'Native count type differs')
 need(native['new_native_rules']==native['new_native_interfaces']==0,'Unreviewed native addition')
 return dict(total_services=total,new_services=total-old,**{k:native[k]for k in keys})

def current_trajectory_check(t,model,suite,evaluation_ref):
 for name,packet in [('trajectory',t),('model card',model),('frozen suite',suite)]:zero(packet,name)
 need(t['schema']=='Theory396TrajectoryEvaluation-v1' and t['status']=='PASS','Wrong current evaluation schema/status')
 need(t['training_performed']is False and t['learned_model_used']is False and type(t['training_effective_sample_size'])is int and t['training_effective_sample_size']==0,'Trajectory training authority changed')
 need(t['learned_inference']is False and t['readiness_gate']is False and t['ranking_gain_claimed']is False,'Trajectory learned/ranking authority changed')
 need(model['schema']=='Theory396TrajectoryModelCard-v1' and model['evaluation']==evaluation_ref,'Model card names another evaluation')
 need(model['training']is False and model['training_ESS']==0 and model['readiness_gate']is False and model['reinforcement_learning']is False and model['return_conditioning']is False and model['learned_inference']is False,'Current model readiness gate changed')
 cases=suite['cases'];ids=[r['id']for r in cases]
 need(len(ids)==len(set(ids))==t['canonical_episode_rows']==model['canonical_episode_rows'],'Canonical case count/identity differs')
 need(all(type(r['checker_budget'])is int and r['checker_budget']>=0 for r in cases),'Invalid frozen case budget')
 byid={r['id']:r for r in cases};policies=t['policy_results']
 need(len(policies)>=2 and set(policies)==set(suite['policies']),'Current policy set differs')
 budget_rows=[];total_calls=0
 for name,row in policies.items():
  outcomes=row['outcomes'];need([o['case']for o in outcomes]==ids,'Policy case sequence differs')
  budget_rows.append([(o['case'],byid[o['case']]['checker_budget'],o['checker_calls'])for o in outcomes])
  need(all(type(o['checker_calls'])is int and 0<=o['checker_calls']<=byid[o['case']]['checker_budget']for o in outcomes),'Checker budget exceeded/type differs')
  used=sum(o['checker_calls']for o in outcomes);allocated=sum(byid[o['case']]['checker_budget']for o in outcomes)
  need(row['actual_checker_calls']==used and row['allocated_checker_budget']==allocated,'Trajectory budget arithmetic differs')
  need(all(o['terminal_class']in ('validated','useful-partial','invalid','bounded-no-path')for o in outcomes),'Unknown trajectory terminal class')
  counts={k:sum(o['terminal_class']==k for o in outcomes)for k in ('validated','useful-partial','invalid','bounded-no-path')}
  need(row['terminal_classes']==counts,'Terminal display differs from actual outcomes')
  total_calls+=used
 need(all(r==budget_rows[0]for r in budget_rows),'Per-case allocated/actual checker budgets differ')
 need(sum(len(row['outcomes'])for row in policies.values())==t['raw_episode_rows']==model['raw_episode_rows'],'Raw trajectory count differs')
 audit=t['leakage_audit'];need(audit==model['leakage_audit'],'Model leakage audit differs')
 need(audit['policy_companions_quotiented']is True and audit['whole_AF_family_grouped']is True,'Dependent family quotient dropped')
 need(audit['query_design_knows_research']is True and audit['role_coupling_disclosed']is True and audit['blind']is False,'Conditioned origin/exposure boundary changed')
 need(audit['no_fitting']is True and audit['labels_excluded_from_ranking_features']is True and audit['ids_paths_work_numbers_excluded_from_ranking_features']is True,'Leakage feature boundary changed')
 need(t['temporal_holdout']==model['temporal_holdout'] and t['whole_lineage_holdout']==model['whole_lineage_holdout'],'Holdout views differ')
 need(t['temporal_holdout']['genuine_unseen_generalization']is False and t['whole_lineage_holdout']['genuine_unseen_generalization']is False,'Availability holdout promoted to unseen generalization')
 need('bounded_no_path'in t and t['comparison_limit']==model['comparison_limit'],'Missing bounded search/comparison qualification')
 return dict(canonical_trajectory_states=t['canonical_episode_rows'],symbolic_trajectory_traces=t['raw_episode_rows'],actual_policy_checker_calls=total_calls,executed_mathematical_families=t['executed_mathematical_families'],training_ESS=0,readiness_gate=False)
