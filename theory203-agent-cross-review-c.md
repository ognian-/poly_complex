# Theory 203 independent cross-review C: annular Lean kernel

## Verdict

The five annular modules rebuild successfully as a group.  Their source
digests agree with `theory203-annular-panel.json`, and a direct source scan
found no `sorry`, `admit`, custom `axiom`, `native_decide`, unsafe declaration,
`Prop := True`, or placeholder marker.  The printed axiom dependencies are
only the standard Lean/Mathlib principles `propext`, `Classical.choice`, and
`Quot.sound`.

The formal kernel is sound at its stated level: perfect matchings and local
reconnection, a weighted basis action, abstract periodic relabeling,
linear-cut noncrossing guards, overlay connected components, and conditional
Gram adjointness.  It does **not** yet formalize a full annular
Temperley--Lieb representation, a surgery theorem for the canonical overlay
statistic, cyclic noncrossing closure, positive-semidefinite Gram matrices, or
native TL4/TL6 enumeration.  The modules themselves are generally careful
about these boundaries.  The main review risk is prose that silently upgrades
an assumption or a basis-level identity into one of those stronger results.

## Rebuild and integrity checks

Audited sources:

- `env-lean/EnvLean/PerfectMatching.lean`
- `env-lean/EnvLean/AnnularTLAction.lean`
- `env-lean/EnvLean/AnnularTLRotation.lean`
- `env-lean/EnvLean/AnnularTLNoncrossing.lean`
- `env-lean/EnvLean/AnnularTLGram.lean`
- `theory203-annular-panel.json`

Using the pinned Lean 4.33.0 environment, the command

```text
lake build EnvLean.PerfectMatching EnvLean.AnnularTLAction \
  EnvLean.AnnularTLRotation EnvLean.AnnularTLNoncrossing \
  EnvLean.AnnularTLGram
```

completed successfully (`8710` jobs).  All five SHA-256 values recorded by
the panel match the current sources.  The panel's zero-failure structural
checks are therefore reproducible for the files it names.

The panel's `definitions` and `theorems` fields are publication receipts, not
a complete declaration census: for example, some helper theorems and
abbreviations are not counted.  They should not be used as evidence for
semantic completeness.  Likewise, the panel contains no reflected finite
enumerator and its green checks do not certify TL4/TL6 Catalan counts.

## Exact theorem surface

### Perfect matching and reconnection

`PerfectMatching.Matching` is a fixed-point-free involutive permutation.  It
is not intrinsically finite, cyclically ordered, planar, or noncrossing.
Relabeling and type-changing transport preserve the matching laws and pairing
incidence.

The local operation

```text
reconnect matching left right
```

is defined by conjugating the matching with a transposition of partners.  The
module proves, with the appropriate endpoint hypotheses, that it pairs the
selected endpoints, is unchanged when they were already paired, is
idempotent, and is natural under relabeling.  It does not construct an overlay
or prove that a topological loop was created.  The later action module merely
assigns the scalar `delta` to the already-paired branch.  Thus “records loop
production” must be read as an encoded TL convention, not an overlay surgery
theorem.

### Basis action

`AnnularTLAction.ActionResult` stores a scalar and one matching.  `generator`
is a deterministic action on a single basis matching; `step` composes such
weighted basis actions.  This is not yet a free module of link patterns, a
linear extension, or an abstract TL algebra homomorphism.

For a commutative semiring and distinct ports,
`generator_quadratic` establishes the basis-level relation
`e_ab^2 = delta * e_ab`.  Relabeling covariance is also proved.  There is no
indexed adjacency package and hence no proof of either

```text
e_i * e_(i+1) * e_i = e_i
e_i * e_j = e_j * e_i       when i and j are distant.
```

Claims of “the TL relations” must therefore be restricted to the quadratic
basis-action law currently present.

### Periodic relabeling / rotation

`RotationSystem` consists of an arbitrary permutation, a positive certified
period (not necessarily minimal), and a proof that this iterate is the
identity.  The module does not derive finite order from finiteness of the
carrier.  It proves iteration laws, periodicity on matchings/results, exact
transport of pairing incidence, and
`RotationSystem.generator_rotate`: simultaneous relabeling of the input,
both ports, and output commutes with the generator.

Accordingly, “rotation conjugates every generator to its successor” is too
strong unless a separate cyclically indexed port system identifies the
transported ports with a successor generator.  The theorem currently gives
port-transport covariance under an assumed periodic permutation.  Orientation
reversal is not constructed in this module.

### Noncrossing

`ChordsCross` is strict interleaving in one fixed `LinearOrder`, and
`Noncrossing` excludes such crossings.  The module proves invariance under an
order isomorphism.  It also proves reconnection/generator preservation only
in the already-paired branch, where reconnection is definitionally reduced to
the unchanged matching.

It does not prove the genuinely planar adjacent-reconnection case.  A cyclic
rotation across the chosen cut need not be an order isomorphism, so the module
also does not prove cyclic or annular noncrossing closure, including a
last-to-first generator.  This limitation is explicitly acknowledged in the
source and should remain a guard on downstream summaries.

### Overlay statistic and Gram kernel

`AnnularTLGram` genuinely constructs the equivalence relation generated by
the union of two pairing relations and the quotient type of overlay
components.  It proves symmetry and simultaneous-relabeling invariance and
packages the resulting `Nat.card` as `overlayLoopStatistic`.

The interpretation as the usual number of closure loops is valid for finite
link-pattern clients.  There is no `[Finite alpha]` hypothesis on
`overlayLoops`; for an infinite quotient type, `Nat.card` is zero.  Infinite
or von-Neumann-dimensional clients therefore require a different statistic.

For any abstract `LoopStatistic`, the kernel

```text
gram delta left right = delta ^ loops left right
```

is proved symmetric and relabeling-invariant.  At `delta = 1` it deliberately
forgets loop counts.  `gram_pos_real` proves strict positivity of each scalar
entry when `delta > 0`; it does **not** construct a finite matrix or prove
positive semidefiniteness, positive definiteness, nondegeneracy, determinant
signs, or radical invariance.

`weightedGram` pairs one weighted basis result with one basis matching.  It is
not yet extended bilinearly to a module or completed space.

Most importantly, `LoopStatistic.SurgeryLaw` is a structure of three
hypotheses describing how loop counts change under local reconnection.  The
module does not prove that `overlayLoopStatistic` satisfies it and supplies no
canonical instance.  `generator_gram_adjoint` is therefore a valid
**conditional** basis-pairing theorem:

```text
law : statistic.SurgeryLaw  ->  generator Gram balance.
```

It is not an unconditional overlay surgery theorem or a full operator
self-adjointness theorem.  `rotation_isometry` is an unconditional scalar
kernel invariance under simultaneous relabeling, because it uses only the
relabel-invariance field of `LoopStatistic`.

## Five overstatement firewalls

| Topic | Kernel establishes | Not yet established |
|---|---|---|
| Overlay surgery | Conditional adjointness from an assumed `SurgeryLaw` | `overlayLoopStatistic.SurgeryLaw` |
| Noncrossing | Order-isomorphism invariance and unchanged already-paired branch | Adjacent planar reconnection or cyclic-cut closure |
| TL relations | Quadratic basis-action law and relabel covariance | Neighbor relation, distant commutation, full algebra representation |
| Positivity | Every real Gram entry is positive for `delta > 0` | Matrix PSD/PD, determinant, radical, Hilbert-space positivity |
| TL4/TL6 | Generic matching/action/statistic infrastructure | Native `Fin 4`/`Fin 6` enumeration or Catalan dimension theorem |

## Narrative and panel review

The dedicated Theory 203 annular notes are mostly appropriately guarded:
`theory203-agent-annular.md` explicitly lists the missing surgery,
neighbor/distant, cyclic-closure, and matrix-positivity results;
`theory203-gram-balance.md`, `theory203-noncrossing-stability.md`, and
`theory203-tl4-tl6-clients.md` likewise keep conditional and computational
claims separate.

Two phrases deserve continued precision:

1. In rotation summaries, replace “finite order and conjugates each generator
   to its successor” by “a supplied positive period closes, and simultaneous
   transport of the two ports intertwines the basis action.”
2. In reconnection summaries, replace an unqualified “records loop
   production” by “uses the conventional `delta` coefficient in the
   already-paired branch”; actual loop production awaits the canonical
   overlay surgery proof.

No Lean theorem needs correction for these points.  They are authority and
scope distinctions for downstream synthesis.

## Recommended next formal milestones

The shortest route from this kernel to a native annular TL client is:

1. prove `overlayLoopStatistic.SurgeryLaw` on a finite carrier, preferably by
   a component-equivalence argument rather than enumeration;
2. introduce cyclic order, adjacency, and generator indices, then prove
   planar reconnection closure and the neighboring/distant relations;
3. linearly extend basis actions and the Gram pairing to a finite free module;
4. reflect finite noncrossing matchings for `Fin 4` and `Fin 6`, proving the
   Catalan counts and connecting them to the Theory 202 regression data;
5. only then formulate matrix PSD/nondegeneracy statements, with the allowed
   `delta` regime made explicit.

Until those steps land, the present modules should be advertised as a clean,
reusable **annular matching/action kernel with conditional closure balance**,
not as a completed Temperley--Lieb or Jones formalization.
