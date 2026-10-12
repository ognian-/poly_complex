from pathlib import Path
from hashlib import sha256
import json,subprocess
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
def read(p):return json.loads((R/p).read_text())
def pin(p):
    p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(name,d):(O/name).write_text(json.dumps(d,indent=2)+'\n')
records=read('campaign-code/theory392/geometry/per-test-results-v1.json')['records']+read('campaign-code/theory392/root/per-test-results-v1.json')['records']
disc=read('campaign-code/theory392/root/phase-gauge-crossline-addendum-v1.json');records.append(dict(id='t392-relative-gauge-prefix-discovery',ordinal=71,statement=disc['statement'],remaining_operand=disc['remaining_operand'],authority_class='exact-finite-quasi-basis-and-written-state-preservation'))
qual={
15:'Three exact integral reductions and termination; no global Groebner completion or untested S-pair assertion.',
17:'Depth1 character vanishes only if both actual compared splittings extend to the same K0; ramified places and actual H1/cup remain absent.',
18:'Accept the failed-constructor obstruction: standard hyperelliptic CM19 type is not prescribed B19. Other Prym factors and numeric slope bound remain absent.',
19:'Generic rational-parameter degeneracy surface has class21h²; no rational numerical specialization or primitive complement supplied.',
20:'Relative spin and Euler-framing transformation laws only; global determinant gluing and all counts are still absent.',
21:'One marked projective-bundle normalization component only; complete fine compactification and final CH2 push remain absent.',
22:'Topological constructible nearby model with nonzero extension; no etale/crystalline comparison or original84/95 receiver identification.',
23:'Abstract even integral full-index lattice candidate only. Matching discriminant does not establish membership in actual marked H2.',
24:'Every composition of the specified factorwise equivalences preserves algebraic support and Ext; no statement about arbitrary nonfactorwise kernels or summands.',
29:'Saturated actual integral topological H2(Km(A6)) and resolved graph pairing; original named Gale/K3 comparison remains absent. Pillowcase classes need not be algebraic.',
31:'Actual chosen integral arc/branch lifts with prime-to3 specialization choices; no lift of special-only NS25 to NS5.',
32:'Whole specified factorwise-operation class remains obstructed; full prescribed coefficient object and nonzero tau are not constructed.',
33:'Analytic simultaneous family proves zero obstruction for the chosen mixed direction; numerical rational Cech representative and entire obstruction map remain absent.',
43:'Rational Chow projector identity only on regular rank10. Denominator11 bound is for retained curves, H1 action zero, full cones unverified.',
47:'Whole-correspondence-class Tate restriction on split F4 rational surface; a characteristic3 target needs an explicit lift/reduction bridge.',
50:'Exact67 torsion for precisely the frozen F3 translated pair; equality of all25 numerical functionals is distinct from integral Chow equality.',
51:'Rational Rosati-orthogonal regular projector; not integral and not identity on the full five-dimensional fixed space, where failure rank is4.',
56:'Retained-section-dependent compatible metrics solve the declared six constrained finite problems; no canonical assignment on all arrows or preservation of original metric.',
57:'Specified pair becomes equal in CH_Q, including division by5. No universal Chow-kernel description or integral F3 degree1 cycle follows.',
60:'Primitive basepoint-dependent finite chain repair; ordered triple normal cycles match four degree3 harmonic marks only, not all85/95 attachment data.',
61:'Positive Frobenius-nearest repair preserves declared flat adjoint in degrees2/3. Preserving original sheared adjoint with translation-invariant metrics is obstructed.',
63:'Weighted first Watatani index is central in a nonfactor algebra. Cylinder-depth and Jones towers differ; no multiplicative expectation, connected-cube equivalence or native recorder adapter.',
66:'Integral equivariant complement is nonorthogonal; rational actual orbit projector descends using degree5 rational transfer. Retained-family denominator33 is not receiver-wide minimality.',
68:'Full rational NS18 marking; integral saturation unresolved. Signed integral degree1 product projector lives on dimension11 J13xJ11/F3 and has no original CM15 H1 implication.',
69:'Receiver-wide even pairing proved for declared characteristic-zero nonisogenous CM quotient, including all integral Hodge curves. No universal special-fibre or arbitrary higher-rank projector obstruction.',
71:'Actual307 endpoint prefixes carry finite PF-state-preserving equal-grade pinching and central index5I; compatible inclusions, graph relations, limits, metric, cup and native recorder maps remain absent.'}
assert set(qual)=={r['ordinal'] for r in records} and len(records)==26
written_only={20,21,24,32,33,47}
checks=read(str((O/'independent-checks-v1.json').relative_to(R)))['checks']
byordinal={n:[c['method'] for c in checks if n in c['ordinals']] for n in qual}
proof=pin(O/'proof-review-v1.md');exact=pin(O/'independent-checks-v1.json')
review=[]
for r in sorted(records,key=lambda r:r['ordinal']):
    n=r['ordinal'];ev=[proof]
    if n not in written_only:ev.append(exact)
    if n==61:ev.append(pin(O/'actual-metric-dependencies-v1.json'))
    if n==71:ev.append(pin(O/'prefix-state-v1.json'))
    if n in [60,63]:ev.append(pin(O/'service-review-v1.json'))
    review.append(dict(ordinal=n,id=r['id'],verdict='accept-candidate-only' if n==23 else 'accept-scoped-with-qualifications',blocking_fault=False,qualification=qual[n],review_depth='independent-written-proof-and-guard-audit' if n in written_only else 'independent-exact-reconstruction-and-written-proof-audit',independent_reconstruction=byordinal[n],statement_reviewed=r['statement'],producer_authority_class=r['authority_class'],remaining_operand=r['remaining_operand'],evidence=ev,full_parent_closed=False,native_constructor_admitted=False,automatic_promotions=0,root_adjudication_required=True))
write('per-test-review-v1.json',dict(schema='Theory392GeometryRootIndependentPerTestReview-v1',automatic_promotions=0,count=26,records=review,all_original_completion_predicates_retained=True))
sources=[dict(title='Milne, Complex Multiplication',url='https://www.jmilne.org/math/CourseNotes/CM.pdf',locators=['Corollary1.10, printed page12','Proposition3.13, printed page30'],use='Primitive CM type criterion and isogeny classification; independently applied to7,11,19.',source_authority='standard written theorem; no local geometry supplied by source'),dict(title='Kumar, K3 surfaces of high rank',url='https://web.mit.edu/abhinavk/www/thesis.pdf',locators=['section2.4, printed pages15-16; PDF pages20-21'],use='Actual integrality of affine-hyperplane exceptional half sums; pillowcase glues reconstructed separately.',source_authority='source-checked standard geometric input'),dict(title='Lutkebohmert, Rigid Geometry of Curves and Their Jacobians',url='https://math.bu.edu/people/yangzhe/Lutkebohmert_RigidCurvesJacobians.pdf',locators=['discussion after2.9.16 referring to5.1.6(d)'],use='Negative inverse convention for Abel pullback and theta autoduality; exact order67 also requires the independent function and Albanese calculation.',source_authority='search-extracted primary book window; direct web PDF open failed; no exact file digest asserted'),dict(title='Chambers2010',pin=pin('campaign-code/theory392/root/sources/chambers-2010.txt'),locators=['lines126-175','lines460-490'],use='Relative-gauge expectation and two-sided quasi-basis/index definition; no transfer of infinite Cuntz example.',source_authority='exact local source read')]
write('source-review-v1.json',dict(schema='Theory392GeometryRootSourceReview-v1',automatic_promotions=0,sources=sources,mirror_mutations=0,source_agreement_is_not_promotion=True,additional_paper_execution_credit_claimed=False))
inputs=[pin('AGENTS.md'),pin('campaign-code/theory392/geometry/seal-v1.json'),pin('campaign-code/theory392/geometry/advisory-packet-v1.json'),pin('campaign-code/theory392/root/advisory-packet-v1.json'),pin('campaign-code/theory392/root/phase-gauge-crossline-addendum-v1.json'),pin('campaign-code/theory392/root/proposed-service-registry-v1.json')]
write('advisory-packet-v1.json',dict(schema='Theory392GeometryRootIndependentReviewAdvisory-v1',automatic_promotions=0,reviewer_role='fresh skeptical independent mathematics reviewer',baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),inputs=inputs,ordinals=sorted(qual),per_test_review=pin(O/'per-test-review-v1.json'),proof_review=proof,independent_checks=exact,actual_metric=pin(O/'actual-metric-dependencies-v1.json'),prefix_state=pin(O/'prefix-state-v1.json'),service_review=pin(O/'service-review-v1.json'),source_review=pin(O/'source-review-v1.json'),blocking_faults=[],qualifications_required=True,full_parents_closed=0,native_admissions=0,root_sole_admission=True,replay_scope='Explicit new-claim review; no blanket replay of predecessor campaigns.',review_implementation_notes=['First reviewer SU attempt used only three disclosed elements and was insufficient; corrected reconstruction uses new Cayley parameters5,7,11, with all four rank8 checks passing.','First prefix check used an unsupported AA exponent API; replaced with exact nth_root(3). Failed logs retained as reviewer development evidence, not mathematical counterexamples.']))
files=[pin(p) for p in sorted(O.iterdir()) if p.is_file() and p.name!='seal-v1.json']
write('seal-v1.json',dict(schema='Theory392GeometryRootIndependentReviewSeal-v1',automatic_promotions=0,packet=pin(O/'advisory-packet-v1.json'),artifacts=files))
print('SEALED 26 per-test reviews; 20 tests independently exact-reconstructed; 6 written proof reviews; 11+1 callable checks; no blocking faults')
