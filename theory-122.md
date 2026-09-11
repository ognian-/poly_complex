# Theory 122 -- finite collision transport and boundary realization

Status: scoped synthesis theorem. Date: 2026-09-11. Works 3319--3382.

## Theorem 122.A -- isolated collision algebra

For one transverse collision of two roots in a degree-`d` split
hypersurface, with all remaining binary factors squarefree, the analytic germ
is

\[
 h=x^2+\sum_{j=1}^mF_j(y_j,z_j).
\]

It is isolated, its Jacobian Hilbert series is
`(1+q+...+q^(d-2))^(2m)`, and its Milnor number is `(d-1)^(2m)`. Its spectral
numbers are `(r+2m)/d-1/2`. For `d=7`, monodromy has order fourteen and no
eigenvalue one in the `m=1,2` controls.

## Theorem 122.B -- fold-to-vanishing transport

Let `K_col` be the anti-invariant kernel of the two-root collision fold and
let `A_d` be the augmentation packet of each unchanged factor. The determinant
boundary--bulk maps construct a link-monodromy-equivariant injection

\[
 \iota:K_{col}\otimes A_d^{\otimes m}\hookrightarrow H_{van,-1}. \tag{122.34}
\]

It has rank `(d-1)^m` and occupies multidegree `(d-2,...,d-2)`. At
`m=1,d=7` it is all six dimensions of the sign eigenspace. At `m=2,d=7` it
is 36 dimensions inside the `20+146+20=186` dimensional sign eigenspace.
This is the first actual map from the finite fold packet into hypersurface
vanishing cohomology, and the strict complement proves that the latter is
genuinely richer.

## Theorem 122.C -- finite limit separator

The order-fourteen base change kills monodromy, after which `N=0`. Semistable
reduction supplies an SNC receiver source-theoretically, but the nonzero
packet (122.34) is not `im N`. Finite eigendata, vanishing cycles, and the
nilpotent weight filtration are therefore three distinct layers.

## Theorem 122.D -- three connections

The ordered label connection is regular with residue zero. On the coarse
coordinate `t=s^2`, its anti-invariant descent has residue `1/2`. The
hypersurface Gauss--Manin connection has the same fractional residue on the
image of `iota`; an Aomoto connection matches only after its local weight is
chosen to be `1/2`. Consequently the covariant defect

\[
 \Gamma_\iota=\nabla_{GM}\iota-(\iota\otimes1)\nabla_{lab}
\]

has zero residue on the common packet. This does not identify the three
global bundles. In the three-label control, projector residues do not commute
individually but obey the braid and Kohno sum relations.

## Theorem 122.E -- ramified metric response

The ordered collision solder has finite squared norm `2/||c_0||^2`. On the
coarse disk it becomes

\[
 \frac{|dt|^2}{2\|c_0\|^2|t|}.
\]

Thus metric singularity records the ramified branch loss without being a
connection residue or a nilpotent monodromy operator.

## Theorem 122.F -- specialization ladder

Each ordered plane family `P_+` and `P_-` is flat through the singular fiber,
yet its ordinary Chow anti-difference specializes to zero. The lost branch
direction survives successively as:

1. the sign nilpotent in the dual-number fiber `k[x]/x^2` on the coarse fiber;
2. a degree-one excess `Tor` in specialize-then-intersect;
3. opposite first jets of the two relative Koszul factorizations; and
4. the vanishing class (122.34) under boundary--bulk.

Exceptional directions alone give no new ordinary Chow class because two
points of `P^1` are rationally equivalent.

## Theorem 122.G -- factorization first-jet transport

The two rank-one collision factorizations specialize to the same central
matrix, but their first jets are opposite nonexact odd cocycles. Tensoring
with the unchanged binary determinant packets and applying boundary--bulk
recovers exactly `iota`. Literal Koszul base change is proved; a central
singular-fiber Orlov equivalence remains source- and hypothesis-guarded.

## Theorem 122.H -- off-diagonal IVHS

For the degree-seven split fourfold, a fixed mixed deformation of
distribution `(2,2,3)` acts with rank 48 on the 216-dimensional plane packet.
For an explicit alternating cube, all fifteen positive mixed multidegrees
give a map of rank 108 from a 456-dimensional tangent panel, with kernel 348.
This is an actual off-diagonal Hodge response, not merely a permitted degree.

## Theorem 122.I -- producer boundary

The root-labelled plane span has injective cycle class, the nearby collision
anti-difference is cohomologically nonzero, and exceptional point differences
are rationally trivial. Hence a finite enlarged library contains no nonzero
ordinary homologically trivial cycle. A rational function on the exceptional
line closes the branch boundary to give a higher-Chow precycle, but its
nonzero class and regulator are not proved. Ordinary normal-function
receivers therefore remain correctly inactive.

## Theorem 122.J -- first genuine representation layer

For the characteristic-two coefficient Mackey packet, the `S^sigma`,
`S^{2sigma}`, and `S^{3sigma}` cellular homology dimensions are respectively
`(2,3)`, `(2,2,3)`, and `(2,2,2,3)`. The Mackey Eilenberg--MacLane object and
`G_A` have matching lower strata and degree-zero gluing bases, but the derived
upper stratum has not been compared, so the genuine objects are not
identified.

## Theorem 122.K -- graded edgewise bridge

The normalized twisted Hochschild boundary ranks through degree six are
`2,8,26,80,242,728`, giving two-dimensional homology through degree five.
Edgewise subdivision identifies the twisted bar of `A tensor A` with the
two-fold subdivision of the bar of `A`, extending the vector-space
Hochschild--Tate bridge to every nonnegative degree.

## Theorem 122.L -- cyclic obstruction and reflective closure

The twisted rotation is paracyclic, and Connes' operator has ranks
`1,0,1,0,1,0`; hence the graded bridge is not a cyclic map to a Tate target
with zero operator. A prospective target operator is forced, but no circle or
cyclotomic lift is claimed. Bivariant reflection over all 2,153 parent
productions and the final parent atlas retained independent geometry and
realization debts, all 799 reflective records, and twelve native verdicts.
Independent enumeration, thirteen warning-free Lean statements, and
thirty-four hostile controls verify the finite and authority spine.

## Consequence

The same collision is now visible as a fold kernel, a braid sign line, a
Thom--Sebastiani eigensummand, a Gauss--Manin residue packet, a metric cone
direction, a nilpotent scheme extension, an excess `Tor`, a factorization
jet, and an off-diagonal Hodge input. These are related by constructed maps
and explicit separators rather than vocabulary alone.

This theorem is local at one collision, rational/characteristic-specific
where stated, and family-guarded. It is not a proof of the unrestricted
Hodge conjecture or a cyclotomic equivalence.

> **Freeze evidence, not ontology.**
