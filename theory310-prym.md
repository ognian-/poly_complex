# Theory310 — Normalized Tate factors in the boundary curve retract

Authority: a receiver-local rational Chow deduction, using the named source
nilpotence theorem after its finite-dimensional-curve hypotheses are checked.
The new statement is a normalized **Tate isomorphism**, not an identification
of an arbitrary curve projector with the preferred point projector.

Retain the actual Theory309 maps A′_i,B′_i and Q_i=B′_iA′_i on the disjoint
union D of two smooth projective elliptic torsors, with A′_iB′_i=D_i.
The finite-étale atlas transfer factor16 and the twists1−i remain present.
For i=1,3 the source realization of Q_i is one-dimensional, respectively in
H²(D) and H⁰(D), and zero in all other degrees. For i=2 it is rank2 in H¹;
the following rank-one Tate argument does not apply to it.

Here D maps constantly to the point ζ in B. Thus D×_B D=D×D, and the
relative endomorphism composition on this support is ordinary curve
correspondence composition. Nilpotence is applied to absolute h(D), not to
arbitrary relative Chow motives. Viewed in CHM(B), T below is the suitably
twisted point motive supported at ζ, not h(B).

## A finite normalization procedure

Choose a degree-one point on each component of D over C. Standard component
and point correspondences give maps j_a:T→h(D), p_b:h(D)→T for a,b∈{1,2},
with p_b j_a=δ_ab. Here T is the appropriate source-degree Tate object,
not an ungraded copy of the unit in both cases. The matrix

    M_ba = p_b Q_i j_a ∈ End(T)=Q

is exactly the realization matrix in that even degree. It has rank1 and is
nonzero, so some entry m=M_ba is a nonzero rational number. This uses an
actual composition of correspondences; it is not a floating estimate of a
period or a guessed integral normalization.

For any such pair (a,b), define

    u=Q_i j_a,    v=m⁻¹ p_b Q_i,    P=uv.                  (1)

Because Q_i²=Q_i and End(T)=Q, the equality vu=1_T holds in Chow, not merely
after realization. Therefore P²=P and Q_iP=PQ_i=P. Its realization is the
same rank-one projector as Q_i: a nonzero column of a rank-one idempotent,
normalized by a nonzero matching entry, recovers that idempotent.

Consequently N=Q_i−P is both idempotent and homologically trivial. The motive
of D is finite-dimensional (curves, finite direct sums); nilpotence of a
homologically trivial endomorphism then forces N=0. The source-scoped input
is Guletskii–Pedrini, math/0303170v1, with characteristic-zero rational Chow
coefficients and Betti realization. It is not a universal nilpotence axiom.
The independent source audit records exact passages and hypotheses.

Thus Q_i=uv and (D,Q_i)≅T. Composing with the actual relative retract gives

    U_i=A′_i u,    V_i=v B′_i,
    U_i V_i=D_i,  V_i U_i=1_(T(1−i)).                     (2)

These are normalized cycle/cocycle pairs for the named relative boundary
corners. Their realizations are Q(−1) for D1 and Q(−2) for D3. This pays the
rank-one Tate-factor port left after Theory309's curve retraction and cycle
surjectivity. It does not solve an octic/Prym comparison or any remaining
arbitrary-projective cycle-spanning obligation.

## What is and is not made explicit

Equations (1)–(2) specify the actual correspondence operations and a finite
four-entry choice procedure. This campaign does not compute those four
intersection numbers, write a polynomial equation for the output cycle, or
claim Q_i equals the standard projector determined by the chosen point.
Different choices yield valid normalized isomorphisms; their provenance is
retained. The odd corner D2, integral coefficients, and arbitrary motives
without finite-dimensionality remain outside this conclusion.

The finite rational-matrix companion checks only the rank-one normalization
identity and its zero-pivot hostile. It is not a formalization of Chow
nilpotence, source geometry or the degree16 stack transfer.
