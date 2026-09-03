# Work 887 — Two-degree attachment data classifies a finite linear orbit

Status: complete. Date: 2026-09-03.

The executable attachment census is
[apoly/attachment_witness_orbits.py](apoly/attachment_witness_orbits.py),
with evidence in
[evidence/attachment-witness-orbits-v1.json](evidence/attachment-witness-orbits-v1.json).

## A positive classification boundary

For every pair of subspaces `A,B` in `F2^3`, retain

\[
(\dim A,\dim B,\dim(A\cap B),\dim(E/(A+B))).
\]

The census covers all sixteen subspaces, 256 ordered pairs, and all 168
elements of `GL(3,2)`.  Two pairs have the same four-part signature exactly
when an ambient linear automorphism carries one pair to the other.  This is
the finite realization of the general normal-form theorem for two subspaces.

The result gives object-per-dimension unexpected strength: the two cofiber
degrees do not merely satisfy an Euler balance; together with the input
dimensions they classify the attachment up to ambient linear symmetry in
this model.

## Retained fibres

The Euler number

\[
\dim(A\cap B)-\dim(E/(A+B))=\dim A+\dim B-3
\]

is strictly coarser.  The complete signature still does not select a literal
embedded pair, and a noninvertible projection can change it.  Therefore the
positive classification is precisely `GL`-orbit level, not literal witness
level and not a theorem about arbitrary exact triangles or extensions.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m attachment_witness_orbits
```

All 17 checks pass and yield twenty ambient-linear orbit types. Archive
SHA-256:
`8d0a571f71438bc77ea2328b6a4834b04b6a75f06c9b6a634d562f1eb63f4b3a`.
Report digest:
`88ef1fffb84186704742f1d6875b313e5d608a2c02c6021feb7a770e22ceb117`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
