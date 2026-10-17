"""Encode the root's explicit receiver decisions after the three independent reviews.

This is a transcription of manual decisions, not a search/promotion algorithm.
It writes only new Theory431 root admission files; publication remains separate.
"""
import json, sys, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
D=ROOT/'campaign-code/theory431'
sys.path.insert(0,str(D/'publication-engineering'))
from campaign_config_v1 import FILES
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(name,x):
 p=D/'root'/name;assert not p.exists(),str(p)
 p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n');return pin(p)
def authority(x):return dict(x,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0)

QUALIFICATIONS=[
 ('DGR-universal-and-bounded',['t431-root-DGR-explicit-flex-elliptic-maps','t431-root-DGR-complete-section-ring-and-conductor'],
  'The flex identity and differential-span argument are universal on g(3h²+2g) nonzero, with the essential d=0 chart. Callable maps have four exact profiles. Full section generation/conductor are proved on the two named fibers under the explicit smooth abelian surface, complete very ample source section and image hypotheses. Equality of the flex quartic with the source line quartic is not a surface-map identification.'),
 ('original-Prym-completion',['t431-root-DGR-explicit-flex-elliptic-maps','t431-analytic-cm'],
  'The chosen original compact CM3 lattice now has the explicit integral map U=diag(N,N)V^-1 to the geometric Prym transfer basis, preserving CM action and the restricted Jacobian polarization; Gamma/sixth-root periods are checked on two fibers. The four-profile cross-trace proof and branched-cover polarization argument establish the product isomorphisms there. The source O(D), full old Jac(C) basis, original surface coordinates, deleted divisor and dynamics remain separate. A frozen earlier CM service residual still says original marking is pending: the new written v2 comparison supersedes only that precise local missing clause; it does not expand the service output.'),
 ('C49-historical-phase',['t431-root-C49-full-three-torsion-and-quaternion-cover','t431-root-C49-phi-lift-on-torsion-family','t431-geometry-prym','t431-integral-marking'],
  'The full torsion-field argument uses the inherited actual degrees4/24 and genus49. It is over the complex function field, not an arithmetic Galois assertion overQ. The literal Theory421 comparison is y_old=-s³v/z and h_old=i*h_current, with r_old=z. Phi changes z and is not a fixed-base deck transformation. Rational H1=Q²+12Q[Q8] does not supply the original98 integral, Hodge or polarized marking, or identify the old Work2 Q8 action.'),
 ('CM15-tensor-authority',['t431-root-CM15-realized-four-donor-tensor'],
  'Milne CM Proposition6.1 supplies algebraicity of the selected complex elliptic CM endomorphism. Consistently oriented graphs and curve H1 projectors give an algebraic correspondence inducing the stated idempotent on the64-dimensional H1 tensor. No additional idempotence identity in the Chow ring is asserted. The fourth donor uses the squared K5 action; h31=h13=4 and h22=0. The rational coordinate denominator150 and saturated image refer to the declared presentation. Actual coordinate graphs, comparison with the CM15 symmetric-square factor and the characterindex2 lift remain missing.'),
 ('CM15-order-and-open',['t431-geometry-cm15','t431-integral-marking'],
  'The degree16 maximal-order quotient changes the chosen compact order-minus60 carrier to order-minus15 and retains a descended integral polarization. This does not remove the independent infinity-type index2. The old deleted real tori are totally real and Zariski dense in the mixed complex carrier; their complement is analytically open but contains no nonempty Zariski open of that carrier. Replacing them by finite torsion points changes the topology, including H3rank216to56.'),
 ('integral-plane-presentation',['t431-root-plane-integral-pairing-Smith'],
  'Smith1^20,8^108,64^216,0^168 describes the literal512 coefficient-pairing matrix. Its cokernel torsion is not ambientH4 torsion or geometric plane-lattice saturation. Finite Haar coordinates are not unimodular, and original24/Pham and the nonplane CM coefficient comparison remain open.'),
 ('octic-cycle-and-language',['t431-geometry-octic'],
  'The two component cycles have generic multiplicity1 and sum32h² on the checked fibers. The14 stabilizer-compatible characters are necessary possible supports, not proved nonzero coefficients. They lie outside the retained fixed512 binary-plane language; this does not exclude all alternative coordinate-pairing plane languages. Individual four-CM coefficients, excess/Tor corrections, integral saturation and original marking remain.'),
 ('same-object-local-global',['t431-geometry-conductor-resolution'],
  'All16 ordered cross-Ext2 generators and their oriented punctured-chart residues are local results for the same nonzero object. The full conductor/ramification/nonfree Cech gluing, global d2 and actual Atiyah/semiregularity trace remain uncomputed. A local trace cannot erase those obligations.'),
 ('theta-analytic-and-services',['t431-geometry-theta'],
  'The canonical cyclic9 semicharacter and all81 products are exact analytic theta constructions on the actual cover. Algebraic Weierstrass conversion and coefficient-field descent remain. Only this geometry family has a newly registered typed service; other geometry scripts marked separately_callable_checker are fixed research checkers, not additional registry services.'),
 ('conic-single-pencil',['t431-geometry-conic'],
  'The three old phase pairs share one primitive fiber class, and the fourth pair is another reducible fiber of the same index2 pencil. They are not three distinct pencils. The partner of catalogcurve116, full relative equation/Jacobian and local fiber-contact types remain pending.'),
 ('mixed-bound',['t431-geometry-mixed'],
  'The128-component number-field rank lower bound128056 follows from good reduction at103;23496 is an upper bound on total kernel dimension, not the exact characteristic-zero kernel or a new global comparison.'),
 ('Work2-wall',['t431-integral-work2'],
  'The interval[0.57,0.59] is certified by all192 sectors. The endpoint0.59 is a budget endpoint. A feasible competing sector at0.60 has strictly smaller radius than3/49; this disproves persistence of the old candidate there but does not determine the first crossing or entire fan.'),
 ('all-arity-and-log',['t431-integral-cup','t431-integral-localization'],
  'The rational all-arity A-infinity statement follows from the written cofree-coalgebra induction, not extrapolation from finite checks. Strict unitality and the actual signed cubical DGA are retained. Integral, positive, cyclic, filtered and metric refinements remain distinct. The marked F2/W3 calculation and two logarithmic charts do not supply the missing global filtered Cech/deRham comparison; denominator3 on cohomology differs from81 on cochains.'),
 ('finite-Nygaard',['t431-analytic-pd','t431-geometry-filtered-crystal'],
  'The chosen horizontal perfect complex implements a finite determinant/thickness specialization into the root Z/81 detector. It is not an identification with the singular crystalline/Nygaard complex or an infinite solid tensor/limit bridge. The geometric polarization and integral strong-divisibility comparisons remain open.'),
 ('nested-partials-and-clock',['t431-root-DGR-typed-map-period-trajectory','t431-analytic-bits','t431-integral-machine'],
  'Checked outer execution preserves nested REFINE/REJECT. The DGR pipeline retains its actual first-stage map when the second stage is unavailable; REFINE is not a completed period result. Finite-prefix precision moments concern the uncapped written algorithm, not total special-function cost or the finite public cap. Recorder lowering preserves each original transition with compressed unchanged-cell scans and variable latency, not a physical iid clock or native Source port.'),
 ('trajectory-boundary',['t431-root-DGR-typed-map-period-trajectory'],
  'The direct symbolic sequence and composed pipeline use the same two-checker budget. Temporal and whole-lineage holdouts here are refusals, not positive generalization. There is one construction family, zero independent training samples, no learned ranking gain, no trained weights and no reinforcement readiness.'),
 ('bounded-obstructions',['t431-geometry-cm11','t431-integral-boundary','t431-analytic-physical','t431-analytic-npt'],
  'CM11 excludes only the specified fixed first entry and13-exponent graph-unit language. The boundary obstruction concerns point-defined probability kernels at the actual fixed point, not arbitrary a.e. kernels. The physical obstruction excludes stationary fields linear in y, not arbitrary nonlinear fields. NPT stationary/nonattainment results concern the declared product family, not the global strict-NPT infimum.')
]

def main():
 assert sys.argv[1:]==['--admit-reviewed-root-decisions']
 reviewpaths=['review-root/advisory-v1.json','review-analytic-ih/review-packet-v1.json','review-geometry/advisory-review-v1.json']
 reviews=[pin(D/p)for p in reviewpaths]
 # Exact contents were read and adjudicated by root before invoking this script.
 for p in reviews:assert read(p['path']).get('automatic_promotions')==0
 qual=put('receiver-qualifications-v1.json',authority(dict(schema='Theory431RootReceiverQualifications-v1',decisions=[dict(id=i,record_ids=ids,tests=[],decision=d)for i,ids,d in QUALIFICATIONS],independent_reviews=reviews)))
 rows=[]
 for role,fs in FILES.items():
  p=pin(D/fs['records'])
  for i,r in enumerate(read(p['path'])['records']):rows.append(dict(id=r['id'],decision='ADMIT-SCOPED-WITH-RECEIVER-QUALIFICATIONS',historical_candidate=dict(manifest=p,json_pointer='/records/'+str(i),full_record_preserved=True)))
 assert len(rows)==39
 math=put('mathematical-adjudication-v1.json',authority(dict(schema='Theory431MathematicalAdjudication-v1',status='ADMITTED-WITH-EXPLICIT-QUALIFICATIONS',method='Root review of exact receiver derivations, source hypotheses, independent changed reconstructions, hostile cases and residuals. Advisory agreement does not itself promote a statement.',records=rows,receiver_qualifications=qual,independent_reviews=reviews,full_original_parent_closures=0,new_native_rules=0,new_native_interfaces=0,new_formal_proofs=0,source_novelty='New receiver-local constructions and proofs, inherited source mechanisms and checked finite cases have distinct authority. No external priority certification or general Hodge theorem.')))
 a=read('campaign-code/theory431/publication-engineering/root-inputs-v1/normalization-admission-template.json')
 a.update(root_adjudicated=True,adjudicated_by='root',receiver_qualifications=qual,mathematical_adjudication=math,independent_reviews=reviews)
 for r in rows:
  ident=r['id'];a['record_families'][ident]=dict(id=ident,kind='software'if ident=='t431-root-DGR-typed-map-period-trajectory'else'mathematical')
 for ids,name in [(['t431-root-DGR-explicit-flex-elliptic-maps','t431-analytic-cm'],'t431-DGR-maps-cross-traces-and-marked-Prym'),(['t431-root-C49-full-three-torsion-and-quaternion-cover','t431-geometry-prym'],'t431-C49-geometric-quaternion-cover'),(['t431-geometry-moment','t431-geometry-moment-homotopy'],'t431-actual-cotangent-double-torsion-linking')]:
  for ident in ids:a['record_families'][ident]=dict(id=name,kind='mathematical')
 a['record_overrides']={r['id']:dict(callable_services=[])for r in rows}
 services={'t431-root-DGR-explicit-flex-elliptic-maps':['t431-DGR-flex-map-constructor-checked-v1'],'t431-root-DGR-typed-map-period-trajectory':['t431-DGR-map-period-pipeline-checked-v1'],'t431-geometry-theta':['t431-actual-canonical-theta-products-v1'],'t431-integral-postnikov':['t431-integral-twisted-frame-cupi-checked-v1'],'t431-integral-machine':['t431-integral-joint-seven-rule-recorder-checked-v1']}
 for short in ['period','cm','entropy','af','gamma','pd','physical','bits','npt']:services['t431-analytic-'+short]=['t431-'+short+'-checked-v1']
 actualservices=[]
 for p in ['root/candidate-contracts-v1.json','analytic/candidate-contracts-v2.json','integral-history/candidate-contracts-v1.json']:
  actualservices.extend(r['id']for r in read(str((D/p).relative_to(ROOT)))['contracts'])
 actualservices.extend(r['id']for r in read('campaign-code/theory431/geometry/service-proposals-v1.json')['services'])
 assert sorted(x for values in services.values()for x in values)==sorted(actualservices)
 for ident,ids in services.items():a['record_overrides'][ident]['callable_services']=ids
 a['record_overrides']['t431-root-DGR-explicit-flex-elliptic-maps'].update(remaining_operand='The chosen original compact CM3-to-Prym integral transfer-basis comparison is supplied by the analytic v2 result. Full old Jac(C) coordinates, actual original DGR surface equations and its O(D) comparison remain.',additional_evidence=[pin(D/'analytic/original-prym-derivation-v1.md'),pin(D/'analytic/original-prym-map-output-v1.json')])
 a['record_overrides']['t431-root-DGR-typed-map-period-trajectory']['remaining_operand']='Installed public execution and future new literal receiver comparisons remain separate; no original surface coordinate map or native composition is supplied.'
 a['record_overrides']['t431-integral-marking']['shared_mathematical_family']='The conditional C49 rational-character calculation shares the root geometric cover; no duplicate cover construction credit. The actual totally-real/Zariski-dense deletion argument is independent current mathematics.'
 a['new_question_overrides']={'t431-root-DGR-explicit-flex-elliptic-maps-next':dict(question='Use the completed explicit elliptic maps and chosen original CM3-to-Prym transfer-basis comparison to construct full old Jac(C) coordinates, actual DGR surface coordinates and the comparison of O(D) with the restricted Jacobian polarization.',next_exact_test='Write one actual source surface coordinate or full old Jac(C) cycle in the completed two-map Prym basis, retaining its branch, integral and line-bundle data.',additional_guards=['The local chosen original compact CM3-to-Prym H1 comparison is completed input, not a missing producer.'])}
 put('normalization-admission-v1.json',a)
 print(json.dumps(dict(status='ROOT-ADJUDICATED',records=39,canonical_families=36,mathematical_families=35,software_families=1,independent_reviews=reviews),indent=2))

if __name__=='__main__':main()
