# Actual projective carriers at every finite Nygaard cut

Root receiver-local derivation. Sources 2610.05892 (the finite crystalline
comparison and derived Raynaud modification) and Li–Yang 2604.03062v1,
Example 3.55 (the actual projective Raynaud decomposition), are pinned in
the source manifests before constructor selection. This extends the
inherited r=1 projective-line calculation to all finite positive r,s
and all finite projective dimensions. It supplies actual geometric
special-fibre inputs, rather than assigning arbitrary filtration labels
to a vector space. Automatic promotions remain zero.

For the geometric comparison let C be the source's complete algebraically
closed nonarchimedean extension of Q_p, let k be its actual residue field,
put W=W(k), and let X be formal projective d-space over O_C.
Its special fibre is P^d_k. The Raynaud calculation below also makes
sense over any perfect k, but that extension of the arithmetic does
not extend the source's geometric comparison assumptions. Retain the actual
relative prism, Frobenius pullback, divided-Frobenius target scalar and
chosen crystalline base-change map from that source. If P_(s,r) is the
source's finite derived homotopy Nygaard quotient, its crystalline
base change is the functor Q_s^r on RGamma(P^d_k,W Omega).

The imported projective decomposition is
`RGamma(P^d_k,W Omega) = direct-sum_(i=0..d) W(-i)[-i]`
in the bounded coherent graded Raynaud category. On its i-th summand
the internal degree is i and the external cochain degree is i, hence
total degree 2i. The Raynaud F is Witt sigma and V is p sigma^-1;
the crystalline Frobenius is p^i sigma. Confusing these two Frobenius
operators would change the exponents below. The decomposition is a
source geometric foundation, and the following calculation is a new
literal application of the exact finite-cut functor.

The Nygaard source specifies internal terms sigma_*^s M below r,
unchanged terms at and above r, wall differential dV^s, and a map
with component `p^(s(r-i-1)) V^s` below r and identity above r.
There are no internal or external differentials between the projective
summands. After retaining the scalar twist, the component for i<r is
thus multiplication by `p^(s(r-i))`. It is injective on W. Its cofiber
has W/p^(s(r-i)) in degree 2i and no negative kernel. For i>=r the
component is identity and its cone is zero. Therefore

`H^(2i)(P_(s,r) tensorL_A W) = W/p^(s(r-i))`

for `0<=i<=d` and `i<r`, and every other cohomology group is zero.
The lengths are exactly s(r-i), with no bounded-error term needed on
these actual carriers. These are higher cuts, not just a repetition of
the first cut: for P^1 and r=3 the two surviving groups have lengths
3s in degree zero and 2s in degree two.

The full finite free cone for summand i consists of W in degrees
2i-1 and 2i with differential p^(s(r-i)), including identity components
above r before cancelling them. It retains all cone and grading data.
For s'>=s or r'>=r the inclusion of modified Nygaard terms induces
the ordinary quotient reduction from the larger exponent to the
smaller one. In free cones the source-degree map is multiplication by
p^(a'-a), and the target-degree map is identity. These formulas give
actual chain maps, and composition is literal multiplication, not an
asserted equality of lengths alone. At a vanishing target component
the identity cone is retained and the induced cohomology map is zero.

The projective classes can be marked by powers of the actual
crystalline first Chern class of O(1). For the projective-line morphism
`[x:y] -> [x^D:y^D]`, D>=1, pullback on these two sectors is 1 and D.
This commutes with every finite cone map. In characteristic p it remains
an actual morphism, including inseparable D divisible by p; this is
crystalline contravariance on a supplied geometric map, not a claim
that inseparable maps are invertible. No Chow identity is inferred
from a crystalline equality or a finite quotient matrix.

## Nonflat hostile control

For a torsion Raynaud sector W/p^A the same modification is a cone of
`p^a:W/p^A -> W/p^A`. With sigma trivial, its kernel and cokernel are
both cyclic of order p^min(A,a), in adjacent degrees n-1 and n.
Replacing this cone by the quotient drops the kernel whenever a>0.
The exact port computes both groups by gcd and checks the maps. A
special-fibre quotient does not erase this derived guard. In particular,
equal visible degree-zero lengths cannot substitute for derived
filtration preservation or a positive-dimensional native receiver.

## Object-per-dimension and compiler use

The direct sum indexed by the actual dimension d supplies a coherent
family of geometric objects with explicit degree, coefficient and
finite-thickness observers. Hyperplane pullbacks preserve the existing
sectors and truncate the new top sector. Products or stack/inseparable
Milnor comparisons still require their actual Raynaud/derived product
maps. The ordinary tensor product cannot silently replace Ekedahl's
star product, and these projective generators are not original poly
cells or original-law states. The compiler can now carry finite
projective cone data and morphism matrices as guarded constructions;
an integral Chow producer, an infinite tower, and a solid tensor/limit
interchange remain distinct missing interfaces.

The finite arithmetic port over Z_p (sigma trivial) takes literal p,d,r,s and optional torsion
exponent and supplies the displayed cones, exact lengths and reduction
maps. Its F_p-coordinate example is a literal arithmetic specialization,
not an assertion that F_p is the residue field of the source C. It
proves only this bounded integer/cone arithmetic. The actual
geometric antecedents remain a separately reviewed written proof with
the two precise source bindings. No analytic completion, arbitrary
prism comparison, benchmark discharge or formal Lean proof is claimed.
