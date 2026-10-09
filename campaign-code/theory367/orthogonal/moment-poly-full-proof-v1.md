# An actual integral moment/poly correspondence with retained fibres

This is a root construction on the unchanged original cubical carrier
`X=T4^(3)`, with cell counts 81,324,486,324 and no original four-cells.
The primary moment source and actual parent searches were frozen before
constructor selection. The target here is the ordinary oriented manifold
`L=S1×S2`; its identification with an actual moment Lagrangian does not
identify its ordinary cochains with a Floer or response receiver.

Choose distinct ordered axes `(i,j,k,l)`, a sphere orientation `e=±1`,
and an omitted ambient four-cell root. Give each circle the cellular map
to the one-cell circle which collapses its first two edges and traverses
the last edge with degree one. On the `(j,k)` torus, first make these
circle collapses, then collapse the one-skeleton of the minimal torus.
The quotient is an oriented sphere. The product of this sphere map and
the circle map on axis `i`, ignoring axis `l`, is an actual continuous
cellular map `g:X→L`. It extends to T4 but its restriction has the actual
original source, and adds no differential to X.

Let `xi_I` be the cubical cut cocycle: it is one on a cell with exactly
the sorted axes I and initial vertex coordinate two on every axis in I,
and zero otherwise. The circle and torus quotient construction gives
`g*a=xi_i`, `g*b=e xi_j cup xi_k`, and
`g*(a cup b)=e xi_i cup xi_j cup xi_k`. The signs are the Koszul signs
of the displayed ordered axes. Direct evaluation of the cubical Serre
diagonal gives `xi_I cup xi_J=sign(I,J) xi_(I union J)` for disjoint
axes and zero for intersecting axes. The addressed rows in
`moment-poly-matrices-v1.json` are thus the cellular chain map and its
transpose, not just an unmarked Smith normal form. Every boundary,
target cup identity and selected cycle pairing is checked by
`moment_poly_constructor_v1.py`.

The integral homology ranks of X are 1,4,6,84. In degree three the
existing necessary input basis consists of four coordinate torus cycles
and eighty actual retained cycles `B_v=d_ambient(cell_v)`. These B_v
are not boundaries in X. The selected root chooses which one of the
eighty-one ambient cells is omitted from this basis. The checker pairs
all eighty-four cycles with their marked integral duals, all 7056
pairings; no ambient differential is inserted into X.

The map is surjective on homology. Its full kernel has primitive ranks
3,5,83. In degree one it consists of the three unused coordinate circles;
in degree two, the five unused coordinate two-tori; in degree three,
all eighty B_v and the three unused coordinate three-tori. These are
actual original chains in the matrix packet. Dually the cohomology
pullback is primitive injective with cokernel ranks 3,5,83.

## All retained module choices and the unavoidable product defect

In each positive degree write `H^d(X)=g*H^d(L) direct-sum K_d` using
the marked basis. Every unital graded module retraction is specified
uniquely by the arbitrary homomorphism `A_d:K_d→Z`. Thus the complete
choice fibre is `Z^3×Z^5×Z^83`, not just its zero representative.
The complement belonging to A is the graph `k-g*A(k)`. Integral
duality gives the corresponding homology sections with the same choice
data. The finite port accepts all 91 literal integer parameters within
its declared coefficient resource bound; the mathematical family has no
such bound. Changing the marked root or axes changes the coordinates
and must be retained, rather than silently canonicalized away.

Every one of these module retractions fails to be a ring map. Since
`g*b=e xi_j cup xi_k`, the retraction of `xi_j cup xi_k` is `e b`.
Both retracted degree-one factors are multiples of a, whose square is
zero. The defect is therefore the nonzero class `e b`, independently
of all 91 parameters. More generally every ring map from the exterior
degree-one generated part of X to L kills its degree-two products, so
no ring retraction of this g* exists. If a continuous section of g
existed its cohomology pullback would be such a ring retraction. Hence
the actual g has no continuous section. This obstruction does not
forbid the following correspondence.

## An oriented span supplies a genuine degree-zero response

Let P be the coordinate three-torus on `(i,j,k)`, and let `j:P→X`
be its actual cellular inclusion. The restriction `q=g j:P→L` has
degree e in the standard ordered orientations. Choose the orientation
of P consistently with e, so that q has degree one. The actual
manifolds P and L have integral Poincare duality. Define
`q^!=PD_P q* PD_L^-1`. Then the response of the span is
`s=j_* q^!:H_*(L;Z)→H_*(X;Z)`. The projection formula, evaluated on
the fundamental classes, gives `q_* q^!=id`, hence `g_* s=id`.
The addressed coordinate cycles in the packet represent this s.
Poincare duality is used only on P and L; X is not declared a manifold.
In cohomology the corresponding response `q_* j*` is the zero-parameter
module retraction just described. Its multiplication defect is retained.
This is a real oriented span, without a reverse continuous map, a
Fukaya quilt, or an unspecified formal correspondence matrix.

## Producer growth and its exact universal ceiling

The 24 ordered axis choices and two orientations give 48 actual maps
and spans. Their integral producer images span all four degree-one,
all six degree-two, and all four coordinate degree-three classes,
primitively. The finite checker records the ranks 4,6,4, not 84.
This loss is universal for ordinary maps to the unchanged L: for every
continuous `f:X→L`, `f*(ab)=f*a cup f*b`. Here H1 and H2 of X are
the torus exterior groups, and their product lies in the rank-four
coordinate H3 sublattice. It annihilates all eighty B_v. Thus no family
of ordinary L-target maps can observe these eighty original classes by
pulling back the top target class. Different targets, higher operations,
or native recorder effects are precise reopening conditions.

The family supports the geometric compiler with actual maps, marked
chains, umkehr variance, orientations and full splitting fibres. For
fold compilation it supplies a finite ordinary comparison, but no
identification between an initialized recorder state and an X cell,
nor higher Work2 filler transport. These missing adapters remain open.

## Quantum and categorical boundary

The moment paper's transformation and unobstructedness assumptions,
including the actual Hamiltonian carrier, spin/orientation choices and
fundamental-group condition, remain source guards. Ordinary `b^2=0`
on L does not imply the Floer product has this relation. If a proposed
quantum receiver has `b*b=q unit` with q nonzero and invertible, any
unital product-preserving adapter sending b to the ordinary cut class
fails: its square is zero whereas the image of q unit is nonzero.
This is a conditional guard rejection, not a computation of HF(L,L).
An actual Floer/categorical adapter, common potential and Maslov data
are still required. The four standing benchmarks are not discharged.

Authority: written receiver-local topology and integral derivation with
finite exact addressed checks. It is not a Lean-verified geometric
theorem. Automatic promotions remain zero. All seven inherited tests
receive outcomes: marked g, full lost lattice, all module/ring choices,
genuine span and producer family are supplied here; quantum response
and native fold adapters retain the precise obligations above.
