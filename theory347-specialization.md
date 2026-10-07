# Theory347 — finite thickness and excess vertical torsion

Baseline03b41f7af7ad094b7f20c257a9759e152f1850d6. This is the omitted
condensed-perfectoid lead's finite first test. It constructs a local polynomial
receiver; it does not identify that receiver with A_inf or a perfectoid site.
The source mirror remains read-only; automatic_promotions=0.

## Source and exact receiver

The pinned 2610.05892 source is
`../poly-assist/sources/arxiv/2610.05892/source/generic_hodge_special_hodge_witt_1_.tex`,
SHA256 `726c30d468f18e7794f3f4a96212be50f4316289240d857a1884acf109b43bbd`.
Lines346–373 supply the selected determinant specialization lemma;
551–568 supply the thickened-point control. The geometric Nygaard producer,
Raynaud coherence and asymptotic cancellation are source dependencies, not
inputs silently constructed by this finite experiment.

For a prime p, take A=Z_(p)[x,y] localized at (p,x,y), W=Z_(p),
rho(x)=rho(y)=0, xi1=p-x, xi2=p-y and q=xi1 xi2. Both xi are distinct
nonassociated prime elements: their quotients are local polynomial domains.
Neither divides p. Their height-one localizations, completed xi-adically,
are DVR branches B1,B2. Each other xi is a unit at the opposite branch.
The specialization sends both xi to p; it is well-defined on A because each
denominator outside (p,x,y) has p-unit constant term. Branches remain distinct
in A even though their images coincide in W.

The point complex P_r=[A --q^r--> A], in degrees0,1, is perfect and acyclic
after inverting q. Its degree1 module A/(q^r) has the finite filtration
q^a A/(q^r), a=0..r, with each successive quotient A/(q). Hence its two
horizontal lengths are (r,r), and its vertical length is2r. At r=2 the
receiver explicitly gives (2,2;4). Replacing q^r by q changes those lengths
to (1,1;2). This is an exact thickness-loss control on our ring, not a
computation identifying A with ordinary Witt vectors.

## An additional effect: branch collision creates hidden torsion

Set u=xi1^a, v=xi2^b with a,b>=1. The Koszul complex

    A --(-v,u)^T--> A² --(u,v)--> A

is a finite free complex in degrees0,1,2, and its differential squares to
zero. It is acyclic over each branch because one of u,v is a unit. It is
also acyclic after inverting q. Over A, u,v is a regular sequence; its only
cohomology is A/(u,v) in degree2. After specialization, u=p^a,v=p^b. Write
m=min(a,b). An explicit primitive generator of the kernel of (p^a,p^b) is
(-p^(b-m),p^(a-m)); the previous image is p^m times that generator. Thus

    H1(K tensor W)=W/(p^m),  H2(K tensor W)=W/(p^m).

Both branch lengths were zero. Therefore vertical length may strictly exceed
the sum of horizontal lengths: intersection-supported information invisible
at the two height-one branches can survive at their specialized collision.
Euler length cancels these two classes, so it misses both individual-degree
effects. This gives a new finite stress test for any proposed filtered
comparison using only generic branch dimensions.

For P_r direct-sum K, the actual matrices are

    d0 = [[q^r,0], [0,-v], [0,u]],   d1 = [[0,u,v]].

Their ranks are2,1 over all relevant fraction fields and over Frac(W),
so the complex is acyclic over those fields. Its degree1 maximal nonzero
minors are -q^r v and q^r u; their branch valuations are r at each branch,
and their specialized ideal has p-valuation2r+m. The degree2 minors are u,v,
giving branch valuations0,0 and specialized valuation m. For r=2,a=1,b=2,
the two degree lengths are therefore5 and1, against horizontal sums4 and0.

## Portable proof and guards

For any DVR R and bounded finite free complex acyclic over Frac(R), Z^n is
saturated in C^n: C^n/Z^n is the torsion-free image of the next differential.
Consequently Z^n is a direct summand. The nonzero Smith factors of d^(n-1)
computed in C^n and Z^n agree, so length H^n equals the valuation of the
maximal nonzero minor ideal of that differential. This argument concerns a
specified degree, not an Euler characteristic.

If each minor is divisible in A by xi_j^ell_j, and distinct prime cancellation
contracts the branch valuations to A, their product divides each minor.
Specialization then gives p-valuation at least sum ell_j. Constant rank
ensures that at least one specialized minor remains nonzero. Our explicit
polynomials check all these hypotheses directly. The same reasoning under
those hypotheses is portable; it does not construct an arbitrary prismatic
complex or its missing geometric comparison.

Do not infer equality from the length inequality: the Koszul example proves
strictness. Do not merge xi1 and xi2 before measuring branches. A vertical p
factor outside q would violate the q-supported premise unless separately
controlled. A finite cutoff r and two branches supply no infinite tower,
solid tensor/limit exchange, completed tensor or effective descent map.

## Executable companion and residual

`apoly/theory347_specialization.py` reconstructs the polynomial matrices,
checks d², ranks and every maximal minor, then evaluates exact branch and
p-adic orders. Public bounds are p in{2,3,5,7} and r,a,b in1..6. The written
derivations hold for every prime and positive finite exponent. Its certificate
includes the point, collision and thickness hostile receivers. Tests compare
the collision result with independent integer Smith normal forms and enforce
the coefficient, branch, finite cutoff and authority guards.

The remaining condensed-perfectoid obligation is a native filtered prismatic
producer with its actual specialization, topology, solid coefficients and
named tower/site comparison. The polynomial receiver supplies an exact finite
mechanism and a strictness obstruction, not that producer or a standing-gate
discharge. No Lean verification or global Hodge/Witt polygon theorem is claimed.
