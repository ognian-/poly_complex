# Theory340 — post-native primary coherence challenge

The native three-stage proof, executor and ten-test packet froze before actual
mirrored source inspection. Their CURRENT frozen hashes and the canonical
certificate are in `theory340-corpus-overlap.json`; no native proof append,
source test insertion or native constructor change follows the freeze. The
certificate remains
`200a8760f9291a6ad660759bd22cdb0eca3324aaff4c88b9d12187b12a1b0162`.
The old Theory339 pre-source proof digest is explicitly historical only,
not a digest of its current corrected file. `automatic_promotions=0`.

All primary sources were read in place under `../poly-assist`. No downloads,
extraction, rewriting or corpus management occurred. A case-insensitive
`rg -l 'associahedron|acyclic.carrier|Alexander.?Whitney|homotopy.coherent'`
scan of existing arXiv TeX returned 78 files; the bounded path preview showed
40. Metadata screening considered 1512.07573v4 and 2609.17282v1; the latter
was not deep-read. The actual primary challenge selected the historical
decomposition-space source and re-opened the pinned AW source in response
to the NEW associator obligation. This is not a corpus-completeness or
literature-first-origin claim. Source, archive, metadata and exact passage
hashes are pinned in JSON. Passage hashes use original bytes from
`sed -n 'FIRST,LASTp'`, including their line endings.

## 1. Objective higher coherence requires actual pullback witnesses

Imma Gálvez-Carrillo, Joachim Kock and Andrew Tonks, *Decomposition spaces,
incidence algebras and Möbius inversion I: basic theory*, pinned
1512.07573v4, has metadata v1 date 2015-12-23, v4 revision 2018-04-24,
retrieval 2026-09-10. Actual extracted TeX SHA-256 is
`6fff19dce1a476071a5080b301c2c86031d53363002ec550640aacce8d528556`.

The actual definition at lines 1778–1804 requires a simplicial
infinity-groupoid carrying active–inert pushouts to homotopy pullbacks.
Lines 2700–2760 explain the two Beck–Chevalley pullback squares for
coassociativity and distinguish a pi0-level comparison from objective
higher coherence. Lines 3240–3335 contain the generalized comultiplication
spans, closure lemma for reasonable linear functors, classification
proposition and the full strong-homotopy-comonoid theorem statement. The
displayed proofs use a monoidal twisted-arrow encoding, actual pullback
exactness, and reasonable spans with ordinalic left/segalic right legs.
Canonical equivalences between those composites are not literal equality
of arbitrary chosen integral chain homotopies.

The independent finite pilot uses the nerve of the poset 0<1<2<3. For an
interval [a,b], the incidence coproduct enumerates ALL cuts c with
a<=c<=b, producing [a,c]⊗[c,b]. The two three-factor composites on [0,3]
enumerate precisely the same ten triples [0,c]⊗[c,d]⊗[d,3]. This is an
exact finite discrete realization of the source mechanism, not verification
of its general infinity-category theorem or a receiver adapter.

For our signed-cover carrier, no simplicial decomposition-space model,
active–inert pullback witnesses or signed-chain comparison is supplied by
that paper. In particular the ACTUAL nonzero eighteen-entry native primary R
survives even though the two chosen secondary composites agree. Treating
canonical equivalence language as primary strictness fails this cheapest
native falsifier. The source sharpens the adapter debt and motivates an
all-parenthesization interval-chart client; it does not prove our local J
identity. A future adapter must check its actual objects, comparisons,
ordering, lift signs and differentials.

## 2. AW coherence is not AW symmetry or arbitrary comparison equality

Semon Rezchikov, *Noncommutative Cartier Formulae*, pinned 2607.05360v1,
has metadata submitted/updated 2026-07-06 and retrieval 2026-09-11. Its
current actual TeX digest is
`fe08ce116d0073c38b61b17bc404d00e3a3cdc5b3377b41b849400305fdc8a0b`.

The operative Dold–Kan setup and remark at lines 5205–5232 distinguish
the Eilenberg–Zilber lax symmetric monoidal map from the AW oplax map,
whose choice of diagonal faces is not symmetric. Disabled `iffalse`
remarks are excluded. The complete subdivision proposition/proof at
5314–5376 uses coend Fubini with actual specified functors. Its chain
complex variant requires a natural comparison transformation that is
levelwise a weak equivalence and concludes a weak equivalence, not equality
between independently chosen secondary maps.

The independent ordinary edge witness is
Δ(01)=0⊗01+01⊗1, which differs from its tensor flip. Thus the new native
strict associator cannot be relabeled a symmetric-monoidal transfer.
Nor can a generic subdivision weak equivalence replace the common actual
simplex-lift carrier proved natively. THH/cyclotomic statements, Steenrod
operations, model-category equivalences and spectra are not verified here.

## 3. Reconstructible exact source pilot and unchanged-native receipt

Run the following with the working absolute launcher
`/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python`
and `PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly`. It reads no new
source, writes no file, and reproduces the compact result pinned in JSON:

```python
import theory340_overlap as native

D = lambda a, b: [((a, c), (c, b)) for c in range(a, b + 1)]
left = {((a, c), (c, b), z)
        for x, z in D(0, 3) for a, b in [x]
        for (a, c), (c, b) in D(a, b)}
right = {(x, (a, c), (c, b))
         for x, z in D(0, 3) for a, b in [z]
         for (a, c), (c, b) in D(a, b)}
assert left == right and len(left) == 10
edge = {((0,), (0, 1)): 1, ((0, 1), (1,)): 1}
flip = {(b, a): value for (a, b), value in edge.items()}
assert edge != flip
result = {"finite_poset": [0, 1, 2, 3], "source_interval": [0, 3],
          "left_equals_right": left == right, "three_factor_entries": len(left),
          "AW_edge_not_symmetric": edge != flip,
          "native_certificate_sha256": native.digest(native.certificate()),
          "automatic_promotions": 0}
assert native.digest(result) == "54bf4ef1392fdcbea6cdebaed09ee97a77118055a6ed06d41e06cb6ed4022bba"
```

The source pilot leaves the native certificate and all ten native tests
unchanged. No general source theorem or literature proximity is promoted.
No standing hard gate is discharged. An arbitrary finite-cover-chain
all-tree theorem in this same rectangular receiver would be a DIRECT
Theory340 corollary by local rotations, not an independent mathematical or
training family. An actual interval-chart/fold compiler retaining Catalan
proof routes is a useful successor native client; an O(n²) interval-object
count must not be confused with O(n³) all-split validation cost. Actual
higher-dimensional/non-local associators remain a genuinely new carrier
frontier, not excluded by the local two-dimensional degree-three zero.
