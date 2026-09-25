# Theory263 — leaf constraints turn a tree sum into a product of smaller receivers

Primary seed: mirrored2609.26525, `main.tex`, the cocodimension-one
Plücker-coordinate proposition and the leaf-basis corollary around lines
671–770. For a generic hyperplane X⊂K^n and the stated nonvanishing coordinate
guard, the source identifies bases of the degenerate short-flag fibre matroid
with spanning trees on[n] in which every s∈S is a leaf. Edge labels use the
paper's complement convention. General hypergraph coefficients carry signed
orientation sums and are not identified with the positive basis polynomial.

## Native exact factorization

Let n≥2, S a proper subset, U=[n]∖S nonempty, and give each undirected edge
an independent weight w_uv. The leaf-constrained tree polynomial satisfies

    Ψ_(n,S)(w) = Ψ_(K_U)(w) ∏_(s∈S) (Σ_(u∈U) w_su),

with Ψ_(one vertex)=1. If n>2, two prescribed leaves cannot be adjacent:
that would disconnect the remaining vertices. Deleting S from a valid tree
therefore leaves a tree on U; each s independently attaches once to U.
Conversely these choices construct a connected graph with n−1 edges and no
cycle. The n=2 cases with proper S satisfy the same description. This is a
weight-preserving bijection, proving the polynomial identity over Z[w].

It also proves the direct-sum basis description

    M(K_U) ⊕ ⨁_(s∈S) U_(1,|U|),

with edges inside S treated as loops. This is the source's special matroid
receiver in native tree-polynomial form, not an assertion for arbitrary
leaf restrictions in an arbitrary graph or for higher hypergraph circuits.

Kirchhoff's reduced Laplacian gives Ψ_(K_U) without listing runtime trees.
The independent checker enumerates Prüfer words only for n≤7. Setting all
weights to1 gives |U|^(n−2). Under w_uv=x_u x_v, the identity becomes

    Ψ_(n,S) = (∏_(v∈[n]) x_v) (Σ_(u∈U) x_u)^(n−2).

For |U|≥2 this follows from the weighted Cayley identity on U and the
attachment factors; |U|=1 is the unique star and gives the same monomial.
The formula is a symbolic indexed-family construction, not an expanded
billions-of-trees graph. Signed or zero scalar specializations are allowed;
their cancellations do not alter the underlying combinatorial basis set.

## Consequences and boundaries

This gives the poly/factorization and grove/forest lines an exact new
leaf-conditioned receiver from Wave35. The construction retains the factor
blocks, suppressed loop edges and labels, so subsequent tropical weighting
does not silently confuse different matroids or erase multiplicity.
It supplies counts and weighted sums, not the paper's full tropical flag
variety, valuated circuit signs, all hypergraph Plücker relations, or a
Hodge-cycle producer. The general matrix-tree and Cayley identities are
established mathematics; the project gain is their checked composition with
the newly ingested leaf-fibre interface.
