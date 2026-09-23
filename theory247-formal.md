# Theory 247 selective formalization boundary

No new Lean kernel claim is made in this campaign. The reusable
Theory 246 [finite boundary kernel](env-lean/EnvLean/Theory246Core.lean)
is unchanged. Theory 247's finite character, orbit and spectrum
receipts are checked by deterministic Python and independently
reviewed mathematics; they are **not** kernel-checked proofs of
the Hodge, Ran-join, Deligne-regulator or mixed-Hodge source theorems.

A sensible selective next Lean target is the abstract monomial-support
lemma behind the [residual response](theory247-residual-response.md):
if every basis tangent monomial survives multiplication by some
character monomial in a subspace, their common annihilator is zero.
Formalizing only that lemma would not formalize the 1251-by-180
Fermat census, the rational Galois decomposition, or Griffiths IVHS.
The quotient-graph equations and orbit count are similarly finite,
but a Lean shadow of them would not certify the graph Künneth
pairing or Ran's algebraic join. We therefore prioritize the
source/receiver-local mathematical proof and leave an honest
formalization target rather than adding `Prop := True` receipts.

The [independent review](theory247-independent-review.md) checked
the new cycle and regulator arguments and corrected one integral
claim. Authority remains explicitly finite-exact, receiver-local,
source-scoped, or open as appropriate. `automatic_promotions=0`.
