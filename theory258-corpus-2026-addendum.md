# Theory258 — post-freeze 2026 primary-source addendum

Role: exact-source reader with an orthogonal finite-incidence adapter. This
reading started after the 547-record observer ledger was frozen and after
the root campaign's blind packet. No Theory258 held-out question, key or
development deck was read. The assistant mirror was read-only; no downloads,
metadata updates or source writes occurred. `automatic_promotions=0`.

## Source identity and read boundary

Jens Niklas Eberhardt, *Condensed configurations and valuative matroid
invariants*, arXiv:2609.20903, source title dated September 16, 2026. The
mirror metadata omits a version suffix; the repository's already pinned
Theory228 inventory identifies this exact archive as v1. That identity is
content-addressed here, not inferred solely from the unsuffixed directory.

All paths below are relative to `/home/ogi-agent/github/poly_complex`.

| Read source | SHA256 |
|---|---|
| `../poly-assist/sources/arxiv/2609.20903/source.tar` | `e98d63ed244c869f98f69003d15989e0e5e3186e7fb64491ebc0f575f79e01f9` |
| `../poly-assist/sources/arxiv/2609.20903/source/main.tex` | `e48def6658e3342dfca832a76702d3fabf8e253c0a5b238f520b59842d32dfbc` |
| `../poly-assist/sources/arxiv/2609.20903/source/Inhalt/title.tex` | `63afd5ca012a5e95d4df6519e3783fbff6d52a59203280683495227ce97cd2d9` |
| `../poly-assist/sources/arxiv/2609.20903/source/Inhalt/condensed-configurations.tex` | `bf85792bad06d67fee803aea75a545a9d8a228934ebc88f91a8cccaf06630ff0` |
| `../poly-assist/sources/arxiv/2609.20903/source/Inhalt/schubert-expansion.tex` | `742a91289a303e95f49ee0cc96d89ed719cd4e245e86f7725d0b566313bf4ee0` |
| `../poly-assist/sources/arxiv/2609.20903/source/Inhalt/intro.tex` | `9d6283e85a0407474162724c5a91947254434ad38389301cf0b2de9e3a81cf76` |
| `../poly-assist/sources/arxiv/2609.20903/source/Inhalt/schubert-evaluations.tex` | `6dc1db930bb19639889efee43ba61fce3cfcfbef85161b579cfdaeb8788846ba` |

The archive was hashed, not extracted or rewritten. `main.tex`, the title,
introduction, both complete proof sections (38 and 190 lines), evaluation
section and macro definitions were read. The Golay and Steiner computational
sections were not reread; no Golay polynomial/discriminant calculation was
replayed. This is a fresh primary-source reading, not a claim to discover a
previously unseen paper: the paper was already present in the repository's
Theory228 literature history.

## Exact source statement and load-bearing assumptions

The definitions in `condensed-configurations.tex:5–38` start with a finite
matroid having no loops or coloops and its cyclic-flat lattice. A block
partition must preserve each flat's rank and cardinality. Crucially, for
blocks B,C, the number of X in B contained in Y must be independent of the
choice of Y in C. Call that number A(B,C). Equal rank/cardinality labels
alone do not establish this condition. An automorphism-orbit partition
supplies it, but a general proposed quotient needs a direct certificate.

In rank order, A is upper unitriangular over Z. The lemma
`lem:condensed-moebius` (`schubert-expansion.tex:11–52`) identifies its inverse
with sums of cyclic-flat Möbius values over each source block, for a fixed
target flat. The proof expands A times the proposed block-sum column and
uses the defining interval convolution identity; it is not spectral
averaging and divides by no block size.

Theorem `thm:Schubert-expansion` (`schubert-expansion.tex:79–150`) then writes
an isomorphism-invariant matroid valuation with values in an abelian group
as a sum over strict block chains from the empty flat to the whole ground
set. A chain coefficient is the product of the negatives of the relevant
inverse-matrix entries. Rank/cardinality labels identify the associated
Schubert matroid up to isomorphism. Integer coefficients act on the abelian
target group by repeated addition and additive inverse; no field or rational
averaging hypothesis is needed.

The proof uses the cited Hampe/Ferroni cyclic-chain expansion and Panzer
factorization as dependencies; those papers were not independently rebuilt
in this lane. For covaluations, the subsequent corollary includes the
additional sign `(-1)^(c(M)-1)`, where c(M) counts connected components.
Omitting this sign outside the connected case changes the formula.

These source conclusions do not recover a labelled matroid, arbitrary
functions on matroids, its automorphism action, or a native proof-history
fibre. They concern the stated (co)valuative observers. Neither the word
"condensed" nor an incidence matrix identifies this construction with
condensed/solid mathematics, completed tensor products, or a Chow cycle
producer for a smooth projective variety.

## Independently reconstructed finite interface

The source suggests a smaller reusable test, separate from the matroid
valuation theorem. Let P be a finite poset, q a partition into nonempty
blocks, and I the inclusion of block-constant Z-valued functions into
functions on P. Let the zeta operator be

`(Z f)(y) = sum_(x<=y) f(x)`.

With A indexed as source block B, target block C, the necessary and
sufficient condition for Z to preserve block-constant functions is exactly
constancy of the counts `#{x in B : x<=y}` as y ranges over C. Applying Z
to the indicator of each B proves necessity; linearity proves sufficiency.
In that case

`Z I = I A^T`.

If the block order makes A upper unitriangular, both inverse operators exist
integrally, and multiplying the displayed identity gives

`Z^(-1) I = I (A^T)^(-1)`.

The transpose is essential: the source paper's incidence convention has
source blocks in rows, whereas Z acts on column-valued functions by summing
lower elements. These identities give an exact finite linear observer
restriction. They do not invert the underlying set quotient or supply an
operation-table congruence, multiplicative structure, or chain homotopy.

An independent integer-arithmetic check used the Boolean diamond
`P={empty,{1},{2},{1,2}}` with blocks bottom / two atoms / top. It verified
`Z I = I A^T` and A times its displayed inverse equals the identity:

```
A     = [[1,1,1], [0,1,2], [0,0,1]]
A^-1  = [[1,-1,1], [0,1,-2], [0,0,1]].
```

This is a four-element finite poset fixture, not an assertion that this
specific diamond is a loopless/coloopless cyclic-flat receiver. The general
linear argument above, not the finite example count, establishes the
conditional finite-poset identity. Root adjudication remains required before
it becomes an authoritative atlas theorem.

## Concrete proposal and cheapest falsifier

Proposed interface: `BlockConstantIncidenceRestriction`.

Inputs are a finite addressed poset, an actual partition, all per-target
downset-count vectors, a declared block order, and the coefficient receiver.
The checker rejects any two target elements in one block with different
count vectors. It also verifies unitriangularity before exporting an integral
inverse. The output would retain q, I, Z, A, inverse matrices, the exact
intertwining square, rank/cardinality labels where relevant, and the original
element addresses as a loss sidecar.

An adapter into a matroid valuation evaluator additionally needs an actual
cyclic-flat lattice, no-loop/no-coloop scope, constant rank/cardinality,
the labelled Schubert-chain objects, and a separately authorized evaluator
for the chosen isomorphism-invariant valuation. An arbitrary block matrix
or abstract finite-poset fixture supplies none of those extra inputs.

The cheapest falsifier is already explicit. Consider the subset-poset

```
empty, {1}, {3}, {1,2}, {1,3}, {1,2,3}
```

and merge the two singleton elements into B, and the two two-element sets
into C. Both source elements have rank/cardinality 1, and both target
elements have rank/cardinality 2. Yet `{1,2}` contains only one element of B,
whereas `{1,3}` contains two. On the block indicator, Z therefore has values
1 and 2 inside the same proposed target block. The finite check confirmed
this count mismatch. Any receiver that accepts this fold from labels alone
fails the proposed interface.

Do not promote the hostile poset to a matroid example: its role is to refute
the generic inference from equal labels to incidence compatibility. A native
matroid client must itself satisfy the matroid and cyclic-flat guards.

## Advisory disposition and successor

The 2026 source is source-verified on the exact definition, inversion lemma,
and Schubert-expansion proof mechanism, with historical dependencies retained.
The small Z-linear interface was independently derived and checked on one
positive and one hostile fixture. The matroid valuation theorem remains
source-scoped; the implementation adapter is proposed, not silently supplied.
No global conjecture or standing benchmark hard gate is discharged.

This enriches Theory258's primary finite-constructor frontier by supplying a
different descent criterion: preservation of a block-constant incidence
submodule is weaker than reconstructing the original carrier but stronger
than equal coordinate labels. The immediate successor is a separately
guarded finite implementation with exact transpose/coefficient tests, then a
genuine cyclic-flat client. Missing matroid realization or valuation evidence
must cause abstention rather than promotion.
