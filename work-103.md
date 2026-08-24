# Work 103 — versioned normalization: repaired K0 and replacement obstruction

Status: complete.  Exact K0 normalization is proved under the selected `v2`
presentation, while the universally quantified normalization statement is
refuted for the same presentation by a certified all-zero octahedral witness.

Artifacts:

- `apoly/versioned_geometric_normalization.py` — retained occurrence theorem,
  K0 repair certificate, octahedral macroball, finite-path isolation theorem,
  replacement obstruction, and exact branch report;
- `experiments/exp118_versioned_geometric_normalization.py` — independent
  occurrence, endpoint, carrier, shape, and path-induction replay plus
  resealed attacks; and
- this Work log.

## 1. The old base case is genuinely repaired

The exact Work-86 all-zero tetrahedron K0 still satisfies

```text
U(K0) = empty,  G(U(K0)) = G(empty).
```

Work 102 supplies the exact two-step certified path

```text
0000 -> 0001 -> 0011.
```

The Work-103 certificate binds the `v2` total-presentation digest, both exact
macroball snapshots, both empty occurrence bags, the two typed lifts, and the
path digest.  Its disposition is

```text
proved-for-exact-K0.
```

The frozen Work-86 obstruction remains a true statement about
`M_total/Work85/v1`; it is explicitly not applied across the version boundary.

## 2. Occurrence normalization remains separate

The four presentation-independent occurrence rules—factor swap, occurrence
swap, opposite-pair cancellation, and birth—retain the Work-86 constructive
normal-form theorem for every finite exact occurrence word.  Work 103
byte-pins the original implementation and retains both a zero-connection
control and an unequal-coefficient separation control.

The import digest is

```text
94539a0932a95c88a0fec5fa81e7f80f9c670a8f9c8b9aace96cc17611377a00.
```

This theorem supplies no geometric path without certified horizontal lifts.
It is not used to infer either Work-103 geometric disposition.

## 3. Certified replacement witness

Let O0 be the canonical cone over the oriented octahedral sphere with six
zero-labelled semantic vertices and eight triangular macrofaces.  It has

```text
(vertices, edges, faces)                 (6,12,8)
(tau triangles, carrier tetrahedra)      (24,24)
constant incidence profile              (24,0,0)
U(O0)                                    empty
Phi(O0)                                  0.
```

Both O0 and `G(U(O0))=G(empty)` have independently replayable certified
fibre carriers.  The target has shape `(4,6,4,12,12)` and profile `(6,6,0)`.

## 4. Exact arbitrary-finite-path exclusion

The obstruction does not impose a length or intermediate-size bound.
Instead it proves a step-type induction for every finite `v2` path:

- each of the four vertical schemas leaves the literal semantic boundary
  unchanged;
- each structural equation is an oriented cellular reindexing and preserves
  semantic shape; and
- each new horizontal cell has an exact closed four-vertex ground endpoint,
  with no context or whiskering metavariable.

Starting from a six-vertex semantic sphere, vertical and structural steps
therefore remain six-vertex objects.  No horizontal source can ever match, so
there can be no first horizontal step.  The path can never reach the
four-vertex target.

Thus

```text
not Path_Mtotal/v2(O0,G(U(O0)))
```

and the universal statement

```text
Path_Mtotal/v2(B,G(U(B))) for every certified arithmetic macroball B
```

is refuted for the exact selected `v2` presentation.  The witness digest is

```text
ca586627f176cd4896864eee10f62270854fa0fc569e97f2d6fbe1a272c41390.
```

This is not a theorem against every possible finite local presentation.

## 5. Exact branch accounting

The two geometric dispositions deliberately have different sources:

| obligation | witness | disposition |
|---|---|---|
| exact former K0 base case | all-zero tetrahedron | `proved-for-exact-K0` |
| universal v2 normalization | all-zero octahedron | `refuted-for-Mtotal-v2` |

The K0 repair digest is

```text
a9dadd43ec0c7d56d85e6300ba9c3eea92bb643ed8932be7aa2c65899a238b5f,
```

and the complete report digest is

```text
93ee69b8f9b475d521ae58520bad56e398416cf1813f823680d9b8333cde34e9.
```

## 6. Verification and attacks

`exp118` completed **68 PASS, 0 FAIL**.  It independently normalized a mixed
occurrence word, reconstructed the exact K0 path, rebuilt the oriented
octahedral sphere and both certified carriers, checked all eight face
products, all shapes and profiles, every exact horizontal endpoint, and the
vertical/structural/horizontal step induction.

The resealed attacks removed occurrence rules and the nonimplication, changed
the Work-86 source pin, shortened or replaced the K0 path, applied the old
obstruction across versions, forged the octahedral shape and domain tag,
changed horizontal endpoint shapes, disabled step preservation and
arbitrary-path exclusion, weakened the quantified statement, conflated the
two witnesses, promoted the universal branch, and removed its scope
nonclaim.  Every mutation failed closed.

Source commitments are

```text
production  726376d00136806a202132b1837d4862c9065db9a19a8ff2ca5ef9e05dd4fad7
exp118      3d1b52c7f110dcc557cb28b1943c932fbad3e65fe686a03a740f9627734344e4
```

## 7. Exact nonclaims

Work 103 does not claim:

- that reconnecting K0 proves normalization for any larger class;
- failure for every finite local presentation;
- that occurrence normalization implies geometric normalization;
- convergence, coherence, FDT, a path-length bound, or path uniqueness;
- that the octahedral witness is minimal among all replacement witnesses; or
- any mutation of the old Work-86/87 obstruction in its frozen scope.

## 8. Next scope

Proceed to Work 104.  Rebuild the Work-87/88 invariant, falsifier, and kernel
classification for the exact `v2` digest.  The decisive pair must be O0 and
`G(empty)`, while the old K0 pair must be retained as connected and therefore
inadmissible as a `v2` no-path witness.  Classify the induced semantic kernel
branch without extrapolating beyond the selected presentation.

