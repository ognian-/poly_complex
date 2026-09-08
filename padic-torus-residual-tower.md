# The p-adic torus splits into valuation, residue, and logarithmic thickness

Status: standard local-field structure with exact mod `3^4` and `2^6`
laboratories at Work 2137.

For an odd prime `p`, a nonzero p-adic coordinate has the typed packet

\[
 x=p^{v(x)}\,\omega(x)\,\langle x\rangle,
 \quad v(x)\in\mathbb Z,
 \quad\omega(x)\in\mu_{p-1},
 \quad\langle x\rangle\in1+p\mathbb Z_p.                           \tag{2137.1}
\]

On principal units,

\[
 \log:1+p\mathbb Z_p\xrightarrow\sim p\mathbb Z_p,
 \qquad \exp=\log^{-1}.                                           \tag{2137.2}
\]

For `p=2`, the safe analogous chart is

\[
 \mathbb Q_2^*\cong2^{\mathbb Z}\times\{\pm1\}\times(1+4\mathbb Z_2),
 \qquad \log:1+4\mathbb Z_2\xrightarrow\sim4\mathbb Z_2.         \tag{2137.3}
\]

The larger `1+2 Z_2` chart is not injectively logarithmic because the torsion
element `-1` has logarithm zero.

## Exact truncated witnesses

Modulo `3^4=81`, the truncated convergent series give mutually inverse group
isomorphisms between the 27 principal units and the 27 multiples of three.
Every one of the 54 units is reconstructed uniquely from its Teichmüller
root `(+-1 mod 81)` and principal logarithm.

Modulo `2^6=64`, log and exp give inverse bijections between the 16 units
congruent to one mod four and the 16 multiples of four.  Every odd residue is
reconstructed from its sign and principal logarithm; `1` and `-1` confirm
the failure of the unseparated `1+2Z_2` logarithmic observer.

## Toric and fold meaning

On the p-adic points of a split torus, a monomial map with exponent matrix
`A` acts:

- linearly by `A` on valuations;
- multiplicatively on residue/Teichmüller units;
- linearly by `A` on principal logarithms.

Thus these three coordinates are jointly conservative and monomial folds are
diagonalized.  Valuation alone is only the tropical shadow; principal
logarithmic thickness is the missing R11 receiver.

## Boundary

The executable proves finite truncations.  The inverse-limit analytic
statement is standard but not re-proved here.  Ramified extensions,
nonsplit tori, perfectoid towers, and points at zero/infinity require further
carriers.

> **Freeze evidence, not ontology.**  Tropical valuation, residue, and
> analytic thickness are complementary ranks, not rival encodings.

