# Work 102 — selected versioned presentation, certified lifts, and endpoint path

Status: complete.  The Work-101 selected mask `0x0011` is constructed as a
fresh finite `v2` move presentation, and exact certified K0-to-`G(empty)`
connectivity is proved for that presentation.

Artifacts:

- `apoly/versioned_geometric_presentation.py` — directed semantic cells,
  directed certified lifts, finite computad manifest, new presentation guard,
  total presentation, endpoint path, and scoped report;
- `experiments/exp117_versioned_geometric_presentation.py` — independent
  presentation/path reconstruction and resealed attacks; and
- this Work log.

## 1. A new type and namespace, not a Work-85 mutation

The accepted identifier is

```text
M_total/post-audit4/tetra-zero/v2/candidate-0011
```

and its predecessor remains the byte-guarded
`M_total/Work85/v1`.  A typed guard accepts only the new identifier/digest
pair and rejects the predecessor.  The Work-85 horizontal digest remains the
exact empty-family digest; no Work-84 candidate is retroactively lifted or
selected.

The new horizontal cells are deliberately not coerced into the Work-84
variable-context `SemanticSchema` type.  They inhabit a fresh finite-ground
type whose matcher is the complete fixed tetrahedral object and whose only
whiskering is the identity.

## 2. Exact semantic and lift presentation

The selected families are

```text
H0/v1/0000--0001
H0/v1/0001--0011.
```

Each family contributes a forward and reverse semantic cell, for four
directed horizontal generators total.  Every directed cell retains its exact
Work-100 facewise `Phi` certificate and names its literal inverse.  Every
directed lift retains the matching certified-carrier identity certificate;
forward and reverse endpoints swap literally.

The four semantic/lift digest pairs have ordered commitment

```text
86e082b9e25ece47680558afe269c5ed8af27b511a833ea0a2e3dcba14990f72.
```

All four use the common certified carrier digest

```text
f5116c7b9d7279c9521431fb91999521c15dd4178af7275e0671c8cfc803ab70.
```

The horizontal presentation has exact digest

```text
16dbbaf042ba42a00012aff1748994888554076aae02fe2d0d9d7d473b6d5c7c.
```

## 3. Finite total computad

The `v2` computad manifest retains:

- the exact four Work-82 inverse-paired vertical schemas and `M_V` digest;
- the two selected inverse-closed horizontal families, represented by four
  directed certified lifts;
- the exact two frozen Work-85 label-preserving structural equation IDs;
- binary constant labels `0,1` for the ground horizontal registry;
- no horizontal context generator; and
- the sole identity whisker.

All indexing sets are literal finite tuples.  The computad digest is

```text
21bdf53e795749add7a2a1730c80e94d9afe56184b8f616ef090c83922e84fc1.
```

The total presentation digest is

```text
08c5ea34197f7db0c62c3142b412ed636c46dd532e120aed8be9ea8844b6eca1,
```

which is distinct from the frozen Work-85 digest
`9c038e4f...05eac8`.

## 4. Exact former-obstruction path

The two forward lifts compose literally:

```text
K0 = 0000  -->  0001  -->  0011 = G(empty).
```

All three objects are rebuilt as exact Work-80 macroballs.  The first and
last are exact Work-86 K0 and `G(U(K0))=G(empty)`.  Every object has semantic
`Phi=0` and raw occurrence bag empty.  Both lift endpoints are independently
certified Work-82 fibre carriers, and the target fibre of the first step is
the source fibre of the second.

The path digest is

```text
d5833105985f710717c3c24304bcb559869de84ef43bf5cb8226fb9b3e8aa52a.
```

The old Work-87 constant-incidence profile changes visibly:

```text
(12,0,0)  -->  (9,3,0)  -->  (6,6,0).
```

Therefore the frozen Work-87 theorem remains true for
`M_total/Work85/v1`, but its invariant is not preserved by the new horizontal
cells and cannot separate these endpoints under `v2`.  This is a direct new
path, not a logical negation of an old theorem.

## 5. Verification and attacks

`exp117` completed **71 PASS, 0 FAIL**.  It reconstructed the selection,
inverse pairing, semantic and lift registries, certified fibre endpoints,
finite indices, version guard, exact path objects, `Phi`, occurrence bags,
and profile trace.

The resealed attack panel redirected semantic endpoints and inverse names,
forged lift digests and cross-bound certificates, substituted the unselected
co-minimal mask, removed reverse cells and lifts, removed vertical and
structural data, denied finite indexing, collapsed the old/new digest guard,
reordered path steps, flattened the profile trace, replaced the intermediate
object, and promoted universal normalization or old-invariant preservation.
Every attack failed closed.

Recursive subprocess replay was intentionally not embedded in `exp117`: the
already nested `exp116 -> exp115 -> exp114` chain and the imported `v2`
objects exceed this runner's concurrent resident-memory ceiling.  The gate
instead byte-pins and rebuilds the exact Work-101 report boundary; sequential
fresh-process replay is retained for the campaign capstone.

The report digest and source commitments are

```text
report      05ae97166ca72370b358e429a05f3a7f7f606a0373c403000c6e313e54663eae
production  ab281b689f158af72f943dada0db9ba8a9bf151f5a17c0787c41d51c775a5580
exp117      3ea7d5e282d24d12cee00efa427ff6ffe4b9e2d0cb3c5e2409c75ce264660c09
```

## 6. Exact nonclaims

Work 102 does not claim:

- `B ~ G(U(B))` for any B other than the displayed exact K0 witness;
- universal geometric kernel generation or component-map injectivity;
- a variable-context schema, context closure, or a successful Work-85 collar;
- that the old Work-87 invariant theorem was false in its frozen scope;
- convergence, coherence, FDT, or uniqueness of the two-step path;
- a result for arbitrary PL complexes or other macroball syntaxes; or
- any mutation of an Audit-4 artifact or status.

## 7. Next scope

Proceed to Work 103.  Rebuild the Work-86 normalization surface under the
exact `v2` digest guard: retain the positive occurrence normal-form theorem,
replace only the exact K0 empty-occurrence obstruction with the displayed
path, and state the universal `B ~ G(U(B))` obligation as open unless a proof
for every certified arithmetic macroball is actually constructed.

