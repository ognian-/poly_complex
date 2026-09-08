# Relative Kan comparison: Beck--Chevalley, cofinality, and Fubini

Status: finite witness theorems and a homological rejection sieve at Work
2122.

## 1. Beck--Chevalley is a witness map

For a pullback square of finite sets, the base-change comparison pairs the
two legs over their common image:

\[
 B\times_D C\longrightarrow\{(b,c):f(b)=g(c)\}.                    \tag{2122.1}
\]

It is a bijection by the pullback universal property.  A merely commuting
square supplies a map into the right-hand witness set but need not be
surjective.  Hence equality after scalar totalization is at most a shadow of
Beck--Chevalley.

The exact laboratory has three pullback witnesses.  Removing one retains a
commuting square but produces a comparison of sizes two and three.

## 2. Cofinality is comma-local

For the inclusion of the terminal object `1` into the chain `0<1`, every
comma category `(i down u)` is a singleton.  Restriction therefore preserves
the tested colimit.  Inclusion of the initial object instead leaves
`(1 down u)` empty and changes the colimit in the hostile diagram.

The general promotion used here is the ordinary final-functor theorem, with
its contractible-comma hypothesis retained.  The executable checks the
finite witness; it does not infer cofinality from equal cardinalities.

## 3. Fubini retains the indexing product

For a finite family `X_(i,j)`, both iterated tagged coproducts and the single
coproduct over the Cartesian product have the same canonical addressed
witnesses `(i,j,x)`.  The checked `2 x 2` family has seven witnesses.  This is
the discrete finite instance of iterated left Kan totalization.

## 4. Comma homology is a sieve, not a verdict

The order complex of the vertex--edge incidence poset of a triangle is a
six-cycle.  It is connected, but has Euler characteristic zero, so it cannot
be contractible.  Thus connectedness alone cannot certify cofinality.  Euler
characteristic and low homology can cheaply reject candidates; their
vanishing cannot by itself prove the required contractibility or comparison
isomorphism.

This supplies the first disciplined role for the proposed homological sieve:
prioritize or reject grammar candidates while leaving proof authority to an
explicit comparison.

## Boundary

The results are finite `Set`/poset instances plus standard ordinary
categorical implications.  Homotopy-coherent, derived, sheaf-valued, and
nonfinite base change remain outside the promoted carrier.

> **Freeze evidence, not ontology.**  The nonpullback witness and the
> connected noncontractible comma shape remain in the relation complex.

