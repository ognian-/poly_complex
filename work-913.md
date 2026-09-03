# Work 913 — tilting is an observer-specific equivalence

Status: complete. Date: 2026-09-03.

The source-grounded atlas is
[apoly/tilting_observer_atlas.py](apoly/tilting_observer_atlas.py), with
evidence in
[evidence/tilting-observer-atlas-v1.json](evidence/tilting-observer-atlas-v1.json).

## 1. Typed tilt packet

Perfectoid tilting over fixed tilted bases transports a precise observer
packet:

- the category of perfectoid spaces;
- underlying topological spaces and rational subsets;
- valuations through the multiplicative sharp map;
- multiplication; and
- etale sites.

It does not identify the two structure sheaves as rings.  The sharp map is
multiplicative but generally nonadditive, and the characteristics differ.
An untilt also remains choice-bearing unless the relevant base and untilt
data are supplied.

The correct global-complex edge is therefore

\[
\boxed{
(X,\mathcal O_X,\text{observers})
\xleftrightarrow{\;\mathrm{tilt}\;}
(X^\flat,\mathcal O_{X^\flat},\text{transport receipts}),}
\tag{913.1}
\]

not an untyped equality `X=X-flat`.

## 2. Finite Witt shadow

Teichmueller representatives give a small exact control for the
multiplicative/additive separation.  In `Z/9`,

\[
[1]+[1]=2\ne8=[2],
\qquad
[2]^2=1=[1].
\tag{913.2}
\]

Across 416 panels in `Z/p^2` and `Z/p^3` for five primes, multiplication of
Teichmueller representatives is exact and addition fails in every prime and
depth.  This is a Witt-coordinate shadow of the source boundary, not a
finite proof of perfectoid tilting.

## 3. Cross-lineage consequences

- Multiplicative factorization can transport through sharp only with its
  perfectoid guards; additive polynomial relations require a Witt/additive
  reconstruction receipt.
- The poly complex must distinguish monomial transport from sum transport.
- Metrics gain a valuation-preserving observer without acquiring an
  additive ring isomorphism.
- Fold and witness descent may use the common topological/etale carrier
  while retaining two coefficient fibres.
- EML's complex analytic `exp/log` semantics is not identified with a
  `p`-adic analytic shell.

No theorem about arbitrary untilt moduli is asserted.  No historical Work
is replayed.

> **Freeze evidence, not ontology.**
