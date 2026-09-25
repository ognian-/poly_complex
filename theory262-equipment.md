# Theory262 — finite comparison cells and residual universal constructions

Baseline: `a2a15ffcd221b500a7f80146a6ccfe6a7800609e` (Theory261).
Implementation: `apoly/theory262_equipment.py`; exact controls:
`tests/test_theory262_equipment.py`; receipt: `theory262-equipment.json`.
This is finite ordinary Set-valued mathematics, independently reconstructed
from explicit tables. It is not an enriched model-category executor or a
global atlas equipment. `automatic_promotions=0`.

The inherited Theory260 receiver supplies validated immutable finite
categories, functors, profunctors, and balanced coend quotients. The present
contribution adds noninvertible comparison data and constructive universal
properties; it does not replay the former category/composition tests merely
as a trust ritual. Theory147's equipment/mate contracts remain predecessors.

## 1. Cells, pasting, and a real mate correspondence

Throughout, `P:A→B` means `P:A×B^op→Set`. The composite of `P:A→B` and
`H:B→C` is `H⊙P`, with representatives `[b,p,h]`. A transformation `t:P→Q`
is a total family of functions `t_(a,b)` commuting with both actions. It
need not be injective or surjective. The constructor checks every component
type and both naturality equations, and copies the data into read-only maps.
The `as_bijection` method separately checks the stronger condition.

A square from `P:A→B` to `Q:C→D` with vertical boundaries `F:A→C` and
`G:B→D` consists of

    s_(a,b):P(a,b) → Q(Fa,Gb).

Its equations are `s(P(f,b)p)=Q(Ff,Gb)s(p)` and
`s(P(a,g)p)=Q(Fa,Gg)s(p)`, with the endpoint indices retained. Vertical
pasting is composition of the component functions and boundary functors.
Horizontal pasting sends

    [b,p,r] ↦ [Gb,s(p),t(r)].

For an intermediate arrow `g:b→b'`, naturality of the two squares sends
the two coend-generator representatives to the corresponding generator
for `Gg`. Hence this map descends. Naturality at the outside boundaries
follows from naturality of the original squares. Both ways around the
interchange equation send a raw representative to the same raw image, so
interchange holds after quotienting. The implementation checks *every*
representative of each class before accepting its image. Whiskering is
horizontal composition with the appropriate identity transformation.

For the square above, its companion mate is a transformation

    G_* ⊙ P → Q ⊙ F_*.

On a representative `[b,p,k:d→Gb]` it has the value

    [Fa,id_Fa,Q(Fa,k)s_(a,b)(p)].

Conversely, evaluate a proposed mate on `[b,p,id_Gb]`. If its image is
represented by `[c,h:c→Fa,q]`, apply `Q(h,Gb)` to `q`. Coend balance makes
this independent of representative. Starting with a square gives it back
by the identity action. Starting with a mate gives it back by naturality
in `d` and the coend relation identifying `[c,h,q]` with
`[Fa,id_Fa,Q(h,d)q]`. Thus this is an actual bijection between square data
and mate data, not a claim that a particular mate is invertible. The API
constructs both directions and tests their round trips.

For an ordinary functor `F:A→B`, the companion/conjoint adjunction is
also explicit. Its unit sends `h:a'→a` to
`[Fa',Fh,id_Fa']`; its counit sends `[a,q:Fa→b,p:b'→Fa]` to `q∘p`.
The same coend relation proves balance. In either triangle a representative
is taken to one with a newly inserted identity and then evaluated back to
itself. The tests compose the actual associator, unitor, unit and counit
maps to check both triangle identities, including nontrivial isotropy.
This horizontal adjunction does **not** assert that `F` has a vertical
right adjoint. Ordinary functor transformations are separately validated;
their companion transformations use postcomposition by their components.

## 2. Right internal Hom: exact construction, not a missing-producer oracle

Given `H:B→C` and `Z:A→C`, define

    K(a,b) = Nat(H(b,-), Z(a,-)).

These are natural transformations of finite presheaves on `C`. Each element
is stored as its complete ordered value tuple on the pairs `(c,h∈H(b,c))`,
not as a fiber cardinality. Enumerate all such component functions and keep
exactly those satisfying, for each `g:c→c'` and `h∈H(b,c')`,

    phi_c(H(b,g)h) = Z(a,g)(phi_(c')(h)).

An `A`-arrow acts by postcomposition with the left action of `Z`; a
`B`-arrow acts contravariantly by precomposition with the left action of
`H`. Those actions preserve the displayed equation because left and right
actions of each profunctor commute. Their identity, composition and mutual
commutation laws follow by function composition; the resulting *entire*
profunctor is then independently validated by the inherited table checker.

Evaluation is

    ev:H⊙K → Z,       [b,phi,h] ↦ phi_c(h).

For `g:b→b'`, precomposing `phi` by `H(g)` shows equality of the evaluations
on the two balancing representatives. Its `A`-naturality is the definition
of postcomposition, and its `C`-naturality is the presheaf equation above.
The implementation retains the evaluation transformation and verifies its
value on all representatives.

For every supplied `X:A→B`, a transformation `alpha:H⊙X→Z` transposes to

    beta_(a,b)(x)_c(h) = alpha_(a,c)([b,x,h]).

Right `C`-naturality of `alpha` gives naturality of each function `beta(x)`;
left `A`-naturality gives the left transformation equation for `beta`.
For `g:b→b'`, the generator relation `[b,X(g)x,h]=[b',x,H(g)h]` gives
the right transformation equation. Conversely,

    alpha = ev ∘ (H⊙beta)

is natural. Substitution into either formula is literally the identity on
each `x,h` or each raw coend representative. Therefore

    Nat(H⊙X,Z) ≅ Nat(X,K)

with constructed inverse maps. The public transpose additionally verifies
its round trip; the residual-search wrapper verifies the other round trip.
The tests exhaust both sides on small nontrivial action examples. A useful
separator is a regular `C2` presheaf versus a two-element trivial presheaf:
only two of the four set functions are natural. Ignoring the arrows would
produce the wrong internal Hom.

`right_internal_hom` spends one candidate unit for each complete proposed
row-function family. A budget stop returns the next candidate and the tested
families with their first naturality failure; it returns **no partial K**.
The empty function is a real candidate and consumes one unit. If a source
fiber is nonempty and a necessary target fiber empty, there are no function
candidates; that empty result can be exact at budget zero. Empty categories
and `None` labels are covered separately.

`backward_residual` first constructs K within its explicit budget, then
enumerates component functions `X→K` within a separate search budget. It
retains the actual beta, alpha, K, evaluation, and candidate trace. A found
map need not be an equivalence, an adjunction, a representation, or even
nonconstant. An exhausted map search proves only that the *supplied finite
objects* admit no natural comparison of this direction. A budget stop says
neither that nor a global no-path. This kernel uses structural table equality;
the parent object-bound wrapper must retain distinct occurrence IDs even
when two supplied occurrences have equal tables. This work does not assert
a search-efficiency gain over forward enumeration.

## 3. Finite weighted colimits and pointwise Kan extensions

A finite covariant Set diagram `D:C→Set` is represented as a profunctor
`D:C→point`. For a weight `W:A→C`, the ordinary weighted colimit is

    L(a) = (coproduct_c W(a,c)×D(c))/balance.

For another `T:A→Set`, a supplied family `lambda_(a,c)(w,d)∈T(a)` must
respect every intermediate-arrow balancing equation and be natural in A.
Balance gives a unique function on each quotient, because every class has
a representative. A-naturality says precisely that these functions form a
natural transformation `L→T`. Conversely, compose a natural transformation
with the quotient projections to recover the family. `factor_cocone`,
`expand_cocone`, and `check_unique_factor` implement these operations and
reject unbalanced or nonnatural data rather than treating pointwise maps
as cocones.

For `J:C→A`, choose `W(a,c)=A(Jc,a)`, the conjoint of J. Then

    (Lan_J D)(a) = integral^c A(Jc,a)×D(c).

The unit sends `d∈D(c)` to `[c,id_Jc,d]`. Given
`eta:D→T∘J`, the unique factor sends `[c,h:Jc→a,d]` to `T(h)eta_c(d)`.
Naturality of eta supplies balance. Evaluating at identity arrows recovers
eta; naturality of any proposed factor shows that its values on all other
representatives are forced by those identity values. This proves and
constructs the Kan universal property, not merely its objectwise sizes.
`LeftKanWitness` includes the unit and both operations. The tested inclusion
of the initial point of `[1]` extends a two-set to a constant two-set, whereas
inclusion of the terminal point gives an empty value at the initial object.

For composable finite weights W,V and D, the two iterated weighted coends
are related by the exact inherited associator. Flattened tuples generate
the same balancing relation; `weighted_fubini` returns both constructions,
their intermediate quotients and the checked natural bijection. This is an
ordinary finite all-weights Fubini reconstruction. It imports neither a
homotopy-colimit theorem nor existence of a geometric colimit.

## 4. Finite families: separate origin, no blanket cut equivalence

This pilot extends the Theory260 cut-source inference, not a theorem that
Leoncini's paper newly supplies. Suppose each row P(a,-) is presented by a
finite family `(r_j,u_j)` with `u_j∈P(a,r_j)`. Its Yoneda map is

    theta_(a,b): coproduct_j B(b,r_j) → P(a,b),
    (j,h) ↦ P(a,h)u_j.

The constructor checks bijectivity at every b. For an arrow `f:a→a'`, the
image `P(f,r_j)u_j` has a unique inverse `(k,t:r_j→r'_k)` under theta.
This is the exact transport of summand j. On `(j,h)` it is `(k,t∘h)`:
the commuting actions prove this formula. Uniqueness proves identities and
composition of these transports. The implementation retains the transport
and validates the reconstructed profunctor and natural bijection.

The summand function `j→k` need not be bijective: two source summands can
coalesce under a perfectly valid natural map. Therefore this general pilot
does not silently infer the stronger compatibility bijections of an
admissible-cut theorem. Overlapping cones are rejected by the fiberwise
bijection check; multiplicity is never Booleanized. The positive two-branch
row is a family of size two but is not singly representable.

`family_representability` enumerates subsets of all possible `(r,u)` pairs
up to a supplied family-size bound. A valid direct-sum representation
cannot repeat a pair, since the two copies of its identity would have the
same image. Thus subset enumeration loses no solution at the stated size
bound, up to summand ordering. A negative records that bound and the finite
target; an unfinished enumeration records the next candidate. Nothing here
constructs the general derived equivalence of a cut or its chain functor.

## Source and authority boundary

The already inspected official source is Giuseppe Leoncini,
[arXiv:2609.28435v1](https://arxiv.org/html/2609.28435v1): §§2.1–2.2,
3.3.1, 4.1, and 4.4 inform the comparison/universal-property interfaces.
Its model-category, projective-structure, local cofibrancy/fibrancy and
derived representability hypotheses remain source-scoped. The executable
and proofs above are ordinary finite reconstructions. No derived
replacement, arbitrary enriched natural-map decision procedure, completed
Roos comparison, or FilteredSPC positive-gain certificate follows from them.
The terminal-unit finality theorem is not invoked for chain complexes.

The cut-family origin is the inherited `theory260-multirepresentable-cut.md`
and its separately pinned cut-source intake; positive incidence on B requires
the opposite-target variance adapter before using this presheaf interface.
No new source was downloaded or mirrored for this bounded implementation.

## Validation and remaining debt

Run `PYTHONPATH=apoly python -m unittest discover -s tests -p
test_theory262_equipment.py -v`. The 24 tests include all laws used above,
noninvertible maps/mates, wrong boundaries, action-sensitive hostiles,
coend balance, exact triangle identities, universal-property round trips,
explicit budget boundaries, empty objects, and branching/overlap controls.
These are exact finite checks plus the displayed proofs, not Lean proofs or
an independent mathematical review. Parent campaign integration owns the
blind/corpus/policy lanes, independent review, and any authoritative atlas,
grammar or coordinate changes. The next mathematical boundary is an actual
derived/enriched receiver and its coherence/realization data, not relabeling
these finite objects as weak enrichment.
