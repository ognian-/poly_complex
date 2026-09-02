# Work 867 — Paired filtrations form a nested relative fold

Status: complete. Date: 2026-09-02.

The executable total-cofiber study is
[apoly/paired_filtration_total_cofiber.py](apoly/paired_filtration_total_cofiber.py),
with canonical evidence in
[evidence/paired-filtration-total-cofiber-v1.json](evidence/paired-filtration-total-cofiber-v1.json).

## A two-degree loss receipt

For low pieces `A,B -> E`, put

\[
T=\operatorname{cofib}(A\oplus B\to E).
\]

On all 1,364 coordinate-subspace pairs through ambient dimension five,

\[
\boxed{
H^{-1}(T)=A\cap B,
\qquad H^0(T)=E/(A+B).}
\]

The same object is obtained by either staged fold

\[
T\simeq\operatorname{cofib}(A\to E/B)
\simeq\operatorname{cofib}(B\to E/A),
\]

and the bicartesian quotient pair gives the inverse presentation

\[
E\simeq\operatorname{fib}(E/A\oplus E/B\to T).
\]

Ordinary cokernel would lose the overlap term.  Conversely, complementary
subspaces give `T=0` while the quotient pair remains nonzero; the total
cofiber alone is not the full fold witness.

## Object-per-dimension consequence

The output quotient, overlap receipt, and bicartesian coherence occupy
relative semantic ranks rather than fixed ambient dimensions.  Two rotated
attachments can have identical total-cofiber cohomology while different
incidence, so even the derived output is not an attachment classifier.

In the paper's `A_2` phase-cut fixture, the total cofiber is `S_1`, but the
paired filtrations and nonzero connecting class are what allow the total
fiber to reconstruct `P_1`.  This is the strongest concrete nested-relative
fold yet obtained; arbitrary use still requires ascending-phase filtrations
and the stable-infinity enhancement assumed by the theorem.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m paired_filtration_total_cofiber
```

All 13 checks pass. Archive SHA-256:
`3e93ff683aaf5c8ce502628aadc69d325ca583322e8dddda10752b9d3814e4b0`.
Report digest:
`ca52b15a2b7af0c8aea5089f6b8f7b524e52dffe8c7cb2b4ebf48745ed4717f8`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
