# Work 389 — Non-Diagonal MF/HKR Probe

Status: complete. Date: 2026-08-29.

The categorical source now deforms literally.  Two four-by-four exterior
Koszul matrices cover the primary `E6` family and the modal control, and each
satisfies

```text
delta_lambda^2 = f_lambda Id.
```

At `lambda=0` the primary matrix is exactly Work 373's signed tensor
factorization; away from zero it has a genuine coupling term rather than
product syntax.

Differentiating the curved identity gives six exact homotopies:

```text
delta partial_q(delta) + partial_q(delta) delta
  = partial_q(f_lambda) Id,
q in {lambda,x,y}.
```

Consequently `f_x` and `f_y` act nullhomotopically, so scalar action factors
through the Jacobian quotient, while `partial_lambda(delta)` nullhomotopes the
deformation monomial.  This is a categorical counterpart of Work 387's
regular connection, obtained from a matrix equation rather than Milnor rank.

The finite HKR probe is deliberately two-tiered.  Six antisymmetric words

```text
(1/2) h([x|y]-[y|x])
```

are literal ordinary Hochschild cycles and map exactly to the six forms
`h dx dy`.  They do not yet carry the curved-bar and Connes corrections
needed for negative/periodic cyclic chains of `MF(f)`.  Thus the ordinary HKR
section is real, but the full MF/HKR chain arrow remains theorem-backed.
The locally explicit higher pairing and join adapter live on the de Rham
minimal model; Shklyarov's categorical pairing theorem is not renamed as a
bar-chain computation.

```text
report  Coh_poly/work389-nondiagonal-mf-hkr-probe/v1
digest  d3eaa34d40917cf1f21549bcec143029c4e399e6cc09f9c10fc894d615ea039b
source  b2f8add4bf19b5058754e83dd355839f998d39a7e084d477cdfab29e349f5f3e
```

> **Freeze evidence, not ontology.**
