# Theory270 Lean — equivariant-image annihilation kernel

The command

```sh
./lean-env.sh lake env lean EnvLean/Theory270Core.lean
```

succeeded with exit code 0, no warnings, and eight theorem axiom reports.
Source: `env-lean/EnvLean/Theory270Core.lean`, SHA256
`be526b076adb1b2f1306ebcdf0706bca1c70c61868c4ab2f99bff6ab4d27fccf`.
Campaign baseline: `7aec3ae1f505b951c3fca1d8a63b52b3f71a7b2b`.
Lean 4.33.0, commit `d8b18978322de05a8f3dba51ef03cf5461676c17`;
mathlib revision `db584cd6d46c92f209a44c0f1c829460d327499d`, pinned by
the project manifest at tag `v4.33.0`. The JSON stores dependency digests
and the complete successful axiom output.

## Formal scope

For arbitrary additive commutative groups A,B, additive map f:A->B,
functions tau:A->A and h:B->B, and x:A, the supplied pointwise
equivariance equation gives

```
f(tau(x)) = h(f(x))
    => f(x-tau(x)) = f(x)-h(f(x)).
```

Therefore the kernel proves the exact equivalence

```
f(x-tau(x)) = 0  <=>  h(f(x)) = f(x).
```

It proves annihilation from image fixedness, and both obstruction
orientations: under equivariance, a nonzero difference image prevents
image fixedness; under image fixedness, a nonzero difference image
prevents the proposed equivariance equation. Uniform equivariance and
fixedness on the image give annihilation for every x. Linear-map
specializations work for modules with additive-group structure over an
arbitrary semiring, with no field or scalar-commutativity requirement.

Neither action is required additive, invertible or involutive. Only the
supplied pointwise equivariance/fixedness data are needed. In particular
global identity of h on its entire codomain is not inserted as a stronger
guard. These are general-variable statements, not numerical shadows.

All eight axiom reports contain only `propext`, `Classical.choice`, and
`Quot.sound`. The file contains no `sorry`, `admit`, new axioms or unproved
mathematical instance declarations.

## Authority boundary

The formal kernel proves additive algebra once the receiver map, actions,
equivariance, image fixedness and any claimed nonzero value are actually
supplied. It does not construct a Chow group, a correspondence, a cycle,
a realization map, an automorphism of a geometric object, or a nonzero
Griffiths class. It neither verifies those geometric hypotheses nor
upgrades a retrieval suggestion to a theorem. No formal Chow assertion,
formal Hodge-conjecture result, numeric substitute, or automatic atlas
promotion is made. `automatic_promotions=0`; the stable reusable kernel
and the campaign's separate mathematical claims retain distinct authority.
