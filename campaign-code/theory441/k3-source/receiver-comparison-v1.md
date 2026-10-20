# Actual cyclic-three receiver and the HNS model

This is an advisory derivation at baseline
`2246097296b07748421a7ec2ed75a1cb97920a8e`. The receiver is the actual
`Aminus=(E_a × Eminus)/<(P_a,Qminus)>` from Theory440, with the specified
nonzero order-three points. Over C it is the manuscript's `A_a`.
No authoritative atlas record is changed.

## 1. The actual polarization

Write `q:B=E_a×Eminus→A` and let `F,G⊂A` be the images of the two
factors. The cyclic kernel meets each factor trivially, so each image is
isomorphic to its factor. The inverse image of F consists of three
translates of the first factor, and the inverse image of G consists of
three translates of the second factor. Hence

    q*F = 3F_B,    q*G = 3G_B,
    F² = G² = 0,  F.G = 3.

The equality `3(F.G)=(q*F).(q*G)=9` uses the actual degree-three quotient.
Thus `L=O_A(F+G)` is ample: its pullback is the ample product bundle
`O_B(3F_B+3G_B)`, and ampleness descends under a finite surjective map.
It has `L²=6`, so its elementary divisors have product three and its
polarization type is `(1,3)`. This construction works at smooth isogenous
parameters as well; only the following full NS identification is generic.

Choose product homology bases with `P=e1/3,Q=f1/3`, and put
`g=(e1+f1)/3`. The quotient has basis `(g,e2,f1,f2)`.
The pullback of L is three times the principal product polarization.
Its alternating form in this quotient basis is

    E_L = [[ 0, 1, 0, 1],
           [-1, 0, 0, 0],
           [ 0, 0, 0, 3],
           [-1, 0,-3, 0]].

The integral basis `(g,f1,e2,f2-e2)` puts this form into the block
form `[[0,D],[-D,0]]`, with `D=diag(1,3)`. This is an exact elementary
divisor calculation on the actual quotient, rather than an inference
from the K3 discriminant.

If `Hom(E_a,Eminus)=0`, the rational algebraic part of `H_2(A,Q)` is
the span of the two pure wedges. For rational x,y,

    x(e1∧e2)+y(f1∧f2)
      = 3x(g∧e2)+x(e2∧f1)+y(f1∧f2).

This element is integral precisely when x,y are integers. Thus the
classes F,G generate the saturated algebraic lattice and `NS(A)=U(3)`.
In particular every square is divisible by six and every intersection
is divisible by three.

The nonisogenous receiver consequently has no genus-two curve class,
whose square would be two, and no elliptic pair of intersection one.
It cannot be principally polarized or a product abelian surface. It
also cannot be the principally polarizable bielliptic receiver in HNS
Theorem3.4 and Corollary3.5. These are the receiver-local reasons that
exclude the exceptional cases III, IV, V listed on p.8 of HNS.

Therefore the HNS anti-invariant `(2,6)` theta map gives a smooth
Heisenberg-invariant quartic model of **this** `Km(A)` on the
nonisogenous locus after choosing a level-two marking. The source
route applies to the actual model class, not merely to another abelian
surface with numerically matching invariants. It does not give the
quartic coefficients as rational functions of a in this packet.

## 2. A marked period adapter

Uniformize the two actual elliptic factors with periods `(1,t)` and
`(1,s)`, choosing their symplectic markings so the specified cyclic
subgroups are represented by `1/3`. The parameters t,s lie in the
upper half plane. They are symbols for the periods of these marked
curves, not arbitrary numerical replacements for the given equations.

In the polarized symplectic basis above, the real and complex period
blocks before coordinate normalization are

    R = [[1/3,0],[1/3,1]],
    C = [[t,-t],[0,s]].

Multiplication by `D R^-1` gives the real block D and the symmetric
complex block

    tau = D R^-1 C = [[3t,-3t],[-3t,3(t+s)]].

Its imaginary part is positive definite: its leading principal minor
is `3 Im(t)>0`, and its determinant is
`9 Im(t) Im(s)>0`. Scaling coordinates by two puts the lattice exactly
in the HNS convention `(2 tau, 2D)`. The coordinate transformation is

    z_HNS = (6 z_E, 6(z_0-z_E)).

The associated theta period matrix of HNS §1 is therefore

    tau' = [[3t/2,-t/2],[-t/2,(t+s)/6]].

Set the source's origin shift omega to zero, as permitted by its
Remark1.3(ii), so that its inversion is the actual `z↦-z`.
The four anti-invariant theta combinations in that source then give
an analytic projective model of this quotient Kummer. In particular,
the two-parameter cyclic quotient family maps into the explicit
period locus `tau11+tau12=0`; fixing the marked j=0 second factor
restricts it to the manuscript's one-parameter family.

This supplies an analytic model adapter. Evaluating marked periods,
eliminating theta constants to obtain algebraic quartic coefficients,
identifying a level-two field, and finding the birational map from the
sextic or Y remain separate tasks.

## 3. Exact execution and hostile controls

`polarization_theta_adapter_v1.py` checks the marked flex, nonsingularity,
quotient index, alternating form, integral basis change and polarization
type for the actual rational parameters `a=2,7/4,1/3`. The CM parameter
is accepted only for the polarization calculation; the code does not
classify its NS or assert the nonisogenous smooth-quartic inference.

The source supplies twelve theta sections with labels
`(alpha,beta)∈Z/2×Z/6`. Inversion fixes four labels and interchanges the
other eight in pairs, giving dimensions eight and four. The checker
constructs the four odd combinations `g_0,...,g_3` from HNS §1 and
verifies all four two-torsion generators as exact signed permutations.
This finite representation calculation verifies the source-to-receiver
basis conventions; it does not numerically approximate theta series.

The negative controls reject singular `a=0,±1`, a non-three quotient,
a kernel with zero projection onto the second factor, and a boolean
parameter. The sign change `Q↦-Q` is accepted using the actual
`id×[-1]` isomorphism. A quotient supported on only one factor would
instead be a product; it cannot inherit the `F.G=3` proof.

The receipt is a separately callable finite checker. It is not a
native composition port, a proof of a full coordinate comparison, or
a novelty certificate. `automatic_promotions=0`.

## 4. Skeptical comparison with the inherited carrier theorem

The polarization argument independently reconstructs the generic
`NS(A)=U(3)` on the specified kernel. It reveals no contradiction with
the inherited carrier claim. It also supports the manuscript's
warning against replacing A by the Jacobian of the auxiliary genus-two
curve: A has no principal polarization on the nonisogenous locus.

The source's model-class theorem does not prove `Y≅Km(A)` for the
particular Y equation. That claim still requires the inherited actual
correspondence, its integral index-three extension, and the precise
Hodge identification. Nor does a common complex quartic class repair
the arithmetic point-count obstruction. The existing receiver theorem
and its arithmetic boundary must retain their own evidence.

The fresh source review did not reprove every dependency in Theory439.
Its monodromy argument, integral half-pairing, specialization across
rank jumps, and use of high-Picard Torelli remain independently
auditable dependencies. In particular the generic NS calculation
above must not be applied at the CM specialization.
