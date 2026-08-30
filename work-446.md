# Work 446 — The completed HKR kernel contracts

Status: complete. Date: 2026-08-30.

Let `(p,I,H)` be Work445's ordered completed SDR, let `q` be standard
factorial HKR, and let

```text
F=qI=id+N,       N^2=0.
```

The corrected factorial section and its homotopy are

```text
j=I F^-1,
H_q=(id-jq)H.
```

These formulas give, exactly and continuously,

```text
qj=id,
D H_q+H_q D=id-jq,
qH_q=0,
H_qj=0,
H_q^2=0.
```

The key calculation is not an assumed equality between the ordered and
factorial projections.  Since `jF=I`, the projector `(id-jq)` kills `Ip`, and
therefore

```text
(id-jq)(D H+H D)
  =(id-jq)(id-Ip)
  =id-jq.
```

Continuity follows from the two-length gain of `H`; `q` observes only bar
lengths zero through two.

A reconstruction checks 192 coefficients of `qj`, 64 nilpotent-gauge
squares, the uncurved contraction and normalized side conditions on 363
chains, and 90 curved/Connes equations through perturbation weight two.  All
close.

Consequently

```text
ker(factorial HKR)
```

is continuously contractible, and the completed curved negative-cyclic bar
product is homotopy equivalent to the full twisted de Rham complex.  The
section still depends on a coordinate chart, and no `End(K)` source has yet
been constructed.

```text
report  Coh_poly/work446-factorial-hkr-kernel-contraction/v1
digest  091bea3766aa22eaed1125410d545d822d0a3f89fe294d0515301f7b61a70c76
```

> **Freeze evidence, not ontology.**
