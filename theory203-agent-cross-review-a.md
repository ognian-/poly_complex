# Theory 203 independent cross-review A

## Verdict

**PASS for all six modules.** No mathematical defect, placeholder proof, custom
axiom, or authority promotion was found. No reviewed source file requires a
fix.

The most important review conclusion is a scope boundary: the reusable graph
and cone theorems are kernel checked, while the concrete Theory-202 graph
enumeration remains a premise of the final corollary. Likewise, nothing in
these modules constructs or rules out the missing two-dimensional tube lift.

## Rebuild and source audit

The following pinned-toolchain build completed successfully:

```text
lake build EnvLean.ClaimAuthority \
  EnvLean.TraceSupertraceSeparation \
  EnvLean.FiniteGraphChain \
  EnvLean.TwoTermMappingCone \
  EnvLean.CommonSpineComparison \
  EnvLean.Theory202K7TL6

Build completed successfully (8711 jobs).
```

Each source was also elaborated directly. All six exited successfully, with no
warnings. The only emitted text was the modules' deliberate `#print axioms`
output.

A static scan found none of:

- `sorry` or `admit`;
- `native_decide`;
- custom `axiom` declarations;
- `Prop := True` scope shadows;
- unsafe declarations.

An independent `#print axioms` sample covered the central graph-rank,
mapping-cone equivalence and Euler formula, common-spine image and
path-independence results, and both the abstract and small-control Theory-202
cone profiles. They depend only on Lean/Mathlib's standard `propext`,
`Classical.choice`, and `Quot.sound`. The central `ClaimAuthority` theorems
themselves report no axioms.

## Module findings

### `ClaimAuthority.lean` — PASS

- Only `KernelClaim` contains a proof of its indexed proposition.
- Exact-external, finite-exhaustive, numerical, source-scoped, and proposal
  packets contain metadata only. Their phantom proposition cannot be
  eliminated.
- `ReflectedClaim` is a legitimate kernel bridge: its `decide P = true`
  equality is converted by `of_decide_eq_true`.
- The hostile `False` receipts correctly prove that there is no uniform
  promotion from any metadata-only authority to its proposition.
- Historical Theory-202 `nativeExact` is conservatively classified as
  external exact, not kernel checked.

No authority mismatch was found.

### `TraceSupertraceSeparation.lean` — PASS

- The trace polynomial specializes correctly at `1` to total trace and at
  `-1` to supertrace.
- Both cancellation fixtures reconstruct, including the version built from
  actual finite-dimensional linear traces.
- The positivity argument is sound: faithfulness and nontriviality make the
  trace of the unit strictly positive, so it cannot equal a functional that
  vanishes on the unit.
- The product-ring witness really is a faithful positive algebraic trace; the
  nonfaithful zero-functional hostile control prevents weakening the key
  hypothesis silently.
- The publication packet scopes the result to a finite algebraic separator and
  explicitly withholds analytic-completion claims.

Scope note: this proves a separator and a general `apply_one = 0` criterion;
it does **not** claim that total trace and supertrace differ on every graded
packet. The `evenOnlyPacket` control correctly documents that distinction.

### `FiniteGraphChain.lean` — PASS

- The addressed oriented incidence boundary is correct, including loops and
  parallel edges, and every boundary lies in the augmentation kernel.
- `ConnectedChainCertificate` supplies exactly the missing reverse inclusion:
  a linear lift of every augmentation-zero vertex chain.
- Rank-nullity and augmentation surjectivity yield the additive and subtraction
  forms of the connected cycle-rank formula without a hidden cardinality-only
  connectivity assumption.

Scope note: `ConnectedChainCertificate` is an algebraic splitting certificate,
not merely a Boolean graph-connectivity assertion. Concrete clients must
construct it (for example from a spanning tree); the module does not infer it
from counts.

### `TwoTermMappingCone.lean` — PASS

- The sign convention
  `d₂(x) = (f₁x,-d_Cx)`, `d₁(y,x) = d_Dy+f₀x` gives `d₁d₂=0` from the chain-map
  square.
- Cone homology is represented by the expected kernels, restricted range, and
  quotients.
- `ConeH₂` is linearly equivalent to the kernel of the induced map on
  degree-one homology.
- Surjectivity of `f₀` correctly forces cone `H₀` to vanish.
- The finite-dimensional Euler-rank formula uses all necessary hypotheses:
  finite dimensions, surjective `f₀`, and equality of degree-zero dimensions.

No concealed exactness or quasi-isomorphism assumption was found.

### `CommonSpineComparison.lean` — PASS

- The source-to-common retraction and injective common-to-target map are used
  materially, not decoratively.
- The induced degree-one image is exactly the transported common cycle space.
- Kernel, cokernel, and cone Betti **dimensions** are therefore independent of
  path choices inside the declared `SpineComparison` class.
- The zero-map hostile control shows why factorization through a common carrier
  without the retraction condition is insufficient.
- The extra cycle-balance hypothesis is exactly what is needed to identify
  cone `H₁` rank with the induced cokernel rank.

Scope note: path independence is not asserted for arbitrary boundary-preserving
maps or as an isomorphism of the actual residual spaces; it is a rank theorem
for comparisons carrying the full spine certificate.

### `Theory202K7TL6.lean` — PASS

- The graph arithmetic is consistent:
  `210-132+1=79`, `330-132+1=199`, and `476-132+1=345`.
- The common-spine formulas then give induced rank `79`, kernel `120`, and
  cokernel `266`.
- The cone Euler formula gives `(H₂,H₁,H₀)=(120,266,0)`.
- The small rational control independently realizes the analogous profile
  `(1,2,0)`.
- Crucially, the headline theorem requires actual quivers, three connected
  chain certificates, all cardinality equalities, and a full
  `SpineComparison`. It does not promote the Python enumeration merely from
  the six reported numbers.
- The file explicitly limits itself to the relation one-skeleton and withholds
  the 300-face/native-tube two-cell adapter.

Authority note: `graph_stage_ne_tube_two_cell_stage` proves only that the two
stage constructors are distinct. It should continue to be cited as a typed
scope marker, not as a theorem that no two-cell lift exists. The current prose
uses it in that appropriately limited way.

## Required fixes

None.

## Nonblocking publication guards

Future synthesis should retain these exact qualifiers:

1. “kernel-checked conditional corollary from graph certificates,” until the
   concrete finite enumeration is reflected into Lean;
2. “path-choice-independent Betti dimensions within the common-spine
   retraction class,” not arbitrary comparison maps;
3. “one-skeleton obstruction/profile,” not a native tube two-cell theorem;
4. “algebraic faithful positive trace,” not an analytic von Neumann or
   C*-algebra completion result.
