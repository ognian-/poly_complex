# Work 847 — Fold homotopy acquires an exact curvature correction

Status: complete. Date: 2026-09-02.

[apoly/curved_fold_homotopy.py](apoly/curved_fold_homotopy.py) tests fold
transport and homotopy on curved matrix carriers. Canonical evidence is in
[evidence/curved-fold-homotopy-v1.json](evidence/curved-fold-homotopy-v1.json).

## Folds transport the whole residual square

Degreewise intertwiners transport adjacent boundary maps and automatically
transport their curvature:

\[
Q_{k-1}d_k=d_k'Q_k,
\quad
Q_{k-2}d_{k-1}=d_{k-1}'Q_{k-1}
\Longrightarrow
Q_{k-2}\Omega_k=\Omega_k'Q_k.
\]

All 512 controlled basis panels satisfy the law, including curved carriers.
This is the higher-rank extension of the generator/Fox fold descent in
Theory 55.

## The curved homotopy law

Let `D,D'` be possibly curved differentials and let `H` be a homotopy. Put

\[
K=D'H+HD.
\]

Then direct associativity gives the exact identity

\[
\boxed{D'K-KD=D'^2H-HD^2.}
\]

All 4,096 binary `2 x 2` panels verify it. In the 144 flat panels, `K` is a
chain map as usual. In 3,354 panels the curvature correction is nonzero; it
precisely measures why a nominal homotopy boundary fails to intertwine.

This is a new high-connectivity bridge: retained fold error is not arbitrary
lost information. It is the source-target action of the residual tower on
the homotopy. The correction is an observer, not by itself an attached
higher cell.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m curved_fold_homotopy
```

All 14 checks pass. Archive SHA-256:
`f583bfcaa678b4a2a95703b2071b1d108532bb70b0c6c0398917b0d31ee45f38`.
Report digest:
`e862745c822f026e8f905460ed193288fc213ec36311cc4cd7f7853259a520ce`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
