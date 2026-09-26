# Theory279 — independent Hodge, boundary, and source review

ADVISORY skeptical reconstruction; main admission is separate.
Campaign baseline `bc224f56132d652ea8eb3d18b9de4e9fd31a8e06`;
review checkout `46ac89a924c036527565446546b2fb251f6aef18`.
`automatic_promotions=0`. The Hodge/corpus author packets and the source mirror
were not modified. Reviewed hashes and exact source passages are in the JSON.

## Verdict and scope

Accept the scoped claims with the two explicit clarifications below: the
scheme-theoretic normal cone has a receiver-local complete-intersection
justification, and the compact-support trace identity uses a Tate-twisted
cycle class (equivalently, a curried untwisted pairing). Neither changes a
cycle, coefficient, receiver, or claimed trace value. No blocking mathematical
defect was found. No period, Chow value, full support kernel, projective
endpoint, second-block transport, or standing hard obligation is discharged.

The inherited actual normalization/proper graph from Theory277 and actual
global/local MHS bridge from Theory278 are necessary inputs, not regenerated
as an unrelated audit. I inspected those arguments and the predecessor's
independent review; this review does not claim a new execution of MHM functors.

## 1. Exhaustion of the stated symmetry class

Here coordinate-monomial means an invertible scalar rescaling followed by a
coordinate permutation, not arbitrary nonlinear monomial/Laurent maps.
The constant coefficient fixes the scalar multiplier of the defining
polynomial to one. Its degree-two monomial fixes a; its only mixed monomial
forces preservation of the unordered pair {b,d}; the remaining permutation
freedom is the independent swap of {q,h}. Exhausting all 120 permutations of
the exponent support gives exactly these four. The pure eighth powers force
eighth-root scalars, the a-square forces a sign, and the mixed coefficient
forces B+D even. This yields 4096 diagonal and 16384 full maps.

For the same reduced K_s, q^2 h^2=s k b d forces
2(Q+H)-B-D=0 modulo 8. The generically nonzero second residual forces no
a-flip when b,d are unswapped, and exactly an a-flip when they are swapped.
This gives 512 and 512 maps, respectively. A q/h swap, with or without b/d
interchange, fails the third residual at the actual normalization witness
u=1,v=2: its value is -79650. Allowed phases and b/d interchange do not change
that residual. Hence the complete stabilizer within this precisely bounded
class has order 1024. This does not classify arbitrary automorphisms of X.

The finite-character calculation can be reconstructed without an exhaustive
search. The four displayed types of diagonal stabilizer elements give
j=-2r=-2s, k=j, l=-j modulo 8. Since 1<=r,s<=3, these give exactly
(2,2;3,3;6), (4,4;2,2;4), and (6,6;1,1;2).
Conversely their exponent is r[B+D-2(Q+H)], hence vanishes on the whole G.
The b/d exchange sign is -1 on each line and the a-flip is -1; kappa adds
no new restriction. The independent companion also tests all 882 characters
against every element of G, using no author implementation.

## 2. Hodge types, the rational idempotent, and signs

For an independent check of the f factor use its isolated weighted-Jacobian
spectral sum sigma=1/2+(j+k)/8. Its Hodge degree is floor(3-sigma), with
weight 3 at integral sigma and weight 2 otherwise. Thus the two outer
f modes have types (2,1) and (1,2), respectively, and trivial full f
monodromy; the middle f mode has type (1,1), weight 2, monodromy -1.
The actual quartic factors have types (0,1), (1,1), (1,0), respectively.

The exact Saito twists give total types (2,2), (3,3), (2,2) and weights
4,6,4. In particular the middle pair has alpha=beta=-1/2: its Hodge
degree increases by one and its weight by two. Ordinary tensor filtration
would produce a false weight-four algebraic candidate. The source's beta
comparison is nonzero on these finite semisimple modes and cannot be omitted
from any future numerical de Rham comparison.

Every algebraic automorphism induces a rational MHS morphism even when its
coordinate coefficients are not rational numbers. Therefore E_G is rational.
There is also a representation-independent idempotence check:
tau_q^2:q->-q belongs to G, so tau_q^2 E_G=E_G; tau_q commutes with G.
It follows that ((1-tau_q^*)/2)E_G really is an idempotent, despite tau_q
having order four on the ambient variety. Its H4 image A consists of the
two outer conjugate lines and has dimension two over Q, weight 4/type (2,2).

A codimension-two algebraic cycle gives a morphism Q(-2)->H4(X,Q).
G-invariance and strictness exclude the middle weight-six line. Thus
cl(K_+) lies in A. Proper pushforward by tau_q corresponds to inverse
pullback; the inverse still has eigenvalue -1 on A. Consequently
cl(K_-)=-cl(K_+) and, using the inherited actual coefficient,
cl(j_*c)=-cl(K_+). This is not a rational equivalence in CH_2(X)_Q.

## 3. Native branches and a scheme-theoretic cone supplement

On T° the relation a^2+1=q^8 makes a+i and a-i units. The monic
normalization equations give u^8=(a+i)^2/4 and
v=q^2/(s k u). The polynomial has eight distinct roots, with discriminant
-1024(a+i)^14. Its forced fourth-power relations give
u^4=epsilon(a+i)/2 and v^4=-epsilon(a-i)/2; they imply all the actual
normalization equations. There are not sixteen independent sign choices.
The cover of T° is finite etale of degree eight; global connectedness of
that cover is neither necessary nor asserted.

Since q!=0, the ambient equation solves analytically for q, leaving a,b,d,h
as local coordinates. The simple roots on each normalization sheet lift
with coordinates a,h and first normal derivative (u_0,v_0,1). In particular
each branch is smooth and transverse to h=0, and the eight tangent lines
are distinct. The singular points of N_s at u=v=q=0,h^8=1 do not meet this
stratum.

Distinct tangent lines alone would not justify excluding embedded structure
at a tangent-cone vertex for an arbitrary space curve. Here the following
additional actual equation supplies that justification. Put

    F2 = q^2 h^2 - s k b d,
    F4 = a(b^4+d^4) + i(h^8-1)(b^4-d^4).

Both vanish on K_s: substitute b=hu,d=hv,
a=i(v^8-u^8), h^8-1=(u^4+v^4)^2 to check F4 identically.
Their initial forms for the ideal (b,d,h) along T° are

    q^2 h^2 - s k b d,
    (a-i)b^4 + (a+i)d^4.

They form a regular sequence of degrees 2 and 4 in the normal polynomial
ring over T°. The first is a nondegenerate conic. Their projective
intersection contains no point with h=0, since a±i and q are units.
In the h=1 chart, eliminate v=q^2/(s k u); the second equation becomes

    (a-i)u^8 - (a+i)(a^2+1)/4
      = (a-i)[u^8-(a+i)^2/4] = 0.

Thus the projective intersection is exactly the eight reduced etale
directions already constructed. Its affine cone is reduced: it is a
one-dimensional complete intersection over each base point, hence has no
embedded vertex, and is generically reduced on every line. The relative
statement follows as well from the etale splitting over T° and the same
regular-sequence argument.

The initial regular sequence computes the associated graded of the local
complete intersection (F2,F4). It has transverse multiplicity 2*4=8, and
the eight actual smooth branches of K_s account for all of it, each with
multiplicity one. Consequently (F2,F4) is the local reduced ideal of K_s
along T°, and this is its scheme-theoretic normal cone. This supplement
rules out the possible hidden apex defect without altering the frozen
author packet or asserting anything at q=0.

## 4. What the exceptional detector does and does not see

The normal frame b,d,h trivializes N_(T°/X), so E=T° times P2.
The strict transform meets E along the actual degree-eight etale
multisection Z_s, since the pullback of (b,d,h) on every sheet is (h).
The preceding complete-intersection calculation also excludes an unseen
exceptional multiplicity or component.

T° is a connected smooth affine curve: a^2=q^8-1 is irreducible and smooth,
and deleting q=0 preserves connectedness. Its ordinary cohomology is zero
above degree one. Kunneth therefore gives H4(E,Q)=Q(-2), generated by xi^2.
Restriction to any P2 fibre detects that generator, and each multisection
meets the fibre at eight reduced points with complex orientation. Thus
cl_E(Z_s)=8xi^2 for both signs, and their difference is zero in this
ordinary cohomology group. No compact-support class, Chow equality, or
ambient vanishing follows. Neither q=0 nor projective infinity is erased.

## 5. Proper compact-support trace, with its Tate typing explicit

Poincare duality for smooth X gives the perfect pairing
H4(X,Q) times H_c4(X,Q)->Q(-4). Adjoint idempotents restrict this to a
perfect pairing between A and im(E_A^c), so the latter has dimension two.
Finite nu_+ is proper; its pullback therefore preserves compact supports.
The integral complex surface N_+ has its canonical top trace
H_c4(N_+,Q)->Q(-2). Its eight isolated singularities cause no top-degree
ambiguity: restriction to the smooth locus gives the same fundamental
orientation trace by the compact-support localization sequence.

For precision, the displayed trace equality uses
cl(K_+) in H4(X,Q(2)), with the resulting pairing target Q(-2).
Equivalently, curry the untwisted pairing by the cycle morphism
Q(-2)->H4(X,Q); Hom(Q(-2),Q(-4))=Q(-2).
One must not literally identify the two different Tate targets. With this
typing, proper cycle-class functoriality gives exactly

    <cl(j_*c),eta> = -Tr_N(nu_+^*eta).

Nondegeneracy on the adjoint images and cl(j_*c) in A prove the stated
if-and-only-if on the two-dimensional source. The graph r:Gamma->N_+
is proper, dominant, and generically degree four, so r_*[Gamma]=4[N_+]
in Borel--Moore homology as in Chow. Integration against a compactly
supported pullback consequently gives the same degree factor. For
eta in im(E_A^c), the inverse/adjoint tau_q action is -1, and hence
Tr_Gamma(P_-^*eta)=-4t_K(eta). The inherited -1/8 coefficient is exactly
-(4-(-4))/8=-1. Gamma need not be proper over C; compact supports and
properness over the actual affine target are the required hypotheses.

The function t_K has not been evaluated. A nonzero value would prove this
actual affine Chow class nonzero. Two zero coordinates would prove only
homological triviality, not rational equivalence or the entire kernel.

## 6. Independent exact-source checks and validation boundary

I read the pinned Saito TeX at lines 1-150, 620-715, 1308-1495,
1550-1605. Theorems 2.5 and 5.3 impose the stated nonzero-value
vanishing-cycle support guard, not isolatedness of g. Equations (5.1)-(5.3)
give exactly the middle-line shift and beta comparison described above.
This source computes neither nu_*[N] nor the present compact-support trace.

I read Asakura--Matsubara-Heo lines 79-255. The quoted introductory theorem
does require an ordinary homogeneous projective family smooth over the
punctured disc and a valuation vector off the secondary-fan skeleton. It
states arithmetic containment, distinguishing that result from its later
computation theorem. The proposed weighted compactification has the four
displayed singular points in the smooth d!=0 ambient chart, as all partial
derivatives vanish there. No qualifying degeneration, fan test, rational
period basis, or same-cycle map has been supplied; the rejected shortcut is
correctly rejected rather than replaced by an asserted impossibility theorem.

I read Kloosterman lines 79-150. The stated smooth ordinary-projective
complete-intersection hypotheses and the exact Koszul regular-sequence
guard are present. They imply the guarded Hilbert numerator
(1-t^(m-1))^n, not a formula for the nonisolated squared g: both its
derivatives share b^4-d^4. The residual sign statement concerns primitive
cohomology, not Chow equality. No historical theorem is applied to affine K.

The independent companion imports no author/repository mathematical code.
It checks all 120 coordinate permutations, all eighth-root diagonal phases,
882 characters, the alternative f spectral calculation, the native F4
identity, exceptional elimination/discriminant, the hostile q/h witness,
and the rational coefficient. It passes, as do the author's four tests.
The first companion invocations exposed only an absolute-path requirement
of glibc-local-run and a symbolic expression-normalization issue; both were
corrected before the final passing run. No failed mathematics was hidden.
The code does not execute normal-cone geometry, properness, MHS functors,
cycle traces, or Chow groups; those remain the arguments above.

All mirror hashes agree with the frozen packet. Source downloads and mirror
writes are zero. Main alone decides admission; the trace, affine Chow value,
full support kernel, excluded strata, projective endpoint, second block,
and all fifteen standing hard obligations remain open.
