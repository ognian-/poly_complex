# Work 106 — versioned double/globular coherence and FDT

Status: complete.  Double coherence, globular coherence, and finite derivation
type are independently `OPEN` for the exact selected `v2` presentation.  The
finite horizontal ground subsystem has a scoped convergent orientation, but
the complete mixed filler and comparison obligations remain absent.

Artifacts:

- `apoly/versioned_geometric_coherence.py` — finite-computad profile, ground
  orientation and peak census, version-safe ancestry controls, seven-family
  matrix, role/globular gaps, and three global dispositions;
- `experiments/exp121_versioned_geometric_coherence.py` — independent graph,
  atlas, matrix, blocker, digest, and resealed-attack replay; and
- this Work log.

## 1. Exact finite computad is positive but insufficient

The new presentation has exact finite indexing data:

```text
vertical schemas             4
horizontal families          2
horizontal directions        4
structural equations         2
ground horizontal objects    3
label generators             2
context generators           0
whiskering generators        1.
```

Thus `finite_computad = true`.  The profile separately records that all
derived vertical occurrences have not been enumerated, finite convergence is
not proved, and no finite homotopy basis is supplied.  Its digest is

```text
19be398c62c9c0a86cfdef6b66f943533aa86515206d97de45d3317c8ea04e4d.
```

## 2. Scoped horizontal orientation

The exact inverse-closed horizontal ground graph has three objects, two
undirected edges, and four directed cells.  It is a tree, but its full
direction set has one nontrivial peak at `0001`, branching to `0000` and
`0011`.  Both branches have literal inverse joins back to `0001`; no coherence
filler is attached.

Select only the two forward cells and rank objects by their number of
one-labelled semantic vertices:

```text
0000 (0) -> 0001 (1) -> 0011 (2).
```

This exact three-object subsystem terminates, has no nontrivial forward peak,
is confluent, and has maximum path length two.  The certificate explicitly
sets both `coherence_fillers_supplied` and `global_transfer` to false.  Its
digest is

```text
b154a3152fab754c2a41d4ff80c741e27a3faf963adcbe8cba44aba05a290cfa,
```

and the inverse-closed peak digest is

```text
9a5af8fa65a1dbc81826fb0b964550da0100e13a382c560b7a02894e06f27362.
```

## 3. Version-safe Audit-4 controls

The unchanged Work-82 vertical manifest and Work-85 structural identifiers
permit exact replay of one Audit-4 vertical boundary and two structural
round-trip boundaries.  Their old presentation digest remains distinct from
the new `v2` digest.  They enter only as scoped boundary controls:

```text
retained fillers       0
conclusion transferred false.
```

The control digest is

```text
dccb422c6c70624dc49aeb88a6aff82eece0e37b50fcd31e1f4457508f1b1fcf.
```

## 4. Seven exact critical-family rows

The fresh matrix is:

| family | formal pairs | boundaries | fillers | completeness/disposition |
|---|---:|---:|---:|---|
| vertical/vertical | 16 | 1 | 0 | bounded witness only / not established |
| horizontal/horizontal | 16 | 1 | 0 | exact ground registry / not constructed |
| vertical/horizontal | 16 | 0 | 0 | not established / not constructed |
| structural/vertical | 8 | 0 | 0 | not established / not constructed |
| structural/horizontal | 8 | 0 | 0 | not established / not constructed |
| Peiffer/interchange | 64 | 1 | 0 | bounded witness only / not established |
| equation coherence | 2 | 2 | 0 | exact ground registry / not constructed |

The totals are 130 formal pairs, five retained boundaries, and zero admitted
fillers.  Exact ground coverage is not occurrence completeness for the
arbitrary-carrier vertical families.

## 5. Full role and globular gaps

The two-cell ground orientation does not select an orientation for all four
inverse-closed vertical schemas.  Full convergence is therefore not
established.  The two structural equations can still be named as `E`, but the
derived `S` family and complete critical fillers are absent.  The role-audit
digest is

```text
b546301ab9129f38593fff9bc3e98314cb6a6924f2a80417eb65428faef8a1a6.
```

Globularization has three separately typed gaps:

```text
source double coherence    not established
quotient compatibility     not constructed
comparison homotopies      incomplete.
```

The adapter is inapplicable and returns neither a positive nor negative
conclusion.  Its digest is

```text
270a5182e8e064db7a234f79b26e356231622a5d9f05958cb71d16375c955f80.
```

## 6. Three independent global dispositions

The exact result vector is

| property | disposition |
|---|---|
| double coherence | `OPEN` |
| globular coherence | `OPEN` |
| finite derivation type | `OPEN` |

Each row has property-specific blockers and neither a positive nor negative
proof digest.  Their disposition digests are

```text
double     0c14c6622d7bc11a99a9cbe1445144cf2830e7d9ca7a1814d601988aa40b28ad
globular   65e3a205b3b68632cdc1d6770e404b41f61bb742a7a495f7213ad77a80da95cc
FDT        76d8324f7201fcb7fb6b876fe5ea7305f2ec03c66fb611eab3b569a9efbc88b6.
```

The complete report digest is

```text
564b2f33badffe5e7cd027ccbbc6e00aa19de9fa436f3e95d9679036ef8cfca8.
```

## 7. Verification and attacks

`exp121` completed **94 PASS, 0 FAIL**.  It independently reconstructed the
finite indexing counts, inverse pairs, tree, full peak, forward distances,
retained Audit-4 atlas controls, all seven family rows, role gaps, globular
gaps, and each global blocker vector.

Fully resealed mutations invented peak or ancestry fillers, deleted the peak,
transferred the ground theorem globally, erased finite computadicity, inferred
convergence, marked an unfilled family satisfied, altered pair counts,
selected an unsupported vertical orientation, promoted complete fillers,
applied the incomplete globular adapter, attached a proof to an `OPEN` row,
removed blockers, and promoted FDT.  Every mutation failed closed.

Source commitments are

```text
production  54f9e813b99e91e9c215990166795f321acec77484a865669fe5dcfe57d6cb3b
exp121      a90c1656380c1f2e89fcc1eb691878ffc6f992bc447b65d6b6afc68f57d64ea2
```

## 8. Exact nonclaims

Work 106 does not claim:

- that finite computadicity implies convergence, coherence, or FDT;
- that the scoped horizontal orientation transfers to mixed families;
- coherence fillers for a joinable boundary;
- noncoherence or non-FDT from missing fillers; or
- any transfer of an Audit-4 disposition across presentation versions.

## 9. Next scope

Proceed to Work 107.  Construct the component map induced by semantic `Phi`
for the exact `v2` path relation.  The former K0 pair must map from one
component, but O0 and `G(empty)` must remain two distinct components with the
same image.  Classify well-definedness, surjectivity, and injectivity without
promoting the repaired witness to global injectivity.
