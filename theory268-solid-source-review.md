# Theory268 solid source/adaptation review

Role: fresh exact-source reader and receiver adapter, advisory only.
Baseline 92f9a812d3531a80878ff65ad541db0a6b7bcedf; automatic promotions zero.
The parent reported that the four-client blind packet was frozen in commit
bb4a29785 before this source read. No source suggestion entered that pass.

## Pinned source and complete read

Brav–Konovalov, *Beilinson–Parshin adeles via solid algebraic geometry*,
arXiv:2403.08472v3. Read all 163 lines of the mirrored file
../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex.
SHA256 ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c.
The mirror was only read; no download, archive mutation, or sibling write.

| Exact anchor | Source authority | Campaign adaptation |
| --- | --- | --- |
| 15–26 | Static finite-type base A; fully faithful continuous symmetric-monoidal discrete embedding, not preserving general infinite limits | Fixed B=Z[t,(1+t)^-1]; no new solid-C base |
| 27–34, gen-sol-basic-properties | Solid products of copies of A are compact generators and obey the Cartesian-product tensor formula | Necessary inherited input to Theory266's compact E proof |
| 117–125, lem-tensor-vs-prods | Compact coefficient C tensors through a product of uniformly cohomologically bounded-above factors M_j | Set source coefficient C=our E; our tower stages may be noncompact |
| 137–138 | Complete standard t-structure and exact products/filtered colimits | Inherited solid foundation, not inferred from ordinary coefficients |
| 140–163 | Proof handles possibly infinitely leftward complexes by lower naive truncations while retaining a common upper bound | Our growing negative amplitude is permitted; growing positive amplitude does not satisfy this sufficient guard |

The paper's source variable C in the compact-coefficient lemma is not the
campaign's ordinary infinite localization ring C. Confusing those variables
would incorrectly require or assert compactness of that coefficient ring.
The new proof instead uses Theory266's already proved compact solid object
E as the tensoring coefficient. Its compactness does not imply dualizability
or arbitrary product/limit preservation.

## Receiver-local reconstruction

The source only supplies the guarded product equivalence. The countable
outer-limit theorem follows here by the Roos fiber and exactness of tensor.
Naturality of the product equivalence identifies the 1-shift maps, so the
comparison is the canonical alpha, not merely an abstract object isomorphism.

Theory267 proves K_n dualizable. Consequently Lambda commutes with arbitrary
limits, independent of the source upper-bound lemma. This distinction
produces the natural triangle

O(tower) -> D(actual limit) -> Rlim D(stages) -> O(tower)[1].

This is a new stable-category argument, not an imported theorem about
perfectoid objects. Every term is E-local/t-invertible. Under the source
guard, O vanishes and the actual inverse limit of stage defects is the
necessary and sufficient obstruction. A list of nonzero stage defects
does not automatically imply a nonzero derived limit.

The unit-constant tower uses literal scalar bonding maps and an explicit
all-index gauge h_(m+1)=h_m/q_m. It does not ask the source to manufacture
coherence. The coefficient family has no common finite-type subalgebra,
but remains an ordinary B-algebra acting in the original receiver.

The prime-denominator array gives exact global, rowwise, and coefficientwise
quantifiers. The first comparison can fail already modulo t; the genuine
completion defect cannot be detected by any derived t-power reduction.
The unit-constant product-localization defect is instead nonzero E-acyclic.
These different authority-bearing maps must not share an undifferentiated
"nonuniform denominators" residual.

## Hostile controls and bounded conclusions

The q=2-t control prevents replacing polynomial denominator growth by a
constant-prime uniform coefficient bound. The positive-amplitude family
C[-k] makes the source upper-bound test abstain; no failure is inferred.
The compactness of individual stages is neither presumed nor necessary,
and there is no extrapolation from finite coefficient windows to infinity.

Provenance: inherited proofs and independent review were read as necessary
dependencies: theory266-solid.md, theory267-solid.md,
theory267-solid-source-review.md, theory267-ac-solid-independent-review.md.
Their content pins are in theory268-solid.json. New arithmetic is independent
of the predecessor checker and tests gauge/projection identities exactly.

No native evaluator of arbitrary solid objects, Gamma conservativity,
unrestricted tensor/limit exchange, theorem that the upper bound is necessary,
new analytic-ring structure on C, perfectoid descent, ComparisonNerve
realization, hard benchmark discharge, or Lean verification is asserted.
All source/control descendants are one mathematical lineage for training.

