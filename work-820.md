# Work 820 — Smith factors generalize cyclic annihilation

Status: complete. Date: 2026-09-02.

[apoly/smith_character_kernel.py](apoly/smith_character_kernel.py) compares
exact modular kernel enumeration with determinantal Smith data. Canonical
evidence is in
[evidence/smith-character-kernel-v1.json](evidence/smith-character-kernel-v1.json).

## A multi-generator annihilator law

Let an integer relation matrix `A` have `n` generator columns, rank `q`, and
nonzero Smith factors `s_1|...|s_q`. Characters valued in `Z/N` extend
precisely through `ker(A mod N)`, whose cardinality is

\[
\boxed{
|\ker(A\bmod N)|=N^{n-q}\prod_{i=1}^q\gcd(s_i,N).}
\]

Ninety fresh matrix/modulus panels agree with direct enumeration. The old
cyclic `gcd(k,N)` law is the one-column case.

This is a strong ETP/EML bridge at the abelian level: a vector of attaching
degrees or based branch windings is tested by one modular kernel. It is also
an explicit loss boundary. The empty and commutator presentations have the
same Smith data for every tested modulus, as do `b` and `aba^{-1}`. Smith
factors count abelian characters; they do not reconstruct attaching words or
nonabelian holonomy.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m smith_character_kernel
```

All 12 checks pass across six matrices and 90 fresh modulus panels. Archive
SHA-256: `d49eb282223e190882c99662af10a760e7cf9719e3aa38d5336ae73b7bab221b`.
Report digest:
`736718f1e790c19db1d5d6337a1be4f448a03b4a8ee1bf8fb66dcca48d737583`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
