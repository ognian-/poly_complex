# Work 989 — the integral Tate boundary is a stabilizer locus

Status: complete. Date: 2026-09-03.

The coefficient census is
[apoly/stabilizer_tate_boundary.py](apoly/stabilizer_tate_boundary.py), with
frozen evidence in
[evidence/stabilizer-Tate-boundary-v1.json](evidence/stabilizer-Tate-boundary-v1.json).

## Result

For a transitive permutation module \(R[G/H]\), both coinvariants and
invariants are rank-one orbit modules. The norm between them is not
multiplication by \(|G|\), but by the stabilizer order:

\[
N_G:R[G/H]_G\longrightarrow R[G/H]^G,
\qquad [e_H]\longmapsto |H|\sum_{gH}e_{gH}.
\]

Over \(\mathbb Z/p^k\), its kernel and cokernel both have size
\(\gcd(|H|,p^k)\). Therefore the Tate residual vanishes exactly where
\(|H|\) is a \(p\)-adic unit. A finite permutation module decomposes this
law orbitwise.

This substantially refines the crude \(p\mid |G|\) warning. A free torsor has
\(H=1\), so the Work 988 integral norm comparison is an isomorphism even at
\(p=3\), although an ambient Reynolds idempotent still cannot divide by 12.
Conversely, fixed or ramified orbits acquire residual precisely when their
stabilizer has \(p\)-part.

The result directly joins factorization and perfectoid descent: stabilizer or
inertia jumps become coefficient-sensitive Tate strata. Fifty-four panels
cover all subgroup orders occurring in \(C_2\times S_3\), three primes, and
three truncation levels. This orbitwise theorem does not replace
completed-solid hyperdescent; it identifies the local residual that descent
must carry.
