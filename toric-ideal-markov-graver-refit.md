# Work 40's fibres are fibres of an affine toric monomial map

Status: general configuration-ring dictionary and exact positive hexagon
refit at Work 2132.

For an integer configuration `A=(a_1,...,a_n)`, the monomial homomorphism

\[
 k[x_1,\ldots,x_n]\longrightarrow k[\mathbb N A]\subset k[M],
 \qquad x_i\longmapsto\chi^{a_i}                              \tag{2132.1}
\]

has prime toric ideal

\[
 I_A=\langle x^{u^+}-x^{u^-}:A(u^+-u^-)=0\rangle.                 \tag{2132.2}
\]

The nonnegative integer fibre `Au=b` is the set of monomials of `A`-degree
`b`.  A Markov basis supplies moves connecting every such fibre; the Graver
basis supplies its conformally primitive kernel moves.  Thus Work 40's
integer-kernel geometry is not merely called “toric”: it is the binomial
relation geometry of an affine toric embedding.

## The hexagon configuration

The 20 triangle variables fall into four equal-column classes of sizes

\[
 (4,6,6,4).
\]

The monomial map repeats four coordinates, so its image closure is an
`A4` embedded in `A20`.  Its prime ideal is generated minimally by a spanning
tree of equality binomials inside each class: `3+5+5+3=16` generators.  All
pair differences form the 42 unoriented Graver moves.

The degree `(1,1,1,1)` fibre chooses one variable from every class and hence
contains

\[
 4\cdot6\cdot6\cdot4=576                                      \tag{2132.3}
\]

monomials.  Work 40's polygon-triangulation predicate retains only two.  The
four-swap endpoint binomial lies in `I_A`, but every proper intermediate of
that conformal decomposition leaves the realization subset.  Therefore

\[
 \text{toric-fibre connectivity}\not\Rightarrow
 \text{connectivity of the geometric realization locus}.         \tag{2132.4}
\]

## Fold and factorization consequence

The toric map folds 20 addressed generators to four monomial degrees.  Its
kernel ideal records all algebraic exchange paths; the realization predicate
is an additional fibre decoration.  A correct factorization packet is

\[
 (k[x],I_A,\mathbb N A,b,\text{Markov/Graver routes},
   \mathcal R_{\rm geom}).                                        \tag{2132.5}
\]

Dropping `R_geom` is precisely the failed promotion in Work 40.  Keeping it
makes the old obstruction a reusable relative-Kan/filler test.

## Boundary

The clean affine statement here uses the positive hexagon configuration.
Signed columns naturally map to a Laurent group algebra, and finiteness of
nonnegative fibres needs a pointedness guard.  General geometric realization
spaces and minimal lift gadgets remain open.

> **Freeze evidence, not ontology.**  Algebraic paths and realized geometric
> paths are two connectedness relations on the same addressed fibre.

