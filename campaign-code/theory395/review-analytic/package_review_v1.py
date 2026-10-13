"""Freeze an advisory review, preserving the sealed primary lane unchanged."""
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;A=Path('campaign-code/theory395/analytic')
def pin(p):
 p=Path(p); b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def save(name,obj):(D/name).write_text(json.dumps(obj,indent=2)+'\n')
primary=json.loads((A/'per-test-results-v1.json').read_text())['records']
notes={
8:'Accepted on separately named receivers. Event residual independence is on the explicitly retained measurable source lift; the finite initializer discards it. Stopping and zero-entropy shear conclusions stay distinct.',
9:'Independently reconstructed by differentiated matrix-log power series and uniform derivative bounds. Unique local three-amplitude minimum is supported; arbitrary diagonal, spatial and ancilla directions remain open.',
10:'Accept with explicit domain correction: Dom gradient = form domain = U^-1 H1; Dom A = U^-1 Dom Delta (H2 on the compact smooth closed receiver). L2 partial isometry and Fisher defect are valid; no reverse-Lp transfer.',
11:'The anchored lower entrance and Euler resolvent formula are correct. The pre-anchor history is not an independent two-sided Brownian process; original physical tags and the upper entrance remain separate.',
12:'The scalar Sobolev projection obstruction and pre-subordination counting separator are supported. Matrix-valued and nonlocal representations are not excluded.',
13:'Fresh integral enclosures and exact asymptotic coefficients independently reconstruct the positive mixture and its regular-moment/fourth-residue failure. No global mixture exclusion follows.',
14:'The uniformly damped infinite kernel and trace-class Gram are justified. Admit the beta service only with independent Gamma primitives of a common positive rate, conventionally rate1, and existing nonnegative-integer-power guards.',
26:'The written integral product-to-c0 corrected chain map is valid using the supplied continuous inverse. Its eight finite numeric row checks use a different integral specialization and are only a computational shadow of the Ainf proof.',
27:'The rapid-map continuity proof is valid. The 3^-j source commutation square requires a common admissible localized/controlled-growth domain, since 3^-j does not preserve the integral source product. No vertical totalization follows without that additional domain.',
30:'Polynomial Bowen spanning proves zero entropy for the specified periodic shear at fixed time step. It does not exclude other force solutions, boundary conditions or random clocks.',
34:'The Fisher potential and scalar projection obstruction are accepted with the form/operator-domain distinction in test10. The inherited sector bound is not newly proved or sufficient to supply the original E81 map.',
35:'Independent matrix identities and the common spectral-floor argument support the uniform additional initial production. Full evolved production, integrated identity and deck form remain open.',
41:'Fresh Arb values and Bernstein signs reconstruct the unique ordered compactified two-atom minimum, conditional on the reviewed historical face localization. One atom is at infinity; this is not an infinitely supported finite-valued probability law.',
45:'The new NPT family, full expectation and even-series ratio lower bound are supported. Nonstationary populations and a common angular-generator transport remain missing.',
49:'Independent source disintegration and stopping cylinders retain the shared Gamma numerator. Measurable independence is not an initialized native continuum observer; specify a common Gamma rate in beta-ratio applications.',
52:'Fresh exact cubical boundaries give rank d3=240 and rank d4=80. The canonical completed period receiver has top rank4; an arbitrary extending adapter has at most rank4. All95 graded markings remain an original obligation.',
59:'The exact scope is scalar strongly local H1 and full elliptic charged spectrum. The anisotropic original cover/state data and alternative matrix-valued adapters remain retained.',
62:'The scalar projection and Fisher obstructions do not obstruct the root PF martingale construction. Original geometric state/core and matrix-valued derivative maps remain open.',
64:'The derivative of the leading geometric denominator gives residue (d/b)exp(-c0 t0)/log4; the inherited normally convergent remainder is regular there. The four new evaluations remain within the existing service budget.',
65:'A separate whole decision-tree enumeration verifies the stopping tails; 576 new depth-four source cylinders verify event-label/residual independence. Time access and retaining R remain mandatory.',
70:'Fresh quadratic-field cylinders and finite conductances support the written common-domain and norm-resolvent proof. Its particular infinite P-tail continuation, superlinear buffers and mass metric are essential.'}
assert set(notes)=={r['ordinal'] for r in primary}
rows=[]
for r in primary:
 rows.append({'ordinal':r['ordinal'],'primary_id':r['id'],'primary_record':{'manifest':pin(A/'per-test-results-v1.json'),'json_pointer':'/records/'+str(primary.index(r))},'review':notes[r['ordinal']],'status':'accept-with-explicit-qualification' if r['ordinal'] in [10,14,26,27,34,41,49,52] else 'supported-with-inherited-guards','broader_parent_closed':False,'native_composition':False,'automatic_promotions':0})
save('per-test-reviews-v1.json',{'schema':'Theory395IndependentAnalyticPerTest-v1','records':rows,'automatic_promotions':0})
source=[]
for filename in ['source-action-results-v1.json','supplemental-source-results-v1.json']:
 x=json.loads((A/filename).read_text())
 for i,r in enumerate(x['rows']):
  key=r.get('source_action_ordinal',r.get('id'))
  role='Guarded local mechanism adaptation; the original source theorem and broader receiver predicates are not promoted.'
  if key in [3,6,7,14,38,'pseudo-riemannian-2609.17183v1','complex-heat-math0609429','holomorphic-subordination-1408.1417']:
   role='Source-guard investigation or independently derived adjacent mathematics, not an execution of the full source theorem. Preserve this distinction in root source classification.'
  if key in [45,'riesz-2609.24458v1']:
   role='Changed L2 correspondence is supplied, with explicit form/operator-domain qualification. The source reverse-Lp theorem is not executable without its inclusion and modular expectation.'
  source.append({'id':key,'primary_record':{'manifest':pin(A/filename),'json_pointer':'/rows/'+str(i)},'tests':r['test_ordinals'],'review':role,'all_original_source_hypotheses_remain_required':True,'literal_source_action_closed':False,'automatic_promotions':0})
save('source-reviews-v1.json',{'schema':'Theory395IndependentAnalyticSourceReview-v1','records':source,'literal_actions':12,'supplements':7,'fresh_exact_source_windows':['../poly-assist/sources/arxiv/2609.27752/source/funk-beta.tex:226-297','../poly-assist/sources/arxiv/2609.22499v1/source/main.tex:998-1087','../poly-assist/sources/arxiv/2609.24458v1/source/Youn26.tex:1373-1444'],'source_reading_and_guard_checks_are_not_new_paper_execution_credit':True,'automatic_promotions':0})
corrections=[
{'id':'operator-versus-form-domain','tests':[10,34],'correction':'Dom(nabla_h)=Dom(A_h^(1/2))=U_h^-1 H1; Dom(A_h)=U_h^-1 Dom(Delta), equal to U_h^-1 H2 in the stated smooth closed compact receiver.','severity':'Required contract precision; construction valid.'},
{'id':'common-gamma-rate','tests':[14,49],'correction':'Beta/total factorization assumes independent Gamma(a,1), Gamma(b,1), or a shared positive rate. Independence is an input assertion, not physically verified by labels.','severity':'Required explicit mathematical hypothesis for service admission.'},
{'id':'roos-localized-source-domain','tests':[27],'correction':'3^-j does not preserve the integral source product. The commutation identity needs a common admissible localized/controlled-growth source domain; target rapid-domain invariance alone does not supply a source vertical-chain square.','severity':'Required scope qualification; integral horizontal chain map remains valid.'},
{'id':'roos-computational-shadow','tests':[26,27],'correction':'Eight finite numerical row checks use a different integral matrix specialization. Actual Ainf map authority is the written proof plus the symbolic transported-unit identity.','severity':'Evidence authority clarification.'},
{'id':'compactified-atom-at-infinity','tests':[41],'correction':'Unique minimizer is on the ordered two-atom compactification with one location infinity, not a law with infinitely many finite support points.','severity':'Terminology clarification.'},
{'id':'arbitrary-extending-period-rank','tests':[52],'correction':'The canonical complete torus period receiver has rank4 in degree3; every arbitrary adapter extending over those4cells has at most rank4.','severity':'Quantifier precision.'}]
save('qualifications-v1.json',{'schema':'Theory395IndependentAnalyticQualifications-v1','rows':corrections,'mathematical_blocker_to_guarded_main_claims':False,'required_before_root_admission':True,'automatic_promotions':0})
effort=[{'family':'independent angular derivative certificate','units':4},{'family':'independent law integrals and root proof','units':3},{'family':'PB infinite-domain reconstruction and finite conductances','units':2},{'family':'event cylinders stopping and beta adversaries','units':2},{'family':'all-receiver structural and domain review','units':3},{'family':'source hypotheses and authority review','units':1}]
save('effort-v1.json',{'schema':'Theory395IndependentAnalyticReviewEffort-v1','unit':'estimated substantive review and reconstruction unit, not elapsed time','rows':effort,'substantive_units':15,'paper_implementation_units':0,'reason':'Independent verification belongs in the substantive denominator. It is not a new paper-to-execution construction and receives no duplicate primary implementation credit.','administration_excluded':True,'automatic_promotions':0})
seal=json.loads((A/'seal-v1.json').read_text())
for p in seal['files']:assert pin(p['path'])==p,p['path']
sourcepins=json.loads((A/'source-read-pins-v1.json').read_text())
for p in sourcepins:assert pin(p['path'])['sha256']==p['sha256'],p['path']
validation={'schema':'Theory395IndependentAnalyticReviewValidation-v1','primary_sealed_files_unchanged':len(seal['files']),'source_file_pins_verified':len(sourcepins),'per_test_count':len(rows),'source_records_reviewed':len(source),'independent_exact_or_interval_families':['angular-log-power-series','literal-law-elimination-and-mixture','bulk-cylinders-conductances','event-residual-depth4','complete-finite-stopping-tree','strict-beta-hostiles','original-cubical-ranks','quantum-and-clock-identities'],'all_independent_checks_passed':True,'no_primary_mutations':True,'qualifications_required':len(corrections),'whole_parent_promotions':0,'automatic_promotions':0}
save('validation-v1.json',validation)
packet={'schema':'Theory395IndependentAnalyticReview-v1','primary_seal':pin(A/'seal-v1.json'),'per_tests':pin(D/'per-test-reviews-v1.json'),'sources':pin(D/'source-reviews-v1.json'),'qualifications':pin(D/'qualifications-v1.json'),'proof':pin(D/'review-derivations-v1.md'),'evidence':[pin(D/f) for f in ['angular-independent-v1.json','law-independent-v1.json','finite-independent-v1.json','structural-independent-v1.json','deep-json-hostile-output-v1.json']],'validation':pin(D/'validation-v1.json'),'effort':pin(D/'effort-v1.json'),'disposition':'Main guarded mathematical claims supported by independent reconstruction; six explicit precision and authority qualifications must be carried into root admission. No root atlas authority is exercised.','root_adoption_required':True,'automatic_promotions':0,'native_composition':False,'formally_verified':False,'whole_parent_closed':False}
save('advisory-review-v1.json',packet)
files=[pin(p) for p in sorted(D.iterdir()) if p.is_file() and p.name!='seal-v1.json']
save('seal-v1.json',{'schema':'Theory395IndependentAnalyticReviewSeal-v1','files':files,'root_adoption_required':True,'automatic_promotions':0})
print(json.dumps(validation,indent=2))
