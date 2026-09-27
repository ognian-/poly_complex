# Theory288 independent review: relation-bearing dual-path receiver

Fresh cross-lane reviewer: native condensed attacker, after completing the
native conormal packet. This is advisory independent reconstruction, not
main-agent admission; `automatic_promotions=0`.

## Verdict and mathematical reconstruction

No correctness defect found in `theory288-search-proof.md` or the strict
`check_dual_path_defect` implementation in the reviewed scope. I independently
reconstructed the inverse maps between the stated presentation and
`A tensor_Q Q[epsilon]/epsilon²`: vertex orthogonality makes the summed
epsilon square-zero, and transport across EACH base arrow makes it central.
This uses actual defining relations and explains why separated epsilon
factors vanish. It does not assume confluence or a generic nonmonomial solver.

For the base zero-arrow DAG, the bound `|V|(N+1)-1` on path length follows
from at most N positive arrows and N+1 zero segments of length <=|V|-1.
The two-layer presentation therefore gives finite weighted pieces despite
the RAW zero-loops. No other base zero-cycle is admitted. The completion
statement uses the explicit finite rank-two factor D and locally finite
graded coefficients; it is not an arbitrary tensor/completion interchange.

The corner convention is coherent: p:s->t lies in e_t B e_s; LEFT projective
columns use sources, RIGHT columns use targets. Both idempotent separation
and `R_ab=R_b R_a` are correct. Selected columns are invariant under the
declared action. The representing-module Yoneda calculation correctly
distinguishes natural operations from B-linear maps between projectives.

The augmentation observer kills precisely the epsilon ideal, but not all
base operations. Its zero action is not promoted to a faithful zero test.
The nonsplit B-module extension is correct because epsilon kills both
constituents but not the middle; it splits after forgetting to A-modules.
This is a supplied-algebra fact, not a Hodge or condensed realization.

## Independent exact attack on the defining ideal

Added `apoly/test_theory288_search_independent.py`. Unlike the author block
tests, it does NOT call the author's normalizer/product or the inherited
monomial checker to compute expected dimensions. It enumerates raw paths,
forms the actual linear span of square, transport and monomial relations in
all bounded contexts, then performs independent exact rational elimination.

- One arrow and two vertices: the actual ideal-span quotient has dimension6.
- Two composable arrows and three vertices: dimension12 is independently
  stable for raw word bounds3,4,5,6.
- Killing the composite base path gives dimension10. A word with epsilon
  inserted BETWEEN the forbidden arrows dies in the full relation span and
  in the checker, although a raw contiguous-subword-only test would miss it.
- Disconnected vertex idempotents remain separate: omitting the required
  vertex leaves a nonzero epsilon word invisible and retains partial status.
- Wrong right-action variance is rejected even when all finite matrices in
  the example happen to be zero.

All five independent tests pass. All24 author tests also pass, including
full block columns on both sides, associativity triples, cutoff projections,
literal bounds before cancellation/nilpotence/monomial reduction, malformed
schemas, rational coefficients, and resource rejection. These are finite
companions; the all-degree claims rest on the written proof.

Commands (absolute paths required by the audited launcher):

    /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/test_theory288_search_independent.py -v
    /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/test_theory288_search.py -v

Both exited0, with5 and24 tests respectively.

## Strict schema, workload, and integration boundary

The checker validates literal dict/list/int/string types, endpoints, fresh
loop IDs, one loop per vertex, Q coefficients, per-term bounds before all
reductions, and resource caps. Noncomposable paths reject before quotient
normalization. Full finite bases are constructed before selected projectives.
The augmentation matrix cannot leak an epsilon-layer basis vector because
epsilon terms are explicitly killed. Resource rejections remain bounded
execution failures, not mathematical obstruction certificates.

The source-shaped dimension formula is corroborative, not the faithfulness
argument. The authored five-arm workload is not an independent holdout;
equal checker calls are not equal computational cost. Its returned exact
normal forms are explicitly distinguished from conservative observer status.
These disclosure guards avoid claiming augmentation blindness as inability
to decide a supplied polynomial by another exact method.

Reviewed the new native-rule wrapper and live backend source. The wrapper
invokes the strict checker and hard-rejects wrong orientation. A constructed
certificate can legitimately contain `partial-receiver`; this must remain
visible and must not be promoted to exact-zero by outer publication. Root
still owns current-configuration activation, complete live CLI recipes,
source-pin validation, and append-only atlas/grammar admission. This review
does not certify publication files that are still being built.

The connection with this campaign's native conormal square-zero quotient is
only a typed structural analogy unless an actual representation and receiver
map are supplied. In particular the Q path algebra is not substituted for
the native A=E1. Both packets preserve this distinction.
