from pathlib import Path
import json,hashlib
O=Path(__file__).parent;D=O.parent/'analytic'
def pin(p):
    p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
notes={
8:('qualified','Certified integer-Gamma approximation and retained carries; native logarithm lowering and original clock remain absent.'),
9:('qualified','Saddle passes after replacing the I-change per-epsilon²M label with the uniform per-epsilon² bound. Negative curvature is uniform; saddle terminology applies at the actual amplitude critical point.'),
10:('qualified','Smooth Neumann maps and noise domains pass. Unbounded ordered adjoint is only a pairing/core identity unless an extension/closure and maximal domain are specified.'),
11:('pass','Two-carry and same-initial/boundary shear uniqueness accepted on declared receivers. Trace and physical clocks remain distinct.'),
12:('pass','First rank-ten contact crossing and compact-positive-parameter elliptic domains accepted; no Robin simplicity or Lorentzian heat transport.'),
13:('qualified','Full six-scale certificate independently reconstructed. Replace exact-looking m7=74742 by its actual rational, and update stale current receiver label from five scales/node25 to six/node30.'),
14:('pass','Thorin pushforward/capped auxiliary and four derivative bounds accepted; source first-moment hypothesis fails undamped, full original X inverse law remains pending.'),
26:('pass','Actual h-shifting F commutes with delta and continuous tail SDR; finite totalization retains all degrees. Full geometric/solid/higher-form source missing.'),
27:('pass','FV=3, VF=3(1-P0), explicit V boundary defect accepted. Singular coefficient inverse-F obstruction retained.'),
30:('pass','Weighted energy uniqueness confined to equal-initial/equal-boundary shear class; no universal physical obstruction.'),
34:('qualified','Abel/Cauchy positive-time bounds and noise domain accepted for changed block generator; unbounded adjoint limited to supplied core.'),
35:('pass','Infinite fixed reducing-corner entropy identity follows from summability/Tonelli; no arbitrary-support or original-PF extension.'),
41:('pass','Seven residues and three moment observers hold on entire certified rectangle; eighth coefficient rejects only that branch.'),
45:('qualified','Nine exact finite improving steps at rational midpoint accepted. Endpoint derivative checks do not establish every interior point of old bracket; new-step NPT and all-gradient criticality remain unproved.'),
49:('pass','Independent changed quantile/carry checks support scoped approximation; true native logarithm compilation and original two-leg X remain debt.'),
52:('qualified','Local full third jets accepted. Cable/memory and geometric K3 producer authority belong to their independent root/geometry reviews; analytic trace clock does not replace original geometry.'),
59:('pass','D3/D4 anisotropic horizontal/central scaling prevents unchanged single clock when both positive.'),
62:('qualified','Fine noise graph domain, distinct block criterion and PB norm-resolvent pass; core-adjoint qualification applies, no generator-domain identity.'),
64:('qualified','Killed disjoint-interval spectrum/zeta accepted as changed receiver. Genuine K3 cycle factor is compatible with geometric review; marking and primitivity are not inferred.'),
65:('pass','Two native carries and declared approximation/domain budgets accepted; exact shared-numerator dependence retained.'),
70:('pass','Compactness and 121/100 norm-resolvent accepted; separate pre-unitary variational candidate reopens arbitrary divergent buffers without relying on energy threshold.')}
tests=[]
for r in json.loads((D/'per-test-results-v1.json').read_text())['records']:
    v,n=notes[r['ordinal']]
    tests.append({'ordinal':r['ordinal'],'id':r['id'],'verdict':v,'scope_decision':n,'original_statement':r['statement'],'all_original_guards_retained':r['guards'],'remaining_operand':r['remaining_operand'],'whole_parent_closed':False,'automatic_promotions':0})
assert len(tests)==21 and {x['ordinal'] for x in tests}==set(notes)
source_rows=[]
sources=json.loads((D/'source-actions-v1.json').read_text())
for r in sources['rows']:
    ordinal=r['source_action_ordinal'];qualified=ordinal in [4,5,29]
    source_rows.append({'literal_source_ordinal':ordinal,'verdict':'qualified' if qualified else 'pass','mechanism_reviewed':r['source_mechanism_execution'],'receiver_debt':r['guards_and_remaining_operand'],'source_theorem_transport':False,'correction':'Phase I-change and unbounded-adjoint/current-Mellin-receiver qualifications apply where this action consumes them.' if qualified else None,'automatic_promotions':0})
supp=[]
for r in json.loads((D/'supplemental-source-results-v1.json').read_text())['rows']:
    supp.append({'id':r['id'],'verdict':'qualified' if r['id']=='riesz-2609.24458v1' else 'pass','mechanism_reviewed':r['source_mechanism_execution'],'receiver_debt':r['guards_and_remaining_operand'],'source_theorem_transport':False,'automatic_promotions':0})
assert len(source_rows)==12 and len(supp)==8
packet={'schema':'Theory399IndependentAnalyticReview-v1','baseline':'84a1dc9a1c972f8bf0ffc7933d5b828a90f49bcd','root_adjudicated':False,'automatic_promotions':0,'reviewer_role':'fresh skeptical receiver-local analytic reviewer','input_packet':pin(D/'advisory-packet-v1.json'),'input_seal':pin(D/'seal-v1.json'),'decisions':tests,'literal_source_actions':source_rows,'supplemental_sources':supp,'source_pins':json.loads((D/'source-read-pins-v1.json').read_text()),'external_source_pins':json.loads((D/'external-source-read-pins-v1.json').read_text()),'new_reopening':{'id':'pre-unitary-variational-norm-resolvent','verdict':'independently-derived-candidate-root-adjudication-required','statement':'For frozen exact P-tail PB massmetric receiver, uniform density/kernel comparison yields explicit O(e_n) norm-resolvent after density unitary whenever both endpoint buffers diverge. No linear slope condition needed for this resolvent conclusion.','proof':pin(O/'norm_resolvent_reopening_v1.md'),'unchanged':'No equality of transported unbounded domains or multiplier/carre bound; old bounded energy-failure evidence preserved.'},'evidence':[pin(O/f) for f in ['integrity-v1.json','independent-math-results-v1.json','independent-guard-results-v1.json','half-observer-results-v1.json','review-v1.md']],'execution_categories':{'native_composable_constructors_admitted':0,'separately_callable_service_admissions':0,'reviewed_candidate_service':1,'formal_Lean_claims':0,'whole_parent_closures':0},'review_limitations':['The existing amplitude critical-point existence/positive amplitude Hessian and corrected p=1,2 moment enclosures are necessary pinned prior mathematical inputs, not new proof credit.','Root independently owns cable/minimal-memory integration; geometry owns closed-cycle/marking integration.','Changed finite samples corroborate only their computational claims; continuum/domain results rely on the reconstructed written arguments.']}
(O/'review-packet-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
seal={'schema':'Theory399IndependentAnalyticReviewSeal-v1','authority':'Frozen advisory independent review; no root promotion','files':[pin(p) for p in sorted(O.iterdir()) if p.is_file() and p.name!='seal-v1.json'],'automatic_promotions':0}
(O/'seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n')
print('Sealed 21 decisions, 12 literal sources, 8 supplemental sources')
