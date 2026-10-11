# Retained full lattice flags and the geometric projective Nygaard tower

Prospective questions and source/atlas proposals were frozen before these
constructions. This packet is advisory until fresh independent review and root
adjudication. The two results have different receivers and authority boundaries.

## One homotopy for every retained lattice stage

Let C,D be bounded finite free cochain complexes with integer matrices, f an
integer cochain map, p a prime, and h0 an actual nullhomotopy modulo p^n. In each
degree supply full-rank integer column bases B_C(j,i), B_D(j,i) for a finite
descending sequence of Z_p lattices. Require the differentials and f to preserve
every stage. Optional supplied integer cochain operators P,Q must preserve the
flags and satisfy fP=Qf. They are linear operators; no geometric or semilinear
Frobenius is inferred.

The problem is to find a SINGLE h over Z_p, reducing to h0, with dh+hd=f,
hP=Qh when requested, and h(F_j C) contained in F_j D for every j. Previous
single diagonal-weight interfaces do not express arbitrary independently marked
lattice bases and their simultaneous conditions.

Choose the canonical integer residue matrix H0. Write h=H0+p^n z. For each
stage and homotopy degree introduce a matrix Y_(j,i) and require

    (H0_i+p^n z_i) B_C(j,i) = B_D(j,i-1) Y_(j,i).

Since B_D is invertible over Q_p, these equations are equivalent to preservation
of that actual lattice; Y is uniquely determined by h. Together with the
homotopy and operator equations they form ONE integer linear system A x=b in
the coefficients of z and Y. No unrelated stagewise choices are glued without
checking equality. The integer-presented Smith certificate from Theory380
decides Z_p-solvability, constructs a rational witness with denominator prime
to p and the full affine Z_p kernel, or supplies an exact finite congruence
obstruction. Substitution into all original equations rechecks the result.

The affine kernel in (z,Y) projects injectively to homotopies because every Y
is uniquely determined by h. Multiplying the z coordinates by p^n gives the
full retained homotopy fibre, with compatible reductions at every exponent.
This is an all-power conclusion from exact equations, not extrapolation from
finitely many congruence tests.

The lower flag guard uses its ACTUAL image modulo p^n. A vector v belongs to
that image exactly when v is in B_D Z_p^r + p^n Z_p^r. The rectangular integer
matrix [B_D | p^n I] and its Smith factors test this membership. Requiring
B_D^-1 v to be integral would incorrectly impose the upper lattice at the
lower level. Nesting, differential, f and operator preservation are separately
checked using p-integrality of the corresponding conjugated matrices.

The implementation bounds complex length at3, ranks at3, flag stages at2,
prime at251, retained exponent at8, integer input coefficients at32bits, and
linear systems at64 unknowns/128 equations. It does not declare all geometric
Nygaard filtrations to have such a presentation.

### A simultaneous-choice obstruction invisible in either stage alone

Take zero differentials and zero f, with a two-by-two homotopy H congruent to I
modulo2. At its source and target degrees mark the following descending flags:

    C1 = diag(4,1),       D1 = diag(4,1),
    C2 = diag(8,2),       D2 = [[8,4],[0,2]].

At the other degrees use full lattices. Both flags are descending; D1^-1 D2
has integer entries. Stage1 preservation says h12=0 modulo4. Stage2 says
h12-2h22=0 modulo4: its second source generator is2e2, and its target lattice
consists of vectors (8u+4v,2v). But h22 is odd, so these conditions conflict.
The two conditions separately have retained lifts I and I+2E12. Both stages
reduce lawfully for H0=I modulo2. Thus separate liftability of every marked
stage does not imply a simultaneous retained filtered homotopy. The exact
checker returns a finite dual obstruction; independent modulo16 enumeration
finds2048 lifts for each stage separately and none for both.

This is a failure of a specified simultaneous retained construction, not an
obstruction to unrelated homotopies, a field-level splitting or an unrestricted
geometric comparison. It supplies a concrete reopening guard for retained
complements, integral Work2 comparisons and filtered compiler maps.

## The actual projective crystalline-specialized tower

The Theory367 proof and semilinear refinement are accepted inputs, not new
finite-cut discoveries. Theory368 additionally completed coefficient thickness
n at FIXED r,s; its derived kernel/transition argument is an input as well.
Here the varying index is the Nygaard iteration s itself, over complete W,
followed by a named solid-category tensor exchange. Let W=W(k), k the perfect residue field of the source
complete algebraically closed nonarchimedean C, and X the formal completion of
P^d over O_C. Retain the source relative prism and crystalline comparison.
For fixed r>=1, the crystalline-specialized finite Nygaard quotient K_s has
the marked projective sectors

    [W --p^(s(r-i))--> W] in degrees(2i-1,2i),  0<=i<=d, i<r.

Sectors i>=r are contractible identity cones. The transition s+1 to s is
p^(r-i) on the source and identity on the target. Before the retained Witt
coordinate identification, the source map also includes sigma^-1, exactly as
in the Theory367 naturality refinement. Conjugating by those specified
coordinates yields the displayed scalar tower; it does not erase Frobenius.

Set c=r-i>0. The source tower is (W, times p^c); the target tower is constant
W. On the product of source terms, 1-shift has an explicit inverse:

    (a_s) -> ( sum_(j>=0) p^(cj) a_(s+j) )_s.

The series converges p-adically. Its telescoping product is the identity, and
the homogeneous equation has only zero solutions, since its first coordinate
is divisible by every p-power. Hence both lim and lim^1 of this source tower
vanish. For the constant target, 1-shift is surjective by finite recursive
sums, and its kernel is W. The homotopy inverse limit of the two-term cones is
therefore

    Rlim_s K_s = direct_sum_(0<=i<=d, i<r) W[-2i].

This retains the actual coherent maps and proves the absence of hidden inverse
limit cohomology. It is stronger than listing finite lengths or independently
choosing lifts. Under r growing cofinally as well, finite dimension ensures
every projective sector eventually occurs with exponent tending to infinity;
the same contraction gives all d+1 sectors. Increasing dimension without a
fixed finite bound is a different question.

### The named solid tensor exchange and its boundary

Use the derived category of solid modules over the solid condensed ring W,
with its p-adic topology. Scholze's pinned lectures supply the solid category,
its closure under limits and the derived symmetric monoidal product. The
following argument is a receiver-local application, not a theorem attributed
to the Nygaard source. Discrete abelian groups are solid, and W is the inverse
limit of its discrete quotients, hence solid. On an extremally disconnected
test space, sections of W/p^a lift continuously to W: the finite image of a
continuous map into the discrete quotient admits chosen lifts. Thus the
quotient sequences are exact condensed sequences as well.

The contracting series above also converges uniformly p-adically on each
compact test space, so gives continuous sections. Products are exact in the
solid category. The same product/1-shift calculation therefore computes this
homotopy inverse limit in solid W-modules, with no replacement by an ordinary
abstract inverse limit.

For a finite perfect solid W-module P (a retract of a bounded finite complex of
copies of W), its dual P^vee supplies evaluation and coevaluation. Tensoring
with P is both a left and a right adjoint, the latter to tensoring with P^vee;
therefore it preserves limits. Consequently the CANONICAL morphism

    P tensor^L_W Rlim_s K_s -> Rlim_s(P tensor^L_W K_s)

is an equivalence. The assertion includes torsion perfect coefficients such
as the cone of p^b, so does not replace derived tensor by ordinary tensor.
Finite direct sums, shifts, cones and retracts also give a direct proof from
the unit case. Every sign in a finite tensor representative remains the usual
cochain Koszul sign.

The finite-perfect guard is substantive. Take P=W[1/p], realized by the
filtered colimit of multiplication-p maps in solid W-modules. It is nonzero
(for k=F_p it is the usual solid Q_p), but tensoring it with every finite
p-power cone makes that cone contractible. Thus the right side is zero while
the left side contains P in degree0. Arbitrary coefficient base change does
not commute with this limit. This example remains a coefficient/receiver
separator, not a denial of every useful nonperfect exchange theorem.

This result is about the tower AFTER the named crystalline specialization.
It does not interchange A_inf-to-W base change with a limit, construct a
nonsplit prismatic filtration, supply perfectoid descent, or identify CM11
etale cochains with prismatic cochains. Those original comparison producers
remain mandatory. The exact finite program below checks signed tensor and
transition instances; the categorical/continuous arguments have written,
source-dependent authority and require independent review.

### Finite derived torsion can disappear only after taking the coherent limit

Take P=[W --p^b--> W] in degrees(-1,0). In sector i let a=s(r-i).
The tensor has differentials (-p^b,p^a)^t and (p^a,p^b), in degrees
(2i-2,2i-1,2i). Its two nonzero cohomology groups each have length min(a,b).
The primitive middle cycle is (p^(b-min(a,b)),-p^(a-min(a,b))). Once a>=b,
the next-to-current transition on this middle class is multiplication by
p^(r-i), while the top class has the usual identity reduction. Thus every
individual sufficiently deep middle group is nonzero, but its tower is
pro-zero: a fixed number of transition steps kills it. Its inverse limit
and derived inverse limit vanish. The top tower gives W/p^b in degree2i,
exactly as P tensor W[-2i] predicts. Dropping middle torsion at a finite
level would be wrong even though it disappears in this coherent limit.

The exact program checks243 signed tensor complexes and transition squares
at p=2,3,5, dimensions1..3, cuts1,2,4, levels1,2,4, coefficient exponents1..3,
and36 finite tails of the contracting series. These finite checks support
the formulas; the preceding all-parameter argument supplies the scope.

## Actual CM11 discrepancy mapped to the retained interface

The geometry lane's new finite bar/exterior packet supplies actual integer
matrices at the accepted reductions23 and67. Its differential sends
binomial(g0,2) to -t00; projecting degree1 onto that binomial coordinate and
degree2 onto t00 is therefore an actual cochain quotient. Project the
Frobenius/exterior discrepancy P2 S-S W on wedge(0,3) at23 and wedge(0,2) at67.
The two scalar maps are respectively2 and-6; the projected nullhomotopies
are-2 and6. They vanish modulo2 but have nonzero discrepancy modulo4, so
omitting the binomial term loses an actual chain comparison.

Feed the quotient [Z --minus1--> Z], with source Z concentrated in degree1,
to the new full-flag service. Retain h0=0 modulo2. Mark source homotopy-domain
stages Z,2Z and target stages2Z,4Z; at the target differential codomain use
Z,2Z. Both stages are preserved by the displayed integral homotopies, and the
service constructs their full compatible2-adic lifts. These are explicitly
supplied coefficient flags, not identified with geometric Nygaard stages.
Frobenius generally mixes the discarded coordinates and does NOT descend to
this quotient. The full geometry packet retains its actual65/100-dimensional
chain map and homotopy; this projection tests the exact bounded comparison
interface without claiming a smaller Frobenius-stable geometric carrier.
