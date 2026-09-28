# Theory296 independent algebra and receiver review

Advisory review by the integral/period attacker, subsequently reassigned to
skeptical algebra review. Campaign baseline is
`d4e7d57b680e3e63533b83b3830dd0bb9b1f069a`; review-time HEAD is
`99354088a639a02de7818f8ddecbf3fb3e967e0f`. Final reviewed input digests are in
`theory296-review-algebra.json`. No authoritative atlas or grammar edits were
made by this reviewer, and `automatic_promotions = 0`.

## Findings

The native formal factorization, differential identities, integral unit
cancellation, and guarded matched Mellin construction pass. The Work2
half-period is an exact integral-target theorem, with a rigorous derived
tensor formulation. Its application to the literal cubical cycle remains
conditional on the precisely isolated integral product-comparison square.
The independent rank-6300 character/geometry review also passes. These are
separate authority statements: neither the matrix tests nor the source
proximity certifies a native missing comparison.

## 1. Native logarithm and differential identities

In a separated complete Q-algebra with continuous involution sigma, assume
B is a unit and J=B^-1 sigma(B) lies in 1+I. Then

    sigma(J)=sigma(B)^-1 B=J^-1,
    ell=log J, sigma(ell)=-ell,
    C=B exp(ell/2), sigma(C)=B J exp(-ell/2)=C.

Only power series in the single element ell are combined. This does not
commute ell past B or C. Conversely, if
B=C' exp(-ell'/2), sigma(C')=C', sigma(ell')=-ell', ell' in I,
then B^-1 sigma(B)=exp(ell'). Formal log/exp are inverse on I and 1+I,
so ell'=ell and C'=C. The stated uniqueness is correct and needs neither a
star operation nor positivity. Passing from an unseparated algebra to its
ordinary inverse-limit completion does not itself establish injectivity of
that algebra into its completion.

The claim that ell^n has exact I-adic order n uses the inherited compatible
native triangular receiver: its leading n-step product has nonzero d entries
and nonzero B diagonal entries. It is not a consequence of the formal
factorization alone, nor of the finite nilpotent examples. The root packet
retains this distinction. It does not claim a joint PBW theorem.

For the differential calculation, the inherited relation [s,u]=0 is needed
when applying sigma=Ad_u to [s,B]. Write delta=u^2, D=d/delta,
P0=B+D and P=P0u. The native laws give uD=-Du and uP0=P0u. Thus

    [s,B]=-BDu,
    [s,B]+2[s,D]=(B+2D)Du,
    [s,D]=(B+D)Du=P0Du=-PD,
    [s,P0]=D^2u,  [s,P]=delta D^2.

Keeping order in the Leibniz expansion gives

    [s,P^2+delta D^2]
      =delta(D^2P+PD^2-PD^2-DPD)
      =delta D[D,P].

All signs agree. The residual vanishes only with a further actual relation;
it is not legitimate to infer [P,D]=0 from the displayed differential laws.
The code checks formal factorization and detects the forbidden reordering;
it does not claim to check the entire native presentation.

## 2. Integral cancellation and spectral guard

For D_k=[[a,b],[c,E]] with a=+1 or -1, the root maps satisfy both chain-map
identities, pi=1, 1-ip=dh+hd, and hi=ph=h^2=0. Adjacent differentials are
essential to the global statement: after the given unimodular basis changes,
the chain identities kill the isolated adjacent row and column. Extending
the displayed maps by the identity in the other degrees therefore yields
an integral strong deformation retract of the whole complex. If dz=0 and
dbar w=pz, then d(iw+hz)=z exactly. A nonunit pivot is not allowed.

The metric transformations are covariant Gram transformations:
G'_k=T^t G_k T and G'_(k-1)=(R^-1)^t G_(k-1) R^-1. With the full cancelled
pair and cross blocks retained, the transformed Laplacian is conjugate to
the original one; deleting the pair does not preserve spectra. For
D=[[1,2],[3,7]], the original D^tD trace is 63 and determinant is 1, whereas
the incorrectly orthonormalized diagonal matrix has trace 2. The code's
rectangular formulas and negative pivot also pass. This supplies no directed
pasting or legal AC move sequence.

For the matched finite/Gamma construction, the admissible common Mellin strip
is the intersection of Re(z)>0 with the two positive Gamma moment bounds,
namely 0<Re(z)<min(r,r+epsilon). Zero modes must first be removed. The finite
summand contributes at most W exp(-gamma t), provided lambda_j>=gamma>0;
the compact contour-box hypothesis remains necessary for the Gamma
remainder. The exact collision expression must be used at epsilon=0.
Arbitrary positive real w_j define a trace on the commutative spectral
algebra, not the ordinary full Hilbert-space operator trace unless the
weights are multiplicities. The final circulation record now says this
explicitly. Direct sum does not identify the finite integral lattice with
the Gamma multiplication receiver.

## 3. Work2: the derived tensor argument is sufficient, conditionally

Use cohomological grading A_p^j=z^p(point,2p-j). Then C has degree 0,
eta has degree 1, dC=-2eta, and

    t=C tensor eta+eta tensor C

is closed already in A_1 tensor A_1: its differential is
-2 eta tensor eta+2 eta tensor eta=0. Cubical external concatenation sends
t to the actual T, and d(-CC)=2T.

Let K_p=[Z -> C] in degrees 0,1 with normalized Tate lattice. Its root
asymmetric multiplication is a chain map and is associative. For bidegree
(0,0), d(ab)=ab receives exactly the a db term; all remaining Leibniz
checks have zero differential in degree 2. This is not a strictly
commutative multiplication. The opposite product is chain homotopic to it;
on degree-(1,1) inputs one may use the homotopy v tensor w |-> vw.

Suppose regulator morphisms R_p:A_p -> K_p exist in D(Z), send the unit eta
to 1/2 mod Z, and satisfy

    R_2 mu_cube = mu_K (R_1 tensor^L R_1)                 (square)

in D(Z). The normalized cubical groups are free abelian, with degrees
bounded above; hence A_1 and A_1 tensor A_1 are K-projective and K-flat.
The K_p are bounded complexes of flat Z-modules. The derived morphisms have
chain representatives, and equality in the square becomes a chain homotopy
on this domain. A representative sends eta to 1/2+k; the equation dC=-2eta
forces C to the integer -1-2k. Therefore t maps to

    -(1+2k)^2/2 = 1/2 modulo Z.

Its image has exact order two. A product homotopy evaluated on t changes
this by a boundary, since dt=0. Thus the square would prove the literal T
has exact order two, without choosing cuts or normalizing that literal
chain explicitly. One must not replace the square by a homology-ring
statement: C is not a cycle, and this tensor class is a Tor contribution.
Nor may one rationalize; C/Q has no such order-two detector.

The square is the remaining native input, not established in this review.
Li's published integral construction and the stronger simplicial product
homotopy of Lima-Filho have been source-checked. Affine stabilization removes
the point's equidimensional codimension obstruction. The cubical-to-simplicial
multiplicative bridge remains unverified as an integral derived square; see
`theory296-work2-source-adapter.md` for the exact compositional obligation.
Consequently the root's final conditional classification is correct.

## 4. Independent rank-6300 geometry check

For the actual block-scaling group H=(mu_8)^4/diagonal, restriction of a
native character is beta=(alpha0+alpha1,alpha3+alpha4,alpha2,alpha5) modulo 8.
For all four beta entries nonzero, each prescribed first or second pair sum
has exactly six choices in {1,...,7}^2. Each surface character therefore has
36 native characters over it. There are 301 primitive surface characters,
of which exactly 175 have sum 16 throughout their Galois orbit. The rational
Tate projector consequently has rank 175*36=6300. The remaining nonzero-pair
rank is 126*36=4536; the zero-pair rank is 3871, and the total is 14707.

This count is consistent with, but not by itself a proof of, the geometric
claim. The geometry also checks: H acts on the fixed surface T in the
product correspondence, the nontrivial selected characters exclude H^0(T),
H^4(T), and ambient H^2(T), while the two nonzero pair sums and deck
invariance force H^1 from each curve. The receiver is consequently
H^1(C_s) tensor H^1(C_t) tensor M_Tate. Divisors spanning the rational
(1,1) surface subspace, graph correspondences between curves, and the
degree-64 resolved pushforward give the claimed rational algebraicity
mechanism. This does not claim that a displayed collection of 64 lines
spans all 175 dimensions, does not give all cycle equations, and does not
make the non-Tate or zero-pair sectors Tate.

## Verification receipt and boundaries

Audited `apoly-audit4` runtime through `glibc-local-run`, Python `-B`, absolute
repository import path, no root receipt-writing run functions invoked:
four logarithm matrix sizes 3--6; three integral cancellation shapes
(including rectangular matrices and pivot -1); pivot 2 rejected;
41 exact target branches k=-20,...,20; exact projector count
(175,6300,14707). All pass. These are exact finite companions, not formal
proofs of the native or geometric inputs. The mathematical proofs and
source-adapter hole remain separately typed. No additional atlas promotion
or claim about the actual order of T is authorized by this review.
