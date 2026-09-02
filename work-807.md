# Work 807 — Attachments acquire an arithmetic holonomy profile

Status: complete. Date: 2026-09-02.

[apoly/rank_phase_attachment_persistence.py](apoly/rank_phase_attachment_persistence.py)
tracks finite character classes through degree-`k` higher-cell attachments.
Canonical evidence is in
[evidence/rank-phase-attachment-persistence-v1.json](evidence/rank-phase-attachment-persistence-v1.json).

## A stronger creator–killer–holonomy law

Let the surviving relation loop carry a character `z` in `mu_N`, and attach
a higher cell along degree `k`. Extension requires

\[
z^k=1.
\]

Consequently the number of extendable phase classes is exactly

\[
\boxed{|\{z\in\mu_N:z^k=1\}|=\gcd(k,N).}
\]

All 255 fresh `(k,N)` panels with `2 <= N <= 16` and `0 <= k <= 16`
verify the formula. For `N=12`, a degree-one attachment permits only the
trivial character and obstructs eleven holonomies; degree four retains four.

## Twisted homology remembers more than rational homology

For every nonzero degree, ordinary rational homology only sees that the
one-dimensional loop is killed. The phase filtration retains the arithmetic
degree profile. Moreover, a nontrivial character satisfying `z^k=1` creates
a twisted `H2` class. This follows from the cellular identity

\[
(z-1)(1+z+\cdots+z^{k-1})=z^k-1,
\]

verified on 924 finite character panels.

The result gives a precise phase-enhanced event:

\[
\text{kill ordinary }H_1
+\text{ obstruct some holonomies}
+\text{ create twisted }H_2\text{ on the surviving characters}.
\]

This is a genuine refinement of the Work 801 creator–killer classifier, not
a fractional Betti number.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import rank_phase_attachment_persistence as m; print(m.self_check())'
```

Archive SHA-256:
`77e8f217cbb99f9364b1ae5e13c2e5ac18f4db125255c2e6c3a9a5790e6fc47d`.
Report digest:
`3f7afd36cd18162ad492bdc49c7d31ee4ca6f0d768c30044177c438201ba028a`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
