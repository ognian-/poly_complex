# Theory260: finite ordinary profunctor composition and comparison

Baseline: `b1482742c`. This receiver-local contribution adds finite ordinary
category tables, Set-valued profunctors, coend witnesses, representability
reconstruction, and carefully separated comparison tests. Its code is
`apoly/theory260_equipment.py`; its recovery packet is
`adjudication/theory260/equipment-recovery-v1.json`. No atlas/grammar promotion
is performed here: `automatic_promotions = 0`.

## Source boundary

The pinned source is Giuseppe Leoncini,
[formal weakly enriched category theory, arXiv:2609.28435v1](https://arxiv.org/html/2609.28435v1),
posted 23 September 2026 and directly inspected on 25 September 2026.
Section 3.0.1 assumes a symmetric monoidal model category with cofibrant unit
and suitable projective enriched functor model structures. The categories in
the equipment are locally fibrant-cofibrant. Definitions 3.8/3.12 use a
localization of enriched left Quillen functors and derived representability;
Lemma 3.13, Definition 3.14, and Theorem 3.15 establish composition and the
equipment. Theorem 4.16 additionally uses the terminal-unit context and
contractibility of specified realizations. Proposition 4.22 tests
representability in a homotopy presheaf category for weak adjointness.
These general enriched statements remain **source-scoped**. The code does
not implement model structures, cofibrant replacement, Quillen functors,
localizations, arbitrary nerve contractibility, or a global atlas equipment.
The following ordinary finite results are independent elementary
reconstructions, not a computational proof of those enriched theorems.

## Actual finite data and variance

A category consists of finite sets of objects and arrows, total source and
target maps, designated identities, and a composition table containing
exactly the composable pairs. The table entry `(g,f)` means `g after f`.
Validation checks types, both identity laws, and every associativity triple.
Functor validation checks endpoint maps, identities, and all compositions.
Tables are copied and made read-only, so later caller mutation cannot alter a
validated input. No order, freeness, or thinness of the category is assumed.

Our convention is

\[
P:A\times B^{op}\longrightarrow\mathrm{Set}.
\]

For `f:a→a'`, the left action maps `P(a,b)→P(a',b)`. For `g:b→b'`,
the right action maps `P(a,b')→P(a,b)`. Every fiber and every action value is
materialized. Validation checks exact action domains and codomains,
identities, composition in the stated variances, and commuting left/right
actions. A `NaturalBijection` checks bijectivity on every fiber, both
naturality equations, and its explicit inverse.

## Coend construction and universal witness

For `P:A→B` and `Q:B→C`, `coend_compose(P,Q)` forms

\[
(Q\odot P)(a,c)=
\left(\coprod_{b\in B}P(a,b)\times Q(b,c)\right)/\sim.
\]

For every arrow `g:b→b'`, `p∈P(a,b')`, and `q∈Q(b,c)`, the generating
equation is

\[
(b,P(a,g)p,q)\sim(b',p,Q(g,c)q).
\]

The implementation preserves the raw triples, all generating equations,
every equivalence class, and the raw-to-class projection. Classes are
computed as undirected connected components of the generator graph, not
identified merely by fiber cardinalities. Its output action checks every
representative of every class: all images must land in a single target
class. It then validates the entire resulting profunctor.

For an arbitrary set `T`, a function from the raw triples to `T` is balanced
exactly when its values agree on the generating equations. Agreement then
propagates along every finite generator path. Consequently assigning the
common value to a class is well-defined and factors the function through
the quotient. The projection is surjective, so this factor is unique.
`factor(a,c,balanced_map)` constructs it, rejects unbalanced maps, and
checks its value on every raw element. `check_factor` tests a supplied
factor against that unique result. The proof applies to every codomain,
not just the two-element test codomain. Empty raw fibers have the unique
empty factor.

Discrete intermediate categories have only identity relations, so this
reduces to addressed fiber-product composition of finite correspondences.
This is the precise ordinary discrete adapter to the existing finite-span
lane, not a declaration that every native relation already supplies
category actions. For a one-object `C2` intermediate category, regular
right and left two-element actions instead give four raw pairs and two
quotient classes. Thus intermediate-arrow relations are observable.

## Units, associativity, and companions

The identity profunctor is `I_A(a,b)=A(b,a)`. The unit comparison maps are

\[
[b,h:b\to a,p]\longmapsto P(h,c)p,
\qquad
[b,p,h:c\to b]\longmapsto P(a,h)p.
\]

Their inverses choose the appropriate identity arrow. The generator
relation identifies any representative with that identity representative;
the action laws prove naturality. `unitors` constructs these maps and
checks all fibers and both action directions.

The associator sends

\[
[c,[b,p,q],r]\longmapsto[b,p,[c,q,r]].
\]

Relations arising from arrows in `B` and `C` generate the same quotient of
the same flattened tuples `(b,c,p,q,r)`, regardless of parenthesization.
Hence the displayed map is well-defined and has the reverse reassociation
as inverse; endpoint actions are unchanged. The implementation checks all
outer representatives and all their inner representatives before accepting
a value. For four factors every path around the pentagon preserves the
flattened four-tuple; for a unit the triangle reduces to its action law.
This proves the ordinary coherence identities. The current executable API
checks natural associator/unit maps, not an independently implemented
general double-category square or pentagon engine.

For a functor `F:A→B`, its companion is

\[
F_*(a,b)=B(b,F(a)),
\]

with postcomposition by `F(f)` and precomposition by `g`. For `G:B→C`,
`companion_comparison(F,G)` sends `[b,h,k]` to `G(h)∘k`. An inverse uses
`b=F(a)` and `h=id`. The relation for `h` identifies every representative
with this choice, giving an explicit natural bijection with `(GF)_*`.
Its conjoint, also constructed, is `F^*(b,a)=B(F(a),b)`. The familiar
ordinary horizontal adjunction is not a claim that every conjoint is
representable by a vertical functor.

## Representability with a genuine decision boundary

For each `a`, search pairs `(r,u)` with `r∈B` and `u∈P(a,r)`. The candidate
defines the entire Yoneda map

\[
\theta_{a,b}:B(b,r)\longrightarrow P(a,b),\quad
h\longmapsto P(a,h)u.
\]

This map is automatically natural in `b`, and the checker tests that all
its components are bijections. This search is complete: given any natural
bijection `B(-,r)≅P(a,-)`, choose the image of `id_r`; naturality forces
exactly the displayed formula. Thus no unenumerated permutation or
isomorphism can escape exhaustive universal-element search.

Once `(r_a,u_a)` is chosen for each `a`, define `F(a)=r_a`. For `f:a→a'`,
define `F(f):r_a→r_a'` as the unique arrow whose image under
`θ_(a',r_a)` is `P(f,r_a)u_a`. Such an arrow exists uniquely by
bijectivity. The commuting actions imply

\[
\theta_{a',b}(F(f)h)=P(f,b)\theta_{a,b}(h).
\]

Applying uniqueness to identities and composites proves that `F` is a
functor. The same equation proves the second naturality direction.
The implementation independently validates this reconstructed functor
and the resulting `F_*≅P`, returning both maps of every bijection.

Each candidate consumes one explicit budget unit. A spent budget returns
`budget_stop` with the next untested candidate and a reopening condition.
`not_representable` is returned only after exhausting every universal
element of a failing row in the supplied finite category. That exact finite
negative does not exclude representations in a changed or enlarged target.
Empty source categories are represented uniquely even at budget zero;
nonempty source with empty target is not represented. Merely matching
cardinalities is insufficient: the two-element trivial `C2` presheaf has
the same fiber size as its representable but fails the action-compatible
Yoneda test.

Applying the same test to `conjoint(F)` gives the ordinary finite
right-adjoint criterion `B(F(-),b)≅A(-,R(b))`. This is an ordinary
reconstruction, not the derived test of source Proposition 4.22.

## Three distinct comparison questions

`comma_category(F,b)` explicitly constructs `b↓F`: objects are `(a,h)`
with `h:b→F(a)`; an arrow from `(a,h)` to `(a',h')` is an arrow `f:a→a'`
such that `F(f)h=h'`. It validates the resulting category table.

Ordinary finality holds exactly when every comma category is nonempty and
connected. For sufficiency, extend any cocone on `D∘F` to an object `b`
using any `h:b→F(a)` and the composite `D(b)→D(F(a))→x`. A comma arrow
makes the two choices equal; connectedness makes all choices equal.
Precomposition of comma objects proves naturality in `b`, and nonemptiness
gives uniqueness. For necessity, apply preservation to the Set-valued
diagram `B(b,-)`: its colimit over `B` is a singleton, while its colimit
over `A` is exactly the set of components of `b↓F`.

The homotopy checker is deliberately partial. An explicit terminal object
of each comma category supplies a unique-arrow natural transformation
from the identity functor to a constant functor; its nerve contracts.
These witnesses therefore certify homotopy finality. Empty or disconnected
commas disprove it through `π0`. Connected commas without a terminal
witness return `unknown`, even when a different contraction exists. A
three-object poset with an initial object and no terminal object is a
tested positive mathematical example for which this conservative engine
correctly returns `unknown`.

Separately, `functor_comparison` checks full faithfulness on every hom-set
and essential surjectivity using actual inverse-arrow pairs. It does not
substitute a coarse orbit count for isotropy-sensitive comparison.

## Frozen separators and validation

The two-point discrete category collapsing to a point has an accepted
Theory259 integral zeta restriction: the indicator column is `(1,1)` and
both zeta matrices are identities of their respective sizes. Its sole
comma has two components, so the functor is neither ordinarily nor
homotopy final. Zeta restriction is not a finality certificate.

The free `C2` action on two points and the trivial action on one point both
have one coarse orbit. The first action groupoid has exactly one arrow
between any pair and trivial isotropy; its map to a point is an equivalence
and terminal-comma certified. The second has isotropy `C2`; its map is not
fully faithful but is ordinarily final. The implemented homotopy test
returns `unknown`. Independently its nerve has fundamental group `C2`:
the nonidentity loop has the relation `s²=1` and survives the homomorphism
to `C2`. Thus its comma is not contractible. This elementary additional
obstruction is a prose result, not a capability silently attributed to
the terminal-only executable checker. The recovery packet includes fresh
inputs through the native Theory259 `action_groupoid_comparison` receiver;
its full-faithfulness/equivalence results agree with this new table kernel.

Finally a profunctor between two point categories with four elements in
its only fiber has Boolean support equal to a graph of a function. The
only representable has one element. Exhausting all four universal-element
candidates therefore proves nonrepresentability in this discrete Set
receiver, while retaining the multiplicity forgotten by Boolean support.

Run `PYTHONPATH=apoly python -m unittest test_theory260_equipment -v`.
Seventeen tests include malformed associativity, reversed functor types,
missing actions, nonfunctorial actions, noncommuting actions, nonnatural
fiberwise bijections, empty categories, budget stops, coend balance,
exhaustive factorization uniqueness into a two-element set, companion
comparisons, and both nontrivial and discrete composition. A bounded sweep
checks all eight labelled `C2` actions on at most three points, their 64
balanced products against a direct orbit invariant, and 512 associators.
Using
`python -m unittest apoly/test_theory260_equipment.py` is not equivalent in
this environment: it imports the optional SymPy-dependent package initializer.

Remaining debt: general natural transformations/squares and their API,
larger canonical comparison suites, richer certified nerve contractions,
and any chosen enriched/model-category receiver need separate work. The
finite tests and prose proofs do not grant a native realization or a
global atlas equipment. Benchmark, corpus, and trajectory-policy integration
belongs to the parent campaign; this bounded packet does not claim those
lanes ran within its own implementation subtask.
