from common_v1 import *
import gzip,collections
raw=read(str((D/'retrieval-comparison-v1.json').relative_to(R)));corpus=json.loads(gzip.decompress((D/'qualified-corpus-frozen-v1.json.gz').read_bytes()));by={r['id']:r for r in corpus['records']};qs={q['id']:q for q in read(str((D/'questions-frozen-v1.json').relative_to(R)))['questions']}
# Receiver-local judgments against the already frozen criteria. No ranking changes.
judgments={
'hodge-rational-cycle':[
 ('useful-written-partial','Actual smooth cyclic-cover zero-cup obstruction identifies the missing nondivisor/nonample H1/cycle producer, but does not construct a cycle from an arbitrary Hodge class.'),
 ('wrong-receiver','A sign-local X3 chain-power calculation has no rational Hodge-class-to-algebraic-cycle map; the linked t385-local service stays on that other receiver.'),
 ('useful-written-partial','Actual smooth projective families and four rational Hodge maps carry a precise zero-cup obstruction and named missing nondivisor producer. The matrix checker cannot certify projectivity or a cycle.'),
 ('near-match-guarded','An actual abelian product Chow correspondence and nonintegral half-normalization are useful mathematics, but no supplied Hodge class is identified with this product class. No arbitrary Hodge-cycle construction follows.')],
'hodge-h1-four-maps':[
 ('relevant-open-question','Names the same-surface four-map and nonzero-period producer on a precise CM19 receiver, but supplies no maps and no callable producer.'),
 ('wrong-receiver','A chosen cellular image of five native transitions is not a rational H1 map between CM surfaces.'),
 ('relevant-open-question','Same exact CM19 producer question as the baseline; no constructed maps.'),
 ('useful-written-partial','The actual nonproduct CM15 family carries all four rational H1 maps on a common surface; the chosen four-cup vanishes. Its callable arithmetic presupposes supplied maps and does not itself construct the surface.')],
'physical-path-law':[
 ('wrong-receiver','A stationary Gamma first-mode correlation is not the density or initialized itinerary of the original physical recorder; even the full joint process is a separate guard.'),
 ('near-match-guarded','Retaining the Gamma radial path and random clock prevents a false independence compression, but it does not construct the original symbolic-to-physical access map.'),
 ('useful-written-partial','Precisely distinguishes conditional geometric coordinate bits and a dependent three-Gamma law from the missing initialized physical recorder access map. The linked checker checks the Gamma law only.'),
 ('useful-written-partial','Retains original physical cylinder, finite-survival, endpoint and bulk states separately and names the missing itinerary access and repeated-stream producer. No original path density is asserted.')],
'conditional-path-spectrum':[
 ('wrong-receiver','Cube contraction and recorder/tag history have no four-colour return-prefix Laplacian or spectrum.'),
 ('wrong-receiver','A five-edge cellular path and energy Gram are not the finite four-colour conditional source Laplacian.'),
 ('near-match-guarded','The binary interval-cylinder hierarchy has an exact Haar and incidence spectrum, but its H0 and incidence2I receiver differ from the four-colour retained-start return prefix. No receiver cast is allowed.'),
 ('wrong-receiver','Ancilla-preserving averaging and smooth-resolvent error concern a smooth Clifford receiver; the step output leaves its source domain and supplies no requested finite spectrum.')],
'conditional-volume-chain':[
 ('wrong-receiver','Transported ordinary third jets and local determinant/form guards do not calculate whether a chosen finite metric section commutes with a chain differential.'),
 ('wrong-receiver','Contact graph quotients and a lost H1 generator do not decide the determinant-volume versus chain-section compatibility question.'),
 ('near-match-guarded','A determinant-one cubic diffeomorphism transports a changed complete metric; no finite section/chain differential compatibility residual is computed.'),
 ('useful-checked-partial','The exact metric-minimizing section criterion and nonzero actual cube defect show why positivity alone does not force a chain map. Its explicit linked finite chain-metric service can verify a changed cube example; DPP conditioning remains a separate393 receiver.')],
'gamma-product-stein':[
 ('near-match-guarded','The Thorin law factors Gamma times a Dirichlet random mean and its two-leg sample statistic is not the product of two independent Gamma variables.'),
 ('wrong-receiver','A Gamma radial-process correlation is not a differential Stein characterization of the product law.'),
 ('near-match-guarded','The two exact Stein routes concern an independent Gamma sum, not a Gamma product. The denominator and Euler transformations cannot be cast across the changed law.'),
 ('wrong-receiver','An initialized history times an independent CIR process is a product of processes, not the multiplicative Gamma random variable in the question.')],
'poisson-gamma-palm':[
 ('wrong-receiver','A fixed-total conditional rational Gamma sampler has no compound-Poisson zero atom or Palm jump identity.'),
 ('wrong-receiver','An integral cyclotomic norm and polarization pairing do not concern a Poisson jump law.'),
 ('near-match-guarded','A Gamma sum has no Poisson count/zero atom. Related shift-to-differential shape alone does not supply the Palm law or its atom guard.'),
 ('near-match-guarded','This finite Thorin-atom Euler question does not supply a compound-Poisson Gamma2 Palm identity or the zero atom.')],
'periodic-cup-product':[
 ('wrong-receiver','A normalized Gamma correlation supplies neither periodic direction classes nor a graded cup product.'),
 ('wrong-receiver','A K3 HKR trace row and ideal family are not two periodic directions with retained coefficient cup data.'),
 ('near-match-guarded','A declared product CW rectangle has actual squares, but its guard explicitly withholds original native cup/state transport; it is not a checked periodic-direction cup.'),
 ('wrong-receiver','A coefficient-sensitive centered gauge and Z/2 cocycle question is not the requested two-direction periodic cup construction.')],
'k3-chow-zero-cycle':[
 ('wrong-receiver','A characteristic-zero CM11 integral divisor block is not a K3 Chow zero-cycle producer; it explicitly withholds special-fibre Chow equality.'),
 ('wrong-receiver','A CM11 pairing/Rosati metric service does not produce a K3 Chow zero cycle or integral Chow descent.'),
 ('near-match-guarded','Actual product/quotient Chow projectors and a division2 obstruction live on the specified abelian receiver. No K3 target map is supplied.'),
 ('wrong-receiver','A tetrahedral fundamental-domain cycle and metric gluing are topological chains, not a K3 algebraic zero cycle.')]
}
results=[]
for q in raw['results']:
 i=0
 for policy,c in q['comparison'].items():
  for rid in c['top2_ids']:
   row=by[rid];label,reason=judgments[q['question_id']][i];i+=1
   results.append(dict(question_id=q['question_id'],policy=policy,record_id=rid,record=row,record_sha256=h(row),frozen_criteria=qs[q['question_id']]['relevance_criteria'],advisory_relevance_label=label,receiver_local_reason=reason,explicit_callable_bindings=row.get('callable_services',[]),written_or_named_partial_useful=label.startswith('useful-'),eligible_receiver_checked_action='t387-integral-chain-metric'if label=='useful-checked-partial'else None,native_cast_permitted=False,automatic_promotions=0))
metrics={p:dict(top2_records=18,useful_written_or_named_partials=sum(r['written_or_named_partial_useful']for r in results if r['policy']==p),eligible_receiver_checked_actions=sum(r['eligible_receiver_checked_action']is not None for r in results if r['policy']==p),relevance_counts=dict(collections.Counter(r['advisory_relevance_label']for r in results if r['policy']==p)))for p in raw['results'][0]['comparison']}
freeze('manual-relevance-v1.json',dict(schema='Theory393AdvisoryReceiverRelevanceReview-v1',status='PASS',question_freeze=pin(D/'questions-frozen-v1.json'),rankings=pin(D/'retrieval-comparison-v1.json'),full_statements_and_guards_retained=True,decisions=results,metrics=metrics,post_ranking_manual_adjudication=True,rankings_or_criteria_changed=False,root_adjudication_pending=True,small_nonblind_sample=True,statistical_or_learned_gain_claim=False,automatic_promotions=0))
freeze('retrieval-callable-binding-correction-v1.json',dict(schema='Theory393AppendOnlyRetrievalDiagnosticCorrection-v1',status='PASS',supersedes_fields=['retrieval-comparison-v1 results comparison probes separately_callable_action','retrieval-comparison-v1 useful_checked_actions_gain and conclusion pending actual linked-service probe'],original=pin(D/'retrieval-comparison-v1.json'),corrected_by=pin(D/'manual-relevance-v1.json'),correction='The initial literal-screen probe did not inspect callable_services and incorrectly marked none-explicitly-bound. Several returned written records carry explicit separately callable service links. Written records still have zero native ports; each linked service keeps its own receiver/input guards. The manual review inspects every actual link. Exactly one top2 hit provides a receiver-relevant finite source-side partial action for the frozen question; no general absence of callable bindings is claimed.',ranks_scores_questions_guards_unchanged=True,automatic_promotions=0))
freeze('retrieval-execution-plan-v1.json',dict(schema='Theory393FrozenLinkedActionProbe-v1',manual_relevance=pin(D/'manual-relevance-v1.json'),policy_budget_per_question=2,exact_check_budget_unit='one candidate receiver/action admissibility probe, executing its explicit service only when the receiver check permits a finite partial',constructor_calls_are_subset_not_additional_budget=True,equal_actual_probes_per_question=2,executable_selected='t387-integral-chain-metric',input_choice='published changed_example on the finite cube; explicitly a checked partial, not393 DPP conditioning or original geometric realization',automatic_promotions=0))
print(json.dumps(metrics))
