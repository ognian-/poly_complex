# Integral CM Nygaard windows before specialization

Candidate for independent mathematical review. The receiver, ring, prime,
variance, CM eigenspaces and coefficient twists are fixed below. This is a
written source-dependent construction and a finite symbolic arithmetic service;
it is not a kernel-checked proof or an executable period-ring implementation.

## Actual geometric input and the integral CM model

Keep the smooth lift E/Z3: y²=x³−x and its actual odd projector
(1−[-1]*)/2 from Theory382. Over O_C adjoin the unramified quadratic order
O=Z3[i]. The automorphism [i](x,y)=(−x,iy) acts by i on ω=dx/y.
Its two idempotents are integral: their denominator2i is a unit. Let
A=W(O_C^flat), φ its Witt Frobenius, μ=[ε]−1, ξ=μ/φ⁻¹μ and
ξ_j=φ⁻ʲξ. Put tildeξ=φξ. The coefficient i has φ(i)=−i.

The actual H¹_Ainf(E) is free of rank2, with its O-action. BMS Theorem1.8
and its integral freeness result apply because all crystalline groups of this
elliptic curve are torsion-free. Anschütz–Le Bras1907.10525v4,
Corollary4.5.7 and Proposition4.3.6 identify the actual contravariant
prismatic Dieudonné object of E[3^infinity] with this H¹ object, keeping the
Frobenius twist between their absolute prism and (A,ξ). Their
Remark1.4.2 and Lemma4.1.14 identify its first Nygaard window and quotient.
These are the geometric imports, not consequences of a chosen matrix.

Anschütz1707.08857, Lemma4.2 and explicit construction4.5–4.9 classify
integral O-CM BKF modules. Use only that CM classification and the integral
period equation in Lemma4.6. The author's erratum explicitly preserves the
CM results after its repair. The general exact filtered-fibre-functor claim
in Lemma3.25 is unavailable. We specify the two divisor exponents and the
actual Hodge eigenspace, avoiding a sign inference from a convention for the
word “type”.

In an O-eigenbasis e1,e2, with i acting as diag(−i,i), the selected height-one
model is

    M=A e1 + A e2,
    F(x,y)=(-tildeξ φ(y), φ(x)).                         (1)

This is the CM prime-factor construction: Frobenius permutes the two CM
factors, and its sole tildeξ factor occurs in the row of e1. Multiplying
that factor by −1 does not change its integral CM isomorphism class, by
Lemma4.8 (the unit equation). The divided Frobenius preimage is

    N¹M=ξ A e1 + A e2.                                (2)

Its image in M/ξM is the i-eigenline. This is the actual Hodge line generated
by ω. Among the two height-one O-CM distributions, this selects the one
belonging to E. The CM classification therefore supplies an integral
O-linear Frobenius isomorphism with H¹_Ainf(E). This is an isomorphism
class with a retained choice of isomorphism, not a canonical period basis.
No explicit Z3 Galois descent cocycle or coordinate of ω in that chosen
basis has been constructed.

Under the Witt residue map ρ:A→W(k), ξ_j↦3, (1) becomes
F=[[0,−3],[1,0]]σ. Thus it recovers precisely the companion marking used
in Theory382 after choosing its compatible CM eigenbasis over W(F9).
Equation(2) reduces to the same special Hodge kernel line. The generic
Hodge line is also retained; the comparison does not manufacture a
Frobenius-stable line.

## Finite iteration in the actual height-one window

For r≥1 define N^rM=F⁻¹(tildeξ^r M). Formula(1) gives

    N^rM=ξ^r A e1 + ξ^(r−1) A e2,
    f_r=F/tildeξ^r : N^rM → φ_*M.

This divided map is an isomorphism onto its twisted target. The source's
relative diagram in2610.05892 uses exactly this divisor and twist. On the
elliptic odd summand, its first window is the prismatic Dieudonné window;
for subsequent cuts the sheaf Hodge–Tate complex has amplitude[0,1]. Thus
above cut1 the graded truncation map of BS15.2–15.3 is the full graded map,
and completeness extends the window by powers of ξ. This is the particular
curve argument required to apply the finite diagram to M. It is not an
arbitrary replacement of a filtered complex by its cohomology. All statements
about the original sheaf diagram depend on this adapter; the explicit window
calculations below can also be read independently of it.

Writing the inverse of f_r followed by its inclusion into M gives

    T_r(a,b)=(ξ^r φ⁻¹(b), −ξ^(r−1) φ⁻¹(a)).            (3)

The finite source is the image L_s=T_r^s M; the transition is inclusion
L_(s+1)→L_s after identifying by the first projection. Before this
identification the source is φ_*^s M. Each matrix has exactly one nonzero
entry per row, in column row+s modulo2. Its sign in row0 is
(−1)^floor(s/2), and in row1 is (−1)^floor((s+1)/2). Its row ideals are

    I_(s,0)=product_(0≤j<s) ξ_j^[r−(j mod2)],
    I_(s,1)=product_(0≤j<s) ξ_j^[r−((j+1) mod2)].       (4)

These formulas follow by multiplying (3) and applying φ⁻¹ to every
coefficient in the next factor. They determine the full finite marked
matrix, its CM action and all its composition maps. Treating ξ_j as ξ
would be a different tower.

At ρ the sums of the two exponent lists are s(r−1)+floor(s/2) and
s(r−1)+ceil(s/2), in parity-dependent row order. This reconstructs the
Theory382 Smith orders and length s(2r−1). The finite specialization
therefore agrees exactly with the established geometric receiver.

## A nonzero original source survives every finite cut

Unlike their Witt residues, the divisors in(4) do not contract to zero
modulo3. Normalize the valuation of ξ mod3 to1. Then v(ξ_j mod3)=3^(-j),
and the two sums increase to

    alpha0=(12r−3)/8,    alpha1=(12r−9)/8.              (5)

They are finite and strictly positive for r≥1. A bounded valuation alone
would not produce an actual A-element, so use the integral period equation.
Apply Anschütz Lemma4.6 to φ² on A with the nonzero-mod3 multiplier

    c=−φ²(ξ)^r φ(ξ)^(r−1).

It gives a nonzero a∈A solving φ²(a)=c a. Divide by a maximal power of3
so that a mod3 is nonzero. Set

    b=−ξ^(r−1) φ⁻¹(a).

Both a and b are integral and nonzero modulo3. Applying φ⁻² to the equation
for a shows a=ξ^r φ⁻¹(b). Consequently w=(a,b) satisfies T_r w=w,
equivalently F(w)=tildeξ^r w. It supplies an actual compatible element in
every source L_s. So does i w=(−ia,ib), and 2i is a unit. Their A-span is

    a A e1 + b A e2 ⊂ intersection_s L_s.             (6)

The period equation independently gives v(a mod3)=alpha0 and
v(b mod3)=alpha1. This agrees with(5); it does not follow from the finite
checker merely printing a limit.

In fact equality holds in(6). For either row let d denote a or b and
I_s its principal ideal in(4). Since the residue O_C^flat is a valuation
ring, the intersection of the reductions of I_s is precisely (d mod3),
by(5). If z∈intersection I_s, choose z0∈A with z−d z0∈3A.
Each I_s is3-saturated, because its generator mod3 is a nonzero divisor.
Also d∈I_s for every s. Thus (z−d z0)/3 again lies in every I_s.
Iterate and use3-adic completeness of A to obtain
z=d sum_(n≥0)3^n z_n. This proves

    lim_s L_s = a A e1 + b A e2 ≅ A².                 (7)

This is a full algebraic ordinary inverse-limit calculation for the fixed
window. It refutes source vanishing before specialization in that model;
under the preceding geometric adapter it applies to the odd elliptic source.
Each nonzero solution still retains its choice; no algorithm for computing
its Witt coordinates is asserted.

## Precisely what this does and does not settle

Theory382 proves Rlim of the specialized source is zero by3-adic contraction.
Equation(7) proves the unspecialized ordinary source limit is nonzero.
Even ordinary tensor with W and ordinary inverse limit already disagree:
W⊗_A lim L_s≅W², whereas lim(W⊗_A L_s)=0. The inclusion of the former
into W⊗M is zero: apply ρ to T_r w=w. The specialized transition
is contracting, so its only fixed vector is zero and ρ(a)=ρ(b)=0.
A nonzero free source module can map to zero after this specialization.

We do not identify R¹lim L_s. We therefore do not conclude that
W⊗^L_A Rlim L_s is nonzero, nor compute the cone or the solid derived
comparison. Possible derived terms and their interaction with completed
tensor remain real obligations. In particular this does not contradict the
finite-perfect W-linear exchange proved after specialization. The successor
must compute the derived source and its actual specialization, with topology,
using(4) and(7) as inputs; it must not again try to prove ordinary source
vanishing. An explicit descent datum and comparisons from the original
poly/CM11 carrier remain pending.

## Orthogonal guard from the erratum

The erratum's rank-two BdR+ lattice
BdR+ e1 + BdR+ (t⁻¹e1+e2) in Q3²⊗BdR defines an extension of two trivial
latticed lines whose induced associated-graded sequence fails exactness.
This is a supplied source counterexample to unrestricted filtered exactness.
It cannot be used to erase the separately established CM classification or
admissible prismatic Dieudonné exactness. Those are different categories.
Our construction uses a CM object and explicit prime-factor equations;
no arbitrary extension splitting is inferred.

## Validation and authority

The finite service checks symbolic twisted products, actual changed r,s,
Witt exponents and normalized rational valuations. An independent recurrence
checker reconstructs matrix signs, columns and divisors rather than invoking
the formula to check itself. Hostile controls reject forward Frobenius,
wrong curve/coefficient model, out-of-bound and Boolean integers, unknown
fields and malformed JSON. Finite receipts support arithmetic only. The
classification, the geometric Nygaard adapter and the infinite-intersection
proof require independent mathematical review and root adjudication.
