# Retained homotopies, finite obstructions and ordinary p-adic towers

This root construction is a candidate pending independent review. Its question,
reviewed-atlas search, source-bound proposal and later CM11 feedback were frozen
before the corresponding implementations or applications.

The source receiver is the bounded finite free representative retained before
specialization in 2610.05892, determinant lemma (lines 346–373 of the pinned
mirror). Its preceding splitting argument is explicitly noncanonical. We do not
attribute the lifting theorem below to that paper. The geometric/prismatic
antecedents, Frobenius and infinite solid exchanges are not produced by choosing
integer matrices. The earlier bounded-free homotopy/derived comparison is an
input; here we retain the actual homotopy and transition data.

## One-step correction with literal retained structure

Let C,D be bounded finite free cochain complexes over Z/p^(n+1), f:C→D a
cochain map, and h0 a supplied nullhomotopy after reduction modulo p^n. Write
all homotopy entries as a vector x and all equations dh+hd=f as Ax=b.
If actual linear cochain endomorphisms P,Q are supplied, append hP=Qh;
the checker separately checks their cochain and map-equivariance conditions.
These are supplied linear operators, not an inferred geometric or semilinear
Frobenius.

Use the canonical integer representatives x0 modulo p^n. Every retained lift
has exactly the form x0+p^n y, with y in F_p^r. Since h0 solves the lower
equations, b−Ax0 is divisible by p^n. The full upper equations are equivalent to

    (A mod p)y = (b−Ax0)/p^n mod p.

The program constructs A from the literal cochain matrices and verifies all
original upper equations after solving. RREF retains its invertible row
operations. If the system is inconsistent, an actual row lambda satisfies
lambda A=0 and lambda rhs≠0 over F_p, an independently checkable obstruction.
If consistent, the solution set is the displayed particular correction plus
the kernel basis, with exactly p^nullity lifts. There is no enumeration bound
in this finite-rank theorem; the program caps dimensions and input sizes.

The optional filtration is one marked diagonal submodule in each degree,
F C^i=direct_sum p^w_j R e_j, and its p-power multiples. It is not an arbitrary
Nygaard or multistep filtration. A matrix entry from source weight s to target
weight t must be divisible by p^max(t−s,0), with weights truncated at the
coefficient exponent. Differentials, f and supplied operators must preserve
the upper marked submodules; h0 must preserve the lower ones.

For a homotopy entry with required upper valuation q≤n, a retained lift is
possible only if its fixed residue x0 is already divisible by p^q. Such a
failure gives a constant inconsistent correction equation. This case matters:
two different upper submodules can both reduce to zero. For q=n+1, the lower
guard forces x0=0 and the additional correction equation is y=0. Together these
conditions are necessary and sufficient for a filtered retained lift.

Three independent failures are explicit. For C=[Z/p² --p--> Z/p²], f=p id,
the lower witness h0=0 is lawful but cannot lift: p(p y) is zero modulo p².
The upper map nevertheless has the unrelated nullhomotopy h=1. For zero
differentials and zero map over Z/4, source weight1 and target weight2,
h0=1 preserves the two zero reduced submodules but no odd lift preserves the
upper ones. Finally, for zero d,f over Z/9, h0=1, source degree-one operator3
and target degree-zero operator0, the lower equivariance equation holds but
3h=0 cannot hold for a lift congruent to1 modulo3.

These are obstructions to retaining the supplied choice or structure, not
obstructions to all unrelated upper homotopies.

## Compatible ordinary towers and a finite integer-presented certificate

For fixed finite free Z_p complexes/maps, with fixed marked submodules and
linear operators, let H_n be the finite set of admissible homotopies modulo
p^n. Reduction sends H_(n+1) into H_n. If every H_n is nonempty, there is some
compatible family: form the finitely branching tree of finite compatible
prefixes. Every height occurs because a witness at that height reduces to
a prefix. Among finitely many first nodes one has arbitrarily high descendants;
repeat this choice at each depth. The resulting branch determines p-adic
entries satisfying every equation and marked condition. Conversely a p-adic
homotopy reduces to witnesses at every level.

The same argument works with a prescribed initial residue only when its
compatible descendants exist at every height. Nonemptiness of unrestricted
H_n does not imply extendability of every initial witness, as the first
counterexample shows. This is an ordinary fixed finite-rank inverse-limit
statement. It supplies no varying-rank, solid tensor, geometric Frobenius or
effective infinite search theorem.

When the equations have an actual integer presentation A x=b, p-adic existence
has a finite certificate. Also require valuations x_j≥w_j and, optionally, a
retained solution x0 modulo p^n. First check the retained residues satisfy the
necessary lattice conditions. Then all allowed x have the unique form

    x = x0 + diag(p^max(n,w_j)) z,  z in Z_p^r.

With no retained residue take n=0 and x0=0. Put B=A diag(p^max(n,w_j)) and
c=b−Ax0. For integer Smith matrices U B V=D, the equations are
d_i y_i=(Uc)_i. They are soluble in Z_p precisely when a zero d_i has zero
right side and each nonzero d_i has p-valuation no larger than its right side.
Choosing y_i=(Uc)_i/d_i gives an exact rational solution with denominator
prime to p; free coordinates give the full affine Z_p parameterization.
Thus this finite certificate yields compatible reductions at every exponent,
not an extrapolation from finitely many tests.

If a row fails, let k=v_p((Uc)_i)+1. The same integer row of U annihilates B
modulo p^k while its pairing with c is nonzero. This is an explicit finite
obstruction to the proposed p-adic lift, including the zero-diagonal case.
The service rechecks A x=b using exact rationals, the denominator/valuation/
retained-residue guards and every kernel vector. It accepts integer matrices;
arbitrary inaccessible p-adic coefficient data are outside its interface.

For a changed concrete system at p=5,
A=[[10,20],[0,50]], b=(5,25), the retained residue (2,3) modulo5 has the
compatible rational solution (−1/2,1/2). The lawful residue (1,3) fails at a
higher level. Such systems can be the literal homotopy equations of a supplied
finite free complex; the generic linear service does not itself certify that
an arbitrary input matrix came from one.

## CM11 supplies an actual geometric coefficient module

The geometry lane supplied the integer 45-by-45 matrix
A_p=exterior_square(pi_p)−p I for the two accepted CM11 Frobenius elements,
p=23 and67. Root's later feedback record pins the source of these matrices.
At ell=2, the cyclotomic order O_E tensor Z_2 is an unramified degree-ten DVR
because ord_11(2)=10. The actual rank-ten Tate lattice (or its dual cohomology
lattice) is a torsion-free rank-one module over this DVR, hence free. Choose
and retain a generator and the embedding/duality convention; under it the
given Frobenius is multiplication by the accepted conjugate pi_p. This is a
local existence-and-choice identification, not a canonical global physical
marking or an integral Chow lattice.

Both A_p are even, so all 45 vectors modulo2 are invariant. Their Smith factors
have exactly forty nonzero entries with 2-valuation one and five zeros.
Consequently the reduction image of solutions modulo4 has dimension five,
although the invariant space modulo2 has dimension45. The supplied exterior
basis vector e01 has A_p(e01)/2 nonzero modulo2; every lift e01+2w has the
same nonzero residual because A_p is even.

The root integer-presented p-adic service independently returns a finite
congruence obstruction for that retained vector at each prime. It also
constructs the full rank-five compatible Z_2 kernel and extends a chosen
nonzero residue in it through all powers. This connects a geometric Frobenius
input to the retained-choice lifting issue. It does not prove that every
integral compatible Tate class is an algebraic cycle, or identify the missing
CM15, CM19 or cubic target classes.

## Validation and limits

Independent finite enumeration tests the one-step service on scalar, marked,
operator and mixed-rank complexes, separately from its field elimination.
The integer-presented service is compared with exhaustive finite congruence
solutions on bounded scalar and invertible rank-two inputs; exact Fraction
checks independently reconstruct its positive witnesses. Public CLI examples
include changed valid inputs, all three retained-structure obstructions and
malformed guards. The accompanying receipts state their actual case counts.

The written finite-rank and p-adic proofs, integer matrix certificates, geometric
local-marking imports and public checked instances have distinct authority.
Independent review is still required before atlas admission; automatic
promotions remain zero.
