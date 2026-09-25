# Theory259 — exact finite-algebra receivers

Baseline: `c908a55c36be8fbb3a0c946af17f99a9159f9ae9`. Inherited publication:
`theory258-publication.json`, schema `Theory258CurrentPublication-v2`, points to
the version-two atlas, grammar and coordinate delta. The frozen
[Theory258 constructors](theory258-constructors.md) and
[fold-section proof](theory258-fold-section-theorem.md) are inputs, not edited
history. This lane did not read Theory259 blind questions, key, or corpus.

The new contribution is a supplied-data implementation of finite mathematics,
with independently replayable equations and genuine coefficient/variance
guards. It is not a new general theorem of linear algebra or groupoids.
No hard benchmark gate is discharged; `automatic_promotions = 0`.
The lane is advisory until receiver-local main-agent adjudication.

## Callable native input schemes

`apoly/theory259_receivers.py` exports `construct(kind, payload)` and the named
functions below. The dispatcher adds schema `Theory259FiniteReceiver-v1`,
the kind, and `automatic_promotions=0`. Outcomes are `constructed`,
`obstructed`, `rejected`, and `dependency-unavailable`. Only malformed inputs
raise the guard exception caught as `rejected`; failed mathematical
postconditions propagate as implementation errors. A missing or timed-out
Smith backend makes no nonexistence claim.

All objects have exactly the listed field sets. JSON arrays are actual lists;
integers exclude booleans. Rational entries are integers or exact strings
like `"-2/3"`; floats are rejected. Matrices are row-major. Explicit dimensions
retain zero-row and zero-column shapes. Native-input schemes are callable
interfaces, **not** generic bindings from source names or atlas records.

| Kind / literal proof anchor | Exact payload fields | Actual constructed receiver |
| --- | --- | --- |
| `rational_affine_fibre` | `source_rank,target_rank,matrix,offset,rhs,coefficient="Q"` | Affine image basis and annihilator, full kernel basis, lift origin or separating functional |
| `integral_affine_lift` | `source_rank,target_rank,matrix,offset,rhs,coefficient="Z"` | Image lattice, integral kernel, Smith witnesses, lift origin or divisibility/zero-row obstruction |
| `graph_modular_homology` | `vertices,edges,modulus` | Forest, ordinary chain and cochain generators, projections and homotopies over Z/n |
| `signed_bicomplex_totalization` | `coefficient,variance,cells,horizontal,vertical` | Addressed signed total cochain complex after checking both squares and commutation |
| `finite_action_groupoid` | `group,action` | Actual finite action groupoid, orbits, hom sets, representative isotropy groups |
| `action_groupoid_comparison` | `source,target,object_map,group_map` | Audit of a supplied functor, separating coarse orbit bijectivity from equivalence |
| `exterior_degree` | `generator_degrees,degree,coefficient="Q"` | Actual addressed wedge basis, including zero-generator and zero-degree cases |

The affine map is `x -> matrix*x + offset` between the displayed finite-rank
free spaces or lattices. `rhs` is a specified target. Kernel basis vectors
are columns, not rows; image basis vectors are columns as well. These are
general finite-dimensional maps, not only diagonal or signed-occurrence maps.

`cells` consists of `{p,q,rank}` objects, where `p,q` are integers and rank is
nonnegative. Each directional map list contains exactly one
`{source:[p,q],matrix}` for every displayed cell. A missing target cell has
rank zero, so its outgoing matrix has zero rows. Horizontal maps go to
`(p+1,q)` and vertical maps to `(p,q+1)`; `variance` must be `"cochain"`.
No chain/cochain convention is inferred from a source label.

`group` is `{table,identity}` with labels `0,...,|G|-1`; `action[g]` is an
actual permutation of labels `0,...,|X|-1`. An empty set is allowed, but an
empty group is not. Source and target in a comparison each have this same
`{group,action}` schema. `group_map` and `object_map` are lists of image labels.

## rational_affine_fibre

For an `m x n` rational matrix A, put `b=rhs-offset`. Pivot columns of A give
an image basis B; Gaussian elimination gives a kernel basis K. Apply the
same kernel calculation to the transpose to obtain a matrix L whose rows
basis the annihilator of `im(A)`. Thus `LA=0`, `AK=0`,
`rank(B)+rank(K)=n`, and `rank(L)=m-rank(B)`.

If a coordinate `(Lb)_i` is nonzero, the returned row `L_i` is an exact
separator: it vanishes on every A-image but not on b. In the other case
`Lb=0`; rank-nullity implies `ker(L)=im(A)`, so the augmented linear system
has no inconsistent pivot. Set its free coordinates to zero and solve for
the pivot coordinates to obtain x0. The implementation verifies `Ax0=b`.

Every solution is uniquely `x0+Kt` for `t in Q^dim ker(A)`: subtraction
places the difference in the kernel, and K is a basis. Hence the fibre is
a torsor with a chosen computational origin, not canonically pointed.
The construction returns image equations and image generators even when
this particular target is obstructed. There is no enumeration bound and
no claim about cycle-class realization, integral effectivity or positivity.

For example, `A=[[1/2,3/4,0],[1,3/2,0]]`, `offset=(1,4)`, and `rhs=(3,8)`
has origin `(4,0,0)` and kernel generators `(-3/2,1,0),(0,0,1)`. Changing
rhs to `(3,7)` is separated by `(-2,1)`. The native normalization scalar
2 gives the explicit Q-lift `1/2`; that is deliberately a changed
coefficient receiver and does not solve its Z/2 normalizer problem.

## integral_affine_lift

The repository's dependable integral backend is Sage, already used by
`apoly/kernel_gap.py` for Smith and Hermite witnesses. The new receiver calls
`sage -c` through JSON stdin, without interpolating supplied values into
executable code. A 30-second backend timeout is a bounded dependency stop,
not an image obstruction. Zero dimensions do not require Sage.

Sage proposes matrices D,U,V with `UAV=D`. Ordinary Python rational
arithmetic independently checks this equation, all off-diagonal zeros,
contiguous nonzero diagonal entries, successive divisibility, and **integral
inverse matrices** for U and V with both-sided identity products. Integral
inverses explicitly prove unimodularity; mere numerical determinant
agreement is unnecessary. Negative diagonal entries are allowed and their
absolute values are used for divisibility. Invalid backend witnesses are
implementation errors, not user-input rejections or mathematical failures.

Write `z=Ub` and `x=Vy`. The equation is equivalent to `Dy=z`. If the
nonzero diagonal entries are `d_0,...,d_(r-1)`, solvability is exactly

    d_i divides z_i for i<r, and z_i=0 for r<=i<m.

For failed divisibility, row i of U evaluates every vector in `im(A)` to
a multiple of `|d_i|`, but evaluates b to a nonmultiple; the receipt gives
the row, divisor, value and nonzero residue. For a nonzero later coordinate,
the same row annihilates `im(A)` but not b. These are distinct exact
obstruction types. A nonzero rational image obstruction is not required
for integral impossibility: `2x=1` is the simplest counterexample.

On success set `y_i=z_i/d_i` for i<r and the remaining coordinates to zero.
Then x0=Vy is integral and `Ax0=b` is rechecked. The last `n-r` columns of V
form an integral kernel basis: because V is unimodular, the last coordinates
are arbitrary integers, not merely rational parameters. The first r columns
of AV form a basis of the image lattice. Thus all lifts, and only lifts,
are uniquely `x0+Kt` for `t in Z^(n-r)`. No finite search is used to infer
this lattice statement.

The literal native hostile normalization data `panel(2,2,1)` are adapted by
the exact equivalence `2w=1 mod 2` iff `2w-2k=1` over Z. The new matrix
receiver returns the divisor-2 obstruction. Replacing rhs by 0 produces
an integral origin and the kernel generator `(1,1)`. This is a modular
lifting reduction to an integral equation, not an identification of the
infinite integral fibre with the finite modular fibre. Both are retained.

## graph_modular_homology

The input is a finite oriented multigraph, with loops and isolated vertices
allowed, and any positive integer n. Let d be its integral **cochain**
incidence matrix: `(da)_e=a_head-a_tail`. Choose a spanning forest by scanning
the supplied edge order and one root in each component. Let S take an edge
cochain to vertex potentials obtained by signed integration along the unique
forest paths from roots, with potential zero at every root. All entries are
integers; no division is used.

Let I0 send component coordinates to constant functions and P0 evaluate at
the roots. The unique forest-path formula gives

    S d = 1 - I0 P0,        P0 I0 = 1.

For any edge cochain a, `a-dSa` vanishes on every forest edge. Let I1 include
the coordinates on nonforest edges (chords) and P1 extract those coordinates
from `1-dS`. Then

    I1 P1 = 1 - d S,        P1 I1 = 1,
    d I0 = 0,              P1 d = 0,
    S I1 = 0,              P0 S = 0.

These are an integral strong deformation retract onto the zero-differential
complex `Z^c -> Z^(e-v+c)`. Every matrix is constructed and every displayed
identity is checked over Z before reduction. Therefore tensoring these
explicit equations with Z/n proves

    H^0(G;Z/n) = (Z/n)^c,   H^1(G;Z/n) = (Z/n)^(e-v+c).

The code also transposes the **integral** retract to produce chain homology:
the chain boundary is `d^t`, its H0 inclusion uses chosen root vertices, its
H0 projection takes component sums, its H1 inclusion `P1^t` consists of
fundamental cycles, its H1 projection `I1^t` takes chord coefficients, and
its homotopy is `S^t`. Transposing identities, not taking a field dual after
quotienting, establishes the same H0/H1 formula over Z/n.

For n=1 every module is zero; the reported rank labels refer only to the
chosen free presentation and are not intrinsic ranks over the zero ring.
For n composite they are free-module coordinates, not vector-space
dimensions. A loop survives as a chord; two parallel edges give a fundamental
cycle with opposing signs; disconnected components remain separate.
The same integral coordinates commute with coefficient homomorphisms because
no choice depends on coefficients. This does not itself construct an
inverse-limit, condensed, solid, or unbounded comparison.

The three literal native `GRAPHS` in `apoly/theory256_tower.py` (tree, cycle,
theta) are parsed without running its old cardinality gate. At modulus 4
the new receiver supplies the actual SDR matrices missing from that older
enumeration. Its native H1 free ranks are respectively 0,1,2. The finite
formula supports, but does not re-prove, the infinite tower statement in
`theory256-finite-free-tower-boundary.md`.

## signed_bicomplex_totalization

Let the displayed finite bigraded free modules have commuting cochain maps
`h:C^(p,q)->C^(p+1,q)` and `v:C^(p,q)->C^(p,q+1)`. Both `h^2=0` and `v^2=0`
are separately required. Missing bidegrees are actual zero modules, not
unknown producers. Build `Tot^k = direct_sum_(p+q=k) C^(p,q)` with addressed
bases sorted lexicographically. Define on bidegree (p,q)

    D = h + (-1)^p v.

On an element x of that bidegree,

    D^2 x = h^2 x + (-1)^(p+1) v h x
                  + (-1)^p h v x + v^2 x = 0.

This is why commuting, not already anticommuting, input squares are the
required convention. Applying the sign twice to already signed source data
is rejected when the resulting unsigned-square equation fails. The total
matrices are assembled from the actual input blocks and their products are
independently rechecked. Arbitrary integer bidegrees are supported; the
finite displayed degree range includes intervening zero ranks. Coefficients
are Z or Q only; variance `chain` is rejected, not silently reindexed.

The one-dimensional unit square has ranks `(1,2,1)` and unsigned two-path
composite 2, while the signed total square is zero over Z. The native tensor
of two interval cochain complexes supplies ranks `(4,4,1)` and nontrivial
blocks. Data come from the primitive `mixed_interval_bicomplex()` constructor,
not its old publication gate. The new sorted degree-one basis exchanges the
two old blocks, so literal total matrices are checked against the archived
matrices using the explicit permutation `[2,3,0,1]`. This basis change is
retained in the receipt. No Frechet resolution, analytic sheaf, or infinite
direct-sum/product comparison follows from this finite bicomplex.

## finite_action_groupoid

The receiver checks closure, actual identity, two-sided inverses and all
associativity equations for the supplied finite group table. It checks each
action row is a permutation and every equation `g(hx)=(gh)x`. These are
data-level requirements, not names inferred from a claimed symmetry group.

Objects are the supplied labels; arrows are `(g,x):x->gx`. The hom set from
x to y is exactly `{g:gx=y}`; composition is `(h,gx) after (g,x)=(hg,x)`.
The action and group equations prove this is a groupoid. The constructor
returns all hom sets, all orbits, and an actual multiplication table and
inverse list for each representative stabilizer. Stabilizers are subgroups:
the identity fixes x, products of fixers fix x, and inverses of fixers fix x.
Orbit-stabilizer cardinality is independently checked for each component.

The native action is C2 by negation on the 25 elements of `F5^2` from
Work1839. Coordinates are explicitly indexed. There are 13 orbits, one
representative stabilizer C2 at zero and 12 trivial representative
stabilizers; the 24 nonzero objects have trivial isotropy. The source formula
is adapted into actual permutation rows and then validated independently.
No algebraic stack or infinity-groupoid realization is claimed.

## action_groupoid_comparison

A group homomorphism phi and phi-equivariant object map f induce
`F(g,x)=(phi(g),f(x))`. The code checks the homomorphism and equivariance
equations before considering any orbit comparison. For every ordered pair
(x,y) it computes the map

    {g: gx=y} -> {h: h f(x)=f(y)},    g -> phi(g).

The functor is fully faithful exactly when all these maps are bijections.
It is essentially surjective exactly when each target orbit meets f(X).
The receiver computes those conditions and the induced coarse orbit map
separately, returning explicit failed hom maps when full faithfulness fails.

For completeness, their conjunction is exactly equivalence of groupoids.
Necessity follows by a quasi-inverse. Conversely, for each target y choose
x_y and an isomorphism `alpha_y:F(x_y)->y`, which is possible by essential
surjectivity. Given `a:y->z`, full faithfulness supplies a unique preimage of
`alpha_z^-1 a alpha_y`; that defines the quasi-inverse on arrows, and unique
preimages prove preservation of identity and composition. The alpha_y give
a natural isomorphism to the target identity. Full faithfulness supplies
the corresponding source natural isomorphism. This proof is receiver-local;
the current audit does not output those optional quasi-inverse choices.

For the native fixed zero, the functor from its one-object C2 groupoid to
the one-point trivial groupoid induces a bijection on coarse orbits but
collapses two automorphisms to one. It is not faithful and not an equivalence.
Conversely, the free transitive C2 action on two objects is equivalent to
the trivial point through its unique forgetful functor: every hom set is a
singleton. Different ambient group orders alone therefore do not obstruct
equivalence of action groupoids. The output audits only the **supplied
functor**; failure does not generally rule out all other functors or decide
abstract groupoid equivalence.

## exterior_degree

For named generators `e_0,...,e_(r-1)` with strictly positive auxiliary
integer weights, an ordinary exterior Q-algebra has basis
`e_(i_1) wedge ... wedge e_(i_s)` indexed by strictly increasing subsets.
The requested degree-d piece is exactly the subsets whose weights sum to d.
The constructor returns those actual index lists. It is an ordinary
alternating exterior algebra; weights do not assert super-commutativity or
a free CDGA structure with even generators.

If r=0, the unique subset is empty and has degree 0. Hence `Lambda^0(0)=Q`
with unit and every positive-degree piece is zero. A claim that all positive
degree elements satisfy a property is consequently vacuous in that receiver,
while a demand for a nonzero positive-degree element fails. Zero dimension
does not make degree zero vanish. With weights `(1,1,2)`, degree 2 has the
two distinct basis elements `[2]` and `[0,1]`; equal weights never identify
different named generators. This constructor decides only finite degree
nonvacuity, not Hodge, Kahler, or realization hypotheses.

## Evidence, validation and authority

`adjudication/theory259/receivers-native-v1.json` pins the code, predecessor
publication and five source files. It retains all eleven actual native or
explicitly fresh inputs and full outputs. It includes nine native/adapted
cases and two fresh empty-generator degree controls. These are one
mathematical family per mechanism, not eleven independent discoveries or
training examples. Source mutations require a new versioned receipt rather
than rewriting this snapshot.

Run the focused suite with:

```sh
PYTHONPATH=apoly python3 -m unittest discover -s apoly -p test_theory259_receivers.py -v
```

The tests include 162 rational matrix/target instances, complete graph
cochain enumeration for seven shapes at moduli 1,2,4,6, integral Smith
matrix and inverse equations, bounded independent enumeration of integral
lifts **as a test**, both integral obstruction kinds, signed and unsigned
square controls, negative bidegrees, zero dimensions, nonfaithful and
nonfull functors, empty actions, changed group orders, and strict bool/float
and dimension rejection. Sage absence is tested as a dependency stop, not
an obstruction. No Lean status is claimed. Python assertions and exact
computational receipts are not kernel-checked proofs of the general
arguments above.

Residuals: unspecified native inputs remain requests; general finite
presented-module maps with torsion source/target are not this free-lattice
API; analytic/completed realizations, integral homology beyond graph
incidence, all abstract groupoid equivalences and generic atlas-to-port
bindings remain separate. The strongest successor is an exact finite
presented-module and chain-map receiver consuming verified Smith witnesses,
with comparable native realizations and retained coefficient guards.
