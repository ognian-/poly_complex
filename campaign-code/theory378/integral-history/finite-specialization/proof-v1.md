# Theory378 finite specialization: local proof and extension example

Authority: independently written elementary proof plus exact finite computation;
not Lean checked. This packet is advisory until root adjudication. It provides a
separately callable polynomial receiver, not a native Source port.

## Source and receiver

The source is paper 2610.05892, determinant lemma at lines 346–373 and thickness
control at lines 551–568 of the pinned local TeX file. Its general A_inf and
geometric claims are not imported into this receiver. The algebraic mechanism is
reconstructed directly over R=Z[xi_1,...,xi_s]. Let D be an n by n matrix with
`det D = epsilon product xi_j^a_j`, epsilon in {1,-1}. The represented complex
is `[R^n --D--> R^n]` in degrees zero and one. R is a domain, hence its degree-zero
cohomology vanishes. Inverting q=product xi_j makes the determinant a unit, so the
complex becomes acyclic. This proves the support and perfectness guards rather
than relying on a declared flag.

For each j, localization R_(xi_j) is a DVR: R is a UFD and xi_j is a prime element;
the other variables and all nonzero integers are units there. A nonzero sparse
polynomial has xi_j valuation equal to the minimum exponent of xi_j after exact
coefficient collection. The specialization R→Z_p sends every xi_j to p, and its
determinant is epsilon p^(sum a_j), which is nonzero. Thus the specialized
complex is acyclic over Q_p and its degree-one cohomology has finite length.

Write b_(j,k) for the minimum xi_j valuation among the k-minors, and v_k for the
minimum p valuation among their specializations. Full determinant rank ensures
these minima are finite. Every k-minor is divisible by each xi_j^b_(j,k), hence
by their product. Specialization therefore proves

    v_k >= sum_j b_(j,k),   1 <= k <= n.

The exact minor expressions in the receipts exhibit this factorwise divisibility.
Over either DVR, Smith elimination says that the cumulative valuations of the
first k invariant factors equal the minimum valuation of k-minors. Thus the
successive differences of these sequences are precisely the Smith exponents.
For k=n our determinant guard gives equality, and the lengths are

    length_(R_(xi_j)) coker D = a_j,
    length_(Z_p) coker D(p,...,p) = sum_j a_j.

The k<n comparisons concern determinantal/Fitting ideals; they do not purport
to be separate cohomological degrees. This is a bounded square presentation
specialization of the paper's mechanism. A general bounded complex may have
non-square differentials and only an inequality in a selected degree; that
larger service is not implemented here.

## Two-coupling extension family

Let q=product xi_j and take

    D = [[q^2, p q,       0],
         [0,   q^3, p^2 q],
         [0,   0,     q^4]].

At each horizontal branch, the first minor minimum is 1. The minor formed by
rows (0,1), columns (1,2) is p^3 q^2, so the second minimum is 2; every other
2-minor has at least that valuation. The determinant has valuation 9. Therefore
each horizontal Smith profile is (1,1,7).

For s>=2 the specialized nonzero entry valuations are 2s,s+1,3s,s+2,4s.
The first minimum is s+1; the second is (s+1)+(s+2)=2s+3; determinant valuation
is 9s. The specialized Smith profile is

    (s+1, s+2, 7s-3),  s>=2.

For s=2,p=3 this is (3,4,11), whose cumulative excesses above the sums of branch
minor minima are (1,3,0). The diagonal matrix diag(q^2,q^3,q^4) has horizontal
profile (2,3,4) and specialized profile (2s,3s,4s). Both families have identical
branch total lengths and vertical total length; their smaller determinantal
ideals detect the different module structure. The total-length bound therefore
cannot classify even these finite extension patterns. This extends the previous
size-two probe with two interacting off-diagonal couplings and an actual reusable
input interface. Changing to p=5,s=3 produces (4,5,18), checked independently.

## Hostile controls and remaining producer debt

The scalar matrix [p xi_1] has an extra vertical factor and is rejected by the
unit-monomial support guard: inverting xi_1 does not make p a unit in R. The
scalar [xi_1-p] specializes to zero and is rejected for vertical rank loss.
Composite primes and boolean coefficients are also rejected by the type/prime
guards. These are actual public CLI executions, not declared expected behavior.

No Frobenius, filtration, A_inf comparison, derived inverse limit, solid tensor
bridge, or positive-dimensional geometric realization is supplied. The paper's
finite Nygaard object needs these extra producers to reach the standing
condensed-perfectoid benchmark. The receiver can be reused now for finite
polynomial presentation questions, but its supported answer is a finite module
calculation, not a solution of that benchmark.
