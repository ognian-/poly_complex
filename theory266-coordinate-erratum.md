# Theory266 — census is not a transient-cycle profile

Main source review rejects the interpretation of the historical coordinate
`coord-t235-transient-cycle`. Its literal values `[869,11,79]`, source and
original payload remain unchanged in history.

The original coordinate declares carrier `base powers modulo 869`, axes
`modulus, tail, cycle`, and type `TransientCycleProfile`. The actual cited
`theory235-base-cycle.json` reports `TransientCyclicTheorem.exhaustive_clients
= 869`. The generator `apoly/theory235_base_cycle.py:242` enumerates bases
2 through12 and moduli2 through80: **11 × 79 = 869 clients**. It does not
bind these three numbers to one modular power orbit. The coordinate
publisher at `apoly/theory235_publication.py:179` introduced that interpretation.

There is also a direct hostile check: 869=11×79 is squarefree. For powers
of any integer base modulo this modulus, every nonunit prime component
becomes zero after at most one positive power. Thus tail11 cannot describe
that modular-power receiver. This rejects the coordinate interpretation,
not the underlying transient-cycle theorem or its finite calculations.

A new `CartesianClientCensus` coordinate retains the same values with axes
`clients, bases, moduli`, scoped to the source's finite rectangle. The old
coordinate remains searchable as a **rejected historical interpretation**,
not as a validated numerical fingerprint. Source-role adjudication retains
the advisory withholding and records the main contradiction explicitly.
No old evidence, digest or atlas snapshot is rewritten.
