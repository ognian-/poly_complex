# Work 224 — Explicit ETP correction and coherence cells

Status: complete.

Date: 2026-08-28.

Eighth work of the Coherent Decorated Base-Change campaign.

## 1. A correction can be proof-relevant—but is not automatically so

For the actual EML homotopy square, Work 224 declares a two-cell whose
boundary consists of the literal parallel routes

\[
C\xrightarrow{R}D\xrightarrow{G}B,
\qquad
C\xrightarrow{F}A\xrightarrow{S}B.
\]

The cell records:

- the route steps and address traces;
- exact source and target objects;
- distinct matrix digests for (GR) and (SF);
- boundary orientation `(-1,1)`;
- the digest and rank profile `(1,0,0)` of (Q);
- the verified equation (GR-SF=dQ+Qd); and
- the corrected-cone chain law.

Its explicit signature adapter is

```text
dg-chain-homotopy-boundary/v1
```

and its role is `rewrite:2`. This is a supplied constructor, not an endpoint
factory.

## 2. Pasting is a proof constructor

Two declared correction cells paste by the explicit constructor

\[
\boxed{Q_{21}=Q_2R_1+S_2Q_1.}
\tag{224.1}
\]

The composite cell retains the exact child-cell digests. Its correction
matrix and cone map agree with literal composition, and three-cell pasting is
associative on the tested chain panel.

This upgrades Work 220’s matrix law into a proof-relevant operation: the
complex remembers not only that a composite correction exists, but which two
cells produced it.

## 3. A declared secondary 3-cell

When a direct correction and the pasted correction differ by

\[
Q_{\mathrm{direct}}-Q_{\mathrm{paste}}=dH-Hd,
\]

Work 224 declares a `rewrite:3` cell carrying the exact (H) digest and
orientation. Its induced cone homotopy with block (-H) verifies exactly.

A separate zero-differential control has a nonzero closed correction cycle
and no degree-two unknown. It remains unfilled. A closed boundary does not
manufacture a 3-constructor.

## 4. Admission remains typed

The bounded admission table is:

| boundary | (Q) or route data | adapter + declaration | admitted proof cell |
|---|---|---|---|
| EML correction | yes | yes | yes |
| factor correction | (Q) yes | absent | no |
| native non-Boolean triangle | route pair yes | absent | no |

The factor lane is deliberately reopenable by supplying its own signature
adapter and constructor. The EML adapter is not silently generalized.

For four named two-boundaries and two declared fillers, the relative proof
cokernel is (mathbb Z^2). The supplied secondary (H) kills its one named
three-boundary, while the unrelated holes remain.

## 5. Relation to native ETP

The discipline matches the Work-126/210 ETP line: path identity, trace,
orientation, signature, and declaration are load-bearing. The new dg-chain
adapter is not claimed to be the native magma-term signature. It is a precise
new proof layer adjacent to it.

Thus (Q) and (H) can carry proof meaning, but only through explicit typed
admission—not because semantic equality or parallel endpoints exist.

The report identifier is

```text
Coh_poly/work224-etp-correction-cells/v1
```

with digest

```text
ecc4a2c264da47685e0838c0f1c5ecd678334b342f420db61b7a380eed4b4b55
```

Work 225 moves from finite panels to lazy indexed overlap and descent at
(N=10^{12}).
