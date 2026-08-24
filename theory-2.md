# Arithmetic Polyhedral Complexes — Versioned Geometric Extension

## Post–Audit-4 minimal-generator campaign

## Abstract

This document is a successor to `theory-1.md`; it does not rewrite that
signed ancestry surface.  It studies one exact question left by Audit 4.  The
frozen presentation

```text
M_total/Work85/v1
```

cannot connect the certified all-zero tetrahedral macroball K0 to
`G(empty)`, even though both have semantic value zero.  We freeze a finite
universe of sixteen reversible, semantic-ground tetrahedral relabellings and
ask for the smallest subset which repairs that one pair while preserving
semantic `Phi` and certified carriers.

The complete finite search has a two-generator minimum.  Its selected
presentation is

```text
M_total/post-audit4/tetra-zero/v2/candidate-0011.
```

It connects K0 to `G(empty)` by a shortest path of length two.  This repair is
not a universal geometric normalization theorem.  A certified all-zero
octahedral macroball O0, and more generally every all-zero `n`-gonal
bipyramid for `n>=3`, still has semantic value zero but cannot reach
`G(empty)` in the selected presentation.  Consequently the induced map from
exact `v2` components to the implemented image of `Phi` is well defined and
surjective, but not injective.  Double coherence, globular coherence, and
finite derivation type remain independently open.

---

## 1. Immutable ancestry and version boundary

The Audit-4 predecessor is commit `e573d89`, with exact presentation digest

```text
M_total/Work85/v1
9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8.
```

The predecessor has four inverse-closed vertical schemas, no admitted
horizontal geometric generator, and two structural reindexing equations.  In
that exact presentation, K0 and `G(empty)` lie in distinct components.

The successor does not mutate that theorem.  It uses a new identifier and
digest, and every theorem below is version-pinned.  In particular, a no-path
theorem for `M_total/Work85/v1` cannot be applied after adding horizontal
cells, and a path in `v2` cannot be projected backwards as a path in `v1`.

The exact successor digest is

```text
08c5ea34197f7db0c62c3142b412ed636c46dd532e120aed8be9ea8844b6eca1.
```

---

## 2. Frozen finite generator universe

Fix the oriented tetrahedral semantic sphere on vertices `0,1,2,3`.  Label
each vertex by `0` or `1`, and retain precisely the words of Hamming weight at
most two.  Every admitted word has semantic `Phi=0`.  The state count is

```text
C(4,0)+C(4,1)+C(4,2)=11.
```

A candidate reversible ground generator joins two admitted words differing
in one bit.  It inspects the complete closed tetrahedral sphere, changes one
semantic vertex, changes three face incidences, and has no context or
whiskering parameter.  There are four weight-zero/weight-one edges and twelve
weight-one/weight-two edges, hence sixteen reversible families.

A candidate presentation is an arbitrary subset of those sixteen families.
The exact search space therefore has

```text
2^16=65,536
```

members.  Rank is generator cardinality followed by the lexicographic tuple
of generator identifiers.  Cardinality is the mathematical minimum;
lexicographic order selects one candidate only after the complete co-minimal
frontier is retained.

### Theorem 2.1 — exact finite universe

The eleven states, sixteen Hamming edges, and 65,536 subsets are independently
enumerated by cartesian-product/pair generation, zero-bit toggles, integer
masks, and lexicographic combinations.  The enumerators agree exactly.

This theorem is exhaustive only for the declared ground tetrahedral universe.
It does not enumerate all finite local geometric schemas.

---

## 3. Atomic semantic and carrier soundness

Every one of the sixteen candidate families is checked in both directions.
For each endpoint, every one of the four oriented macrofaces has literal
product zero, so exact semantic `Phi` is preserved facewise.  Across all
families this audits 128 endpoint face products.

The canonical fibre carriers at both endpoints have the same literal carrier
snapshot.  Each family therefore has a replayable certified identity-carrier
lift; the semantic decoration changes at exactly one boundary code and all
mesh/interior policies remain inert.

### Theorem 3.1 — atomic validation

All sixteen candidate families preserve exact semantic `Phi` and carry
certified identity lifts.  No candidate is rejected by either atomic gate.

Atomic soundness does not imply endpoint connectivity for a selected subset.

---

## 4. Exhaustive minimum and selected presentation

Every one of the 65,536 candidate masks is classified for soundness and exact
K0-to-`G(empty)` connectivity.  Breadth-first closure and disjoint-set union
produce the same reachable component for every mask.

The census is

```text
connected       35,082
disconnected    30,454.
```

K0 is `0000` and `G(empty)` is `0011`.  Since a generator changes one bit,
at least two generators are necessary.  Every size-zero or size-one mask is
disconnected.  Exactly two size-two masks succeed:

```text
0x0011 and 0x0082.
```

The lexicographically first complete generator tuple selects `0x0011`.

### Theorem 4.1 — finite-universe minimum

The minimum successful cardinality in the frozen universe is two, the
complete co-minimal frontier is `{0x0011,0x0082}`, and the deterministic
selected path is

```text
0000 -> 0001 -> 0011.
```

This is not minimality among every finite local presentation.

### Definition 4.2 — selected v2 presentation

The selected semantic horizontal presentation has two reversible families,
four directed cells, and four certified identity lifts.  Together with the
four Work-82 vertical schemas and two structural equations it forms a finite
versioned computad with no context generators and identity whiskering only.

---

## 5. Normalization: repaired base case and failed universal statement

The occurrence-level coefficient normal-form theorem remains valid and
separate: finite exact occurrence words are normalized by factor swaps,
occurrence swaps, cancellation, and birth/death.  It does not by itself
supply geometric paths.

For exact K0,

```text
U(K0)=empty,
G(U(K0))=G(empty),
```

and the selected horizontal cells give the certified two-step path above.
Thus the former Audit-4 base obstruction is genuinely repaired in `v2`.

Now let O0 be the canonical cone over the all-zero oriented octahedral sphere.
It has

```text
(vertices,edges,faces)            (6,12,8)
(tau triangles,carrier tets)      (24,24)
U(O0)                             empty
Phi(O0)                           0.
```

The target `G(empty)` has semantic shape `(4,6,4)`.  Vertical occurrences
retain the literal semantic boundary, structural equations preserve its
shape, and every new horizontal cell has an exact closed four-vertex ground
endpoint with no context metavariable.  Starting at O0, no first horizontal
step can ever become enabled.  Hence no arbitrary finite `v2` path reaches
the target.

### Theorem 5.1 — exact normalization split

Exact K0 normalization is proved for `v2`, while the statement

```text
for every certified arithmetic macroball B,
Path_Mtotal/v2(B,G(U(B)))
```

is refuted by O0.

This is a refutation for the selected presentation, not for every possible
finite local presentation.

---

## 6. Versioned invariant and kernel classification

The old constant-incidence detector is not invariant under the repaired path:

```text
(12,0,0) -> (9,3,0) -> (6,6,0).
```

The fresh detector collapses the three selected tetrahedral ground objects to
one value.  Outside that component it retains semantic `(V,E,F)` and the
exact semantic boundary-invariant value.  Carrier tetrahedron count is
deliberately excluded because vertical moves can change it.

The detector is defined on semantic spheres, arithmetic macroballs, fibre
bases, fibre states, and certified fibre carriers through their common
semantic base.  It is preserved by all four vertical schemas, all four
directed horizontal cells, and both structural equations, hence by every
arbitrary finite exact `v2` path.

O0 and `G(empty)` have equal `Phi` and empty occurrence bags but distinct
detector values, so they lie in distinct components.

For every integer `n>=3`, the all-zero `n`-gonal bipyramid has

```text
(V,E,F,tau,carrier)=(n+2,3n,2n,6n,6n),
U=empty,
Phi=0.
```

It has at least five semantic vertices and is detector-separated from
`G(empty)`.  The same arbitrary-path invariant excludes a finite path.

### Theorem 6.1 — exact v2 kernel branch

The semantic kernel is not component-complete for the selected presentation.
The branch is

```text
negative-for-Mtotal-v2.
```

The former K0 pair is connected and is not an admissible `v2`
counterexample.

---

## 7. Exact path objects and bounds

Each K0 path step retains the full directed semantic generator, certified
carrier lift, inverse identifier, endpoint snapshots, and absence of context
or whiskering.

Count one-labelled semantic vertices.  K0 has zero and `G(empty)` has two.
Vertical and structural steps change this count by zero, while every selected
horizontal direction changes it by exactly one.  Every full-`v2` path between
the endpoints has at least two total steps, and the retained path attains the
bound.

### Theorem 7.1 — exact K0 distance

```text
distance_Mtotal/v2(K0,G(empty))=2.
```

For O0, the invariant excludes all finite natural lengths without invoking a
search or serializing a radius.  There is no shortest length or finite upper
bound for that disconnected pair.  Consequently no total finite bound exists
over all equal-`Phi` pairs.  No uniform bound is proved for the remaining
reachable pairs.

---

## 8. Coherence and finite derivation type

The exact `v2` registry is a finite computad.  Its horizontal ground graph is
the three-vertex tree

```text
0000 -- 0001 -- 0011.
```

The two forward directions strictly increase one-count, terminate in `0011`,
have no nontrivial forward peak, and are confluent on this exact finite
subsystem.  The full inverse-closed direction set has one explicit peak at
`0001`; its inverse joins are present but no coherence filler is admitted.

The fresh critical-family matrix has seven rows, 130 formal schema pairs,
five retained boundaries, and zero admitted fillers.  No orientation is
selected for the complete vertical system, full convergence is not
established, mixed vertical/horizontal and structural action squares are
absent, and no finite homotopy basis or finite Tietze comparison is supplied.

The double-to-globular adapter separately lacks source double coherence,
quotient compatibility, and comparison homotopies.

### Disposition 8.1 — global higher rewriting

For the exact selected `v2` presentation:

```text
double coherence       OPEN
globular coherence     OPEN
finite derivation type OPEN.
```

Finite computadicity does not imply any of those three results.  Missing
fillers prove neither noncoherence nor non-FDT.

---

## 9. The component map induced by Phi

Let `~_v2` be the equivalence closure of every typed exact vertical,
horizontal, and structural occurrence.  Step soundness gives a well-defined
map

```text
barPhi_v2 : pi0(M_total/v2) -> im(Phi),
barPhi_v2([B])=Phi(B).
```

It is onto the implemented image by definition: every value in `im(Phi)` has
a certified representative `B` and is the image of `[B]`.  This
surjectivity is not a kernel theorem.

The certified K0 path proves

```text
[K0]=[G(empty)].
```

The O0 invariant proves

```text
[O0] != [G(empty)],
barPhi_v2([O0])=barPhi_v2([G(empty)])=0.
```

### Theorem 9.1 — versioned geometric UAPoly disposition

The induced component map is well defined and surjective onto its implemented
image, but it is not injective for the selected `v2` presentation.

Component noninjectivity is independent of the open coherence/FDT questions:
it neither proves noncoherence nor would be repaired merely by organizing
parallel paths.

---

## 10. Exact theorem ledger summary

| result | disposition | exact scope |
|---|---|---|
| finite tetrahedral candidate universe | computed | 11 states, 16 reversible families, 65,536 subsets |
| atomic generator soundness | proved | all 16 exact ground families |
| minimum reconnecting subset | proved | cardinality 2; masks `0x0011`, `0x0082` |
| selected `v2` computad | proved | candidate `0x0011`; 4 vertical, 4 horizontal, 2 structural directions |
| exact K0 normalization | proved | shortest path length 2 |
| universal `v2` normalization | refuted | O0 to `G(empty)` |
| exact `v2` kernel completeness | refuted | O0 and all-zero bipyramid family |
| double coherence | open | complete exact `v2` presentation |
| globular coherence | open | complete exact `v2` presentation |
| finite derivation type | open | complete exact `v2` presentation |
| induced component-map injectivity | refuted | declared certified class under exact `v2` |

Machine-readable records live in `theorem-ledger-2.json`.

---

## 11. Relationship to theory-1.md

This campaign resolves one narrow successor question: the smallest generator
subset in one frozen finite universe which repairs the Audit-4 K0 witness, and
the consequences of selecting it.  It does not make `theory-1.md` globally
complete.

In particular, the following broad ambitions remain outside the proved
scope:

- a finite local presentation whose components are exactly all semantic
  `Phi` fibres;
- universal geometric normalization `B ~ G(U(B))`;
- convergence, double or globular coherence, and FDT for the complete
  geometric presentation;
- uniform path-length or complexity bounds for reachable semantic fibres;
- unrestricted arithmetic complexes, arbitrary PL carriers,
  `CircuitMacroball`, or braided/ribbon syntax; and
- a theorem that no alternative finite local presentation can be kernel
  complete.

The new results are therefore a precise partial extension: they replace one
obsolete witness after a version change, exhibit a stronger replacement
family, and keep the remaining theory debts explicit.

---

## 12. Nonclaims

Nothing in this extension claims:

1. that the sixteen ground families exhaust all meaningful geometric moves;
2. that finite-universe minimality is global finite-presentation minimality;
3. that repairing K0 proves universal normalization or component injectivity;
4. that the O0 family rules out every alternative finite locality;
5. that finite computadicity supplies convergence, coherence, or FDT;
6. that surjectivity onto `im(Phi)` implies injectivity;
7. that component noninjectivity implies noncoherence or non-FDT; or
8. that any frozen Audit-4 theorem, review, ledger status, or presentation has
   been mutated.
