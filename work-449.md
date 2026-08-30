# Work 449 — The full categorical cyclic source

Status: complete. Date: 2026-08-30.

The compact generator now supplies a genuine chain-level source.  Let
`B=End(K)`.  The composite is

```text
CC^-_II(B)
  --iota_*--> CC^-_II(MF(A,W))
  --tr_nabla--> (Omega[[u]],-dW wedge+u d)
  --sigma-->    (Omega[[u]],+dW wedge+u d)
  --j-->        completed curved commutative bars.
```

Here `iota_*` comes from the one-object full dg subcategory on the compact
generator.  It is a Morita quasi-isomorphism.  `tr_nabla` is the explicit
affine connection/supertrace map of Chung–Kim–Kim; their Theorems 5.2 and 5.4
prove its mixed-complex chain equation and quasi-isomorphism.  The finite sign
adapter is

```text
sigma(omega u^n)=(-1)^(degree(omega)+n) omega u^n.
```

All 192 monomial/form/`u` tests verify

```text
sigma(-dW wedge+u d)=(+dW wedge+u d)sigma,
sigma^2=id.
```

The final section `j` is Work446's completed factorial-HKR inverse.  Therefore

```text
Psi=j sigma tr_nabla iota_*
```

is a negative-cyclic quasi-isomorphism from `End(K)` to our completed bar
carrier.

A particularly strong structural match appears here: the categorical theorem
uses normalized Hochschild complexes **of the second kind**, whose
totalization is a product over Hochschild length.  That is the same topology
forced independently by our curvature/Connes recursion.  Replacing either by
the direct-sum bar complex is not licensed.

On homology, the source has the full six modes

```text
1, y, y^2, x, xy, xy^2.
```

Their images attach to the six completed cycles with strict factorial-HKR
shadow.  Thus the missing `1` and `x` modes are recovered.  Work436's rank-four
result remains correct for raw words through length two; it was not the
homology of the full dg cyclic source.

The six inverse homology classes are identified abstractly through the
quasi-isomorphism, but explicit corrected `End(K)` bar-word representatives
are not materialized.  Likewise, agreement with the diagonal route is earned
in the derived category, not by a displayed chain homotopy.  Pairing
normalization remains Work450.

Primary source: [Chung–Kim–Kim, *A chain-level HKR-type map and a Chern
character formula*](https://arxiv.org/abs/2109.14372), especially Theorems
2.5, 5.2 and 5.4.

```text
report  Coh_poly/work449-e6-cyclic-morita-source/v1
digest  fd64cf16707dc947281e99f6143fa4d75dd6066239f9ee4c030bba5793268380
```

> **Freeze evidence, not ontology.**
