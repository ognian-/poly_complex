"""Root-only integration of the explicit whitelist and fresh qualifications."""
from pathlib import Path
from hashlib import sha256
import copy,json
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
 return pin(p)
reviews={k:pin('campaign-code/theory372/review-'+k+('/final-review-v1.json' if k=='integral' else '/advisory-v1.json')) for k in ['analytic','geometry','integral']}
for k,r in reviews.items():
 x=read(r['path']);assert x.get('automatic_promotions')==0
 assert x.get('blocking_issues',[])==[],(k,x.get('blocking_issues'))
freeze('campaign-code/theory372/root/reviewed-mathematics-freeze-v1.json',dict(schema='Theory372ReviewedMathematics-v1',reviews=reviews,root_adjudicated=True,root_derivations=pin('campaign-code/theory372/root/mathematical-adjudication-v1.md'),required_qualifications_incorporated=True,automatic_promotions=0))
rows=copy.deepcopy(read('campaign-code/theory372/root/provisional-selection-v1.json')['records'])
statements={
 'literal-twisted-coefficient-receiver':'The actual marks u_i=b_i z^i define normal UCP maps between A and M7(B). The twisted embedding beta preserves the entire fixed coefficient algebra, its products and exact state/reference/clock squares. Factoring entrywise scalar trace identifies the additional free-coefficient loss.',
 'normal-S-range-log7':'Literal normal-functional order and support conventions give D(omega||nu)<=log C under omega<=C nu. The actual synthesis range satisfies sigma<=7E_B(sigma), hence conditional entropy <=log7 and clock contraction <=p(u)log7, with declared finite-tracial ancillas.',
 'strict-reset-two-degree7-choices':'The actual strict-reset Gram matrix is positive definite. Two concrete complement choices define unitaries agreeing through degree6 and separated by 2h at degree7; the actual u4 interval has h>0.726710.',
 'practical-whole-clock-Gamma-evaluator':'An actual MPFI outward evaluator certifies the original u4 inverse-half observer and Gamma(1/4), Gamma(1/2), Gamma(3/2), without a Gamma oracle. The recorded run uses 524 clock calls and about4.28seconds; exact error and operation-domain bounds are retained.',
 'actual64atom-whole-observer-loss':'The actual64-atom positive Gamma-sum producer has certified u4 inverse-half moment minus the original in [0.12350621305378676,0.12422363474060774]. The corrected upper includes absolute trapezoid error; exact binary-rational endpoints in the independent receipt are authoritative.',
 'correctly-inverseweighted-damped-Stein':'Applying the jump operator before inverse-half weighting gives bounded target-mean-zero features for each b>0 and u>0. Finite positive mixtures are valid; general mixtures require an integrable squared envelope. A separate actual three-node ordinary Stein Gram has a certified positive determinant.',
 'actual-band-cb-sector-component':'On the actual first-coordinate B-valued Fourier band -6..6, weak-star complex-time action is entire and the cb-sector derivative bound is 12/(e cos(theta)) for theta<pi/2. No uniform increasing-band or original81 core theorem follows.',
 'actual-recorder-free-central-state-comparison':'Actual finite full-history recorder corners, tensored with the independent free factor, supply a normal trace-preserving transport of literal combined marks and all twisted state/reference/clock squares. The transported old-bit guard is essential; the receiver remains a corner comparison.',
 'finite-defect-and-reverse-Lipschitz-hostiles':'The actual noncommuting three-vertex path admits a finite entropy/BKM comparison. A diagonal matrix has degree seminormzero and reverse roundtrip errorone. A fixed diffuse density has conditional entropyzero and infinite absolute entropy. These are concrete receiver-local source-gate controls.'}
for r in rows:
 lane=r['integration_lane'];reviewkey='integral' if lane=='integral-history' else lane
 ident=r['id'];short=ident.removeprefix('t372-analytic-')
 if lane=='analytic' and r['record_kind']=='scoped-result':r['statement']=statements[short]
 if 'fullcertificate-budget-environment' in ident:
  r['statement']='The pinned complete Work2 certificate checker accepts the actual16-sector portfolio and rejects17 hostile mutations. Instrumented calls count26,393 multiplications and31,662 additions;1,360 right-hand-side subtractions and other uninstrumented costs are excluded. No total arithmetic budget or equal-budget gain is asserted.' if r['record_kind']=='scoped-result' else r['statement']
  r['guards'].append('The operation budget covers instrumented mult/plus calls, excluding1,360 rhs subtractions on the16-sector input and all other stated costs.')
 if r['id']=='t372-frontier-symmetric-products-object-per-dimension':
  r['remaining_operand']+=' Include primary Poincare W_d class/effectivity proofs; integer class recipes do not settle literal Chow divisibility or exceptional span.'
 formal=r.get('formal_verification_claimed',False) and r['record_kind']=='scoped-result'
 authority='accepted-pending-research-question' if r['record_kind']=='pending-question' else 'formally-verified-limited-formal-substitution-kernel' if formal else 'root-reviewed-written-and-independently-reconstructed-with-explicit-source-foundations'
 if r['record_kind']=='scoped-result' and any(s in ident for s in ['evaluator','observer-loss','budget-environment']):authority='root-reviewed-computational-with-local-error-proof-and-explicit-trusted-base'
 r.update(schema='ReviewedTypedMathematics-v1',status='pending-question' if r['record_kind']=='pending-question' else 'scoped-accepted',authority_class=authority,campaign='Theory372',semantic_executable=False,native_input_inferred=False,native_ports=0,full_parent_closed=False,original_completion_tests_pending=True,receiver_scope_binding=False,automatic_promotions=0,formal_verification_claimed=formal,origin='Explicit root selection after receiver-local derivations and fresh independent skeptical review; no first-origin claim.')
 r['evidence']+= [reviews[reviewkey],pin('campaign-code/theory372/root/mathematical-adjudication-v1.md')]
 r['evidence']=list({p['path']:p for p in r['evidence']}.values())
 assert all(not Path(p['path']).is_absolute() for p in r['evidence'])
freeze('campaign-code/theory372/root/selected-records-input-v1.json',dict(records=rows,explicit_root_whitelist=True,automatic_promotions=0))
mapping=[dict(scoped_record=r['id'],literal_remaining_operand=r['remaining_operand'],pending_record=r['id'].replace('t372-','t372-frontier-',1),broad_parent_closed=False) for r in rows if r['record_kind']=='scoped-result']
byid={r['id']:r for r in rows}
assert all(byid[r['pending_record']]['record_kind']=='pending-question' and byid[r['pending_record']]['remaining_operand']==r['literal_remaining_operand'] for r in mapping)
freeze('campaign-code/theory372/root/residual-handoff-v1.json',dict(schema='ScopedProducerResidualHandoff-v1',rows=mapping,all_scoped_residuals_registered=True,new_operative_records=[r['id'] for r in rows if r['record_kind']=='pending-question'],automatic_promotions=0))
g=read('campaign-code/theory372/geometry/local-debt-transitions-v1.json')['completed_local_facets'];closed=[]
ginputs={'371-geometry-CM15-full-integral-H4-divisor-exceptional-gluing':'t372-CM15-full-H4-cross-piece-Z5-gluing','370-geometry-CM11-graph-lattice-native-saturation':'t372-CM11-full-ambient-NS-graph-index1','t370-graph-lattice':'t372-CM11-full-ambient-NS-graph-index1'}
for c in g:
 for b in c['exact_old_bindings']:
  closed.append(dict(commitment_id=b['commitment_id'],facet_id=c['old_facet_id'],literal_old_remaining_operand=b['old_remaining_operand'],full_original_binding=b,new_scoped_producer=ginputs[c['old_facet_id']],status='completed-local-test',broader_parent_closed=False,remaining_comparison=c['remaining_comparison'],evidence=[reviews['geometry'],pin('campaign-code/theory372/geometry/local-debt-transitions-v1.json')]))
for t in read('campaign-code/theory372/analytic/local-debt-transitions-v1.json')['transitions']:
 if t['binding']['facet_id']=='t371-frontier-domination-log7-S-range-entropy':
  closed.append(dict(commitment_id=t['binding']['commitment_id'],facet_id=t['binding']['facet_id'],literal_old_remaining_operand=t['literal_old_remaining_operand'],full_original_binding=t['binding'],new_scoped_producer='t372-analytic-normal-S-range-log7',status='completed-local-test',broader_parent_closed=False,remaining_comparison=t['remaining_original_comparison'],evidence=[reviews['analytic'],pin('campaign-code/theory372/analytic/local-debt-transitions-v1.json')]))
assert len(closed)==10 and len({(r['commitment_id'],r['facet_id']) for r in closed})==10
lp=freeze('campaign-code/theory372/root/local-debt-lifecycle-v1.json',dict(schema='BindingLocalDebtLifecycle-v1',adjudicated_by='root',completed_bindings=closed,preserve_all_historical_contexts=True,operative_exclusions_are_exact_completed_bindings=True,partial_transitions=[pin('campaign-code/theory372/analytic/local-debt-transitions-v1.json'),pin('campaign-code/theory372/integral-history/local-debt-transitions-v1.json.gz')],all_broad_original_parents_pending=True,automatic_promotions=0))
freeze('campaign-code/theory372/root/local-discharge-relations-v1.json',dict(schema='AtlasLocalTestDischarges-v1',rows=[dict(source=r['new_scoped_producer'],target=r['facet_id'],commitment_id=r['commitment_id'],evidence=lp) for r in closed],automatic_promotions=0))
coords=[['full-CM15-H4','t372-CM15-full-H4-cross-piece-Z5-gluing',dict(full_rank=33,divisor_rank=21,exceptional_rank=12,joint_quotient='Z/5',ambient=1001)],['actual-CM11-NS','t372-CM11-full-ambient-NS-graph-index1',dict(full_NS_rank=12,mixed_rank=10,ambient_index=1,discriminant='-11^9')],['full84-native','t372-full84-finite-rational-global-radius',dict(phase_rank=84,period_rows=85,C3_entries=324,C2_entries=486,branches=[16,16,8],radii=['2511063/110000000','13447/600000','2209307/108000000'])],['native-degree2-filling','t372-entire-native-degree2-integral-filling-correction',dict(lifting_volume='1/18',correction_bound='37/18',actual_integral_preimage_required=True)],['normal-range','t372-analytic-normal-S-range-log7',dict(order_constant=7,entropy_ceiling='log7',reference='conditional E_B')]]
freeze('campaign-code/theory372/root/coordinate-specs-v1.json',dict(coordinates=coords,automatic_promotions=0))
print(json.dumps(dict(status='ROOT-SELECTED-AND-QUALIFIED',scoped=31,pending=37,local_bindings_completed=10)))
