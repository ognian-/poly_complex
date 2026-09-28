# Theory 305 — selective exact-source receiver follow-up

Advisory packet, prepared only after `theory305-blind-agent.md/.json` were
frozen and the main agent notified. The earlier blind packet is not modified.
Mirror access was read-only. No download, source rewrite, atlas mutation or
automatic promotion occurred. Source versions, paths and digests are in the
companion JSON. The correct profinite/Kähler source is **2609.31523v1**, not
2609.30626.

This lane reread the necessary source statements and mechanisms in
2609.31604, 2609.30586 and 2609.31523. Deep source results retain source-scoped
authority. The new double-cover construction below is a receiver-local
mathematical reconstruction with explicit standard Jacobian inputs; it is
advisory until main-agent adjudication. It is not an octic/Prym correspondence.

## An actual smooth integral Prym family

Work over C. Let C be the smooth projective completion of

    y² = x⁵ - 1.

It has genus 2 and one point infinity. Let

    B = Spec C[a, (a⁵-1)^(-1)],  L = O_C(infinity).

On C times B, the rational function x-a is a global section s of L²:
x has a pole of order 2 at infinity. Form the relative double cover

    c: X = Spec_(C times B)(O direct-sum L^(-1)) -> C times B,

with multiplication `L^(-2) -> O` induced by s. This is a finite flat degree-2
map; X is projective over B. On the affine chart its equations are

    z² = x-a,  y² = (z²+a)⁵-1.

For a⁵ != 1, s has two distinct simple zeros on C, both above x=a, and no
zero at infinity in its L² trivialization. Thus the double cover is branched
simply at those two points and is smooth. It is connected and integral because
x-a has odd valuation at either branch point and cannot be a square in C(C).
The source curve is therefore a family of smooth, projective, locally planar,
integral curves, and Riemann-Hurwitz gives

    2g(X_a)-2 = 2(2g(C)-2)+2 = 6,  hence g(X_a)=4.

The affine discriminant is exactly

    disc_z((z²+a)⁵-1) = 10^10 (1-a⁵).

This identity was checked by exact SymPy in the audited environment. It also
follows directly from f'=10z(z²+a)^4: a common root of f and f' must have
z=0 and a⁵=1. There are no hidden singularities at infinity. With w=1/z and
v=y/z⁵, the second chart is

    v² = (1+a w²)⁵-w^10.

At w=0, v=+1 or -1, and the derivative in v is nonzero. These two points give
global disjoint sections of X/B.

### Norm kernel, inertia and support guards

For a nontrivial degree-zero line bundle gamma on C, projection formula and
the displayed double-cover algebra give

    H⁰(X_a,c_a*gamma)
      = H⁰(C,gamma) direct-sum H⁰(C,gamma(-infinity)) = 0.

Here `c_a*gamma` denotes pullback, not direct image. The first summand vanishes
because a nontrivial degree-zero line bundle has no section; the second has
negative degree. Consequently pullback `J(C) -> J(X_a)` has trivial kernel:
if the pullback were trivial its H⁰ would be one-dimensional. In characteristic
zero a finite kernel has no hidden nonreduced component; alternatively
`Nm composed with pullback = [2]` makes this kernel finite étale.

The standard duality of pullback and norm on Jacobians identifies the component
group of the norm kernel with the character group of the pullback kernel.
The source states this identification in the proof of
`prop: Prym has correct dual` (lines 1468 onward, citing HP). Therefore

    M = ker(Nm: J(X/B) -> J(C) times B)

is an abelian scheme of relative dimension 2. Smoothness of the norm follows
also from its composition with pullback being [2], whose derivative is
invertible; its connected kernel is proper. In particular, M is smooth over
the smooth quasiprojective base B.

The source group `Gamma = J(C)[2]` has order 16 and acts on M by translations
by the distinct points c*gamma. Translation by a nonzero point has no fixed
point. Hence

    B_1=B,  B_gamma=empty for gamma != 1,
    IM^vee=M^vee=M/Gamma.

The free finite étale quotient M/Gamma is an abelian scheme, so the required
map `IM^vee -> IB=B` is smooth, in particular flat. Translations of a connected
complex abelian variety act trivially on its cohomology. Thus the Gamma action
on every fiber of every `R^i pi_* C` is trivial, and the nontrivial character
parts vanish. Proper smooth pushforward has local-system cohomology throughout
B; its simple perverse summands have full support B, with no proper-support
summands. This verifies the source's support condition for the identity
character; the empty sectors are vacuous and contribute zero correspondences.
Finally `delta(B)=0=codim_B(B)`, and all fibers are smooth, hence at worst
nodal. These checks verify all three clauses of `defn: good fibration`.

### Normalization and Poincaré guards

For this smooth family the normalization is the identity and the node count
is k=0. There are no node sections or branch-label covers to construct. Either
infinity section above supplies the source's extra section. If one uses its
normalization-comparison setup despite being in the smooth case, the
determinant Hodge line is trivial: the coordinate ring of B is a localization
of C[a], hence a PID, so every algebraic line bundle on B is trivial. The
source's smooth Poincaré route applies directly; no global singular
normalization is being asserted.

Subject to the source theorem, this is therefore an explicit good-family
receiver for its Todd-corrected Fourier correspondences, relative Chow
projectors and multiplicative perverse filtration. Here b=1 and h=2; only
the identity inertia sector remains. The source's correspondence category is
defined with complex coefficients (lines 1040 onward). A Q symbol in its
realization statement does not by itself establish rational descent of those
Chow correspondences. This packet does not claim such descent, a multiplicative
splitting, a cycle family spanning a standing Hodge receiver, or an arrow to the
octic family.

## Exact hostile boundary and historical reopening

The same finite-flat algebra makes sense over all A1, but the previous
smooth-family certificate stops at a⁵=1. Fix a fifth root of unity zeta and
let `P_zeta=(zeta,0)` on C. At a=zeta, the affine polynomial has exactly one
double root z=0, and all its other roots are simple:

    (z²+zeta)⁵-1 = z² h_zeta(z),  h_zeta(0)=5 zeta⁴ != 0.

The two tangent directions of `y²=z² h_zeta(z)` are distinct over C, giving
one ordinary node. Its normalization has genus 3, while nearby smooth fibers
have genus 4. Consequently no smooth proper family over a connected base
containing both types can be the fiberwise normalization: smooth proper curve
genus is locally constant. The source's `prop: U exists` instead shrinks to
a constant-node open part of a support and then uses étale covers and line
bundle trivializations. It does not promise simultaneous smooth normalization
across this jump.

There is also an exact support change. Since

    div_C(x-zeta)=2P_zeta-2 infinity,

the line bundle `eta_zeta=O_C(P_zeta-infinity)` is nontrivial 2-torsion.
It is nontrivial because a function with divisor P_zeta-infinity would give
a degree-one map of the genus-2 curve to P1. The normalized boundary cover is
the connected étale double cover corresponding to eta_zeta; its pullback
kernel is `{O_C,eta_zeta}`. This follows either from the cover algebra
`O_C direct-sum eta_zeta^(-1)` and the same H⁰ test, or the usual étale-cover
description. The source's endoscopic criterion, expressed using the
normalization, therefore detects a nonempty eta_zeta support at a=zeta.
The five eta_zeta are distinct: equivalence of two distinct degree-one
divisors would again produce a degree-one map to P1.

This does **not** prove that the all-A1 compactified Prym is bad. It proves
that its certification cannot reuse the free-action/empty-support argument
from B. Its total-space smoothness, inertia-flatness, and characterwise full
support remain to be checked. At these candidate boundary supports the
numerical inequality is promising (`delta=1=codimension`), but that alone
does not prove the support theorem. This is a specific historical-reopening
question, not a manufactured global obstruction.

## Retained derived-Cartier and profinite contracts

For 2609.30586v1 retain the actual full derived Cartier–Dieudonné object
`tau<=1 RHom_fpqc(W_hat,G)` over a p-nilpotent ring, with G finite locally free,
commutative and fiberwise connected. Its three essential-image guards are:

1. Derived V-completeness.
2. Perfect derived mod-V reduction of Tor-amplitude [0,1].
3. `LDiv(E_(R/pR) derived-tensor_(E_R) M)=0`.

The source's essential-image proof uses the first two to obtain a two-term
formal-Lie complex and the third to make its differential an isogeny. The
H¹/cokernel observer, not the full derived functor, sends an alpha_p
endomorphism coefficient c to c^p. The Theory 304 dual-number separator is
retained without replay. Neither this complex-curve Prym receiver nor a formal
analogy constructs a Cartier-to-solid/perfectoid comparison. The new family's
characteristic-zero base is outside the p-nilpotent hypothesis.

For 2609.31523v1 retain the source arithmetic pair for n>=2, r>=2, and n odd
or r even, with groups in `Spin(2n-1,2)^r` and `Spin(2n,1)^r`. Their profinite
completions agree while Kähler status differs. This is an exact source-scoped
obstruction to recovering that status from profinite completion alone, not an
explicit group presentation produced here and not the standing categorical
Kähler realization. A finite torsion action in the Prym family is not an
adapter to those arithmetic lattices. No two-paper universal construction is
asserted.

## Disposition

Exact-source, receiver-adapter and orthogonal/historical-reopening roles ran.
The concrete smooth Prym family and its nodal support change are the new
advisory contribution. The Cartier and profinite contracts are scoped
no-change receipts. All 15 broad benchmark gates remain open; no theorem is
promoted by source proximity. Main-agent adjudication should decide whether
to admit the native smooth-family certificate and source-scoped theorem
application separately, and whether the singular boundary deserves a new
bounded attack.
