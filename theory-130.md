# Theory 130 -- chain-realized response, formal periods, and Fermat cycle coverage

Status: scoped campaign synthesis. Date: 2026-09-12.

## Theorem 130.A -- explicit plane chain models

On the smooth degree-seven Fermat fourfold, each selected root-labelled plane
has an explicit three-factor hypersurface matrix factorization.  Tensor and
Tate/Koszul models recover the self, adjacent-line, point-intersection, and
disjoint derived-Hom dimensions.  A central basis element of
$H^1(\mathbb P^1,\mathcal O(-10))$ represents every oriented adjacent edge,
and Koszul face anticommutation fixes all square Yoneda signs.  The untwisted
alternating complex fails the grading test; that negative is what selects the
twisted construction below.

## Theorem 130.B -- a strict twisted perfect object

For

\[
A_m=\bigoplus_{|v|\text{ even}}\mathcal O_{P_v}
\oplus\bigoplus_{|v|\text{ odd}}\mathcal O_{P_v}(-m)[1],
\]

the twelve even-to-odd central edge cocycles form a strict square-zero
Maurer--Cartan element $q$.  Its full-support $S_3$-equivariant gauge stratum
totalizes at the minimal receiver-crossing twist $m=11$ to a nonsplit perfect
object $E_{11}=\operatorname{Tot}(A_{11},q)$.  Its endomorphism spectral
sequence has graded dimensions $(8,108,564,96,24)$, differential ranks
$(7,0,0,18)$, and therefore

\[
\dim\operatorname{Ext}^{0,1,2,3,4}(E_{11},E_{11})
=(1,101,564,78,6).
\]

This is an actual changed object, not a capacity inferred from an abstract
algebra.

## Theorem 130.C -- relative object response

The eight planes, twelve intersection lines, central edge cocycles, and $q$
extend over the square-zero base with tangent space $L_{588}$.  Thus
$E_{11}$ has a flat perfect first-order family and its Atiyah obstruction
vanishes on $L_{588}$.  For second-order extensions the source-bounded
Buchweitz--Flenner square gives

\[
\bar\sigma_1\circ\kappa_{E,q}=II_{\mathrm{ch}_2(E_{11})}
=II_{Z_{\rm alt}}=12H_{\rm GD}|_{L_{588}}.
\]

The composition has exact rank 543 inside an Ext-two receiver of dimension
564, so its kernel has dimension at most 21.  The explicit chain-coordinate
supertrace matrix, equality of that upper bound, and semiregularity
injectivity remain open.

## Theorem 130.D -- formal third-order period return

The local residue two-jet extends to a formal Gauss--Manin frame through order
three.  Exact arithmetic over $\mathbb Q(\zeta_{14})$ identifies a selected
24-dimensional radical of the quadratic response.  All 2,600 columns of its
symmetric cube have zero pole-five component and span an exact rank-24
residual in the pole-four $H^{1,3}$ quotient.  Consequently the selected
quadratic radical does not survive cubically.  This constructs the Hodge ideal
modulo the fourth power of the maximal ideal, not a convergent or global
period locus.

## Theorem 130.E -- weighted nearby charts and their separator

The base change $t=s^{21}$ gives smooth weighted cover charts for the axis and
coupled branches.  Their local Milnor spaces have dimensions 216 and 72 with
monodromy-order distributions $(30,186)$ for orders $(1,7)$ and $(12,60)$ for
orders $(3,21)$.  An order-42 symmetry constructs six branch-germ matrices
whose six-step holonomy has order seven, and the coupled fibre splits into two
cyclotomic rank-36 halves.  The coarse coupled chart still has $\mu_3$ and
$\mu_7$ quotient strata, and its character data does not descend to the
parent rational rank-36 packet.  Toric resolution, strict multi-$V$, and
nearby-cycle transport therefore remain open.

## Theorem 130.F -- rational Fermat cycle coverage

The primitive Fermat character census has 6,666 entries and Hodge vector
$(6,1161,4332,1161,6)$.  The rational $(2,2)$ criterion selects 1,860
characters in 310 Galois orbits.  Each is complement-pairable, and the fifteen
perfect matchings of six coordinates produce rank-216 plane Fourier packets
whose union covers all 1,860 characters.  Their direct-sum coverage map has a
1,380-dimensional cohomological relation kernel.  This is a finite
reconstruction of the source-known rational codimension-two Fermat instance;
it is not an integral, variational, or unrestricted Hodge theorem.

## Theorem 130.G -- the matching support nerve

The nerve of nonempty intersections among the fifteen matching packets has

\[
f=(15,105,200,150,60,10),\qquad
\operatorname{rank}\partial=(14,91,100,50,10),
\]

and rational Betti vector $(1,0,9,0,0,0)$.  Its matching graph is strongly
regular with parameters $(15,6,1,3)$ and spectrum
$6^1,1^9,(-3)^5$.  Exact $S_6$ Lefschetz traces identify $H_2$ with the sign
twist of the eigenvalue-one module.  Equality with the nine-dimensional edge
Ext group is a typed candidate only: no equivariant correspondence has yet
been constructed.

## Theorem 130.H -- folded EML and cyclic response

Folding a finite acyclic EML tree to a branch- and basepoint-matched shared DAG
preserves value, first response, full Hessian, and reverse response; reverse
accumulation at a shared node is the codiagonal.  Based two-jets pull back
contravariantly and obey rectangular cyclic trace, but their ordinary trace
depends only on the Jacobian and symmetric-square Jacobian.  The Hessian is a
strictly filtration-raising off-diagonal block.  Hence a Hessian-sensitive
cyclic invariant must be marked or transgressive rather than an ordinary
trace.

## Theorem 130.I -- factor-two and cyclic object shadows

The local pair-sum occurrence matrix $L$ and diagonal inclusion $\iota$
satisfy $L\iota=2\iota$, inducing the exact integral isomorphism
$\operatorname{coker}(2)\cong\operatorname{coker}(L)\cong\mathbb Z/2$.
This is an occurrence-lattice result, not Chow torsion.  Similarly,
$\mathrm{ch}(E_{11})$ forgets the extension parameter $q$, while the derived
endomorphism differential detects it.  The appropriate object-response
receiver is therefore the marked Atiyah supertrace, not unmarked Chern
decategorification.

## Theorem 130.J -- reflective, independent, and stored closure

Reflection adds 48 rules in seven type families, admits 38 scoped or exact
negative rules to closure, and retains ten open requests.  It exposes three
rank near-matches only as partial similarities.  All 300 prospectively hashed
heldouts, including 45 hostile cases, pass their integrity gates; a standalone
defining-formula reconstruction passes 22 finite checks; and a warning-free
Lean core contains 96 arithmetic and type-separation theorems.  The append-only
grammar has 2,886 productions and the atlas has 3,656 nodes, 4,817 edges,
3,778 higher cells, 128,504 proof routes, and 1,860 residual signatures.
Search remains visibility, not proof authority.

Together these results change the Hodge benchmark qualitatively: an actual
perfect object now reaches the exact intrinsic response through a
source-bounded comparison, and the selected Fermat rational Hodge sector has
complete algebraic-plane coverage.  The chain matrix, Chow relations,
analytic globalization, strict nearby descent, and universal quantifier are
still open.  These theorems do not prove the unrestricted Hodge conjecture.

> **Freeze evidence, not ontology.**
