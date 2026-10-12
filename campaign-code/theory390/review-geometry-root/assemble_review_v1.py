"""Freeze the fresh skeptical packet without assigning atlas authority."""
import hashlib
import json
from pathlib import Path

ROOT=Path('/home/ogi-agent/github/poly_complex')
OUT=ROOT/'campaign-code/theory390/review-geometry-root'
claims=[]
def claim(cid, verdict, reason, guards, fix=None):
    claims.append(dict(claim_id=cid, verdict=verdict, exact_reason=reason,
                       retained_guards=guards, actionable_fix=fix,
                       automatic_promotions=0))

claim('K3-full-Ext-dimensions','accept',
      'The three-column endomorphism spectral sequence has only the nonzero scalar-to-extension differential of rank one and its Serre-dual rank-one differential. Off-diagonal supports exclude d2. Independently reconstructing dimensions gives Ext0=Ext(g+2)=1, Ext1=Ext(g+1)=2g+10h-1, and 2[choose(g,k)+choose(g,k-2)] for 2<=k<=g. The g=1 case has Ext1=Ext2=10h+1 and is handled separately. Changed g=1,2,4 checks satisfy Serre symmetry and Euler characteristic -(1+(-1)^g)10h.',
      ['Complex smooth projective retained K3; D nonzero, D^2=-6 and H.D=0 with H ample.',
       'Complex abelian B of dimension g>=1; M ample; extension class nonzero.',
       'Computed dimensions are not a numeric Cech realization or a source full-p construction.'])
claim('K3-canonical-diagonal-Ext2','accept',
      'For g>=2, Ext1(L1,L2)=Ext2(L1,L2)=0. The inclusion i:L1->E makes Ext2(L1,L1)->Ext2(L1,E) an isomorphism, and quotient q:E->L2 makes Ext2(L2,L2)->Ext2(E,L2) an isomorphism. Hence u maps canonically to the unique x1,x2 satisfying i[2]x1=u i and x2 q=q[2]u. The filtered lifting obstruction and ambiguity are Ext3(L2,L1) and Ext2(L2,L1), both zero. Equivalently the three-column spectral sequence now shows this map is an isomorphism, not merely an equality of dimensions.',
      ['g>=2 is essential; g=1 has reverse off-diagonal Ext2.',
       'Use the canonical map constructed from i and q; arbitrary endomorphisms do not have a naive restriction to a quotient.'],
      'Add the explicit i/q construction to make the claimed diagonal restriction map unambiguous.')
claim('K3-Hochschild-evaluation','accept',
      'Naturality with i and q identifies the canonical diagonal components with the line-bundle evaluations. The K3 two rows have rank two because their difference is twice the nonzero D contraction and their common H2(O_S) coefficient is one. For every i<j the B rows (C+R+K,C) have rank two. Nondegeneracy of the ample polarization permits the displayed complex coordinates even for changed integral polarization type. Thus the rank is g(g-1)+2 and the kernel dimension is (22+2g^2-g)-(g^2-g+2)=g^2+20. At g=512 these are 261634 and 262164.',
      ['Characteristic zero vector spaces, g>=2.',
       'The Todd change beta_prime=beta-alpha changes [-3,+/-1,1] to [-2,+/-1,1].',
       'No integral lattice conclusion; no eighteen-component source p conclusion.'])
claim('K3-semiregularity','accept',
      'Under the canonical diagonal isomorphism, the trace is exp(-D+ell)x1+exp(D)x2. This follows from a filtration-preserving representative of u and additivity of Atiyah trace on the extension filtration. Since H1(O_S)=0, write xi=a_i eta_S+b_i. The K3 degree-zero and D components imply exp(ell)b1+b2=0 and -exp(ell)b1+b2=0, hence b1=b2=0. The eta_S component implies a1+a2=0 and a1 ell=0; ampleness gives ell!=0, so a1=a2=0. Multiplication by sqrt(td) is invertible. This proves injectivity on all Ext2 for the stated receiver.',
      ['g>=2 diagonal identification; complex coefficients; ample M.',
       'The source full-p semiregularity theorem is a different receiver.'],
      'State the filtration-additivity step explicitly if the written proof is expanded.')
claim('K3-full-p-algebraic-gluing-obstruction','restrict',
      'The source full-p cap-trace bound and the algebraic Mukai-vector closure of finite sums/shifts/cones/extensions imply the stated gap 523796-523779=17. However the conclusion requires the prescribed source p and a nonzero scalar rho. With rho=0 the zero object is an immediate counterexample to an unrestricted lower bound. The rank-one retained extension does not have the required p; low Ext2 therefore does not contradict this obstruction.',
      ['rho in Q^times; exact source Picard19 K3, torus and eighteen Clifford components.',
       'Finite sums/shifts/cones/extensions only; arbitrary idempotent summands excluded unless their Mukai classes are separately controlled.',
       'The source cap-trace computation is source-scoped rather than independently formalized here.'],
      'Add rho!=0 and the exact source-receiver qualification to the joint-mechanism sentence; retain genuine transcendental-tau object production as pending.')
claim('CM7-actual-primitive-NS-orbit','accept',
      'For y^2=x^7-1/F3, smoothness and rational infinity give genus three and an actual principal Jacobian polarization. Tame quotient by zeta has genus zero, so the invariant part of H1 vanishes. Semisimplicity over an auxiliary prime-to-21 Tate coefficient field gives Phi7(zeta)=0, and Tate faithfulness gives the endomorphism identity. Rosati sends 2theta-(1+zeta)^*theta to -(zeta+zeta^-1). The three inverse-pair Frobenius orbit terms sum to identity, hence their integral NS sum is theta. Any invariant integral functional therefore has theta value divisible by three, while the actual F3 Abel curve has degree three. The claimed ideal 3Z is sharp.',
      ['Signed divisor classes allowed; no effectiveness assertion for B.',
       'Arithmetic-invariant integral numerical curve functionals; not arbitrary functional values.',
       'No assertion that this computes the entire CM7 NS lattice.'])
claim('CM-prime-service-and-composite-controls','accept',
      'Changed actual CM7/F5 passes with inverse-pair orbit [1,2,3] and norm one. The smooth curve y^2=x^13-1/F3 is correctly rejected because its arithmetic inverse-pair orbit is not transitive. Squareful norm-zero and mixed n=15 sector controls correctly prevent a primitive algebraic calculation from producing a new geometric factor.',
      ['Finite cyclotomic service and actual geometric binding remain distinct.',
       'gcd/unit and whole-primitive-receiver assumptions are required.'])
claim('CM11-rational-Chow-Abel-cycle','accept',
      'The Abel map based at F3-rational infinity directly defines [C]/5 over F3. Its complete retained NS functional has denominator exactly five and theta degree one. This is a genuine rational Chow class without an additional descent inference. It is not an integral cycle and does not prescribe an arbitrary target functional.',
      ['Inherited independently accepted full NS marking L and corrected Rosati convention.',
       'Rational coefficients; no numerical-equivalence-to-rational-equivalence implication.'])
claim('CM11-integral-Chow-transfer','accept',
      'Given the retained actual F243 endomorphism h, proper pushforward p_*h_*[C_F243] is an integral Chow1 class over F3. The finite separable base-change formula gives the sum of five arithmetic conjugates. Projection formula identifies the numerical functional through h h^dagger, yielding theta degree100. Equal numerical functionals still leave a CH1 kernel question.',
      ['The existence and marking of h are inherited inputs, not proved by a rational matrix.',
       'No claim of rational equivalence to a separately specified cycle.'])
claim('CM11-divisor-specialization','accept',
      'W(F243) contains the Teichmueller eleventh roots because 11 divides242. Since 2 and11 are units, the smooth proper hyperelliptic model and infinity section lift; its Jacobian, polarization and zeta automorphism lift as actual objects. Thus the five displayed divisors specialize literally. Independent multiplication S*L recovers the first five old coordinates, and Smith entries [1,1,1,1,1] show the image is primitive with free cokernel rank20. The arithmetic comparison is semilinear Witt Frobenius/zeta->zeta^3, not a claim of a characteristic-zero Frobenius endomorphism.',
      ['A rank-five divisor submodule, not an assertion that source and special full NS ranks agree.',
       'The full special NS lattice is the inherited marked input.',
       'No full H1 marking or higher-product cycle comparison follows.'])
claim('CM11-multiplication-and-Reynolds','accept',
      '[m]^* on NS is multiplication by m^2. Consequently [2]^* retains the denominator-five obstruction, and [5]^* kills it but acts by25 on invariants. Thus integral 25P is not a retraction. This correctly distinguishes killing an obstruction from constructing an equivariant integral splitting.',
      ['Actual multiplication isogenies on the same abelian receiver.',
       'No arbitrary Chow-target conclusion.'])
claim('positive-chain-KKT','accept',
      'The complete affine tangent and positive metric give E(T+xZ)=E(T)+2b^t x+x^t Hx. Exact feasibility plus Hx+b=A_I^t lambda, lambda>=0, and complementary zero slacks imply global minimality; positive H gives uniqueness. The stochastic degree-zero projection makes pS=I and S0>=0 imply column sums one. The current zero-tangent infeasibility branch is valid because there is only one affine section. Numerical proposal failure remains inconclusive. Changed active-edge metric gave exact optimizer (1,0), energy5 and penalty4; scaling projection by two is rejected.',
      ['Only degree zero is a law; higher degrees remain signed.',
       'Rational bounded matrices and exact post-verification.',
       'No infeasibility assertion from numerical failure.'])
claim('metric-compression','accept',
      'Schur complement proves B-KA^{-1}K>=0 and rank equal to the off-block coupling rank for arbitrary full-rank marked R. K^{-1}AK^{-1}B is similar to a positive product with spectrum>=1. The new nonorthonormal test has rank-one defect and nonsymmetric product, with determinant of sym(J)-I equal to a negative rational number. It therefore independently confirms the need to exclude a Euclidean numerical-range lower bound. An invariant subspace gives equality and refutes strictness.',
      ['Finite positive-definite G, full-column-rank R.',
       'No unbounded-operator/domain extension.'])
claim('torus-changed-metric-repair','accept',
      'The G-orthogonal projector onto a fixed marked image is unique, so a nonzero cochain defect is an obstruction for that image/metric. Averaging G over the actual order-three translations is positive and invariant, and equivariance of the boundary gives preservation by adjoints when neighboring degree metrics are the retained invariant ones. The root script explicitly changes the degree-three metric and uses those neighboring metrics.',
      ['Fixed original image and original G for the obstruction; averaged H is a changed receiver.',
       'No original Psi-generator comparison.'])
claim('actual-cube-integral-transform','accept',
      'Each factor is the integral subcomplex Ze -> Zd plus Za in degree zero, with d(e)=d. Positive-level pieces are in fact integrally contractible internally; their inclusion into the original cube is not an integral quasi-isomorphism because a has augmentation2. Tensoring gives H0 image index2^N. Degree-j blocks have Smith powers2^r with multiplicity choose(N,j)choose(N-j,r), and the total index is2^(N*3^(N-1)). Changed periodic wrapping origins in dimensions one and two passed actual boundary/sign and Smith checks.',
      ['Pinned actual addressed cube, not full85/95 attachments.',
       'Metric orthogonality only for the pinned direction-block constant metric.',
       'Integral quasi-isomorphism failure refers to inclusion in the original complex.'])
claim('completed-trace-two-and-five','accept',
      'c0(N,Z_p)/p^r is the direct sum of Z/p^r, since tails vanish modulo p^r; conversely compatible finite-support residues yield a sequence tending to zero. Torsion-free Z_p-flatness and surjective quotient transitions give the stated derived completion without a higher inverse-limit term. Duplication and pair-sum preserve c0 and compose to2I. The chosen-child section exists but is not symmetric at p=2. diag(2,5) is injective with the stated direct-sum F2/F5 cokernels at their respective primes. These infinite conclusions come from the written proof, not finite enumeration.',
      ['This concrete c0 receiver; no general tensor/limit interchange.',
       'C2 swap symmetry differs from choosing one child.',
       'Trace composite does not supply a normalized integral splitting.'])
claim('completed-geometric-product-ten','accept',
      'For a functional invariant under child swap and the actual C5 arithmetic action, theta=N B gives f((e0+e1)tensor theta)=10 f(e0 tensor B). Augmentation tensor the F3 Abel-curve functional evaluates the operand to10, proving sharp image10Z. Extension of scalar coefficients and continuous coordinate evaluation gives sharp10Z_p. The argument is correctly made on a declared product receiver.',
      ['C2 product with actual marked CM11 NS; no original H1/cycle map.',
       'Completed claim refers to continuous coordinate evaluations with Z_p-linear scaling.'])
claim('recorder-product-cube','restrict',
      'Disjoint computations commute on their common admissible domain and determine the product of the three frozen macro paths. The independent cubical boundary and signed cellular isomorphism to the actual addressed27-cell cube correctly supply a chain comparison. The native service takes a fresh binary word of length2..12 and performs one bounded update; it does not establish a total macro function on every complete recorder state.',
      ['New asynchronous three-component product receiver.',
       'Each of the three specified computations is retained; common admissible domain for macro commutation.',
       'No single-recorder transition diamond, original ODE or force map.'],
      'Replace unrestricted full-functions wording by commuting partial macro maps on the common admissible domain, or by the product of the three specified path segments.')
claim('recorder-entropy-and-lattices','accept',
      'The declared positive density has mean one and conditional-entropy decomposition F(a)+(1+a)F(b/(1+a))/2+(1+a+b)F(c/(1+a+b))/4. Differentiation gives the third-detail Hessian15/104 at c=0. Vertex relabeling transports every prefix conditional expectation and pointwise degree-zero multiplication. An independent integral transition check gives A_Haar^{-1}W_Walsh integral with determinant32, so the word relative index is justified by actual lattice inclusion, not only a determinant ratio.',
      ['Declared density on the new product configurations; not the original physical law.',
       'Degree-zero multiplication only; higher cup/A-infinity compatibility pending.',
       'Haar index128 and Walsh index4096 concern the vertex lattices; full chain cube index is2^27.'])
claim('selective-Lean-authority','accept',
      'The advertised kernels are appropriately limited to torsion-free trace injectivity, cone-dual energy minimality and divisibility from independent two/five norm identities. None is described as formalizing geometric cycle existence, concrete KKT matrices or the c0 inverse limit.',
      ['No blanket replay requested; the Lean file itself was not independently kernel-rechecked in this review.',
       'Formal authority is limited to the exact statements certified by the existing Lean receipt.'])

pins=[]
for path in ['AGENTS.md','benchmark-halo-protocol.md','research-continuity-protocol.md',
             'campaign-code/theory390/review-geometry-root/targeted_checks_v1.py',
             'campaign-code/theory390/review-geometry-root/targeted-checks-v1.json',
             'campaign-code/theory390/geometry/geometry-derivations-v1.md',
             'campaign-code/theory390/root/root-derivations-v1.md',
             '../openai/math/preprints/Algebraicity-of-Kuga-Satake-Correspondences-for-K3-Surfaces-October-3-2026/build/manuscript.tex',
             'campaign-code/theory389/review-cm11/Milne-Abelian-Varieties.txt']:
    p=ROOT/path;b=p.read_bytes();pins.append(dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
out=dict(schema='Theory390GeometryRootSkepticalReview-v1', reviewer_role='fresh skeptical reviewer',
         baseline_commit='3bbbc62077acfa6b381ea87c2516fb8385228128', automatic_promotions=0,
         root_adjudication_required=True, claims=claims, pins=pins,
         verdict_counts={v:sum(c['verdict']==v for c in claims) for v in ['accept','restrict','reject','needs-input']},
         changed_hostile_checks=14,
         mathematical_scope='Priority K3 Ext/evaluation/semiregularity, CM7/CM11 orbit/Chow/specialization, and root KKT/compression/cube/completion/recorder arguments.',
         authority_boundary='All verdicts are advisory. Accept means the stated mathematics is supported under listed guards; it does not promote a candidate or confer formal authority.',
         not_reviewed='Other geometry derivation sections received only contextual reading; they are not independently adjudicated by this packet. Full Clifford matrix recipe retains source-scoped and lane-computational authority. No blanket replay of old NS construction or Lean proof.',
         unresolved_fixes=['Explicit nonzero rho and exact source receiver for full-p algebraic-gluing obstruction.',
                           'Common admissible domain for recorder macro commutation.',
                           'Canonical i/q construction and trace-filtration additivity are recommended proof clarifications, not discovered counterexamples.'],
         persistent_residuals=['Actual same-source full-p perfect object with nonzero transcendental tau and low Ext/evaluation data.',
                               'Original higher product/H1 marking and specified Chow target rational-equivalence witness.',
                               'Full85/95 attachments, higher cup/A-infinity map, one-recorder and physical force maps.'])
p=OUT/'review-v1.json';p.write_text(json.dumps(out,indent=2)+'\n')
b=p.read_bytes()
(OUT/'seal-v1.json').write_text(json.dumps(dict(schema='Theory390GeometryRootReviewSeal-v1',automatic_promotions=0,review=dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()),checks=dict(path='campaign-code/theory390/review-geometry-root/targeted-checks-v1.json',sha256=hashlib.sha256((OUT/'targeted-checks-v1.json').read_bytes()).hexdigest()),verdict_counts=out['verdict_counts']),indent=2)+'\n')
print(json.dumps(out['verdict_counts']))
