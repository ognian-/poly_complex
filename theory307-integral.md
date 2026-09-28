# Theory307 — an exact norm-bearing radical code in the octic lattice

Advisory packet for main-agent receiver-local adjudication. Baseline
`0babea95b68e7fe89f9d30822aa42ebd320e68b2`. The companion JSON pins the
actual Theory304 primitive lattice, Theory305 integral and quadratic packets,
and Theory306 native action by file digest. No corpus was read in this lane;
no atlas, grammar, current interface, or earlier evidence was changed.
`automatic_promotions = 0`.

The result is a family of **2^44 distinct two-torsion radical cosets with
proved exact minima**, not a bounded-search proposal. A selected native-stable
subfamily has144 distinct cosets of minimum8, arranged in16 actual S4 orbits.
This neither determines every radical minimum nor proves ambient saturation.

## 1. A receiver-local rational orthogonal projector

Let Q=-B_red be the pinned positive definite175 by175 integral Gram. All
coordinates below are in the actual unimodularly reduced integral basis, not
a rational independent-curve subset. Let E be the175 by48 coordinate inclusion
at the zero-based indices127,...,174. Exact rational inversion gives

    E^t Q^-1 E = I48/16.

Set R=16 Q^-1 E. The receipt freezes2R, an integer175 by48 matrix, and checks

    Q R=16E,       E^t R=I48,       R^t Q R=16I48.       (1)

The matrix P=R E^t satisfies P^2=P and P^t Q=QP: it is the Q-orthogonal
projection onto the48-dimensional rational frame spanned by R. Hence

    Q-16EE^t=(I-P)^t Q(I-P),                            (2)
    x^t Qx =16||E^t x||^2+||(I-P)x||_Q^2
            >=16||E^t x||^2.                          (3)

This is an exact sum-of-squares/positive-semidefinite certificate, not a
numerical eigenvalue or semidefinite-optimization conclusion. The producer
also reconstructs an exact rational LDL factorization of Q with positive
pivots; the tests independently check positivity using Sage's exact
block-LDL routine. The complementary projector has rank127. The constant16
is sharp: x=Re_j gives equality, and refutes the tempting replacement17.

For any integral half-vector v/2 in the full175-dimensional receiver,
every representative x=v/2+z, z in Z^175, consequently satisfies

    ||x||_Q^2 >=4 wt(E^t v mod2).                       (4)

This lower bound quantifies over all175 integral correction coordinates.
No radical direction or lattice correction has been suppressed.

## 2. The integrality code supplies matching upper witnesses

The entries of R have denominators1 or2, not all1. Let H be the row-reduced
binary row-space basis of2R modulo2. The checked rank is4, so

    C={p in F2^48 : Hp=0},       dim(C)=44.              (5)

For a binary p use its literal0/1 lift. Then Rp is integral exactly when
Hp=0. For every p in C the actual vector

    v_p=Rp in Z^175,       x_p=v_p/2                    (6)

satisfies Qv_p=16Ep. It is therefore in the dual lattice after division
by2. Equations(1) and(4) match:

    ||x_p||_Q^2=4wt(p),
    min {||x||_Q^2 : x in x_p+N}=4wt(p).               (7)

Different codewords give different full lattice cosets: if
(Rp-Rp')/2 were integral, its48 tail coordinates (p-p')/2 would be integral,
forcing p=p'. Thus there are precisely2^44=17,592,186,044,416 distinct cosets
in this binary section, including the zero coset.

Every one lies in the full111-dimensional polar radical, not just the
isotropic locus. For every integral w whose half-vector represents any
order-two class, the actual pairing is

    (Rp/2)^t Q(w/2)=4p^t E^t w in Z.                  (8)

The restricted polar form is twice this pairing modulo2, so it vanishes;
the quadratic norm4wt(p) is even. The producer also independently solves
for full123 quotient-then-radical coordinates of all44 code-basis lifts and
checks that their12 quotient coordinates vanish. Formula(8), rather than
an inference from those44 examples, proves the assertion for every p.

There is an important non-claim: this literal binary section is not asserted
to be an additive subgroup or stable under S4. Integer carries can matter
because R has half-integral columns. Neither code addition modulo2 nor
forgetting relative signs is automatically a valid lattice-coset operation.

The JSON gives the complete weight enumerator of C. The producer computes
it using all16 words of the dual4-dimensional code and the MacWilliams
coefficient formula. The tests independently reconstruct it by an exact
48-step syndrome/weight dynamic program. There are no codewords of weight1
and exactly72 of weight2: the48 columns of H comprise12 distinct nonzero
syndromes, each repeated4 times, giving12*binomial(4,2)=72. Thus8 is the
smallest positive minimum in this certified binary family, not a claimed
minimum of all order-two classes or of the whole lattice.

## 3. A144-class native-stable minimum-eight family

Allow signed words p in {-1,0,1}^48 satisfying H(p mod2)=0. The same proof
gives an actual integral Rp and exact coset minimum4|support(p)|. For a
weight-two support{i,j}, the two relative signs

    p=e_i+e_j,       p=e_i-e_j                          (9)

give different full cosets. Their half-vector difference is Re_j, which
is not integral because column j of H is nonzero. Global sign does not
produce another class, since Rp is integral. Different supports are
distinguished by tail parity. Consequently all72 supports give144 distinct
full radical cosets, each of minimum8. The full175-coordinate witnesses and
their full123-bit quotient/radical addresses are frozen in the receipt.

For each inherited actual integral coordinate-permutation isometry S,
the checker reconstructs its48 by48 signed permutation P_S and establishes

    S R=R P_S,       E^t S=P_S E^t,
    P_S^t P_S=I48,   rowspace(H P_S)=rowspace(H).       (10)

The S used here are the native factor/cofactor-corrected Theory306 actions,
not abstract symmetries of the finite quadratic form. Equations(10) prove
that the signed weight-two family is stable under their actual S4. Exact
closure on these144 classes gives8 orbits of size6 and8 of size12.
This is the full orbit classification only of this selected family.

For all432 generator/witness pairs the packet records a target index and
an integral175-coordinate correction z with

    S v_source = v_target + 2z.                        (11)

The full123-bit native action is also checked. Signs, radical coordinates,
and carries are retained. The two cosets in(9) are an explicit hostile
control against replacing the full coset by its48-bit support; all144
classes and the zero coset share the same12-bit quadratic quotient address,
while their minima are8 and0, respectively.

## 4. All111 radical basis directions remain in scope

For every pinned radical basis column v=L e_(12+j), the receipt records

    p=E^t v mod2,       delta=1 if Hp!=0, else0,
    max(2,4wt(p)+2delta) <= min_norm(v/2+N)
                         <= v^t Qv/4.                 (12)

The additional2 uses positive definiteness, nontriviality of the full class,
and its even integral quadratic norm. It is not used for the zero class.
The extra2 when Hp!=0 is a genuine integrality obstruction: equality in(4)
would require zero rank127 residual and tail coordinates exactly a signed
binary p divided by2. Its twice-vector would then be R times that signed
word, which is nonintegral because Hp!=0. Norms in a radical coset are even
integers, so strict inequality strengthens the bound by2.

The actual tail projection of the entire111-dimensional radical has rank48,
not44. Its kernel has dimension63, and each of its2^48 tail values has2^63
full radical cosets. The JSON freezes the48 by111 map and all63 kernel
basis vectors. Thus C is a condition for attaining the sharp frame bound,
not a restriction on which tails can occur. For each p in C the minimum
across its whole radical tail stratum is exactly4wt(p), attained by(6);
individual other cosets in that same stratum need not attain it. For p
outside C the whole stratum has the proved lower bound4wt(p)+2, without
a claimed matching upper witness.

No one of the111 coordinates is discarded. Four displayed canonical lifts,
at radical basis indices99,105,107,110, attain the bound8 exactly. The other
107 lower/upper intervals are retained as intervals, not claimed minima.

As a secondary independent method, exact rational LDL sphere enumeration in
the full175-dimensional coset of Theory305 kernel row111 exhausts norm<=6
in18 nodes and finds no vector. The explicit norm8 upper witness and the
even norm congruence give the same minimum8. This enumeration is not needed
for the projector proof or the2^44-family result. Every branch bound uses
rational squares and an integer square-root ceiling; no floating bound or
PARI qfminim result is used as a rigorous exclusion. A node-cap hostile
control returns incomplete and explicitly refuses a negative certificate.

Review found and repaired an executable exact-type boundary defect before
closure: an externally supplied RDF LDL factorization could pass an equality
test through Sage coercion and then lose boundary vectors to floating
subtraction. The explicit hostile Q=diag_QQ(1/10,1/10,1/10), parity(1,1,1),
bound3/40 has exactly8 vectors at the boundary. The checker now rejects
non-ZZ/QQ Grams or triangular factors and rejects approximate, symbolic,
string, or boolean bounds/pivots before coercion or arithmetic. Its exact
QQ version returns all8 vectors; RDF/RR and boolean variants are rejected.
The main projector proof and prior pinned175-dimensional enumeration used
exact QQ data and are unchanged by this guard repair.

## 5. Authority, validation, and remaining frontier

The mathematical authority is an exact receiver-local projector proof,
integral witness construction, and actual native-isometry transport.
It is not a formal Lean proof and does not create new algebraic cycles.
Tests cover pinned digests, rational projection, independent positivity,
independent code enumeration, all144 witnesses, all432 native corrections,
all111 basis bounds, the full-rank exact secondary enumeration, clipped
search, malformed input, nonintegral weight-one lifts, and sign erasure.

Run directly on the host, without a glibc wrapper:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/sage -c "import unittest; import test_theory307_integral; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(test_theory307_integral)); assert r.wasSuccessful()"
```

This does not classify all radical fibers, all short order-two cosets, all
native orbits, or any ambient primitive closure. In particular no norm8
minimum alone decides effectivity,8-saturation, or equality with NS.
The strongest successor is the remaining rank127 orthogonal residual and
its63-dimensional zero-tail radical, with native signed-frame carries
retained. The projector is a sharp partial separation, not a claim of an
integral orthogonal direct-sum decomposition of N.

The enclosing campaign, not this bounded lane, owns the recurrent benchmark,
corpus, trajectory-policy, atlas/grammar integration, and phase commits.
