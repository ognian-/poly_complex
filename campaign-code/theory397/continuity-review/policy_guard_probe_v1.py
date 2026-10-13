"""Compare new policy outputs with the original source-policy receivers.

This is a fresh interface/guard probe. Historical M7 and Work2 implementations
are read as specification inputs and are not replayed or credited anew.
"""
from common_v1 import *
import ast
Q=read(OUT/'literal-producer-questions-v1.json.gz')['rows']
A=read(OUT/'primary-binding-associations-v1.json');indices=A['source_policy_binding_indices']
regpath='campaign-code/theory397/review-runtime/proposed-service-registry-v1.json';R=read(regpath)
evalpath='campaign-code/theory397/review-runtime/trajectory/evaluation-v1.json';E=read(evalpath)
runtime='campaign-code/theory397/review-runtime/review-v1.json';RR=read(runtime)
specs=['campaign-code/theory371/integral-history/check_budgeted_signed_AST_v2.py','campaign-code/theory372/integral-history/check_work2_certificate_environment_v2.py']
schemas=['Theory371BudgetedM7AST-v1','Theory372Work2FiniteSectorProposal-v1']
for p,schema in zip(specs,schemas):
 source=(ROOT/p).read_text();assert any(isinstance(n,ast.Constant)and n.value==schema for n in ast.walk(ast.parse(source)))
current_schemas={r['input_schema']for r in R['services']}
matches={schema:[r['id']for r in R['services']if r['input_schema']==schema]for schema in schemas}
assert all(not m for m in matches.values())
policies=E['policy_results'];assert set(policies)=={'spectrum-first','expansion-first'}
shared=[]
for a,b in zip(policies['expansion-first']['outcomes'],policies['spectrum-first']['outcomes']):
 assert a['case']==b['case']and a['checker_budget']==b['checker_budget']
 if a['eligible_actions']==b['eligible_actions']==2 and a['checker_budget']>0:
  assert a['selected_action']!=b['selected_action']and a['checker_calls']==b['checker_calls']==1
  shared.append(a['case'])
assert len(shared)==3
primitive_budget_present=any('primitive' in k.lower()for p in policies.values()for r in p['outcomes']for k in r)
assert not primitive_budget_present
cases={r['case']for p in policies.values()for r in p['outcomes']}
semantic={
't370-signed-M7-fixed-AST-cost-prototype':('The new registry contains198 services but neither original M7 AST nor original Work2 finite-sector schema. Three zeta states have two actually executed algorithms of the same output sort; this advances typed choice on another receiver.','A callable exact M7 AST binding with independent original signed-operator episodes and the retained rational ingress/primitive counters remains missing.'),
't371-budgeted-signed-M7-typed-AST-environment':('The two symbolic policies have identical per-state checker budgets and make distinct validated choices in three zeta states. Their outcomes have no instrumented primitive-budget field, so checker-budget equality does not establish the original joint primitive/checker budget predicate.','Export original signed-M7 episodes with both charged arithmetic counters and checker counts; freeze temporal and whole-lineage admissibility before comparing orderings.'),
't372-frontier-native-Work2-fullcertificate-budget-environment':('The current registry schema comparison rejects identifying the new zeta/bar/damping interfaces with the original Work2 full85-period certificate environment. New Work2 mathematical chambers exist in the primary lane but are not this public budgeted action service.','Bind changed full Work2 certificates to the literal finite-sector schema and its charged/excluded operations, then measure admissible independent trajectories.'),
'370-frontier-general-ATS-typed-action-environment':('The current runtime records typed valid, guard-rejected and preflight-rejected outcomes; the trajectory has useful partials and masked/temporal availability. These are a finite hand-built action slice, with model absent and no generic parser or native action promotion.','A generic bounded typed-action interpreter with complete original malformed/cycle/field/bool contracts and original receiver producers remains required.'),
't362-prospective-query-operand-intent-feedback':('The primary prospective question/search packets remain pinned, and the new shared-output zeta actions show an actual downstream difference in construction choice without changing the mathematical output sort. This does not prove every original facet query was parsed through a generic intent adapter.','Bind the exact original per-facet operands to current public query and source mechanism contracts, retaining the full question, and test the final published manual recipes.'),
't367-history-family-visibility-to-useful-action':('Three current same-output states genuinely distinguish two symbolic producer orderings with one checker call each. Canonical families and companion receipts remain grouped, and researcher-known query design is disclosed; no learned or first-origin gain follows.','Run a prospective history/display intervention on independently admissible temporal and whole-lineage states, at equal actual checker and declared primitive budgets.'),
't367-residual-history-and-contract-display-binding':('The current complete continuity maps literal residuals to selected receiver records and three new candidate service contracts. Runtime useful-partial output preserves the original physical receiver residual instead of promoting the finite itinerary construction.','Provide and test a general literal residual-to-query and mechanism-to-contract binding on a changed original question, with authority and historical/current display separated.'),
't367-verifier-work-reuse-and-resource-bounded-search':('The current198-service registry preserves its195-service prefix and pins the new dependencies. Current candidate runtime guards are exercised, but the suite is not a new profile of the immutable search owner or a cache mutation/restoration experiment.','On a changed real immutable-search owner dependency, measure bounded verification reuse and persistent poison after mutation restoration while retaining every source/code/row/posting/callable seal; no speedup is inferred from runtime dispatch.')}
rows=[]
for i in indices:
 q=Q[i];argument,missing=semantic[q['facet_id']]
 rows.append(dict(binding_index=i,commitment_id=q['commitment_id'],facet_id=q['facet_id'],literal_question=q['literal_facet_question'],literal_completion_test=q['literal_completion_test'],actual_changed_comparison=argument,remaining_operand=missing,next_exact_test=missing,registered_required_producer=q['registered_producer_obligation'],current_policy_inputs=[pin(runtime),pin(evalpath),pin(regpath)],historical_specifications=[pin(p)for p in specs],original_literal_guard_executed=False,whole_binding_closed=False,independent_execution_credit=0,automatic_promotions=0))
save('policy-receiver-guard-probe-v1.json',dict(schema='Theory397OriginalPolicyReceiverGuardProbe-v1',status='PASS-BOUNDED-COMPARISON',rows=rows,bindings=13,unique_facets=len(semantic),services=198,actual_current_checker_calls=E['actual_checker_calls'],actual_current_typed_states=E['canonical_cases'],same_output_two_producer_states=shared,original_receiver_schema_matches=matches,primitive_budget_comparison_supplied=False,original_immutable_cache_profile_rerun=False,old_mathematical_replay_performed=False,source_execution_credit=0,automatic_promotions=0))
print('PASS13 policy bindings: actual3 two-producer states; original M7/Work2 schemas and primitive-budget comparison remain absent.')
