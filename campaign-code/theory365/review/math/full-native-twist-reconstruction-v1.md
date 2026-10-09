# Integral homology of the new full original native twist

Advisory independent continuation of the newly accepted Theory365 question27.
Root alone admits the result. The actual original cubical cochains have ranks
81,324,486,324 in degrees0–3, ordered by lexicographic origins in{0,1,2}⁴
and increasing axis subsets. Let chi=xi0 be the new literal native coordinate
cochain, and let D=delta+chi cup with the stated front/back Serre convention.
No original degree-four cell is added by the following comparison.

The cubical coefficient differential is transpose incidence: at edge origin v
in direction j, its scalar difference is f(v+e_j)-f(v). The chi-front face
can be nonzero only in direction0 at origin coordinate2. Its right degree-zero
factor is evaluated at the upper endpoint0. Thus the first-circle differential
on the three vertex/edge coefficients is exactly

    A=[[-1,1,0],[0,-1,1],[2,0,-1]].

The wrap is `2f0-f2`, rather than the untwisted `f0-f2`. In positive degree
the same front/back rule evaluates every coefficient at that upper first-circle
vertex, and contributes zero if the input already uses axis0. No seam,
coefficient or cochain variance is changed.

The ordinary differential on any of the other three subdivided circles is

    B=[[-1,1,0],[0,-1,1],[1,0,-1]].

For an input with increasing edge-axis subset I, a new edge in direction j
gets sign `(-1)^(number of i in I with i<j)`. Accordingly the actual D is the
standard tensor cochain differential of the first two-term circle complex A
and three ordinary two-term circle complexes B. The exact independent code
constructs one matrix from actual addressed incidence plus front/back cup,
and a second matrix from these circle operators plus tensor signs. They agree
entry by entry in every degree. This is stronger than a check of D² alone.

Introduce an **auxiliary completed four-torus cochain module** of rank81 in
degree4 to express that tensor comparison. It is an external comparison
module; the original native receiver retains degrees0–3. The first-circle
matrix has determinant1 and the literal integral inverse

    H=[[1,1,1],[2,1,1],[2,2,1]].

The two first-circle identities HA=AH=I are integral. Extending H on the first
circle and identity on the other factors gives h. If the input contains axis0,
h removes that axis and replaces its edge-origin coefficient by the three
vertex coefficients from the corresponding H column; otherwise h is zero.
Axis0 is first in the retained ordering, so no extra contraction sign occurs.
The other-factor terms cancel in hD+Dh because lowering the first-factor degree
reverses their tensor sign. The first-factor terms give identity. Therefore

    h_(d+1) D_d + D_(d-1) h_d = id

in each auxiliary degree0–4, with absent terms zero. This is an explicit
integral contraction of the auxiliary complex. The independent receipt stores
all actual sparse D matrices and h matrices and checks all five identities.
It also computes exact ranks81,243,243,81 and all nonzero Smith factors equal
to1. These finite computations corroborate the displayed integral argument.

The original complex has exactly the same D0,D1,D2 and no D3. The auxiliary
contraction already proves its H0,H1,H2 vanish integrally. Its top cohomology
is coker D2. The auxiliary D3 induces an isomorphism

    coker D2 -> auxiliary C4 = Z81.

Indeed D3h4=id proves integral surjectivity, and
`h4D3+D2h3=id` says any vector in ker D3 lies in im D2. Conversely D3D2=0.
Thus the actual original twisted cohomology is

    H0=H1=H2=0,   H3=Z81,

with no torsion. The top group has a completely addressed integral
identification: apply the stored auxiliary D3. The inverse quotient classes
are represented by the stored h4 columns. This does not assert that auxiliary
C4 is an attached original cell or that these cochain classes are new cycle
producers. The Euler characteristic is -81, agreeing with this result and
the earlier hostile against full acyclicity.

The stable three-by-three integral inverse identities have a selective Lean
kernel in TrivalentWrapTwo.lean. Only those two exact finite matrix equalities
are formalized. The addressed tensor comparison and resulting native homology
have separate written/exact computational authority, and the imported cup
foundations retain their declared authority. No Lean proof of the entire
native, geometric, analytic or building receiver is claimed.

The coefficient wrap multiplier2 is not a unit in Z. Consequently this
integral tensor contraction does **not** supply an integral rank-one flat
local system, a group representation by invertible coefficient transports,
subgroup cocycle, building boundary map or property-T theorem. Those receiver
interfaces remain pending. The changed native differential, its explicit
integral cochain representatives and its complete homology are the bounded
new result; automatic promotions remain zero.
