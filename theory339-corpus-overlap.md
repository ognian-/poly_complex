# Theory339 — post-native AW and subdivision source challenge

The native graded-cover proof, executor and ten tests froze before source
inspection at respectively `7e25d0910764b9f7d130dad3defe72faaeb8cd441fec2f1be86b01e366b55c07`,
`405f1ad950a3316246104ce726c54ebf3c2b997dd5ff73fa03a67e2baf14b984`
and `f82d8dd951130a3595afd4462f733a384ed84e40abbb6d02098c05743a589d79`.
The original pre-source proof pin is historical: its introduction later
received an explicit chronology correction (questions committed before blind
freeze, but hidden from the blind role) and a post-source receipt was appended.
The JSON separately pins the current corrected proof. Their canonical certificate digest was
`db794beaf549f3ebe0fd66f3e9b571ed13c718931414046d91036fc7673e74d1`.
The blind halo and prospective-question chronology is in the native proof.
Two fresh post-native tests below challenge symmetry and reconstruction.
This is an advisory exact-source/historical-reopening packet.

All mirrored material was read in place. No downloads, extraction, metadata
management or mirror writes occurred. JSON pins file/archive/metadata and
passage hashes. Passage hashes use existing bytes emitted by
`sed -n 'FIRST,LASTp'`, including original line endings. The local textual
scan used `acyclic.carrier|Alexander.?Whitney` over existing TeX, producing
four candidate source files; two were inspected. This is a bounded source
visibility statement, not a corpus-completeness claim.

## 1. AW order choices are not symmetric monoidal structure

Semon Rezchikov, *Noncommutative Cartier Formulae*, pinned `2607.05360v1`,
has metadata submission/update 2026-07-06 and retrieval 2026-09-11.
The actual `source/main.tex` is SHA-256
`fe08ce116d0073c38b61b17bc404d00e3a3cdc5b3377b41b849400305fdc8a0b`;
its existing archive is
`737771aee4a7a92d32db79bcbfaf2aa32bf2e0cab901b42d2682a094c1fae06e`.

Lines 5205--5232 inspect the full normalized/fat Dold-Kan setup and the
`rk:dold-kan` remark: normalization uses alternating faces; the AW-induced
oplax monoidal structure is not symmetric because it chooses diagonal faces.
Referenced model-category and Steenrod results are not independently verified.
The source contains three further remarks inside `\iffalse` at lines
5234--5280; they are not operative source statements and were not used.

The independent receiver-side challenge is only the ordinary integral edge:
Δ(01)=0⊗01+01⊗1 differs from its tensor flip. Their difference is
d(-01⊗01). This directly rejects a strict-symmetry interpretation and agrees
with the native least-target-order edge homotopy. It does not verify the
paper's THH/cyclotomic formulae, produce Steenrod operations, or transport a
symmetric-monoidal category to the real-torus receiver.

## 2. Subdivision needs an actual comparison, not a resemblance

Lines 5314--5376 contain the coend subdivision identity and the full
`prop:generic-subdivision-proposition` proof. Its input is a functor G:D→C,
functors X:C^op→Spaces, Y:C→Spaces, Z:D→Spaces and a specified coend
identity Y(c)=∫^d Z(d)×C(Gd,c). Fubini and co-Yoneda identify the two
realizations. The chain-complex variant requires a natural transformation
that is levelwise a weak equivalence, and concludes a canonical weak
equivalence; it is not a claim of equality between arbitrary native maps.
The nearby cofibrant fat-realization claim is guarded separately.

The test reconstructs only the finite discrete-category case: C has two
objects, D has three, G has fibers of sizes two and one, and finite X,Z
give two explicitly inverse eight-element reindexings. No chain-complex,
spectral, cofibrancy or general coend theorem is verified by that set pilot.
This source mechanism sharpens the native-realization guard: a subdivision
or categorical receiver would need the actual comparison transformations
and their differential/weak-equivalence checks. It neither supplies our
signed cover lifts nor removes the exact nonzero secondary R.

## 3. Historical Čech DG multiplication preserves front/back asymmetry

Marco Porta, Liran Shaul and Amnon Yekutieli, *On the Homology of Completion
and Torsion*, pinned `1010.4386v5`, has metadata original submission
2010-10-21 and retrieval 2026-09-10; no v5 date is inferred from v1.
Actual `source/main.tex` is
`1235ba24e8531cbf1e7c0df17d75f28237e56ee2fa6e856f86809848c72c4892`,
and archive is
`fe01cf40ad24d64393520ee8899aef86661bea83e41cd4b709f71faee5b29fa6`.

Lines 2707--2817 give the full affine-cover/normalized Čech DG definition,
alternating restriction differential and explicit AW multiplication through
overlapping front/back indices. The product uses actual localization
restriction maps and is generally noncommutative. The later completion/MGM
theorems have weak-proregularity and derived-category hypotheses and were
not used as transfer results; those general theorems remain source-scoped.

The independent exact pilot specializes to A=Z and a1=a2=1. All displayed
restriction maps become identities, but for f=(1,0) in degree zero and
e=1 in degree one the source formula gives f∪e=1 and e∪f=0. A direct
integer check retains the front/back derivation rule. This is only an
entered two-open Čech DG instance, not an adapter from the torus chain
receiver to derived completion or a coherent-sheaf production theorem.

## 4. Handoff

No source claim was necessary for the native proof, and none changes its
authority. The primary reconstruction is receiver-local over Z, with a
proved graded homotopy, both nonclosed differential terms, preserved old
edge filler, and a genuine nonzero secondary tower comparison. The sources
challenge strict symmetry and expose exact comparison-map debt; they do
not discharge that debt by terminology. Root alone adjudicates publication.

The strongest successor remains an actual three-stage coherence comparison
for the chosen secondary J, with all source/cell/order guards intact.
All-subgroup, double-coset, categorical/symmetric-monoidal, completion and
standing hard-gate interfaces remain missing. `automatic_promotions=0`.
