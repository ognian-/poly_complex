# Theory290 — the full ETP becomes an operational, separately indexed source

The official general and finite outcome matrices for 4,694 laws are now
locally pinned in `external/etp/theory290`, with their equations, exported
proof/countermodel entries, license, source URLs and SHA256 digests. Each
matrix has 22,033,636 entries including reflexives, or 22,028,942 ordered
distinct pairs. Compact byte indexes make a status lookup constant-address;
the entire relation table is not duplicated into the mathematical atlas.

This replaces the *availability limitation* of the earlier eight-law client,
not its frozen mathematical conclusions. No old evidence was rewritten.

## What the source actually says

General outcomes: 8,178,279 true and 13,855,357 false, none unknown.
Finite outcomes: 8,179,099 true, 13,854,535 false, TWO unknown:
`677 -> 255` and `2910 -> 47`. There are820 implications true for finite
magmas but false for general magmas. For example `63 -> 1692` has a named
finite proof and a named general counterexample declaration. Finite-dimensional
Q-cochains are not finite magmas: their underlying set is infinite.

`i?` and `f?` entries in the exported source are conjectural and are excluded
from the certified declaration index. A query returns its exact premise and
conclusion law, model class, source status, content pin, and direct declaration
if one exists. If the source status is implicit, it is labeled as a pinned
closure outcome; a direct proof path is NOT fabricated. Countermodel entries
name source declarations, not automatically executable literal tables.

The equation file is pinned to upstream commit
`1aec8a7acf223b7c56e4830977b6e90d4ef1924b`. The live deployed matrices and
entry exports have their own content pins. We do not assert that their
deployment commit equals that equation commit. No full upstream Lean rebuild
is claimed here. This is official-source authority, separately from the new
independently checked literal countermodel below.

## Actual local checker and native interpretation

The term parser and table checker evaluate the supplied closed magma on every
assignment. The three-element table

    0 2 1
    2 1 0
    1 0 2

satisfies idempotence E3 but violates associativity E4512. The recorded
assignment (x,y,z)=(0,0,1) gives values1 and2. This is an exact independent
counterexample, not a graph lookup. The bounded executable accepts literal
tables of size1..4 and IDs1..4694.

The full graph is useful for implication/countermodel acquisition and proof
memory. Transport to polynomial rings, rational cochains or zero sets still
requires an actual operation interpretation and checked hypotheses. A strict
magma law is not an A-infinity homotopy. In particular the new Whitney product
has a NONZERO associator, so it cannot inherit the E4512 receiver merely
because its associahedral homotopy fills that associator.

## Operational recipes

    python apoly/theory290_etp.py --query 63 1692 general
    python apoly/theory290_etp.py --query 63 1692 finite
    python apoly/theory290_etp.py --query 677 255 finite

Queries are offline and read-only. `--verify` independently validates local
index counts and selected declarations/countermodel checks. `--acquire` is
the explicit source-acquisition operation; it refuses different bytes at a
frozen path. It never accesses or changes the assistant's mirror. The full
ETP is not a fifth standing benchmark and no graph entry is automatically
promoted, interpreted as a geometric theorem, or added as a native constructor.

Source: https://arxiv.org/abs/2512.07087 and
https://github.com/teorth/equational_theories . `automatic_promotions=0`.
