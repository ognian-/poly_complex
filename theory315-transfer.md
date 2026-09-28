# Theory315 — supplied filtered same-object path/cone transfer

Baseline `6ad629b9e1cdc4e23a3ef273299922ff79f950f2`. This post-blind lane
retains the corrected Theory314 source convention and works on a new explicit
commutative receiver, never on the noncommutative S,T Hom pair.
`automatic_promotions = 0`. Source provenance is in `theory315-corpus-hom.md`.

## 1. One coefficient object, two actual cochain realizations

Fix the **same** graded commutative rational algebra

    A_Q=Q[x]/(x^3), |x|=2, d_A=0;
    A_C=A_Q tensor_Q C, with the literal scalar-extension comparison.

Give x^j weight 2j and Hodge index j:

    W_m A=span{x^j:2j<=m},   F^p A_C=span{x^j:j>=p}.

These finite exhaustive separated filtrations are multiplicative. Work with
P=A tensor Q[t,dt], dt^2=0, d(t)=dt, and
C=A tensor C(I), whose interval basis is e0,e1 in degree0 and u in degree1,
d(e0)=-u, d(e1)=u. On both objects both filtrations act on the **same
coefficient** x^j, not on polynomial degree or interval cochain degree.
All rational maps below extend to C and commute with the literal coefficient
comparison. Degrees of x^j are even, so moving them through interval factors
has no extra sign. There is no equality-of-dimensions or unnamed-isomorphism
substitution for the coefficient identification.

The computational service accepts a bounded truncated even coefficient
algebra and complete supplied W/F weight lists. It checks every nonzero
coefficient product for W_out<=W_left+W_right and
F_out>=F_left+F_right. It rejects mismatched path/cone coefficient IDs,
including a merely asserted different-isomorphic algebra. The present
mathematical pilot is the nine-dimensional cone for x^3=0.

## 2. A family of supplied admissible contractions, not assumed splittings

Supply any rational polynomial phi with phi(0)=0, phi(1)=1. No monotonicity,
polynomial invertibility or geometric coordinate interpretation is required.
Define coefficientwise

    i_phi(e0)=1-phi, i_phi(e1)=phi, i_phi(u)=phi' dt;
    p(f)=(f(0),f(1)), p(g dt)=integral_0^1 g;
    h_phi(f)=0,
    h_phi(g dt)=integral_0^t g - phi(t) integral_0^1 g.           (1)

All maps preserve W and F because they retain x^j exactly. They satisfy

    p i_phi=id,  d h_phi+h_phi d=id-i_phi p,
    h_phi^2=p h_phi=h_phi i_phi=0.                              (2)

**Proof on the full polynomial algebra.** For a zero-form f,
h_phi(df)=f(t)-f(0)-phi(t)(f(1)-f(0))=f-i_phi p(f).
For a one-form g dt, differentiation gives
d h_phi(gdt)=(g-phi' integral g)dt=gdt-i_phi p(gdt).
The primitive in (1) vanishes at both endpoints. Applying h twice therefore
vanishes by degree, and p h=0. Finally integral phi'=1 and h(phi'dt)=0;
these prove p i=id and h i=0. Tensoring these exact identities with A changes
neither signs nor filtrations. These are all-polynomial proofs, not deductions
from a polynomial-degree cutoff.

In particular (2) descends to every associated graded for W, F and their
iterates. The comparison is a filtered homotopy equivalence on the supplied
objects; it is stronger than a bare unfiltered quasi-isomorphism. It does
not assert the existence of such a contraction for an arbitrary filtered
complex. Denominators from integration prevent an integral version without
new hypotheses; p(t dt)=1/2 is already a hostile.

## 3. Actual filtered C-infinity structure and inclusion

Use the native shifted convention |sz|=|z|-1, b1=-d. For each input word,
let I_1=i_phi and recursively form

    V_n=sum_(r+s=n) (-1)^|I_r(inputs_left)| I_r(inputs_left) I_s(inputs_right),
    I_n=h_phi V_n,    b_n=p V_n, n>=2.                         (3)

Here the displayed degree is the ordinary degree of that actual homogeneous
lift; negative-degree lifts are zero. These are the planar binary transfer
trees with h at every internal edge and p at the root. They retain every
tree, including non-left-associated ones. Applying d to a tree, using (2),
and pairing its internal-edge contractions gives B^2=0 and
B_P I=I B_C; the ip contributions are precisely the composed b-terms.
The coefficient of a tree is rational, not an integral structure constant.
Commutativity of P makes the tree sum vanish on shifted shuffle products,
so the result is C-infinity, not only A-infinity. This is the commutative
homotopy-transfer mechanism in the pinned source; all native sign conversions
remain those reconstructed in Theory314.

Every tree uses maps preserving W,F and a multiplicative product, hence
b_n and I_n preserve the tensor filtrations for every n. For monomial
coefficient inputs there is the more explicit factorization

    b_n(x^j1 c1,...,x^jn cn)=x^(sum j) b_n^interval(c1,...,cn),

with zero output if sum j>=3. The same factorization holds for I_n. No hidden
odd coefficient crossing occurs. For example

    b3(x e0,x u,u)=x^2 u/12 in W4 intersect F2.

Thus the filtered output is genuinely nonzero away from the scalar coefficient
sector. The native service constructs both the transferred operations and the
polynomial path inclusion I_n, and checks their full equations, not just ranks.

## 4. Varying the contraction has a same-object comparison

Define the path cdga map q_phi by t↦phi(t), dt↦phi'(t)dt, and identity on A.
It is an endomorphism of the **same** filtered commutative P, not a map between
unidentified carriers. Polynomial substitution and the fundamental theorem
give, without an analytic change-of-variable assumption,

    i_phi=q_phi i_t,   p q_phi=p,
    h_phi q_phi=q_phi h_t.                                    (4)

For a one-form g(t)dt, if G'=g then integral g(phi)phi'=G(1)-G(0), and
the primitive from0 to t is G(phi(t))-G(0); these identities prove (4).
For zero-forms (4) is immediate. The map commutes with d and multiplication.
It induces the identity on H(P)=A and on each W/F associated-graded copy,
so it is a filtered quasi-isomorphism, although phi=t^2 is not a polynomial
automorphism. No inverse coordinate map is invented.

Induction on the actual trees in (3), using (4) and multiplicativity, yields

    I_n^phi=q_phi I_n^t,     b_n^phi=b_n^t                       (5)

at every finite arity. Thus the identity map on C is a strict comparison
between the two transferred C-infinity structures, and the displayed path
square commutes at **every Taylor component**, not only f1. This equality is
a proved feature of this admissible reparametrization family, not generic
independence of arbitrary filtered contractions.

## 5. Checks, source boundary, and residual

Pilots phi=t, t^2, 2t-t^2 each verify 18 full-polynomial monomial contraction
controls and54 naturality equations through polynomial degree8; 363 complete
scalar operation/pullback and363 path-inclusion equations through arity5;
363 scalar coderivation equations and1278 shifted shuffle equations for
both the operations and the path inclusion;
66429 native nine-basis filtration/grading checks through arity5; and819
full native coderivation equations through arity3. Higher native equations
follow from the proved coefficient factorization and the complete scalar
identities; those scalar identities are checked separately. Tests also use
3t-2t^2 and t^3, malformed endpoints, nonmultiplicative filtrations, coefficient
identity mismatch, wrong homotopy sign, Boolean/float coefficients, and
inadmissible basis indices.

The path model is not asserted to be the complete Deligne–Beilinson complex
of a supplied variety or its absolute-Hodge diagram. No cycle-class or
geometric period map was supplied. The rational/complex coefficient square
and filtered contraction are actual, but this does not grant a native
categorical-Kähler or broad Hodge benchmark discharge. In particular the
14D noncommutative S,T pair is still outside this commutative receiver.
