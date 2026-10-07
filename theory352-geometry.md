# Theory352 — integral transport on the entire Segre quadric

The new construction produces an actual integral singular five-chain on the
whole quadric, rather than only on a ruling:

    E_(m,n) = B_m × p_n#K + m K × B_n,
    d E_(m,n) = f_(m,n)#Omega - mn Omega.

Here Omega is the actual oriented Segre product of the capped sphere cycle K
with itself. All products below use explicit ordered shuffle simplices.
The same construction also produces a six-chain comparing the chosen E under
composition, and transports the integral ambiguity of ambient four-fillers
with an actual five-dimensional boundary witness. The complete graded
integral homology and cohomology actions accompany these chains.

The baseline is Theory351 closure commit
`8742b766df6e2e8ce3bb7321fe990cbe5fcba402`; the blind packet
`theory352-blind-halo.json` was frozen before this work, with SHA256
`ecf773063386a84af801d02657cac43edc20820a32efc8629dde6e61d5b78dbe`.
The implementation is [theory352_geometry.py](apoly/theory352_geometry.py),
the independent focused checks are
[test_theory352_geometry.py](tests/test_theory352_geometry.py), and the
bounded receipts and dependency digests are retained in
[theory352-geometry-evidence.json](theory352-geometry-evidence.json).
This is an advisory receiver-local construction; root adjudication is the
only promotion boundary and automatic_promotions remains zero.

## The named ambient map and orientations

Use the actual complex quadric and Segre isomorphism

    Q: x0*x1+x2^2-x3^2=0,
    S([a:b],[c:d])=[2ac:2bd:ad-bc:ad+bc].

The rank-one matrix `[[x0,x2+x3],[x3-x2,x1]]` recovers the two factors.
On every chart where matrix entry ij is nonzero, its jth column and ith row
are nonzero projective pairs. Raise their respective coordinates to m and n
and apply S. Changing charts rescales each pair separately, hence glues the
actual map `f_(m,n)=S o (p_m × p_n) o S^-1`, where
`p_k([a:b])=[a^k:b^k]`. Neither powered pair vanishes. The map is proper;
in product affine charts its ring map is `Z -> z^m, W -> w^n`, with the
free module basis `z^i*w^j`, `0<=i<m,0<=j<n`. Reciprocal charts prove the
same statement at infinity, so its finite flat degree is mn.
The chart tuples are guarded quadric maps. They do not assert a global
endomorphism of ambient P3; for unequal m,n their polarization is O(m,n).

For both factors use the positive sphere orientation and actual map

    z(u,theta)=[1-u:u exp(2*pi*i*theta)],
    K=z#(-[(0,0),(0,1),(1,1)]+[(0,0),(1,0),(1,1)])
      + c_0^2-c_1^2.

The angular edges agree as complete maps and the pole edges are constant.
The two constant triangles close K in unnormalized singular chains.
Its area pairing is one: with R=u/(1-u), the normalized area pullback is
`2 R R'/(1+R^2)^2 du dtheta`, whose integral is
`integral_0^infinity 2R/(1+R^2)^2 dR=1`.
This verifies the orientation and the primitive integral sphere class.
The previously oriented second ruling used negative angular winding and an
overall minus sign; its integral class is the same positive second-factor
class. No literal equality of those two singular representatives is used.

Every factor simplex below carries affine functions u, e and phase, with
0<=u<=1 and e>0. Its actual map is obtained by forming

    [(1-u)^e:u^e exp(2*pi*i*phase)].

This is continuous even at the poles, and the homogeneous coordinates do
not vanish together. A product simplex first interpolates these descriptors
on both factors and then applies S. Equal images of the target vertices
do not determine this nonlinear map. Exact cancellation uses the full
affine descriptors, constant-pole identities and common integer phase shifts.

## Reconstructing the degree-correction input

For completeness, retain the geometric producer from Theory350 and the
uncapped derived-power implementation of Theory351. Let K(w,e) be the
capped sphere chain with winding w and positive radial exponent e.
The capped staircase prism P(w;a,b), with signs +,-,+ on every triangle,
has boundary `K(w,b)-K(w,a)` for positive a,b.

Let R be the two-triangle square-domain chain above, and S_k R its subdivision
into k angular strips. At each pole u=i, let T_(i,k) be the cone from (i,0)
on the closed one-chain

    [(i,0),(i,1)] - sum_(j=0)^(k-1) [(i,j/k),(i,(j+1)/k)].

Then `R-S_k R+T_(0,k)-T_(1,k)` is a literally closed domain two-chain.
Cone it from (0,0) in the convex parameter square and map with winding k
and radial exponent one. Call this actual three-chain C_k. Strip maps
agree with the original square maps up to constant integer phase shifts.
The coefficient sum of each pole triangle chain is 1-k, so its image is
exactly `(1-k)c_i^2`. Thus, with the caps retained,

    d C_k = K(k,1)-kK,
    B_k = P(k;1,k)+C_k,
    d B_k = p_k#K-kK.

For k=1 the chosen correction is empty. Every cone is in its convex
parameter domain before applying z, rather than a contraction of the sphere.
These formulas prove the boundary for every positive integer k. The native
receiver's supplied-power limit is eight; it is not a limit on this proof
or on a positive derived product.

## Exact ordered products and the five-chain

For a p-simplex sigma and q-simplex tau, enumerate the paths in the p-by-q
grid from (0,0) to (p,q). Each path has p first-factor and q second-factor
steps. At each path vertex copy the indicated affine descriptor vertex of
sigma and tau. The resulting (p+q)-simplex has coefficient the product of
the factor coefficients times `(-1)^N`, where N counts second steps before
first steps. This is the explicit product triangulation with orientation
first factor followed by second factor.

In its boundary, deleting a vertex at a change from one type of step to
the other yields the same product face from the path with those adjacent
steps exchanged; their shuffle signs are opposite. Those interior faces
cancel. The remaining faces are first-factor boundary products with the
original sign, and second-factor boundary products with an additional
`(-1)^p`. Consequently the actual product maps satisfy

    d(X × Y)=dX × Y+(-1)^p X × dY.

This argument includes degenerate and constant maps in the unnormalized
complex. It does not delete constant caps. Products commute literally with
postcomposition because the two affine projections of each shuffle simplex
remain the same.

Define `Omega=S#(K × K)`. It has 96 four-simplices before cancellation,
its boundary is zero, and its normalized product-area pairing is one.
The actual product cellular comparison therefore identifies it as the
primitive positively oriented generator of H4(Q,Z). For positive m,n set

    E_(m,n)=B_m × p_n#K+m K × B_n.

Since K and p_n#K are closed, with dimensions three and two respectively,
the product boundary rule gives

    dE = (p_m#K-mK) × p_n#K+mK × (p_n#K-nK)
       = p_m#K × p_n#K-mn K × K
       = f_(m,n)#Omega-mn Omega.

The minus sign attached to the second boundary term of the three-dimensional
B_m product causes no leftover, because dK=0. The second summand has a plus
boundary sign because dim K=2. For (m,n)=(2,3), E contains 2080 actual
five-simplices. This is an integral chain, with no division by any degree
and no replacement of p_k#K by kK before the chain comparison is made.

## Full integral graded transport and variance

The sphere CW structure has one point cell and one oriented two-cell,
represented by the chosen point [1:0] and K. Their actual product under S
has cells in dimensions 0,2,2,4. All cellular differentials vanish because
the adjacent cellular groups are zero. This produces the complete torsion
free integral homology groups: H0=Z, H2=Z L1+Z L2, H4=Z Omega; all other
groups are zero. Here L1 is K times the point and L2 is the point times K.

The map p_k fixes the point and is cellular. On the top sphere cell its
degree is k, as proved by the literal B_k comparison and the unit area
pairing of K. The product cellular chain map therefore acts on H0,H2,H4
by `1,diag(m,n),mn`. The last action also has the explicit whole-carrier
singular-chain witness E above. This determines every graded homology
action, rather than inferring the top action from a ruling restriction.

Let x and y be the respective pulled-back positive sphere cohomology
generators. The integral cohomology ring is

    H^*(Q,Z)=Z[x,y]/(x^2,y^2), |x|=|y|=2,
    <x,L1>=<y,L2>=1, <x,L2>=<y,L1>=0,
    <x cup y,Omega>=1.

The cohomological pullback acts by `1,diag(m,n),mn` in the bases
1; x,y; x cup y. These numerically matching matrices have contravariant
variance, whereas homological pushforward is covariant. Poincare duality
sends L1 to y and L2 to x. Thus the flat divisor pullback in the ruling
cycle basis is `diag(n,m)`, not the cohomological matrix expressed in x,y.
With J=[[0,1],[1,0]], the projection and intersection identities are

    P^T J=J R, R^T J R=mn J,
    P=diag(m,n), R=diag(n,m).

The integral cohomological Gysin map is defined by PD, homological
pushforward and inverse PD. It acts on H^0,H^2,H^4 by
`mn,diag(n,m),1`, respectively. It is a separate operation from pullback.
The graded pairing checks, the cohomology ring and the actual basis cycles
retain the orientation and variance information throughout.

## A constructed ambient composition six-filler

The actual maps compose strictly. If f=f_(m,n) and g=f_(p,q), the whole
five-correction composition residual is

    R_(g,f)=E_(pm,qn)-g#E_(m,n)-mn E_(p,q).

Its boundary vanishes by the preceding boundary identity and strict actual
map composition. It is generally a nonzero chain. The already constructed
Theory351 first-factor four-chain obeys

    dA_(k,l)=B_(kl)-p_k#B_l-lB_k.

Form the explicit six-chain

    F_(g,f)=A_(p,m) × p_(qn)#K
            +pm K × A_(q,n)
            -m B_p × p_q#B_n.

Substituting the two A boundaries into R leaves the mixed term

    m B_p × (p_(qn)#K-n p_q#K)
      +m(pK-p_p#K) × p_q#B_n
    =m B_p × p_q#dB_n-m dB_p × p_q#B_n
    =-m d(B_p × p_q#B_n),

where the last sign is precisely dim B_p=3. The other two terms have
boundaries `dA_(p,m) × p_(qn)#K` and `pm K × dA_(q,n)`. Therefore

    dF_(g,f)=R_(g,f).

Every factor map, coefficient and shuffle is executable. The native
six-chain output uses an explicit finite product descriptor containing
the three factor-chain pairs and the ordered shuffle rule; deterministic
expansion is `expand_terms`. This compact representation retains the
complete actual maps. Independent tests reconstruct the expansion by
recursive grid paths and check its entire boundary, including a hostile
mixed-term sign change. The focused control f=(2,2), g=(2,3) activates
both A factors and the mixed B product. These are new checks required for
the new product construction, not a replay of all old bounded A cases.

This F is a genuine ambient six-filler. It does not fill the earlier
four-dimensional ruling triple residual; the original explicit triple
five-filler obligation is still open. No strict equality of the chosen E
composition paths, or higher strict coherence of F, follows.

## Integral ambient choices modulo five-boundaries

If A is a four-filler with a fixed boundary, all other choices differ from
it by closed four-chains. Modulo five-chain boundaries their differences
form H4(Q,Z)=Z, generated by Omega. In particular A+t Omega is an actual
alternative for every integral t. Under the named ambient map f_(m,n),
its difference class becomes tmn. The new chain gives the literal witness

    d(t E_(m,n))
      = f#(A+t Omega)-(f#A+tmn Omega).

The native mode constructs this identity for the actual first-ruling A
from Theory351, with all four-fillers and the five-witness retained.
Classification of arbitrary four-filler differences is a homology theorem;
this mode supplies the producer for its explicitly named alternatives,
rather than pretending to construct a comparison for every arbitrary input
cycle. Since H5(Q,Z)=0, choices of E for its fixed four-boundary have one
class modulo six-boundaries. That existence fact does not emit an arbitrary
six-dimensional comparison producer.

The restriction p_m on the first ruling has at least the two named ambient
extensions f_(m,1) and f_(m,m). Their H4 pushforwards multiply by m and m^2.
For m>1 this distinguishes them, so a ruling restriction alone cannot
determine the whole-carrier operation. Conversely f_(m,n) is a named actual
quadric endomorphism, even when it has no supplied global P3 extension.

## Boundaries, validation and strongest successor

Native packets require the exact named Q(C), characteristic-zero algebraic
maps, Z singular coefficients, positive complex orientations, unnormalized
chain convention and explicit whole-quadric extension. Each supplied power
is an exact integer at most eight; the signed integral choice coordinate
has absolute value at most eight. Booleans, floats, unknown fields, changed
receiver or domain, altered variance conventions and unnamed extensions
are rejected. Mathematical helpers and derived products remain exact and
uncapped. Separate root raw/object/literal ingress budgets are transport
contracts; serializing a large derived receipt does not establish that it
is admissible as a fresh raw packet. The finite product descriptor reduces
unnecessary duplication in the six-chain output without changing the
admitted mathematics.

The focused independent suite checks literal five- and six-boundaries,
recursive shuffle reconstruction, cap removal, shuffle and mixed-term signs,
actual interior maps, integer choice transport, all graded variance and
projection pairings, strict actual postcomposition and native guards.
It does not replay a full 64-case sentinel grid. The retained evidence
records what was actually executed. The authority is a written all-positive
geometric derivation with independently reconstructed finite checks,
not formal kernel verification. Original Work2 C4=0, all benchmark native
realization guards and the missing filtered Chow-period square remain intact.

The strongest new successor is the associativity defect of the explicit
ambient F. For composable f,g,h its constructed six-chain expression is

    F_(hg,f)+deg(f)F_(h,g)-F_(h,gf)-h#F_(g,f).

Its boundary cancels by the proved dF identity and strict actual maps.
Construct and test this actual six-cycle, then seek a genuine seven-filler.
H6(Q,Z)=0 proves existence but supplies no chain producer. No six-cycle
expansion or seven-filler is claimed in this campaign; the earlier ruling
triple five-filler remains a distinct obligation alongside this frontier.
