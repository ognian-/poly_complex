# Theory311 — actual boundary pivots and an odd non-CM elliptic corner

This is a receiver-local rational Chow result for the inherited good Prym
family. It is not a general nilpotence theorem or an octic/Prym equivalence.

## 1. Group invariance computes the formerly unspecified even pivots

Retain Theory309's p:D→[D/Γ], |Γ|=16, actual A′,B′ and Q_i=B′_i A′_i.
The identity Q_i=p* b_i a_i p*/16 implies g_*Q_i=Q_i=Q_i g_* for all g∈Γ.
The group acts on the two components of D by translations and the nontrivial
component permutation established in Theory306. In degrees0 and2 each
component has one rational generator, and the averaging operator is

    e = (1/2) [[1,1],[1,1]].

In the relevant even degree Q_i has rank1, is idempotent and factors through
e on both sides. The invariant line is one-dimensional, so Q_i realizes e,
not an unspecified conjugate rank-one matrix. For normalized component/point
Tate maps j_a,p_b, every scalar p_b Q_i j_a is therefore exactly1/2 in
End(T)=Q. This equality is in Chow because realization is faithful on this
scalar endomorphism ring. It does not assume faithfulness on all curve motives.

Consequently the actual normalization is

    u_i=Q_i j_a,   v_i=2 p_b Q_i,
    U_i=A′_i u_i,  V_i=v_i B′_i.

Theory310's nilpotent-idempotent argument gives u_i v_i=Q_i and v_i u_i=1.
Thus U_i V_i=D_i,V_i U_i=1 with the same twists and transfer16. The numerical
pivot debt is paid, although expanded polynomial equations for the Fourier
cycle outputs are not supplied.

## 2. A named elliptic curve for the odd corner

At ζ⁵=1, normalize the nodal curve by w=y/z. Its genus-three normalization Y is

    w²=z⁸+5ζz⁶+10ζ²z⁴+10ζ³z²+5ζ⁴.

The étale cover involution over C is σ(z,w)=(-z,-w). Composing with the
hyperelliptic involution gives (z,w)↦(-z,w), whose degree-two quotient is

    r:Y→Eζ,  (u,w)=(z²,w),
    Eζ: w²=u⁴+5ζu³+10ζ²u²+10ζ³u+5ζ⁴.

The quartic is smooth. The hyperelliptic involution acts as−1 on H1(Y), so
r*H1(Eζ) is the σ-anti-invariant rank2 part. The same holds for the actual
Jacobian maps: the image of r*:J(Eζ)→J(Y) lies in the connected norm kernel
K⁰ and is an isogeny onto it. Push-pull r_*r*=2 provides its rational inverse.
Choose points on the two D torsors, identifying their h1 factors with this
same h1(Eζ) by these actual maps. These choices are retained; no canonical
origin or principal-polarization identification is asserted.

In these common coordinates Γ translations act identically on h1, and a
component switch induces the identity between the two copies. The odd
realization of Q_2 is therefore e⊗id_H1(Eζ). For the component h1 maps j_a,p_b,
the correspondence m=p_b Q_2 j_a equals(1/2)id on h1(Eζ), not just in Betti
realization. The needed faithful subcategory is specific: degree-zero
correspondences sandwiched by the elliptic π1 are End⁰(Eζ). Indeed a divisor
on Eζ×Eζ determines the homomorphism to Pic⁰(Eζ); after subtracting its
normalized divisor correspondence with the declared transpose/push-pull
convention, the see-saw principle makes the remainder a sum of factor pullbacks,
which π1 kills. A homomorphism acting trivially on rational H1 is zero.
This is not faithfulness for arbitrary Chow motives. The correspondence input
is Milne, *Abelian Varieties*, v2.00, III Corollary6.3, printed p104
([primary source](https://www.jmilne.org/math/CourseNotes/AVc.pdf)).

Now u=Q_2 j_a,v=2 p_b Q_2 satisfy vu=1. The residual Q_2−uv is an idempotent
with zero realization. Finite-dimensional curve nilpotence, on the absolute
curve D supported at ζ, makes it zero. Composing A′_2,B′_2 proves

    (M,D_2) ≅ h1(Eζ)(-1), supported at ζ.

The realization is in target degree3. It is not a Tate direction or an
additional even Hodge class. The nilpotence premise is the same pinned
Guletskii–Pedrini theorem used in Theory310, with its characteristic-zero,
rational-coefficient and finite-dimensional-curve hypotheses unchanged.

## 3. A genuine separator from the current constant octic factors

Scale u=ζt,w=ζ²v. All five boundary elliptic curves become

    E: v²=t⁴+5t³+10t²+10t+5.

Its quartic invariants I=10,J=25 give j=2048; its polynomial discriminant125
shows good reduction at7 and11. Exact counts give10 and16 points, hence
ordinary Frobenius traces−2 and−4. Their endomorphism fields are respectively
Q(√−6) and Q(√−7).

If E had characteristic-zero CM by a quadratic field F, specialization of
endomorphisms at either good reduction would inject F into the geometric
endomorphism algebra of that ordinary reduction. The latter is exactly its
quadratic Frobenius field. The two incompatible fields prove E is non-CM.
The specialization injection follows by extending endomorphisms over good
reduction and their faithful action on prime-to-p Tate modules; it applies
to endomorphisms defined after finite extension as well. Ordinarity matters:
supersingular quaternion endomorphisms would not give this argument. See
Milne, *Introduction to Shimura Varieties*, printed p101 immediately before
Proposition10.5 ([primary source](https://www.jmilne.org/math/xnotes/svi.pdf)).
For completeness the ordinary-field assertion needs no CM classification:
because p does not divide the trace, the p-adic slopes of the Frobenius roots
are0 and1, so their ratio is not a root of unity. Every geometric endomorphism
is defined over a finite field extension. Choose a common extension for a
finite rational basis of the geometric endomorphism algebra, so that the
entire algebra commutes with one Frobenius power. That power has distinct
roots and a two-dimensional Q_l centralizer. Milne's *Abelian Varieties*,
I Theorem10.15, gives injectivity after tensoring End with Q_l; hence the
rational endomorphism algebra has dimension at most2. Since Q[Frobenius]
already has dimension2, the geometric endomorphism algebra is precisely it.

Therefore E is not isogenous over C to the j1728 or j8000 CM factors in the
current constant octic receiver. In particular no nonzero rational H1 Hodge
map can identify this odd Prym corner with those factors. This rules out that
specific shortcut, not comparison with varying octic factors or other cycle
degrees. The explicit curve and retained obstruction enrich the atlas together.

Exact source audit and independent skeptical interpretation are recorded in
the corpus packet. Numerical arithmetic and the matrix analogy alone do not
certify the Chow statement; its actual maps, restricted faithfulness and
source-scoped nilpotence are essential.
