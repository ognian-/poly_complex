# Theory282 — independent review of the native mapping calculation

Main integrator review, independent of the attacker implementation. I read
the complete 162-line pinned `general_solid.tex` from 2403.08472v3, the
actual Theory280/281 receivers, and the new proof. I accept the scoped
native mapping and centralizer conclusions, not an unrestricted geometric
perfectoid identification. `automatic_promotions=0`.

The source's fully faithful contravariant functor applies to bounded
complexes of projective B-modules of unrestricted rank and has compact
native image. Here B is finite type over Z. The explicit two-term
resolutions of Tt and T2 tensor B are injective at their left end by the
last nonzero coordinate; Tt is Z-free. Their tensor therefore resolves M
without an extra Tor object. This proves the required compactness of U
in the original category, a stronger fact than inherited compactness of V.
It does not assume compact objects are dualizable or extend the source
duality to all modules.

I checked the shifts: E=D(Tt)[1], U=D(M)[2] imply
RHom(U,E)=RHom(Tt,M)[-1]. Multiplication t on M is onto, and the inverse
kernel tower is reduction, not inclusion. Thus its ordinary derived limit
is T2[[t]] in degree zero. The relative dual has cohomology in degree ONE.
This is exactly the shift giving a degree-zero extension after taking the
cofiber of the actual cellular counit mapping triangle.

The completion adjunction computes End(U) via maps from E, not by assuming
sections are conservative. Compactness then justifies commuting mapping
from U with target t-localization. In the counit calculation compact V
justifies tensoring its relative dual with the actual section module D0;
this is the cellular functor F, not the discrete embedding. The resulting
triangle can be localized over C without any flat-completion theorem:
C\{0} acts centrally by equivalences on W in all mapping degrees. The
integral-associate theorem identifies localized D0 with L. The localized
long exact sequence therefore proves both discreteness and the exact
L-bimodule sequence. This alternative proof suffices for the main claims.
For the additional unlocalized formula, the flatness input also matches
[Stacks, completion for Noetherian rings](https://stacks.math.columbia.edu/tag/0BNH).

The two scalar actions on the boundary are distinct and correctly tracked:
source precomposition on H/L, target postcomposition on the tensor L.
A constant tau transcendental over Q remains transcendental over
K0 subset Q((t)), by a nonzero coefficient row. The injectivity of
tau tensor1 minus1 tensor tau follows by flat base extension of the
nonzerodivisor x-tau on a localization of L[x], then direct sums for
H/L. It is not a claim about every commutator in the whole algebra.
It implies Cent(tau)=L; since H/L is nonzero, the scalar field is maximal
commutative but not central. The field-center argument correctly uses
surjectivity of the actual boundary map and a nonzero tensor, not just
the possibility of such a tensor.

The quadratic projection has denominator 2omega-1 nonzero, is idempotent,
and extracts exactly the diagonal action. Separability converts coherent
F-linearity to this retract, so the F-linear exact sequence and its
nonzero quotient follow. A preimage of h-bar tensor1 is an existence
construction of actual nonscalar maps, not an explicitly evaluated
canonical endomorphism. The multiplication law of the extension and its
unit group remain uncomputed; no H action, scalar-localized model for W,
or arbitrary Q2-linearity is admitted.

The independent companion imports no author algorithm. It checks polynomial
injectivity in six degree boxes, the four-dimensional quadratic tensor
projector and its algebraic hostile, and eight reduction transition ranks.
These finite checks support the algebraic bookkeeping; the infinite and
native conclusions rest on the displayed written argument and source scope.
