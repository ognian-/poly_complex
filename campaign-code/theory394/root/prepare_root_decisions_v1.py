"""Record the root's explicit per-clause mathematical decisions after review."""
from pathlib import Path
from hashlib import sha256
import argparse,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory394/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();t=R/p
 if t.exists():assert t.read_bytes()==b,p
 else:t.write_bytes(b)
ap=argparse.ArgumentParser();ap.add_argument('--root-adjudicated',action='store_true');args=ap.parse_args();assert args.root_adjudicated
cat=read(D+'continuity-review/candidate-catalogue-v1.json')['records']
paths=[D+'review-analytic-integral/advisory-review-v1.json',D+'review-geometry-root/per-test-reviews-v1.json']
reviews={}
for p in paths:
 j=read(p)
 for v in j.get('records',j.get('rows',[])):
  n=v['ordinal'];assert n not in reviews;assert not v.get('blocking_fault')and v['verdict'].startswith('accept'),(n,v)
  reviews[n]=(p,v)
assert sorted(reviews)==list(range(1,74))
notes={
1:'Admit strict all-sector inequalities and full winner interval; distinguish global primary1170 from one-sector secondary.',
2:'Actual addressed projection supplies a nonunique factorization witness, not the requested class-preserving receiver.',
3:'The primitive observer is an exact obstruction for this projection; preserve historical attaching-map request.',
4:'Withdraw QQ-kernel result; adopt independently reconstructed saturated integral isomorphism9 modulo10, with actual incoming d2 still pending.',
5:'Unit Smith quotient in degree5 leaves the non-null degree4 input intact.',
6:'Positive-volume CDF-baker is an actual changed dynamical map; original smooth-force observation remains a separate obligation.',
7:'Accept exact density Jacobian and all85 refined cochain pairings; do not turn flat variance into original95 geometry.',
8:'The supplied physical changed map makes stopped primitive streams usable conditionally, without a native or original-flow cast.',
9:'Faithful nonconstant radial stationary bracket is stronger than perturbative crossing, but not full stationary system.',
10:'Weighted Stinespring compression and its graph domain are actual; smooth algebra inclusion and uniform Riesz bounds remain.',
11:'Lower entrance has a precise normalization and infinite literal clock; do not equate it with upper finite-clock law.',
12:'Full charged spectrum gives anisotropic scaling, not one time rescaling or original RDIC core.',
13:'Three-residue/physical-strip failure is a named BetaPrime family exclusion, not all Fox-H.',
14:'New dependency-sensitive beta/Gamma construction is one family; exact controls are not independent learning samples.',
15:'Full geometric product divisor bases exist over F243; retain arithmetic action and original receiver obligations.',
16:'Character-indexed integral composition is exact; fixed cup counterexample demands a homotopy, not denial of cohomology naturality.',
17:'Actual Ad lattice and finite-product convergence justify depths; original honest splitting and H1 inputs remain.',
18:'All compatible family signatures are covered; historical single-family result, isolated fibres and nonequivariant donors stay distinct.',
19:'An actual higher-degree incidence surface is constructed, but its full class gives zero growth outside V.',
20:'Rigidified conic trace fixes one comparison only; original frame scalar and all same-energy terms remain.',
21:'Normalization torsion is actual, but stabilization and both gluing survival maps remain; Gm cannot be replaced by finite S2.',
22:'Specify the Rees double cover of an elliptic base and preserve integral deck marking; changed logCY open is not original source.',
23:'Primitive abstract lattice embedding is an input toward a geometric marking, not that marking itself.',
24:'Actual nonexternal graph object has full Chern data and bounded Ext, but rank1/tau0 fails required coefficient span.',
25:'New arithmetic lattice generator and integral chains are actual; no complex toric theorem is imported.',
26:'Uniform Galois action is supplied; the full Roos comparison fails for the displayed point section and is not silently forgotten.',
27:'Localized rapid graph and actual equivariant inverse have declared topology; no infinite solid bridge follows.',
28:'All-piece local prism is geometric with exact connector formula;3042 global side attachments remain.',
29:'Fixed-rank mismatch covers the entire affine-induced class, not all possible Kummer automorphisms.',
30:'The tested prescribed-force partition has missing words; changed baker success does not fill those preimages.',
31:'Higher finite Tate precision and product bases retain F243 and crystalline/Betti distinctions.',
32:'Nonexternal graph is genuinely geometric; its low coefficient rank and tau obstruction remain explicit.',
33:'Seven exact rational boundary lifts are current, with three normal lifts/full obstruction still open.',
34:'Certified comparator improves the actual complete sector bound; absent E81 core is not inferred.',
35:'Positive Jeffreys form and fixed entangled cusp tensor are admitted with exact state scope.',
36:'Traction obstruction is receiver-specific and cutoff residual exact; no universal flow no-go.',
37:'Changed nonspherical source repairs that obstruction through an actual graph map; original S3 claim stays bounded.',
38:'Actual signed RAAG comparison is abelianization with a detected kernel; no inverse.',
39:'Actual cone homology and decomposable triple-cup obstruction are distinct from all original H3.',
40:'Full-state native inverse handles admissible tails; explicit independent ancilla are retained.',
41:'Global two-atom nonattainment and value enclosure do not assert unique optimizer or unrestricted law optimum.',
42:'Actual32-torsion points and pairings form a finite compatible tower only.',
43:'Actual geometric division algebra, independently checked by local invariants, supports the swap-idempotent proof; rational H1 and NS projectors remain distinct.',
44:'Length obstruction is exact for this positive macro signature/canonical encoding only.',
45:'Outward finite NPT family checks give no improvement and no global complete optimum.',
46:'Integral power variance and strict collapse cup have different roles; flat cochain Gram is not chain Gram.',
47:'Actual F2 corestriction changes the kernel; it does not descend the old contracted-line map unchanged.',
48:'W3 ring operations and all-length nonexact dlog are genuine; W3 forms/Nygaard remain unsupplied.',
49:'Stopped independent streams can feed a dependent shared-numerator DAG; duplicate numerator is not independent.',
50:'Actual new2-torsion gives equal-functionals beyond67; subgroup presentation is not universal Chow kernel.',
51:'Prime3 Cartier target loses5-primary connecting datum; geometric swap proof retains actual division assumption.',
52:'Global L2 rank95 is compatible with pointwise rank1 on declared model sections, not original95.',
53:'Two-tape squares are actual and consume the rootF3 proof once; no one-tape state-injective square.',
54:'All nine regions of independent two-wall slice are classified; old different fibre count remains historical.',
55:'Full exact winner continuation and85 pairing transport are admitted, with failed next face and secondary1170 debt retained.',
56:'Coherent changed metrics/arrows give finite CM realization and identity holonomy; fixed-objective obstruction persists.',
57:'Expanded134-cycle subgroup has complete three-invariant relation test; broader target sectors stay pending.',
58:'Local Stokes orientation is exact and distinct from integer bar values/global cell assembly.',
59:'Full unital seam algebra and Haar expectation support anisotropic literalPsi; a charged slice alone is nonunital.',
60:'Integral refinement and strict collapse cup preserve85 marks; homotopy may require C4, excluding skeleton-equivalence overclaim.',
61:'All-prism commutant metric theorem is stronger, yet rank80 top chain defect cannot be repaired by changing metric.',
62:'New PF-preserving M81 pinching is nontrivial; balanced tail trace does not imply PF globally tracial.',
63:'General signed third-coherence derivation plus selective exact checks, with actual concurrent carrier now supplied.',
64:'Requested-width global trace service is admitted within finite rational input budget; analytic formula and original state guards remain.',
65:'Asymmetric child correlations and stopped restart are both actual; original event/clock remains.',
66:'Rational Chow realization of exact NS map supplies a cycle but has H1zero;den330 not claimed minimal and integralNSden10 remains.',
67:'Actual PF cylinder weights and conditional Laplacian intertwinings precede any offdiagonal AF generator.',
68:'New2-torsion full43-functional target is actual and outside67; originalCM15H1 donor not identified.',
69:'Integral Tate/CRT gives F9 degree-one Chow pair; no explicit isogeny equations/F3 or characteristic-zero transport.',
70:'Cylinder limit and PB bounds accepted only with epsilon<1 for the two-sided multiplicative estimate, eventually in H-d divergence.',
71:'Only corrected nontracial PFv2 admitted; nineII1 GNS factors, finite Toeplitz corners and invariant-trace obstruction keep separate scopes.',
72:'Whole-mode DPP is a changed observation basis, actual chain-compatible but nonintegral and not strict cup.',
73:'Finite HPL supplies second-order retained differential; new full-parameter metric obstruction prevents original B/Bt guard conflation.'}
assert sorted(notes)==list(range(1,74))
rows=[]
for c in cat:
 n=c['ordinal'];p,v=reviews[n]
 guards=[]
 for g in c.get('guards',[]):
  if isinstance(g,str):guards.append(g)
  else:guards.append('; '.join(str(k)+': '+(json.dumps(val,ensure_ascii=False)if not isinstance(val,str)else val)for k,val in g.items()))
 r={k:c[k]for k in ['ordinal','actual_receiver','statement','remaining_operand','next_exact_test']}
 r.update(decision='admit-scoped-with-guards',root_reason=notes[n],independent_review=pin(p),guards=guards+[notes[n]],additional_evidence=[])
 if n==4:
  r.update(actual_receiver='A=Z,p=5 and actual rank11 Gamma(5) abelianization from the50-vertex60-edge Bass-Serre quotient, with explicitly integral right coefficient matrices, saturated ZZ Fox kernels, and the B(F5) inclusion into SL2(F5). The preliminary QQ-kernel serialization is withdrawn.',statement='Independent saturated-integral reconstruction gives H1(B,N_ab)=Z/10 and H1(SL2,N_ab)=Z/10; the actual inclusion sends a generator to9 modulo10 and is an isomorphism. H0(B,N_ab)=Z plus Z/2 and H0(SL2,N_ab)=Z/12. The preliminary Z/20 target and cokernelZ/2 claim were incorrect and are withdrawn.',remaining_operand='The two actual integral H3 endpoints and incoming d2 images remain uncomputed. The corrected E2_(1,1) endpoint map is an isomorphism, not an obstruction; compare the actual incoming-image cokernels before any source conclusion.',next_exact_test='Compute integral H3 and the incoming d2 for both actual extensions on the corrected saturated module coordinates, then compare their images under the now verified endpoint isomorphism.')
  r['additional_evidence']=[pin(D+'review-analytic-integral/sl2-corrected-independent-v1.json'),pin(D+'review-analytic-integral/reconstruct_sl2_corrected_v1.py')]
  r['written_proof']=pin(H+'mathematical-adjudication-v1.md')
 if n==9:
  r['actual_receiver']=r['actual_receiver'].replace('gE12','g(E12+E21)')
  r['guards'].append('The angular perturbation matrix is the symmetric E12+E21 used in the actual code; a nonsymmetric matrix is not the density receiver.')
 if n==22:
  r['actual_receiver']='Three separate receivers: repaired actual Rees family w^2=t*f for the inherited branched genus2 double cover of an elliptic component, with inherited integral sheet marking; residue target(P1 minus{0,t,2,3,infinity})×Gm² compactified by(P1)^3; and actual four disjointT3 maps to that target. This is not a hyperelliptic cover ofP1 or the original84/95 same-open source.'
 if n==43 or n==51:
  r['guards'].append('The actual geometric End0(J11) is a degree5 division algebra over Q(sqrt(-11)), with local indices5 and slopes1/5,4/5. A hypothetical split matrix algebra would not support the same idempotent argument.')
  r['additional_evidence'].append(pin(D+'review-geometry-root/CM11-division-check-v1.json'))
 if n==70:
  r['statement']=r['statement'].replace('and finite-depth PB conductance ratios','and, when0<=e<1, finite-depth PB conductance ratios')
  r['guards'].append('Two-sided multiplicative conductance/form bounds require0<=e<1; all executed pairs satisfy this, and H-d→infinity supplies it eventually. Endpoint regimes are not automatically covered.')
 if n==73:
  r['statement']+=' A positive metric commuting with both original B and B^t makes this transferred retract self-adjoint if and only if alpha=beta=0; the nonzero split metric therefore changes that receiver guard.'
  r['remaining_operand']+=' Retain the proved original-B/Bt metric obstruction: nonzero perturbations require changing an adjoint/metric guard or a different actual producer.'
  r['next_exact_test']+=' For any proposed original metric, first test the full commuting-adjoint obstruction rather than reusing the changed split metric.'
  r['additional_evidence'].append(pin(D+'continuity-review/crossline-metric-advisory-v1.json'))
 rows.append(r)
freeze(H+'selected-clause-decisions-v1.json',dict(schema='Theory394RootClauseDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,rows=rows,mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md')))
print('Recorded73 explicit root mathematical decisions with source20 correction and current scope guards.')
