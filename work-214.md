# Work 214 — typed interacting resolution base change

Status: complete.

Date: 2026-08-28.

Tenth work of the Interacting Resolution Base-Change campaign.

## 1. Outcome

Work 214 proves the bounded theorem selected by the Work-213 evidence
tournament.  It supplies two constructors over arbitrary finite free
integral chain complexes:

1. a strictly commuting fold square whose vertical maps are chain
   isomorphisms restricts to an integral chain isomorphism of kernels and
   induces an integral chain isomorphism of mapping cones;
2. strict forward and collapse fold squares equipped with compatible
   deformation retracts restrict to a deformation retract of kernels and
   induce a deformation retract of mapping cones.

The theorem is typed by its hypotheses.  It does not identify the semantic
carriers on opposite sides of a square, and it infers no branch, proof,
factor-completeness, cost, or dimension ontology.

## 2. Strict base change

For a commuting square

```text
      F
  C ------> A
  |         |
R |         | S
  v         v
  D ------> B
      G
```

with degreewise chain isomorphisms `R` and `S`, commutation gives

```text
G R k = S F k = 0
```

for every `k` in `ker(F)`.  Hence `R` and its inverse restrict to the two
kernel complexes.  On mapping cones the block map in degree `n` is

```text
diag(S_n, R_{n-1}).
```

The executable constructor verifies the chain identities, the square,
integrality of the kernel coordinates, both inverse identities, and the cone
chain-map identities before issuing a certificate.

The guarded EML target-plus-kernel splitting from Work 207 is a strict
instance.  Both kernel rank vectors are `(2,3,1)`, and both cone rank vectors
are `(3,7,5,1)`.

## 3. Compatible retract base change

The weaker geometric variant uses vertical inclusions `I`, collapses `P`,
and homotopies `H` satisfying

```text
P I = id,
id - I P = dH + Hd.
```

Both the forward and collapse fold squares must commute.  In addition, the
two refined homotopies must satisfy fold compatibility

```text
G H_rich = H_shared G.
```

These hypotheses make `I`, `P`, and `H` preserve the relevant kernels.  They
also make the cone off-diagonal obstruction vanish.  The induced cone
homotopy is

```text
diag(H_shared, -H_rich),
```

where the minus sign is forced by the shifted source summand of a mapping
cone.

The factor subdivision of Work 206 is an instance.  Its coarse/refined
kernel ranks are `(2,2)` and `(4,4)`; its coarse/refined cone ranks are
`(2,5,3)` and `(3,9,6)`.  Every restriction, left-inverse, and homotopy
identity is checked integrally.

## 4. Interacting indexed corollary

The same retract constructor is applied objectwise to all ten finite,
incidence-closed observations used by the Work-208 cyclic interacting
family.  This includes the empty observation and three observations inside
an ambient family of size `10^12`.

All ten theorem applications succeed.  The largest observation materializes
164 cells, and no ambient index is scanned.  Translation naturality remains
exact.  Thus the finite theorem extends lazily to a symbolic indexed family
through finite closed observation, not through a claim about an actually
materialized trillion-cell complex.

## 5. Necessary hypotheses

Four controls keep the statement sharp:

* chain isomorphisms that do not commute with the fold square are rejected;
* a commuting square without a vertical equivalence can map a zero cone to a
  cone with nonzero first homology and is rejected;
* an indexed observation without its boundary halo is not a subcomplex;
* disjoint copies with equal local semantics change adjacent `H_0` from
  `Z` to `Z^2` and are not called interacting.

These failures record reopening data.  A coherent homotopy square could
eventually weaken strict commutation, and a derived-category formulation
could eventually weaken explicit deformation retracts, but neither is
silently assumed here.

## 6. Unified consequence

The same typed law now covers two representations that were previously
separate:

* EML changes resolution by an algebraic, unimodular target-plus-kernel
  splitting;
* the factor complex changes resolution by a geometric subdivision and
  collapse.

What unifies them is not their ontology.  It is the commuting fold square and
the transport it induces on kernels and mapping cones.  Incidence closure is
then the bridge from finite witnesses to lazy indexed interaction.

## 7. Verification

The report identifier is

```text
Coh_poly/work214-typed-resolution-base-change-theorem/v1
```

with digest

```text
3c5f073b6823b147b60fae84934ddf6945492953f291b044f76f38ec1846f874
```

The gate pins the implementation and five parent sources, checks both
generic statements and both independent witnesses, exercises all ten
indexed applications, rejects fifteen report mutations, and preserves
Theory 11 and its ledger byte-for-byte.  Work 215 must reconstruct the
algebra independently before any public promotion.
