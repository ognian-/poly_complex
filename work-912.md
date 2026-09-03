# Work 912 — almost-style defects compose by ideal products

Status: complete. Date: 2026-09-03.

The executable laboratory is
[apoly/almost_completion_receipts.py](apoly/almost_completion_receipts.py),
with evidence in
[evidence/almost-completion-receipts-v1.json](evidence/almost-completion-receipts-v1.json).

## 1. Annihilator composition theorem

Let `f:M->N` and `g:N->P` be module maps.  Suppose `I^a` annihilates both
`ker(f)` and `coker(f)`, while `I^b` annihilates both defects of `g`.  Then

\[
\boxed{
I^{a+b}\ker(gf)=0,
\qquad
I^{a+b}\operatorname{coker}(gf)=0.}
\tag{912.1}
\]

For the kernel, `I^b f(x)=0` puts `I^b x` in `ker(f)`.  For the cokernel,
first lift `I^b y` through `g`, then lift its `I^a` multiple through `f`.
Thus almost-style equivalences compose, but their ideal receipt generally
grows.

The minimal strict example is multiplication by `p` followed by
multiplication by `p` over `Z/p^3`.  Each factor has receipt `(p)^1`; the
composite has the strictly larger minimal receipt `(p)^2`.  Erasing the
exponent loses compositional information.

## 2. Exact cyclic sector

For a unit `u`, multiplication by `u p^r` on `Z/p^N` has

\[
|\ker|=|\operatorname{coker}|=p^{\min(r,N)},
\]

and both groups are minimally annihilated by `p^min(r,N)`.  Work 912 checks
352 formula panels, 54 directly enumerated modules, and 1,568 compositions
over four residue primes.  Every cyclic composition attains the product-
ideal bound.

## 3. Three different folds

The map `p:Z->Z` separates three operations:

- localization at `p` makes it invertible;
- `p`-adic completion gives `p:Z_p->Z_p`, still with cokernel `Z/p`; and
- solidification is a different reflective construction, not represented
  by this cyclic calculation.

Consequently `Localize`, `IComplete`, and `Solidify` must remain separate
grammar productions.  An almost-zero cone may become zero after a declared
localization; it is not zero beforehand.

The result supplies an ideal-valued refinement of Theory 59's witness
defect, but does not identify ideal exponents with dimensions or prove a
perfectoid almost-purity statement.  No historical Work is replayed.

> **Freeze evidence, not ontology.**
