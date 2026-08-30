# Work 444 — The diagonal HKR contraction descends

Status: complete. Date: 2026-08-30.

The Work432 comparison is `A^e`-linear, so diagonal base change sends it to
an explicit uncurved deformation retract

```text
Omega_A <--p-- C_bar(A) --i--> Omega_A,

p i=id,
b h+h b=id-i p.
```

No flatness shortcut is needed: tensoring preserves these already-written
equalities of maps.  Here `i` is antisymmetrization, `p` is the ordered
divided-difference projection, and `h` is the traced comparison homotopy.

A fresh reconstruction tests all 363 normalized monomial chains through bar
degree four and 64 monomial forms.  It finds zero failures in the contraction
equation, `p i=id`, or the normalized side conditions

```text
p h=0,     h i=0,     h^2=0.
```

Every nonzero `h` image raises bar length exactly once.  It therefore extends
continuously to the bar-length product: output length `n` depends only on
input length `n-1`.

This is the required uncurved SDR.  It is not yet its curvature/Connes
perturbation, it uses the ordered projection rather than factorial HKR, and
it supplies no categorical source.

```text
report  Coh_poly/work444-diagonal-hkr-sdr/v1
digest  84a563786a6cada46c5c4334f736a406f95bf75f0309816a5d4b789c6a043e37
```

> **Freeze evidence, not ontology.**
