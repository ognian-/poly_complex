# Theory 203 annular Temperley--Lieb Lean lane

## Scope and authority

This lane turns the stable algebraic core behind Theory 202's annular panels
into reusable Lean theorems.  It does **not** promote the finite Python panels
to a general topological theorem by declaration.  In particular, finite
TL4/TL6 enumeration remains computational evidence, while the Lean files
prove the arity-independent statements listed below.

The implementation contains no `sorry`, `admit`, custom axiom, `Prop := True`,
or `native_decide` proof.  `#print axioms` reports only Lean/Mathlib's standard
quotient, extensionality, and choice principles.

Source-facing records include:

- `theory202-annular-tl4.md` and `theory202-annular-tl6.md`;
- `theory202-affine-tl-relations.md`;
- `theory202-annular-rotation.md`;
- `theory202-closure-gram-atlas.md`;
- the exact finite implementation in `apoly/theory202_math.py`.

## Module inventory

### `EnvLean/PerfectMatching.lean`

- `Matching α` is a fixed-point-free involutive permutation.
- Pair incidence is symmetric and has distinct endpoints.
- `transport` moves a matching across an arbitrary equivalence of carrier
  types; `relabel` is its permutation specialization.
- transport/relabel is functorial and reflects pair incidence exactly.
- `reconnect` is an actual conjugation by a transposition, not an opaque
  generator symbol.
- reconnection joins its designated distinct endpoints, is idempotent, fixes
  an already-present pair, and commutes with every relabeling.

### `EnvLean/AnnularTLAction.lean`

- The basis action records both scalar coefficient and target matching.
- A pre-existing local pair contributes the loop scalar `δ`; otherwise the
  coefficient is one.
- `generator_quadratic` proves, for every coefficient commutative semiring and
  every perfect matching, the genuine relation

  \[
  e_{ab}^{,2}=\delta e_{ab}.
  \]

- `generator_relabel` proves full naturality under marked-point permutation.

### `EnvLean/AnnularTLRotation.lean`

- `iterateEquiv` is an abstract, materialization-free iteration of a marked
  point permutation and composes additively.
- `RotationSystem` requires a positive certified period; no cyclic order is
  silently inferred from a finite type.
- Rotation has the certified period on every matching and weighted result.
- Pair incidence is transported exactly.
- `generator_rotate` proves annular covariance for every step count:
  rotate ports and input, apply the generator = apply then rotate.

### `EnvLean/AnnularTLNoncrossing.lean`

- `ChordsCross` is strict endpoint interleaving in a linearly cut boundary.
- It is invariant under reversal of either chord, exchange of the two chords,
  and arbitrary order isomorphism.
- `Noncrossing` is a matching-level predicate, exactly invariant under
  order-isomorphic change of coordinates.
- The already-paired branch of every TL generator preserves noncrossing.

The harder cyclic statement that reconnecting *adjacent* boundary points
preserves noncrossing needs an explicit cyclic-order/adjacency interface.  It
is not replaced by an untyped `Fin n` arithmetic trick.

### `EnvLean/AnnularTLGram.lean`

- `OverlayEdge`, `OverlaySetoid`, and `OverlayComponent` construct the genuine
  connected-component quotient of the union of two pairing graphs.
- `overlayComponentRelabelEquiv` proves simultaneous relabeling gives an
  equivalence of component types.
- `overlayLoops` is the resulting `Nat.card`, and
  `overlayLoopStatistic` packages proved symmetry and relabel invariance.
- The Gram kernel is `δ ^ overlayLoops`; symmetry, relabel invariance,
  positivity over `ℝ`, and rotation isometry are generic theorems.
- `generator_gram_adjoint` proves self-adjointness from three explicit local
  component-surgery equations.  Thus the remaining diagrammatic topology is
  exposed as `SurgeryLaw`, not hidden in a proof receipt.
- Hostile control: at `δ = 1` every Gram entry is one, so scalar Gram data
  cannot reconstruct overlay multiplicity.

## Honest residuals

The following were deliberately not asserted:

1. `overlayLoopStatistic` satisfies `SurgeryLaw`.  This should be proved by a
   component merge/split theorem for the quotient relation.  Once supplied,
   generator self-adjointness specializes immediately with no matrix
   enumeration.
2. The neighboring relation `e_i e_{i+1} e_i = e_i` and distant commutation.
   They should be established as reconnection identities, after which all
   finite Catalan clients inherit them.
3. Cyclic noncrossing closure under the last--first generator.  The present
   linear-cut predicate is rigorous, but rotation need not be an order
   isomorphism of the cut.  A cyclic-order structure is the right missing
   type.
4. Positivity or nondegeneracy of the full Gram matrix for arbitrary `δ`.
   Entrywise positivity is not matrix positivity, and root-of-unity quotients
   are precisely where nondegeneracy can fail.

These are mathematical residuals rather than build failures.

## Validation

With the pinned Theory 203 toolchain:

```text
lake build EnvLean.PerfectMatching EnvLean.AnnularTLAction \
  EnvLean.AnnularTLRotation EnvLean.AnnularTLNoncrossing \
  EnvLean.AnnularTLGram
```

passes all five modules (8,710 jobs including Mathlib dependencies).

## Successor themes unlocked

1. **Component surgery as a categorical trace theorem.**  Prove
   `SurgeryLaw` for overlay quotients once, then compare its merge/split proof
   with tube-algebra trace/cotrace and K7 boundary cancellation.  This can
   distinguish native closure from a scalar trace shadow.
2. **Cyclic-order operad for annular and braided clients.**  Add a typed cyclic
   adjacency package, prove noncrossing reconnection and the remaining affine
   TL relations generically, then make TL4/TL6 and coloured braid closures
   small clients rather than theorem sources.
3. **Spectral Gram quotients across the root-of-unity wall.**  Turn the generic
   overlay kernel into finite matrices, prove radical invariance under
   rotation and TL action, and connect quotient rank changes to Jones tower,
   tube-spectrum, and RDIC trace-rank coordinates.
