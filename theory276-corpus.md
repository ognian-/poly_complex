# Theory276 — post-blind corpus challenge: a Gysin residue is not a splitting

ADVISORY exact-source/atlas-adapter/orthogonal packet. The blind packet was
frozen before this intake: theory276-blind-halo.json SHA-256
3dddc50e25a381e329fb6ab0dc3eb7d39d98e0c8225b2e2aaaf30a72570ec86c.
Baseline b093fb46ba89cd06bb84a5631753ab3dd94b5049.
automatic_promotions=0. The mirror was read only; nothing was downloaded,
rewritten or managed there.

## 1. Pinned relevant 2026 passage

Shahryar Ghaed Sharaf, *A Decomposition Theorem for Topological Semi-small
Maps*, arXiv:2608.30875v1, dated 2026-08-31 in the mirrored metadata.

* TeX: ../poly-assist/sources/arxiv/2608.30875v1/source/DecSemiSmall.tex,
  SHA-256 fdc964da6ed3a4a80eb83364dfe1de93c19ca60267e0d35903c89750fae8abb8.
* Source archive: ../poly-assist/sources/arxiv/2608.30875v1/source.tar,
  SHA-256 db78b6e152ee220992588f008f7b8b4250ea36e04c08bab04d2a20daad16c1cd.
* Metadata: ../poly-assist/sources/arxiv/2608.30875v1/metadata.md,
  SHA-256 f422c38ec765652a027f3c0467c5baa9d5bdc7bd104a64a9713774ed47626244.

Exact selected passage: lines 705-717, label TopConnHom (top-degree
connecting homomorphism). Context screened: title/abstract 56-83;
normal-bundle localization triangle 682-702; the wider splitting claim and
its hypotheses around 823-835. The entire paper is NOT certified.

The selected lemma concerns an oriented S^k-bundle over a base whose
cohomology vanishes above N and is nonzero in degree N. Its Gysin
connecting map from degree N+k of the sphere bundle onto degree N of the
base is surjective. Reconstructed proof: exactness identifies its cokernel
with the image of cup product by the Euler class in degree N+k+1 of the
base, which is zero by the stated bound.

Authority: source-scoped statement plus independent reconstruction of this
elementary exact-sequence step only. No broad decomposition theorem, Chow
statement or comparison adapter is imported from the paper.

## 2. Actual receiver-local challenge

On the actual smooth support D_e^o inside Xo, the equation
b^4-d^4-e h^4 is a global defining function. Its complex normal line is
therefore trivial. Its normal circle bundle is D_e^o x S^1. Independently
of a top-degree hypothesis, the Kunneth class

    xi x eta in H^3(D_e^o x S^1,Q),  xi in H^2(D_e^o,Q),

has residue xi, with eta the positively oriented circle generator.
This local statement also follows directly from the disc/circle pair.

This is a real hostile control: zero normal Euler class does not give
an injective ambient Gysin map or a split localization sequence. Indeed,
the local self-intersection map is zero. The source's selected lemma
concerns TOP-degree surjectivity; it alone does not certify this particular
degree-two elliptic summand. Triviality of the actual normal line, proved
from the actual equation, is the additional local input.

The unresolved global comparison is restriction

    H^3(Xo minus D_e^o,Q) -> H^3(D_e^o x S^1,Q).

The existence of a local circle class does not imply that it is in this
image. If a class with nonzero elliptic response were in the global
residue image, it would be a cohomological Gysin-kernel witness.
This is a guarded test, NOT an assertion that such a global class exists.
Nor would cohomological vanishing alone prove Chow vanishing.

The stronger algebraic local work in theory276-hodge.md was discovered
manually, not supplied by this source: cone localization gives the full
affine support quotient; epsilon overlap is killed by the functional; and
a principal divisor moves the supplied cycle to explicitly defined
off-support K_+-K_- surfaces. The source provides no vanishing or
nonvanishing theorem for that residual.

## 3. Named mismatches and cheapest falsifiers

The paper's nearby decomposition result assumes a proper almost-covering
setup, closed topological manifold data, an oriented normal bundle,
specified codimensions/perversity and a vanishing connecting map.
Our open affine divisor inclusion is not that almost-covering setup.
No receiver change is allowed to erase these hypotheses.

Cheapest falsifier for a proposed local-to-global shortcut: exhibit the
nonzero residue xi of xi x eta while its self-intersection is zero.
Cheapest next global test: compute whether this precise tube class
extends through the actual complement, or evaluate the explicit residual
anti-character Chow cycle. Generic semantic similarity to Gysin maps
does neither.

The existing three Hodge hard gates remain unchanged. There is no new
input for categorical Kähler, discrete-Lie globalization or a specified
perfectoid ComparisonNerve; those clients receive no-change receipts.
The fixed-E exchange is unaffected. No deep attack is manufactured from
the source's vocabulary.

## 4. Orthogonal historical reopening

The blind equation-reflection question remains precise but inactive:
a historical observer equality may be reopened only after a concrete
old term pair and a changed native observation or realization are supplied.
This intake supplies neither. No AC or ETP proof/search is replayed.

A different tempting historical inference is actively rejected: the
Theory273 split inclusion among central components does not automatically
split this support-to-endpoint map. The former uses a finite closed-union
Chow presentation and invariant overlap groups; the latter introduces
threefold rational equivalences inside a single endpoint. Equation (5)
of theory276-hodge.md is an actual example of the latter kind of relation.
This is a type-boundary clarification, not a refutation of Theory273.

## 5. Intake ledger and operational bounds

One 2026 source received a bounded deep read of a named lemma and its
immediate hypotheses. Candidate files were screened by local text search;
no broad source census or acquisition campaign occurred. General Chow
inputs were checked on official Stacks pages 02RX, 02RV, 0B74 and 0F96;
these are tool lemmas, not new mathematical outputs or mirror additions.

Corpus pipeline: mirrored -> screened -> selected passage reconstructed ->
receiver-local guarded challenge. Main adjudication is still required;
there is no automatic theorem edge, benchmark discharge or external write.
