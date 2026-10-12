# The finite solid Witt layers retain the actual comparison defect

Candidate for independent reconstruction. Write R=O_(C3)^flat with its
valuation topology, m its positive-valuation ideal, k=R/m, A_n=W_n(R) and
W_n=W_n(k). Give A_n its finite Witt-coordinate topology and W_n the
discrete topology. We work in modules over these actual solid rings. This
does not assert compatibility with a separately specified analytic Ainf-ring
completion or with the original compiler's geometric receiver.

The actual CM elliptic source, its retained periods a0,a1 and its ideals
I_(s,j) are the reviewed Theory383–385 inputs. In particular the two rows
have the alternating products of xi_h=phi^(-h)(xi), all nonzero modulo3,
and the reduced thresholds approach the attained finite alpha_j. The
ordinary Theory384 review already proves W(m)B=0 and completed Witt
specialization of the ordinary defect. That is an input, not a new result
of this campaign. The new issue here is the topology and solid tensor.

## 1. Finite Witt rings, ideals and exactness

Let I_(s,j,n) be the image of the actual principal ideal I_(s,j) in A_n.
Multiplication by its generator is injective: if its product with x is zero,
the nonzero leading Witt component first forces x mod3=0, and induction
forces x=0 mod3^n. It is a homeomorphism onto its image. In Witt coordinates
the inverse is triangular, with division by finitely many fixed nonzero
elements of R; this is continuous on its image. The same observation applies
to a_j A_n. Each I_(s,j,n) is open and closed in A_n: sufficiently high
valuation in all of the finitely many coordinates permits triangular
division by its generator with every resulting coordinate in R.

A_n is solid as an additive condensed group. Its finite filtration by powers
of3 has successive quotients the solid valuation ring R, and Solid is closed
under extensions. Principal ideals inherit this fact from their
homeomorphism with A_n. The quotients A_n/I_(s,j,n) are discrete and solid.
We use exact products and the full exact inclusion of Solid into condensed
abelian groups, as in the pinned Scholze source used in Theory385.

The countable Roos complex K_n of the two inclusion towers is therefore an
actual solid A_n-complex in degrees0,1. Quotient-tower transition maps are
surjective on extremally disconnected compact sections: each section of a
discrete quotient has finite image, and lifts can be chosen on its finitely
many clopen fibres. Its higher inverse limit vanishes. Hence

    H0(K_n)=a0 A_n ⊕ a1 A_n,
    B_n:=H1(K_n)=coker(A_n² → lim_s ⊕_j A_n/I_(s,j,n)).     (1)

For the first identity, the underlying set-theoretic intersection is the
ordinary one proved in Theory384, including reduction mod3^n; that result
uses the actual period lifts and torsion-free ordinary B. A continuous
compact family in the intersection factors continuously through a_j A_n
by the triangular inverse above. This supplies the condensed identity,
not merely equality at the point.

The short exact Witt coefficient sequences induce short exact sequences of
the source towers. The H0 maps in their Roos long exact sequences are
surjective on compact sections: reduce the retained period basis, and lift
the remaining finite Witt coordinates continuously. Thus for every n≥2,

    0 → B_(n−1) --3--> B_n → Q_top → 0,
    0 → Q_top --3^(n−1)--> B_n → B_(n−1) → 0,             (2)

where Q_top=B_1 is exactly the nonzero solid defect of Theory385. The labels
on the injections use the canonical identification of pA_n with A_(n−1);
they are not uncorrected coordinate shifts. These sequences show that B_n
has n successive Q_top layers, and that reduction and multiplication by3
are compatible. Finite truncations of the inclusion tower still have no
such defect; (1),(2) concern the infinite tower in s at fixed n.

## 2. A flat solid residue ideal at every finite Witt length

Set M_n=ker(A_n→W_n). It consists of Witt vectors whose n coordinates all
belong to m. In standard coordinates multiplication by a Teichmüller vector
[d] multiplies the ith coordinate by d^(3^i). Consequently

    underline(M_n) = colim_(v(d)>0) [d] underline(A_n).   (3)

This is an equality of condensed modules, not just of points. For a compact
family in M_n, the finitely many coordinate images in m have a common
strictly positive valuation lower bound after accounting for the factors
3^i. Choose a smaller positive v(d) and divide the coordinates continuously.
Every [d] is a nonzerodivisor, so each module in (3) is free of rank one over
the solid ring A_n. The filtered colimit is flat. Cofinal choices can be
taken with strictly decreasing positive valuations tending to zero.

The sheaf-level relation m Q_top=0 was proved in Theory385 by a uniform
compact-family argument. By (2), for a compact family d in m,
[d] B_n is contained in3B_n. For any epsilon in m choose its unique
3^h-th root d, with 3^h≥n. Taking Frobenius roots is continuous on the
perfect valuation ring. Iterating the preceding containment gives

    [epsilon] B_n = [d]^(3^h) B_n = 0.

The finite Teichmüller expansion of an element of M_n then gives M_n B_n=0,
uniformly on compact sections. In the cofinal free presentation (3), the
transition scalars have strictly positive valuation. They act as zero on
B_n. It follows that

    M_n ⊗_(A_n)^solid B_n=0,
    W_n ⊗_(A_n)^(L,solid) B_n = B_n[0].                (4)

Here the second identity uses the actual flat resolution
[M_n→A_n] of W_n. It does NOT replace M_n by the nilpotent ideal(3), nor
replace W_n(k) by k. For example over Z/9, multiplication by3 has kernel(3);
a purported two-term free resolution of F3 by that map is false and misses
higher Tor. The residue field and the residue Witt ring are different
coefficient receivers.

## 3. The comparison fails already at the first nontrivial Witt layer

Tensor the truncation triangle for K_n using (4). The two principal H0
summands are free, so

    H0(W_n ⊗_(A_n)^(L,solid) K_n)=W_n²,
    H1(W_n ⊗_(A_n)^(L,solid) K_n)=B_n,                (5)

and all other cohomology vanishes. In particular n=2 is an actual solid
Witt-length-two lift, with 0→Q_top→B_2→Q_top→0; it is not the unchanged
reduced example relabelled as mixed characteristic.

At each finite s the source is free. After specialization its transition
is multiplication by the corresponding power of3 (with retained unit and
semilinear markings). Every composite sufficiently far along is zero
mod3^n: alternating exponents have unbounded total even for r=1. The
derived inverse limit of this specialized tower is zero; its Roos inverse
is the locally finite sum of shifts. Hence the actual comparison from (5)
to that limit is not an equivalence. Its cone has H^-1=W_n² and H0=B_n.
Restoring the original odd elliptic shift moves source degrees to1,2 and
cone degrees to0,1. Q_top(*)≠0 remains the accepted C3 result with its
separability and valuation choices.

The formulas are compatible under n+1→n. An inverse limit of these finite
solid comparisons is meaningful, but identifying it with a proposed
analytic Ainf-derived completed tensor requires that analytic ring and its
completion functor. We leave that comparison pending; finite perfection
does not license arbitrary infinite tensor/limit exchange.

## 4. The full G_Q3 action acts on these same solid complexes

Use the reviewed actual geometric descent, not an abstract matrix satisfying
only a Frobenius equation. With O=Z3[i], the retained Tate basis gives
semilinear a_g sigma_g, with a_gh=a_g sigma_g(a_h). On cohomological period
coordinates put h_g=bar(a_g)^−1, u_g=g(t)/t, and

    G_g=diag(u_g h_g,phi(u_g h_g)) composed with g.       (6)

Both entries are actual Ainf units. The coefficient Galois action is
continuous for the Witt-coordinate topology and preserves each principal
Nygaard ideal and M_n. Reducing (6) modulo3^n therefore gives a continuous
action on K_n, on B_n, on the flat presentation of W_n and on the comparison
(5). The compact-family constructions in §2 use intrinsic valuation ideals,
so the identities are equivariant although individual small generators d
are retained choices. No invariant choice of every d is needed.

On the period-basis H0 summands, the action has coefficient
(u_g h_g) g(a0)/a0 and its analogous second-row expression; both are units.
This preserves the original coefficient conventions rather than labelling
H0 canonically trivial. The divided Nygaard map retains its transported
target trivialization:

    f_r G_g = q_g^r G_g f_r,   q_g=g(tilde_xi)/tilde_xi. (7)

All identities hold before reduction and hence on every A_n. Both Galois
cosets are present. The chosen lift tau fixes the cyclotomic tower but its
actual Tate image squares to−Id; tau itself is not declared to have order
two. The inverse cohomological character and sigma_g already account for
conjugation; an extra basis swap is erroneous. The inclusion
A_n→W_n(C3^flat) is injective on Witt coordinates. The period vectors span
after this extension, so equality of finite-free matrix entries there
identifies the same geometric action. No faithful-flat descent assertion
is used.

## 5. Changed finite source constructor and source-chart hostile

`witt2_receiver_v1.py` implements standard p=3 Witt addition and
multiplication, including the nonzero second-coordinate carry. Set
eta=epsilon^(1/3) and xi=1+[eta]+[eta]². In the finite polynomial subring
generated by a sufficiently deep Frobenius root of eta−1, it constructs
all requested xi_h and both actual alternating ideal products mod9. The
embedding of this polynomial ring into R is injective: the nonzero
positive-valuation parameter is transcendental over F3. This is an exact
source formula, while finite depth still cannot prove (1)–(5).

For a positive integer c prime to3 it constructs the actual polynomial
quotient Phi3(X^c)/Phi3(X) and checks transported xi and the q^r target
factor. It also constructs changed compact-family principal factorizations
for M_2. It does not construct an arbitrary Galois element or numerical
Witt coordinates of the retained period t.

The inspected mechanism in 2609.15376 uses omega_n charts on enriched
semiperfect O/(3); its transition raises the first m entries to3^(n−m).
Those are not the standard Witt coordinates used here. Applying plain
truncation to that source chart, or applying its powered rule to our
standard coordinates, changes the map. The native R here is perfect;
semiperfection alone would not justify continuous unique Frobenius roots
or (3). The executable and its public contract retain this distinction.

Remaining debt is the actual analytic Ainf completion/comparison and a
geometric arrow to the original poly/CM11 receiver. The old slope and
simplicity H1 obstructions still apply. No standing condensed-perfectoid
gate or universal tensor/limit theorem is closed.
