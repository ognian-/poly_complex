# Theory341 — post-native proof-forest and actual-coend source challenge

The native interval-chart proof, module and twelve tests froze before this
actual mirrored primary-source challenge. Their exact CURRENT byte hashes
are pinned in `theory341-corpus-overlap.json`, with canonical certificate
`320747d00c21f6447b126636d60534fc6761c9b603c83aad1cb12b3c63f12e08`.
No native proof append, module change or source-test insertion follows that
freeze. `automatic_promotions=0`; root alone adjudicates publication.

This event-triggered intake revisits two pinned primary mechanisms for the
NEW finite all-interval/proof-forest question. It does not indiscriminately
replay old mathematics, claim a new literature-first origin, or count earlier
source packets as independent evidence. All sources were read in place in
`../poly-assist`: no download, extraction, rewrite or mirror management.
Metadata, TeX, archives and exact passages were rehashed. Passage hashes
are original `sed -n 'FIRST,LASTp'` bytes including line endings. Only the
two selected mechanisms below were inspected; no corpus-completeness claim.

## 1. All combinations of reasonable spans, not an arbitrary cover compiler

Imma Gálvez-Carrillo, Joachim Kock and Andrew Tonks, *Decomposition spaces,
incidence algebras and Möbius inversion I: basic theory*, 1512.07573v4,
metadata v1 2015-12-23, v4 2018-04-24, retrieval 2026-09-10. Actual TeX
SHA-256 `6fff19dce1a476071a5080b301c2c86031d53363002ec550640aacce8d528556`.

The complete inspected passage, lines 3240–3335, defines generalized
comultiplication through X1 <- Xn -> X1^n. Its reasonable-span closure lemma
uses a monoidal twisted-arrow encoding and actual decomposition-space
pullback exactness. The classification proposition identifies reasonable
composites with the same source/target by canonical equivalence; the resulting
theorem gives a strong homotopy comonoid in LIN for an actual decomposition
space. The source receiver requires a simplicial infinity-groupoid carrying
active–inert pushouts to homotopy pullbacks, not just names for endpoints.

The new finite pilot below uses the incidence coalgebra of the poset
0<1<2<3. All five binary trees on four factors independently enumerate the
same twenty weak-cut interval quadruples. It preserves the five trees as
different proof routes, rather than turning equal maps into one occurrence.
This is a discrete finite source instance, not general theorem verification.

For the native cover chart, the all-tree result was already proved from the
actual chosen J cocycle and outer signed A/B actions BEFORE reading this
passage. No decomposition-space carrier, reasonable-span realization,
Beck–Chevalley witnesses or signed-chain comparison is supplied. Source
canonical equivalence does not authorize a chosen integral homotopy equality
or an arbitrary-cover cast. The default primary E retains fifty-four signed
entries; erasing it while folding equal secondary routes fails an immediate
native falsifier. The missing adapter can reopen only after its actual
objects/maps, ordering, lifts and differentials are supplied and checked.

## 2. Coend Fubini retains actual functor maps and comparison debt

Semon Rezchikov, *Noncommutative Cartier Formulae*, 2607.05360v1, metadata
submitted/updated 2026-07-06, retrieved 2026-09-11. Actual TeX digest
`fe08ce116d0073c38b61b17bc404d00e3a3cdc5b3377b41b849400305fdc8a0b`.

Lines 5314–5376 contain the complete generic-subdivision proposition and
displayed proof. Inputs are an actual G:D->C, X:C^op->Spaces,
Z:D->Spaces, and a specified coend expression
Y(c)=∫^d Z(d)×C(Gd,c). Coend Fubini/co-Yoneda compares
∫^c Y(c)×X(c) with ∫^d Z(d)×X(Gd). The chain-complex variant
requires an actual natural transformation, levelwise a weak equivalence,
and concludes a canonical weak equivalence, NOT equality of arbitrary
native chosen maps. Spectra/THH/cyclotomic claims are not verified here.

Unlike the earlier discrete-category shadow, the new exact pilot below has
NONIDENTITY arrows: C=(0->1), D=(0->1->2), G=(0,0,1), nested Z sets
with inclusion maps, and an actual contravariant X map 12->10. The ordinary
Set coend quotients seven left raw elements and nine right raw elements
into five classes; the explicit comparison gives a bijection. Quotient
relations, not just object counts or tuples, are checked. Replacing the
actual X map by a value outside X(0) is a hard invalid input.

This is only an ordinary finite Set reconstruction, not verification of
homotopy coends in Spaces, a chain-complex weak equivalence or signed-cover
secondary equality. A coend/forest resemblance supplies no receiver binding.
The source sharpens actual comparison-map debt without changing the native
chart, its fifty-four-entry primary residual, or its complete proof forest.

## 3. Reconstructible new finite pilots

Run the Python block below using
`env PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python`.
It creates no files, reads no new source, and prints the exact result/digest
recorded in the companion JSON. Both pilots are one scoped source-challenge
family, not independent learned examples for each tree or companion receipt.

```python
from itertools import product
import theory341_overlap as native

def shapes(n):
    if n == 1:
        return [None]
    return [(left, right) for k in range(1, n)
            for left in shapes(k) for right in shapes(n-k)]

def incidence(tree, a, b):
    if tree is None:
        return {((a, b),)}
    left, right = tree
    return {l + r for cut in range(a, b + 1)
            for l in incidence(left, a, cut) for r in incidence(right, cut, b)}

maps = [incidence(tree, 0, 3) for tree in shapes(4)]
assert len(maps) == 5 and all(m == maps[0] for m in maps)
assert len(maps[0]) == 20

def quotient(elements, relations):
    elements = set(elements)
    parents = {x: x for x in elements}
    def root(x):
        while parents[x] != x:
            x = parents[x]
        return x
    for a, b in relations:
        assert a in elements and b in elements
        a, b = root(a), root(b)
        parents[max(a, b)] = min(a, b)
    classes = {}
    for x in sorted(elements):
        classes.setdefault(root(x), set()).add(x)
    return list(classes.values())

# Y(0)={0,1}, Y(1)={0,1,2}, with inclusion: these are the
# ordinary left-Kan coends of the actual nested Z functor along G.
Y, X = {0: (0, 1), 1: (0, 1, 2)}, {0: (10, 11), 1: (12,)}
left_raw = {(c, z, x) for c in Y for z in Y[c] for x in X[c]}
left_relations = [((0, z, 10), (1, z, 12)) for z in Y[0]]
left_classes = quotient(left_raw, left_relations)
G, Z = {0: 0, 1: 0, 2: 1}, {0: (0,), 1: (0, 1), 2: (0, 1, 2)}
right_raw = {(d, z, x) for d in Z for z in Z[d] for x in X[G[d]]}
right_relations = []
for d, e in ((0, 1), (0, 2), (1, 2)):
    for z, x in product(Z[d], X[G[e]]):
        pull_x = x if G[d] == G[e] else 10
        right_relations.append(((d, z, pull_x), (e, z, x)))
right_classes = quotient(right_raw, right_relations)
left_lookup = {element: min(c) for c in left_classes for element in c}
images = []
for c in right_classes:
    image = {left_lookup[(G[d], z, x)] for d, z, x in c}
    assert len(image) == 1
    images.append(next(iter(image)))
assert len(images) == len(set(images)) == len(left_classes) == 5
assert set(images) == {min(c) for c in left_classes}
assert (0, 0, 12) not in left_raw  # invalid contravariant-map value

result = {
    "finite_incidence_pilot": {"trees_retained": 5, "four_factor_entries": 20,
                                "all_maps_equal": all(m == maps[0] for m in maps)},
    "ordinary_coend_pilot": {"left_raw_elements": len(left_raw),
        "right_raw_elements": len(right_raw), "left_quotient_classes": len(left_classes),
        "right_quotient_classes": len(right_classes), "comparison_bijective": True,
        "left_class_sizes": sorted(map(len, left_classes)),
        "right_class_sizes": sorted(map(len, right_classes)),
        "actual_nonidentity_functor_maps_retained": True},
    "native_certificate_sha256": native.digest(native.certificate()),
    "automatic_promotions": 0}
print(result)
print("pilot_sha256", native.digest(result))
```

No source theorem, source proximity or candidate count is promoted. All
native bytes and the canonical certificate remain frozen. All fifteen standing
hard gates stay open. The finite chart is a checked construction in its exact
receiver, not a global higher-coherence cast; new higher-dimensional/non-local
carriers, decomposition-space or coend adapters remain separately guarded
research questions with actual producer/comparison obligations.
