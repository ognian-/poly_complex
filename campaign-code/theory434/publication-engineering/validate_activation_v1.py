"""Narrow activation-plan guards and pointer conservation. No alias writes."""
from common_v1 import *
from prepare_activation_v1 import frontier,prepare

def run():
 aliases=['search-current.json','search-manual.md','research-frontier-current.json'];before={p:pin(p)for p in aliases};old=parse((ROOT/'research-frontier-current.json').read_bytes());dummy=pin(OWN+'common_v1.py')
 keys=['configuration','manual','publication','successor_scope','successor_narrative','frontier_manifest','installed_runtime','campaign_closure','closure_review','final_synthesis','final_commitment_manifest'];a={k:dummy for k in keys};history={p:dummy for p in aliases};counts=dict(total=485,pending=275,pending_paper_facets=75)
 result=frontier(old,a,history,counts)
 checks=[]
 def check(label,ok):need(ok,label);checks.append(dict(test=label,status='PASS'))
 check('completed434-unopened435',result['active_campaign']is None and result['last_published_campaign']==434 and result['completed_campaigns_in_batch']==[434]and result['next_campaign']==435 and result['next_campaign_authorized']is False and result['next_campaign_opened']is False)
 check('scope-complete-without-goal-completion',result['campaign_scope_achieved']is True and result['goal_complete']is None and result['goal_scope_achieved']is True and result['enclosing_goal_still_active']is None)
 check('historical-goal-exact',result['historical_theory434_opening_goal']==old['current_goal'])
 check('historical-execution-exact',result['historical_theory434_opening_execution_scope']==old['current_execution_scope'])
 check('all-existing-fields-retained',set(old)<=set(result))
 check('all-mandatory-addenda-retained',result['mandatory_successor_addenda']==old['mandatory_successor_addenda'])
 check('all-discussion-supplements-retained',result['consumed_discussion_supplements']==old['consumed_discussion_supplements'])
 check('old-pointer-exact-history-reference',result['historical_theory434_precompletion_frontier']==history['research-frontier-current.json'])
 check('goal-tool-state-not-inferred',result['current_goal']is None and result['goal_tool_state_not_mirrored']is True)
 check('canonical-counts-separate-from-written-records',result['canonical_commitment_counts']==counts)
 check('preinstallation-state-qualified-by-final-receipts',result['current_completion_qualification']['earlier_preinstallation_or_adoption_pending_text_is_historical']is True)
 try:prepare(OWN+'activation-admission-template-v1.json',999999)
 except ValueError:check('unadmitted-template-refused',True)
 else:raise AssertionError('Unadmitted activation accepted')
 check('no-output-from-rejected-template',not(ROOT/OWN/'activation-v999999').exists())
 check('aliases-unchanged',all(pin(p)==v for p,v in before.items()))
 return dict(schema='Theory434ActivationEngineeringValidation-v1',status='PASS',implementation=pin(OWN+'prepare_activation_v1.py'),checks=checks,alias_pins_before_and_after=before,installed_runtime_not_replayed=True,mathematical_or_goal_admission_synthesized=False,automatic_promotions=0)
if __name__=='__main__':print(json.dumps(write_owned(OWN+'activation-engineering-validation-v2.json',run()),indent=2))
