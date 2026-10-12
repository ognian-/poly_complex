# Theory388: optimal chain sections and the actual CM11 order-five obstruction

This packet makes candidate receiver-local claims pending independent review.
Its matrices are exact rationals or integers. It does not identify the CM11
coefficient complex with a cellular or Chow complex of the abelian variety.

## The constrained positive quadratic mechanism

The prospective search retrieved the previously unexecuted September card
`september-0296-2609.34751-incidence-schur-guard`. The pinned primary source is
the p-convex asymptotic Plateau paper, not a paper about chain contractions.
Its constrained positive quadratic argument suggested the following adapter.
We retain its full spectral form and independent-constraint condition in the
source experiments, and prove the finite algebraic receiver separately.

Let H be a rational positive definite symmetric matrix, and suppose Az=b is
consistent. Select independent rows B of A, with corresponding entries c of b.
Then B has full row rank, so BH^-1 B^t is positive definite. Set

    z* = H^-1 B^t (BH^-1 B^t)^-1 c.

The executable checks **all** equations Az*=b, not just the selected rows.
For every feasible z, B(z-z*)=0, hence (z-z*)^t H z*=0. Consequently

    z^t H z = z*^t H z* + (z-z*)^t H (z-z*).

The remainder is strictly positive unless z=z*. This proves uniqueness over
both rational and real feasible spaces; no rational density argument is needed.
For zero constraint rank the same result has z*=0, provided b=0. Redundant
inconsistent constraints must be rejected. Choosing a different independent
row basis gives the same answer by uniqueness.

In the source form, positive p-sums and the full diagonal spectral terms are
retained. The original n=3 curvature (1,2,3) gives minimum 427/102; changed
n=4 curvature (1,2,3,4), p=2, distinguished index1 gives 174233/63300.
Dropping the spectral terms changes the optimum. The umbilic (1,1,1) normalized
constraints are inconsistent, and (-2,1,1) fails strict positive p-sums. These
are source-local algebra checks, not proofs of the source PDE theorem.

## A minimum among all graded chain sections

Let D and d be graded square-zero differentials, G a grading-preserving
positive definite rational metric, and p,i,h a supplied graded contraction:

    pi=I, pD=dp, Di=id, Dh+hD=I-ip, ph=0.

Write Q=(pG^-1p^t)^-1 and S=G^-1p^t Q. Then pS=I and S^tGS=Q. Every section
T=S+X satisfies pX=0 and S^tGX=0. Fix the declared weighted trace objective

    E(T)=Tr(Q^-1 T^tGT)=m+Tr(Q^-1 X^tGX).

Choose a complete graded basis W of ker p. Expand X in the elementary matrices
W_a e_j^t with deg W_a=deg e_j. The correction metric is positive definite:

    H_(a,j),(b,l)=(W^tGW)_ab (Q^-1)_jl.

Indeed its quadratic form is the squared Hilbert-Schmidt norm of
G^(1/2) X Q^(-1/2), and the expansion basis is independent. Impose the literal
linear equations DX-Xd=-(DS-Sd). The preceding positive quadratic solver gives
the unique global minimum among **all graded chain sections**, with full
constraint residual and exact stationary certificate. The service bounds its
finite input to source dimension64 and 1..256 graded correction variables;
the general derivation is not limited to those implementation bounds.

Feasibility follows from the retained repair S-h Delta, Delta=DS-Sd. We have
p Delta=0, D Delta+Delta d=0, and

    D(S-h Delta)-(S-h Delta)d
      = Delta-(Dh+hD)Delta = ip Delta = 0.

Thus the minimum's exact improvement over the repair is

    E(S-h Delta)-E(T*) = Tr(Q^-1 (S-h Delta-T*)^t G (S-h Delta-T*)).

This scalar minimization does not assert a Loewner-minimal Gram matrix, a
canonical metric, integrality, equivariance, geometric collapse, or physical
generator intertwining. Rational coordinate changes preserving all declared
data transport the optimum; changing the metric or objective changes the task.

## Actual cube: strict improvement and failure of optimal composition

The input is the pinned 27-cell addressed cube of Theory387, with its actual
signed differential and declared tangent-volume diagonal chain metric. Two
inherited unit cancellations and one new admissible square-edge unit
cancellation give source/target sizes 27->25->23->21. The new third cancellation
retains all literal cell addresses and the composed integral p,i,h.

At stage1 the metric section already commutes with the differential. At global
stage2 the optimum strictly improves the retained repair, by

    52293927346428177348259448886322980907 /
    1767173995756037036648670757388260446136.

Composing the first two locally optimal sections happens to equal this global
optimum. At stage3 it does not: the exact positive sequential-minus-global gap
is stored as `stages[2].sequential_energy_gap` in `chain-optimization-v1.json`.
Both sections are verified chain maps and right inverses of the same global p.
The strict gap is about 2.46e-5; its positive exact rational, not this decimal,
decides the claim. Local quotient metrics therefore do not make this optimum
construction preserve composition. This is an actual example, not a general
impossibility of compatible choices or a no-path result for fold.

For a split integral graded p,i choose a graded integral basis W of ker p.
B=[i,W] is unimodular: the decomposition x=i(px)+(x-i(px)) is integral and
unique. G0=B^-t B^-1 is a positive integral graded metric with i perpendicular
to ker p. Thus i is already the unconstrained minimum section and hence the
unique optimal chain section. The actual cube construction checks this.
Changing to G0 sacrifices the original metric; it does not solve preservation
of the original physical tensor or spectrum. A chain-basis map alone also
does not provide a recorder-state or fold-generator map.

## Actual enlarged CM11 lattice: the retained-choice cocycle

The separate geometry packet supplies the actual norm-divisor lattice L of
rank25 and its positive Rosati Gram G. Its stored action has rows as images;
we transpose it to obtain the column action F. Exact checks give F^5=I and
F^tGF=G. Put N=I+F+...+F^4, K=ker_Z(F-I), A=ker_Z N. Both are primitive,
with ranks5 and20, orthogonal for G. Their sum has index5^5 in L. All operands
and an actual determinant certificate are in `cm11-metric-chain-v1.json`.

With K also denoting its chosen integral basis matrix, the orthogonal
retraction p=(K^tGK)^-1 K^tG satisfies Kp=N/5. Its least denominator is5.
K is primitive, so Smith normal form constructs an integral retraction p0.
For the right action on Hom(L,Z^5) define c_g=p0 F^g-p0. These maps vanish
on K, and c_(a+b)=c_a F^b+c_b. Thus they form a 1-cocycle in the integral
module M={b:L->Z^5 | bK=0}.

The cocycle has exact order5 in H^1(C5,M). The integral map b=5(p0-p) lies in
M and satisfies bF-b=5c_1. If c were an integral coboundary b'F-b', then
p0-b' would be an integral equivariant retraction. Such a rational retraction
is unique: it is identity on K and zero on the nontrivial rational summand
A_Q, hence it equals p. But p has an explicit denominator-five entry. This
contradiction proves nonzero class; annihilation by prime5 proves exact order5.

Equivalently this is the connecting morphism applied to the identity in the
exact C5-module sequence 0->M->Hom_Z(L,K)->Hom_Z(K,K)->0, where restriction
is surjective because K is primitive and C5 acts trivially on K. Lift the
identity by p0; its coboundary is exactly c. Replacing p0 by another integral
lift changes c by a coboundary. Thus the transported connecting class is
independent of that retained integral lift, although the representative and
adapted metric depend on it. The order-five calculation is in this explicit
module sequence, not in an unspecified geometric descent complex.

An adapted integral metric makes p0 orthogonal but is not F-invariant. Averaging
that metric over C5 gives an integral invariant metric and restores p as its
orthogonal retraction. In fact every invariant positive metric yields this
same rational retraction by the uniqueness argument. Metric adaptation cannot
remove the integral equivariance obstruction while preserving the action.
The inclusion K->L itself is integral; the obstruction concerns the retraction.

## The actual signed projector diagram

This is a second actual receiver, distinct from the fixed-rank-five diagram.
In the original25 divisor basis the geometry producer has Theta=e0 and
Rosati Gram Go. The Abel curve C has functional c=Go.row(0) and degree5;
f=1+zeta has ff-dagger=2Theta+D(0,1), so f_*C has functional
b=2c+Go.row(1) and degree9. The genuine signed curves 2C-f_*C and
-7C+4f_*C both have Theta-degree1. Transport their functionals and Theta to
the enlarged norm-divisor basis L by ell_new=ell_old L^t and
theta_new=(e0 L^-1)^t. Their membership in the full norm-curve lattice is
checked integrally, not inferred from equal degrees.

For P=theta ell1, Q=theta ell2 one has P^2=P, Q^2=Q, PQ=Q, QP=P. Their
common image is the polarization line. Delta=Q-P has square zero, and the
integral unimodular U=I-Delta satisfies U P U^-1=Q. These are the correct
common-image identities, not the reversed common-kernel identities.

Both exact metric-adjoint defects P^tG-GP and Q^tG-GQ are nonzero. For each
retained functional ell the minimum-energy right inverse is
S=G^-1ell^t/(ell G^-1ell^t), while the signed section is theta. Its energy is5;
the minima are respectively1/9 and1/141. The positive excesses are44/9 and
704/141. These two minimizations use different retained quotient maps; the
smaller second number is not a preferred choice across a common receiver.

The conjugation cocycle c_g=F^gPF^-g-P is nonzero, obeys its literal cocycle
identity, and the orbit average is theta c/5, of denominator5 on the enlarged
norm lattice. The same average results for Q. These formulas concern action
on the divisor lattice. The actual signed correspondences are defined over
F243; a Galois-invariant rational lattice action is not an integral descended
Chow correspondence. The original signed-cycle compositions and their
coefficient guards remain necessary inputs to any geometric assertion.

Evidence: `signed-projector-metric-v1.json` pins both actual geometry producers,
every matrix, integral norm-curve coordinates, metric energies and Galois orbit.

## The literal coefficient chain complex

Use C1=L --(F-I)--> C0=L. The exact Smith form has twenty units and five zeros.
It therefore has free integral H0 and H1 of rank5, and the script constructs
a full integral nonequivariant contraction onto these groups in degrees0,1.
This is a two-term coefficient complex, not the full periodic C5 resolution.

Let q0 be the constructed quotient map to H0. The map from fixed vectors to
coinvariants, q0 K, has Smith invariants (5,5,5,5,5). Consequently no integral
F-equivariant section of q0 exists: its image would consist of fixed vectors,
whose periods occupy a proper sublattice of index5^5. This obstruction survives
although the ordinary integral homology has no torsion.

Apply the new optimizer to the 50-dimensional complex, ten-dimensional
homology receiver and block metric diag(G,G). In degree1 the chain condition
forces the unique fixed inclusion i1. In degree0 every vector is closed; the
minimum section is G^-1 q0^t(q0G^-1q0^t)^-1. It is fixed by F, since F preserves
G and the quotient, and has least denominator5. The resulting full section is
equivariant over Q with exact energy1017120/11. The retained repair is already
optimal in this particular complex; the cube strict-improvement example must
not be transferred here. The code checks both statements separately.

This connects the actual compiler lattice to retained-choice and integral
chain receivers. It neither proves full Neron-Severi saturation nor constructs
a descended integral algebraic cycle. Norm-lattice enlargement at3 and the
order-five obstruction remain distinct arithmetic questions.

## Successor obligations

Investigate an optimal-composition correction retaining exact energy defects;
seek an actual recorder/generator adapter for the cube rather than identifying
cells with states; test further genuine CM11 cycle producers against the fixed
degree-five lattice and possible3-saturation; and identify what additional
geometric datum realizes or kills the retained-choice class. Keep the broader
Work2, object, fold and geometric-compiler parents open until their original
completion tests are met.
