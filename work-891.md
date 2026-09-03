# Work 891 — The first global prototype is stratified, not strictly fibered

Status: complete. Date: 2026-09-03.

The executable prototype is
[apoly/stratified_transport_prototype.py](apoly/stratified_transport_prototype.py),
with evidence in
[evidence/stratified-transport-prototype-v1.json](evidence/stratified-transport-prototype-v1.json).
The operational selector is
[stratified-witness-transport-atlas.md](stratified-witness-transport-atlas.md).

## Verdict

A strict finite chart does produce an ordinary category of elements with a
unique lift above every base arrow.  Three controls then show why this
cannot be the unqualified global model:

1. a relation-valued chart has the same endpoint composite but retains three
   witnessed paths above two endpoints;
2. a partial chart has a direct endpoint lift but no pasted lift because its
   middle fibre is empty; and
3. a lax triangle has nonzero gauge-invariant direct-minus-pasted label.

The fourteen campaign archives contribute their current checks without
replay.  Their semantic routes occupy five roles: strict, torsor/relation,
partial, lax/obstructed, and stratified.

Accordingly, the strongest earned global statement is

\[
\boxed{\text{global witness transport is presently a stratified,
relation-valued object—not one strict fibration}.}
\]

This is constructive rather than merely negative: the atlas records the
strict local charts and the exact extra field required in every other case.
Obstruction homology will now test whether a partial fibration, relational
equipment, or witness-groupoid stack is the most stable next abstraction.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m stratified_transport_prototype
```

All 16 checks pass while inheriting 230 current checks from fourteen frozen
archives. Archive SHA-256:
`4a1078a719e123bb8a047f77f20a02df5a48bf9dec8ab632f9b6e981fd67e20e`.
Report digest:
`55afde885c5840293be56ddb6ded434a2a846242234d49780ac320df60be2e52`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
