# Work 892 — Obstruction homology is coefficient-sensitive and non-promoting

Status: complete. Date: 2026-09-03.

The executable sieve is
[apoly/stratified_obstruction_sieve.py](apoly/stratified_obstruction_sieve.py),
with evidence in
[evidence/stratified-obstruction-sieve-v1.json](evidence/stratified-obstruction-sieve-v1.json).

## Degree-separated obstructions

Finite chain models place the campaign's failures in distinct degrees:

- disconnected lift choices contribute reduced `H0`;
- an unfilled direct-versus-pasted triangle contributes `H1`;
- the EML figure-eight has two independent `H1` classes;
- a Work2 cube shell contributes `H2`; and
- its realized cube cell kills that `H2` class.

On the triangle, the only incidence-compatible columns with coefficients in
`{-1,0,1}` are zero and the two oriented fundamental cycles.  Exactly the two
nonzero unit columns kill `H1`.

## Coefficient and semantic firewalls

The one-loop complex with a degree-`m` 2-cell is rationally acyclic in degree
one for every nonzero `m`, but has `H1=Z/m`.  Modulo two or three the sieve
recovers precisely the corresponding prime divisors.  Rational rank is
therefore insufficient for integral witness transport.

Even integral acyclicity is only a necessary gate.  A formally attached
triangle face kills homology while its semantic-realization field remains
false, and the promotion gate rejects it.  The sieve prioritizes candidates;
it never manufactures analytic branches, categorical comparison maps, or
historical Work2 events.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m stratified_obstruction_sieve
```

All 17 checks pass. Archive SHA-256:
`a066d74ea30f504a5b1b4730b0040beadf25071805cc4d9489be4069d4fdfced`.
Report digest:
`37571379051878fe48b6bf2c4de6ab31e16042da164556401f04c3fd66a8e219`.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
