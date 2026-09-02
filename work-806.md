# Work 806 — ETP coherence is the missing data behind phase systems

Status: complete. Date: 2026-09-02.

[apoly/path_groupoid_local_system_coherence.py](apoly/path_groupoid_local_system_coherence.py)
compares two higher-cell attachments with identical ordinary chain data.
Canonical evidence is in
[evidence/path-groupoid-local-system-coherence-v1.json](evidence/path-groupoid-local-system-coherence-v1.json).

## The boundary matrix cannot recover the attaching word

On a wedge of two loops, both the empty attachment and the commutator

\[
[a,b]=aba^{-1}b^{-1}
\]

have exponent boundary `(0,0)`. Their cellular boundary matrices and ordinary
Betti vectors `(1,2,1)` are therefore identical.

Yet an explicit rational `GL2` representation and an `S3` representation send
the commutator to nonidentity, while the empty word maps to identity. A
`U(1)` representation sends the commutator to identity because its target is
abelian.

## Consequence for the global relation object

Exact phase assignments cannot live over a naked square-zero matrix. They
must remain fibered over the path-groupoid or ETP presentation carrying the
actual higher-cell word. Filling is representation-relative:

\[
\text{attach the 2-cell in coefficient system }\rho
\iff \rho(\partial f)=1.
\]

This gives ETP a stronger isolated role after unification: it supplies the
coherence data that makes local-system semantics geometric rather than just
matrix decoration. The abelian phase lens complements, but cannot replace,
the existing nonabelian sieve.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import path_groupoid_local_system_coherence as m; print(m.self_check())'
```

Archive SHA-256:
`4092b514a8e41f3330e0c97b3a1e0b05f4dbd91820ac2e7142351d596524fbf4`.
Report digest:
`c4bc5dca2ba30405eb178cba8918c943971eb6d9b4c4bf15a0a4f1301ea52801`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
