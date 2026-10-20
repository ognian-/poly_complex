# Independent review of the complete K3 manuscript

Review target: `campaign-code/theory441/k3/manuscript-v1.md`, SHA256
`4bc1d773a1d2267cc48a8428ef34e884361482db7a9d5f53f5c2abf2a07dce8b`.
The reviewer did not author this manuscript or its mathematical source packet.
Earlier campaign PASS receipts were not treated as proofs.

**Verdict:** The mathematical arguments support Theorems 1–3 at their stated
receiver and field boundaries. Two short exposition repairs are required for
a self-contained integral comparison; the promised arithmetic supplement and
source comparison must accompany the final package. There is no identified
mathematical counterexample or unresolved fatal proof gap. This is an internal
mathematical review, not external peer review, priority certification or user
acceptance.

## Required repairs and package completion

1. In §2, the displayed `p_+` is the quotient by `kappa`, while `p_-` is the
   quotient by the product of `kappa` and the hyperelliptic involution. The
   present singular wording can imply that both quotient maps have the same
   invariant eigenspace. State the two involutions explicitly.
2. In §3, explain the passage from integral **homology** (12) to the operator
   `(1/3)q^*` on **cohomology** (13). The result is correct, but its normalization
   is central to the theorem and should not be left to an implicit identification.
   A concrete calculation is supplied below.
3. Attach the promised arithmetic supplement with the local resolution charts,
   and the actual prior-art matrix/source-model comparison. Appendix B currently
   delegates to that supplement, so manuscript-v1 alone is not the complete review
   package. This is a packaging dependency, not a request to solve the remaining
   coordinate-map or divisor-descent problems.
4. `REPRODUCIBILITY.md` should state the actually tested Sage version. The current
   repository launcher uses Sage 10.9, whereas the draft says 10.7. A separately
   tested compatibility claim can be retained if substantiated.

No new coordinate isomorphism, new CM classification or solution of the retained
arithmetic descent problem is needed for these three theorem statements.

## The curve, trace and rank argument

The genus-two equation is smooth when `a(a²−1)` is nonzero: the two roots in
`z³` are distinct and nonzero. The two quotient formulas and the pointed
change of coordinates to `E_a` agree with the equations. The actual degree-six
map is invariant under the displayed order-three and order-two automorphisms,
and its stated generic inverse ambiguity gives the degree.

The new degree-three elliptic isogeny argument is valid. Let `P_±=p_±^*p_±*`
on `H¹(C)`. The complementary involution eigenspaces give `P_++P_-=2`.
The dihedral relation makes both `p_+* tau^{±1} p_+^*` equal to `−1`.
For `alpha=p_-* tau p_+^*`, adjunction consequently gives

    alpha^dagger alpha
      = p_+* tau^(-1) (2-P_+) tau p_+^*
      = 4-1 = 3.

Since these are actual homomorphisms between elliptic Jacobians and adjoints
use their principal polarizations, this means degree three. A finite dihedral
matrix check only verifies this arithmetic; it is not a substitute for the
geometric homomorphism interpretation.

The two quotient elliptics therefore supply the full rational `H¹(C)`, and
nonisogeny of `E_a` with `E_0` eliminates mixed rational `(1,1)` classes.
The order-three invariant tensor subspace has rank four. Resolution contributes
algebraic divisor classes. This justifies the rank-four transcendental claim
without importing the prior campaign's lattice conclusion.

The actual quotient trace calculation gives `Psi^dagger Psi=6`, with the
hyperelliptic/elliptic double sign acting positively on the mixed tensor.
The integral graph maps preserve the transcendental part by adjunction to
algebraic divisors. Together with Appendix A this gives index three, rather
than merely a rational comparison with the correct determinant.

## Appendix A: integral lattice reconstruction

The four coefficient orders of `Y` are `3,3,2,4`; the resulting minimal fibre
configuration is `I0*, I0*, IV, IV*`. On the nonisogenous locus the rank argument
and Shioda–Tate leave no free Mordell–Weil part. For a nonzero prime-order
torsion section, the relevant component corrections sum to at most two, whereas
the height identity requires at least four. Thus the trivial lattice is already
`NS(Y)` and has determinant 144.

The auxiliary surface `Q` and its displayed involution were checked directly:
its rational invariants satisfy (8), and the signs in the transformation leave
`dr wedge dx_Q / y_Q` invariant. A finite symplectic K3 involution is the identity
on the transcendental lattice: its nontrivial eigenspace is rational of type
`(1,1)` and therefore algebraic. Graph pushforward has pairing multiplier two.

The four fibres of `Q` have root lattice `E6²+A2²`. Their component corrections
have maximum total four. Every nonzero torsion section must therefore be
nonidentity at every fibre; specialization to any one component group is
injective. The displayed order-three point proves that the torsion is exactly
`Z/3`, including exclusion of larger three-power torsion.

The discriminant isotropic subgroup generated by `(1,1,1,1)` has order three.
An independent exact calculation checks that the two displayed representatives
generate its orthogonal quotient, have zero quadratic values modulo two and
mutual pairing `1/3` modulo integers. The quotient has order nine and is the
hyperbolic discriminant form of `U(3)`. Its negative is isometric to itself.
The transcendental signature is `(2,2)`, and Morrison Theorem 2.2 applies:
rank four and discriminant length two satisfy its inequality. The theorem was
visually checked in the original scan, page 110, rather than inferred from a
secondary citation. Thus `T(Q)=U+U(3)`. The degree-two graph pushforward lands
integrally in `T(Y)`, and both scaled source and target have determinant 144,
so the inclusion has index one.

## The index-three extension and cohomological normalization

Dividing the transported pairing by two is legitimate because Appendix A
establishes `T(Y)=U(2)+U(6)`. The quotient line must be invariant under the
elliptic order-three automorphism. Modulo three that automorphism is nonidentity
unipotent with fixed torsion line generated by `Q`, giving four candidate
first-factor lines.

The monodromy selection retains the actual cube-root cover. At each point
above `a=0`, that cover is unramified, and the depressed cubic's nonleading
coefficients have valuation two. Its unique Newton slope forces roots to have
valuation `2/3`, impossible in the function field at that place. Consequently
the cubic is irreducible over `C(a,k)`. Its three nonzero torsion-subgroup
coordinates are permuted transitively; the section `P` is the only invariant
line. This excludes the other three extensions, not only a wrong discriminant.

Here is the promised cohomology bridge. Let `alpha1,alpha2,beta1,beta2` be the
cohomology basis dual to the product homology basis. In the quotient homology
basis `(g,e2,f1,f2)`, with `g=(e1+f1)/3`, pullback on integral first cohomology
has columns

    q* H¹(A): 3alpha1, alpha2, beta1-alpha1, beta2.

Taking exterior squares and requiring the two pure elliptic coefficients to
vanish gives precisely

    q*T(A) = <3alpha1 beta1, 3alpha1 beta2,
              3alpha2 beta1, alpha2 beta2>.

This has index 27 in the product mixed lattice. Dividing by three gives
`W + Z(alpha2 beta2)/3`; principal polarization/Poincare duality sends the
homology line `e1 tensor f1` to this cohomology line, up to an irrelevant sign.
Its pairing is three times the product pairing and has Gram

    [[0,0,0,-1], [0,0,3,0], [0,3,0,0], [-1,0,0,0]].

Thus the precise operator `(1/3)Psi q*` is integral and has multiplier two.
The independent script reconstructs the exterior-square kernel, its index and
this Gram matrix. A matching abstract Gram alone would not have established
this operator's integrality.

The homological calculation of the pure sublattice likewise proves the generic
`NS(A)=U(3)` is saturated. It correctly excludes a principal polarization in
this nonisogenous case; that exclusion is not extrapolated to rank jumps.

The Kummer scaling and Huybrechts Corollary 14.3.10 apply to the resulting
integral Hodge isometry. The cited corollary was checked in the author's text:
it applies at equal Picard ranks at least twelve and produces the needed
geometric isomorphism, up to an irrelevant sign on cohomology. The CM extension
uses the flat rank-four orthogonal systems of persistent divisors; it does not
apply a generic determinant to a special transcendental lattice. Extra rational
`(1,1)` directions are removed by their integral orthogonal complements. This
is the correct specialization argument.

## Quotient field and arithmetic obstruction

The pointed Tate changes send the specified three-torsion points to `(0,0)`.
The translation formula cyclically permutes the three rational functions, and
inversion gives the required transposition. Their elementary symmetric
functions establish a degree-six `S3` quotient on each elliptic curve.
The two independent base variables make the product cover regular with group
`S3 x S3`. The six pairing values have stabilizer exactly diagonal `S3`:
a hypothetical equality would contradict the unique linear relation in the
standard two-dimensional representation. Therefore the universal sextic
identity is an irreducible generator equation, not merely a polynomial that
vanishes at a chosen value. Smooth CM parameters cause no failure of this
fixed-field argument.

For the radical-free map, direct substitution gives `d=D²w²`. Differentiation
of the two elliptic quotients gives

    p_+*(dT/Z_+)=(z-1)dz/w,
    p_-*(dT/Z_-)=(z+1)dz/w,

where the stars here denote pullbacks. The new map pulls the two-form back to
`3z dz/w wedge dxi/eta`, so the trace is exactly `3 omega_B`. The scaling by
`lambda=ik` has sixth power `−D²`; it compares `Y` with its stated twist, not
with the full arithmetic Kummer descent datum.

At `a=2,p=5`, both elliptics have six points and two rational two-torsion
points. Their odd-degree isogeny preserves the two-torsion representation.
Rybakov's point formula therefore gives 56. The two `I0*` fibres have one
rational outer-component root and hence 16 points each; the split `IV` and
`IV*` counts are 16 and 36. The two remaining fibres each have six points.
Thus the smooth K3 count is 96.

The detailed Theory440 arithmetic proof was inspected as a necessary input to
the claimed standalone supplement: the `A2`, `D4` and `E6` charts, the successive
`A5,A3,A1` residual singularities, and blowing up complete relative singular
loci give a descent-invariant resolution over `Z_5`. The prime-five unit and
disjointness hypotheses hold. The elliptic/abelian/Kummer constructions also
have good reduction there. These arguments justify using the point counts to
exclude rational-field isomorphisms.

The generic arithmetic conclusion has the necessary stronger argument. The
same constructions give smooth proper families on an open containing `a=2`.
An isomorphism over the generic field identifies the lisse systems on a dense
open; surjectivity of fundamental groups extends that identification to the
original connected normal base. Specializing at `a=2` would identify the
unramified representations and their Frobenius traces, contradicting 56 versus
96. Merely one exceptional specialization would not have sufficed; the paper
does not make that mistake.

## Authority and remaining work

The internal review supports the stated complex isomorphism, exact function
field and arithmetic obstruction. It does not certify novelty, an explicit
birational coordinate comparison, integral Chow coefficients, a complete
arithmetic descent cocycle, or a CM classification. The finite program is
engineering/exact-computation evidence; the Hodge, resolution and source
theorems remain written mathematics.

The next editorial pass should make the two normalization clarifications,
attach the promised supplements and reconcile the precise contribution with
the actual Hulek–Nieto–Sankaran model comparison. This bounded task is sufficient
for a package suitable for specialist feedback; further research campaigns are
not prerequisites to reviewing the narrower proved results.
