# Work 378 — Derived Vanishing Proof Coherence

Status: complete. Date: 2026-08-29.

The comparison line now has a common, external proof-cell interface with ten
required fields: carrier types, degree shift, literal arrow or named zigzag,
phase/orientation data, monodromy, pairing, naturality scope, children, and an
explicit evidence mode.  Seventy-five exact cells inhabit it:

```text
12  direct A_k Fourier maps
10  twisted de Rham bicomplex carriers
11  matrix-factorization carriers
14  Thom–Sebastiani join maps
 8  coordinate pullback squares
 8  finite-system Fourier maps
12  EML differential-chart adapters.
```

Fifty-four cells contain literal internal or transport maps; thirty-four are
literal cross-carrier maps.  Four additional arrows—MF/HKR, twisted
de-Rham/Riemann–Hilbert, analytic Thom–Sebastiani, and Cayley/Morse-thimble—are
theorem-certified but not counted as materialized chain maps.  This makes the
canonical derived zigzag precise without turning citations into code.

The twelve EML jet charts now feed both the value used by `df wedge` and the
differential used by the de Rham axis.  This is a real local EML-to-calculus
adapter, not a global EML-completeness claim.

A new comparison cube has four literal and two theorem-certified faces.  It
joins the conductor and JTV cubes as three oriented facets of a four-cube
boundary.  Two common squares cancel, the fourteen-square exterior has
`boundary^2=0`, and five of the eight required facets remain absent.  Hence no
four-cell filler is promoted.  The external schema also leaves frozen ETP's
native constructor count at zero.

```text
report  Coh_poly/work378-derived-vanishing-proof-coherence/v1
digest  e3e3800e1e72a2a71d5d7e5cebf787d2a5b7dac4ac8a3fd8436623002a3f032a
source  17af3eef63699c57a021d0bd05249a669807df878fc26f665218bdde43a9c009
```

> **Freeze evidence, not ontology.**
