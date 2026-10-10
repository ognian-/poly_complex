# Actual contact receiver as an algebraic punctured line bundle

Fresh bounded advisory reconstruction. The root task froze the hypothesis and
hostile questions before this construction. This is receiver-local written
mathematics, not an authoritative atlas promotion. All broad commitments stay
pending. No Source owner was imported or altered.

Retain the actual compact receiver

    N = R³ / ((a,b,C)·(x,y,c) = (x+a,y+b,c+C+a y)),
    α = dc−x dy,  g_ell = ell² dx²+ell⁻² dy²+4α²,  ell>0.

The x shear and primitive central period one are essential. Set q=ell⁻²,
z=x+i q y, Λ_q=Z+i q Z, and E_q=C/Λ_q. The base complex structure is the
one compatible with the retained oriented horizontal tensor; in particular
J∂x=q⁻¹∂y. Changing ell changes this complex structure on the same marked
real torus. This construction fixes that choice rather than recovering it
from the determinant alone.

## Holomorphic factors, metric, and the actual embedding

On C×C form a holomorphic line bundle by the lattice identifications

    (z,v) ~ (z+a+i q b, j_(a,b)(z)v),
    j_(a,b)(z)=exp(2π a z/q+π a²/q),   a,b∈Z.

These factors are nowhere zero and holomorphic. Their composition identity
has only the extra factor exp(2π i a b′)=1, so this is an honest cocycle for
the FULL integer lattice. It is not a merely unitary smooth gluing.
The Hermitian norm

    ||v||²_h=exp(−2π x²/q)|v|²

is invariant under every lattice identification. The actual map

    ι_ell:[x,y,c] ↦ [x+i q y, exp(π x²/q) exp(2π i c)]

is well-defined: its a shear contributes exp(2π i a y), precisely the
imaginary part of j_(a,b). Its central integer C contributes one. Its image
is the entire unit circle bundle. Conversely, every unit vector gives c
mod Z by its phase in a lifted chart; the ambiguity is exactly the original
lattice shear. These mutually inverse local smooth maps identify N with
that unit circle bundle, with its central marking and base projection.

Writing the holomorphic-frame Chern connection as ∇=d+∂log h gives

    A=−2π x dz/q,  F_∇=−2π i dx∧dy,
    ι_ell* (unitary connection form)=2π i α.

Use the explicit convention c₁(L)=[i F_∇/(2π)]=[dx∧dy]. Thus the holomorphic
line bundle has degree +1. The real normalized principal connection has
dα=−dx∧dy; silently equating c₁(L) with [dα] would reverse the associated
line convention. Both displayed signs are checked together, not changed
to match an intended name for the bundle.

There are retained choices. Multiplying the factors by the unitary character
exp(2π i(a ξ+b ζ)) changes the flat holomorphic twist. The analogous phase
map c↦c+ξx+ζy pulls the unitary connection to α+ξ dx+ζ dy. Such twists have
the same degree and underlying smooth bundle, but do not automatically
preserve the original connection holonomies. We use the zero-character
factors above and the exact original α. No canonical choice in Pic¹ is
asserted solely from c₁.

## Honest algebraic carrier and a marked deformation retract

For Λ_q, the Weierstrass map z↦(wp(z):wp′(z):1), with the lattice origin
sent to (0:1:0), identifies E_q with the smooth projective cubic
Y²Z=4X³−g₄(Λ_q)XZ²−g₆(Λ_q)Z³. The discriminant is nonzero for a lattice.
This is the explicit projective premise needed for algebraization, not an
appeal to an arbitrary nonproper complex manifold. Milne's primary-author
text proves this in Chapter III, Lemma 3.6 and Proposition 3.7.
[Elliptic Curves, 2nd edition](https://jmilne.org/math/Books/EC2.pdf)

Serre's GAGA, Proposition 18, applies to this PROJECTIVE base and GL₁=C*:
the holomorphic line bundle above is the analytification of an algebraic
invertible sheaf L_ell on the cubic. Theorem 2 preserves its bundle
isomorphisms. This invokes existence and full faithfulness; it does not
compute a rational model or an arithmetic descent of its divisor.
[Serre, GAGA, pp. 19–20 and 31–32](https://www.numdam.org/article/AIF_1956__6__1_0.pdf)

Consequently W_ell=L_ell^×, the algebraic total space with its zero section
deleted, is an honest smooth algebraic C* torsor of complex dimension two.
It is quasi-projective, for example as the complement of the zero and
infinity sections in the projective bundle P(O⊕L_ell). Work over C; no
specified Q model, number-field coefficients, or effective polynomial
presentation of this particular line bundle is claimed.

Let r=||v||_h>0. The maps R_u([z,v])=[z,r^(−u)v], 0≤u≤1, descend, vary
smoothly, fix every unit vector, and satisfy R_1(W_ell)=ι_ell(N). They give
an actual strong deformation retract, preserving the displayed central
loop and base marking. The inclusion and radial retraction are smooth
maps; the retraction is not claimed to be holomorphic or algebraic.
Thus the existing Work2 central commutator and history loops genuinely
survive in the fundamental group of an algebraic surface. This supplies
no chain/cochain adapter to the original X or Q and no native CLI port.

## Global Hamiltonian Kähler carrier with exactly the original boundary metric

On W_ell let s=log r. The Chern horizontal splitting is global. In a lifted
holomorphic chart its two (1,0) forms can be written

    dz,  η=dv/v−2π x dz/q=ds+2π i α.

This proves the relevant complex compatibility directly: the horizontal
part has J∂x=q⁻¹∂y, and J∂s=(2π)⁻¹∂c. Put

    F(s)=½ tanh(4s/π),
    ω=(1−F(s)) dx∧dy+F′(s) ds∧α=d((F(s)−1)α).

Here −½<F<½ and F′=(2/π)sech²(4s/π)>0 for every finite s. The equality to
an exact form uses dα=−dx∧dy. In the actual (1,0) forms,

    ω = i(1−F)/(2q) dz∧dbar(z) + i F′/(4π) η∧bar(η).

It is therefore closed, real, of type (1,1), and positive on EVERY point of
the punctured line bundle: a global Kähler form on the algebraic carrier.
No localization to a deleted polydisk is needed.

For the algebraic fibre-scaling C* action, its unitary subgroup R/Z acts by
c↦c+θ. Its period-one generator V=∂c obeys ι_V ω=−dF, so in that stated
moment convention μ=F(s) is a global Hamiltonian. Its regular zero level is
EXACTLY the actual embedded N. For the induced metric g_ω(U,V)=ω(U,JV),
at s=0 the horizontal coefficient 1−F is one and the vertical coefficient
2π F′ is four. Hence

    ι_ell* g_ω = ell² dx²+ell⁻² dy²+4α² = g_ell.

The full tensor, shear, connection and units agree, not only the determinant.
This proves an actual global geometric producer for the contact/Gamma
receiver. It does not identify intrinsic N heat with ambient W heat, and
does not produce the original angular crossed-algebra expectation with its
81 retained coefficients. The Kähler metric here is not asserted complete;
its radial distance to the ends is finite because sqrt(F′) is integrable.
Nor is its nonalgebraic tanh potential an algebraic differential form.

The exact primitive restricts to −α on N; contact-type orientation must
retain this sign. Compact holomorphic curves cannot lie in W_ell: their
normalizations would have positive ω area but the exact form has zero
integral by Stokes. In particular algebraicity of this open carrier supplies
no new proper Hodge cycle. The degree-one elliptic divisor is an ordinary
base divisor; it is not the standing higher-codimension Hodge target.

## The ell=1 versus ell=2 isogeny and a hostile primitive-fibre test

The base lattices Λ₁=Z+iZ and Λ₂=Z+(i/4)Z have index four inclusion Λ₁⊂Λ₂.
The identity on C induces a degree-four isogeny f:E₁→E₂. They are not
isomorphic: an SL₂(Z) transformation taking i to i/4 would require
c²+d²=4, whose integer solutions have nonprimitive (c,d), contradicting
determinant one. Equivalently their endomorphism orders are Z[i] and Z[4i].

A map of principal circle bundles over a degree-d base map, equivariant for
the fibre homomorphism u↦u^k, requires f*c₁(L_target)=k c₁(L_source).
With both primitive degrees +1, this forces k=d. Thus the degree-four
base isogeny cannot be promoted to an identification preserving the
primitive central circle. This is an exact topological obstruction.

There IS an explicit changed-marking lift:

    Φ:N₁→N₂,  [x,y,c]↦[x,4y,4c],
    Φ:W₁→W₂,  [z,v]↦[z,v⁴].

The target factors pull back to the fourth powers of the source factors;
the full y period maps to four target periods. Thus both maps descend.
The relation f*L₂≅L₁^⊗4 is algebraic by GAGA full faithfulness over the
projective E₁, so the punctured-bundle map is algebraic. It is a covering
of degree 4·4=16, preserving unit norms since r₂=r₁⁴. Its marked pullback
is Φ*α₂=4α₁. Its metric pullback is

    Φ*g₂ = 4 dx²+4 dy²+64α₁²,

which is neither g₁ nor a scalar multiple of g₁. Therefore this actual
isogeny/lift supplies no isometry or original-clock heat intertwiner.

Finally W_ell is not a fibrewise algebraic-group extension of E_ell by C*
with this torsor: such a multiplication would force
m*c₁(L)=p₁*c₁(L)+p₂*c₁(L), whereas the actual class dx∧dy has nonzero
cross terms dx₁∧dy₂+dx₂∧dy₁ under addition. The algebraic C* ACTION is real;
a compatible Heisenberg algebraic GROUP structure is not supplied.

## Bounded conclusion and successor obligations

The circle-bundle, algebraization and global Hamiltonian Kähler hypotheses
pass with the displayed retained choices, signs and maps. This is one
mathematical contact-receiver family. Root review must decide authority.
The exact/symbolic receipt checks formulas, not GAGA or the analytic global
theorems by itself. No mixed-Hodge classification, compact Kähler structure
on N, closed Floer category, original X/Q marking, Hodge target, or Ricci
time/ambient heat identification is inferred.

Substantive successors are the actual marked native chain adapter, the
global action correspondence with its brane/support/Novikov guards,
coefficient-preserving compiler maps to an original receiver, and any
heat/clock comparison on its actual domains and fixed algebras. Ricci
metrics can be studied on N with their frozen geometric time, but this
particular Kähler extension has only been constructed for g_ell at time
zero. Primitive fibre power and changed complex-base guards must survive
every attempted cross-line adapter.
