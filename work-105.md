# Work 105 — version-pinned paths and exact applicable bounds

Status: complete.  Exact K0 has a certified shortest path of length two in the
full selected `v2` presentation.  Exact O0 has no path of any finite length by
the Work-104 invariant, not by bounded search.

Artifacts:

- `apoly/versioned_kernel_paths.py` — typed horizontal steps, full-presentation
  K0 minimality, O0 invariant obstruction, and scoped bound disposition;
- `experiments/exp120_versioned_kernel_paths.py` — independent semantic,
  carrier, BFS, structural, vertical, digest, and resealed-attack replay; and
- this Work log.

## 1. Typed positive path

The exact Work-102 path is repackaged as two typed closed-ground steps:

```text
0000 --H(0000,0001)--> 0001 --H(0001,0011)--> 0011.
```

Each step retains its directed semantic generator, certified identity carrier
lift, inverse identifier, exact endpoint snapshots, common carrier digest,
zero `Phi` values, and the explicit absence of contexts and whiskering.  The
three occurrence bags are empty and the steps compose literally.

The step digests are

```text
7eff1436e58136643db2134d029ab5757eb35a19277f9d2b69c0556e330a2ea0
7103643667c4920564d6ff8c9bf9be3af491d41bcf60212146d99f3b05e179c6.
```

## 2. Shortestness in the full presentation

The lower bound is not restricted to the selected ground graph.  Count the
one-labelled semantic vertices.

- K0 has count `0`; `G(empty)` has count `2`.
- Every Work-82 vertical occurrence retains the literal semantic fibre base,
  so its change is `0`.
- Both structural equations are label-preserving oriented reindexings, so
  their change is `0`.
- Each of the four directed horizontal cells changes exactly one binary
  semantic label, so its absolute change is `1`.

Every full-`v2` path therefore contains at least two horizontal cells and at
least two total steps.  The retained path attains that bound.  Work 101
independently confirms the ground-graph distance and records every rank-zero
and rank-one candidate as disconnected.

Thus the endpoint-specific theorem is

```text
distance_Mtotal/v2(K0,G(empty)) = 2.
```

The minimality digest is

```text
5341d586368b632a26f31d1f2cb956ae8a792fa5f5bdc0a4be99d6dc27cc4673,
```

and the complete positive certificate digest is

```text
6267b44e08fb3dcf6b41f8a9ec4e0b27a2bf8ce57431600c2f2de8442c931d6e.
```

## 3. Search-free negative path object

For the exact O0 and `G(empty)` endpoints, Work 105 retains the unequal
versioned detector values, common `Phi=0`, empty occurrence bags, and exact
Work-104 invariant digest.  Finite-path induction excludes every natural
length.  The certificate deliberately records

```text
search invoked         false
search radius          none
all finite lengths     excluded
shortest length        none
finite upper bound     none.
```

Its digest is

```text
ae185a5a88ae03f0582affcecbbb59c7cde1bd23b57bb689890ffbdfce70a2e5.
```

## 4. Exact bound disposition

There are two separate conclusions.

1. The K0 endpoint pair has exact shortest length two.
2. Since O0 is an equal-`Phi` pair with no finite path, no total finite bound
   can exist over all equal-`Phi` pairs for this presentation.

No uniform bound is proved for the remaining pairs that are reachable.  That
reachable-pair question remains

```text
open-outside-exact-endpoint.
```

The bound-disposition digest is

```text
c9ea94148ba4884a26d0426216015b92e443f8c479e56044059b7e837f0ece23,
```

and the complete Work-105 report digest is

```text
8502c05183b1df2435f1afebbecbf0505b0a022e42f30ab423333d005687e6f0.
```

## 5. Verification and attacks

`exp120` completed **80 PASS, 0 FAIL**.  It independently rebuilt the two
steps, all endpoint words, `Phi` and occurrence traces, carrier identities,
the selected-ground BFS distance, an actual carrier-changing vertical move,
and the label multisets of both structural equations.

Fully resealed mutations replaced lifts and contexts, weakened the lower
bound, changed the per-step label effect, removed path steps, replaced the
intermediate, identified detector values, introduced search radii, weakened
the all-length obstruction, attached finite bounds, promoted a uniform bound,
and removed a scope nonclaim.  Every mutation failed closed.

Source commitments are

```text
production  6e9276bc408f61c1cf732124a09c0d59737486075fdc7c48f77e5b970e5a7b7b
exp120      e799f757545bfee50bfdcf17487473158e110d3859aae20e47853ee29e15f8c6
```

## 6. Exact nonclaims

Work 105 does not claim:

- a uniform bound or diameter theorem for every reachable pair;
- path uniqueness for K0;
- a complexity classification;
- convergence, coherence, or FDT; or
- a path result for a different presentation or every finite locality.

## 7. Next scope

Proceed to Work 106.  Recompute double coherence, globular coherence, and FDT
for the exact `v2` presentation.  The finite three-object horizontal graph is
a tree and has no nontrivial horizontal branching, but this cannot discharge
mixed vertical/structural branchings or global termination.  Record each of
the three obligations separately and leave it open unless a complete proof is
actually constructed.
