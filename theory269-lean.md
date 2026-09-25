# Theory269 Lean — finite nilpotent inverse kernel

The requested command succeeded with exit code 0 and no warnings:

```sh
./lean-env.sh lake env lean EnvLean/Theory269Core.lean
```

Source: `env-lean/EnvLean/Theory269Core.lean`, SHA256
`539003088b56b88ec472bc940cc1dcd4f47320f3acc6e141c72296903bdda845`.
Campaign baseline: `33ab367f6ba307a31ec868f85157ea780819ee3c`.
Repository HEAD observed at validation:
`12552e2eb72734084386867291f0db3b1e9061b8`.
Toolchain: Lean 4.33.0, commit
`d8b18978322de05a8f3dba51ef03cf5461676c17`; mathlib revision
`db584cd6d46c92f209a44c0f1c829460d327499d` from the pinned manifest.

## Exact formal scope

For an arbitrary, possibly noncommutative ring R, supplied x:R and n:Nat,
and the explicit hypothesis x^n=0, define G=sum_{i<n}x^i. The kernel proves

```
(1-x) * G = 1,
G * (1-x) = 1.
```

The two orders use the separate mathlib statements `mul_neg_geom_sum`
and `geom_sum_mul_neg`, both in the general `Ring` section. No exchange
of arbitrary noncommuting factors, field assumption, nontriviality
assumption, or positive-exponent assumption is inserted. If n=0, the
supplied hypothesis itself forces 1=0; the statements remain valid.

`nilpotentGeometricUnit` packages these exact values and inverse proofs as
an element of R-units. `nilpotent_one_sub_isUnit` exposes its invertibility
consequence. `nilpotent_endomorphism_two_sided_inverse` specializes the
same theorem to `Module.End R M` for an arbitrary module over a ring;
it explicitly identifies endomorphism multiplication with ordered
composition and proves both functional inverse identities. There is no
finite-dimensional or commutative-scalar restriction.

The four printed theorem axiom reports list only
`propext`, `Classical.choice`, and `Quot.sound`. There are no `sorry`,
`admit`, or newly declared axioms in the file. The JSON receipt preserves
the exact successful output and dependency pins.

## Authority boundary

This is a kernel-checked reusable **finite algebraic inverse**, not a
numeric matrix shadow. It verifies the algebraic identity used once an
actual nilpotent endomorphism has been supplied. It does not prove that
the solid Roos shift is nilpotent, construct solid modules, identify an
infinite product, prove completeness of a t-structure, interchange
derived limits or tensor products, construct a completion comparison,
or establish any perfectoid/descent result.

The row-finite infinite inverse is intentionally not formalized: its
diagram realization and infinite-product interface would require a
separate coherent formal scope. The finite endomorphism kernel is useful
without claiming those inputs. The frozen solid packet was not amended.
`automatic_promotions=0`; main-agent adjudication owns any atlas use.
