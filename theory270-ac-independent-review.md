# Theory270 AC — independent target-stabilizer review

Advisory reconstruction at baseline
`7aec3ae1f505b951c3fca1d8a63b52b3f71a7b2b`.
`automatic_promotions=0`. The companion JSON pins the reviewed proof,
implementation, frozen query deck and evidence. No author files, sibling
repository, atlas or grammar were modified by this review.

## Verdict and independent boundary

No mathematical correction was found. The combined row/generator swap is
a genuine goal-fixing graph involution, and its atom/work dominance rule
is sound under a fixed admitted peak cap. It gives real state quotienting
without a free native symmetry move. The finite capped-completeness claim
is justified; an online-budget stop is not a nonreachability proof.

The fresh review kernel in `apoly/test_theory270_ac_independent.py` does
not import the author receiver, move action, reduction or old oracle. It
uses repeated adjacent-pair deletion, its own fourteen-move implementation,
its own state enumeration, symmetry and an unmerged literal path tree.
Only designated comparison tests import the submitted engine. Independent
reconstruction is not a second mathematical lineage or a global AC result.

## Action law and exact endpoint

Let sigma swap the signed generator names 1 and 2, and put
rho(r,s)=(sigma(s),sigma(r)). Since sigma preserves inverse pairs, every
free cancellation has exactly its substituted cancellation. Thus sigma
commutes with reduction, inversion, multiplication and conjugation.
Swapping the row addresses as well gives the move conjugacy

```
0 <-> 1,  2 <-> 4,  3 <-> 5,
6 <-> 12, 7 <-> 13, 8 <-> 10, 9 <-> 11.
```

Consequently `rho(step(s,m)) = step(rho(s),rho(m))` for each native move.
The same equation inducts along any literal native suffix. The entire
length profile is preserved, so atom count, work and peak are preserved,
not merely the endpoint. The transported list still consists solely of
the original fourteen native operations.

The exact target T=((1,),(2,)) is fixed. Its swapped version is also fixed,
but is a different singleton orbit. This is precisely why this quotient
does not inherit the row-swap-only endpoint error. Fixed points in general
have the form (r,sigma(r)); the action is not assumed free. No fixedness
of the starting source is needed: a retained prefix from that original
source is unchanged, and only its hypothetical continuation is transported.

The independent cap-4 enumeration gives 865 states, 17 fixed states and
441 orbits. It checks all 12,110 state/move equivariance identities using
24,220 independent native applications. These support, but do not replace,
the all-word action argument above.

## Fixed-cap dominance and termination

Suppose P:S->u and Q:S->v are admitted prefixes in the same orbit and
a(P)<=a(Q), w(P)<=w(Q). If R:v->T is a feasible continuation, choose the
needed action g in {identity,rho}, with identity allowed at a fixed
point, so u=g(v). Then g(R):u->T is a native continuation. Its cost profile
equals R's, and length(u)=length(v). Hence

```
a(P;g(R)) = a(P)+a(R),
w(P;g(R)) = w(P)+w(R)-length(v).
```

Both inequalities transfer. The peak is bounded by the maximum of the
retained prefix peak and R's peak; both already satisfy the same fixed B.
It is therefore correct not to optimize historical peak as a third label
coordinate. It would be incorrect to reuse that dominance table after
lowering B. The result asserts capped feasibility preservation, not peak
or certificate optimality.

The implementation retains actual literal prefixes, never pretends their
orbit keys are endpoints, and tests only literal equality with T. A removed
integer label has a permanent dominating successor, so it cannot later be
reinserted. Finite atom/peak/work caps bound the states and labels. Thus
unrestricted-online expansion terminates, and continuation preservation
proves capped infeasibility after genuine queue exhaustion. Stale entries
do not undermine this argument: any removed cost pair remains dominated.
An exhausted call quota, including a partial expansion, correctly abstains.

## Fresh arithmetic and complete frozen-panel checks

Seven independent tests pass under the audited Python wrapper. Besides the
action checks, both submitted exhaustive search arms were compared against
the new unmerged oracle on all 49 cap-2 sources with A=3, B=4, W=13.
Separate cap-boundary, nonfixed-target, wrong-order-goal and zero-online-
quota controls pass. An explicit nonfixed source's three-atom suffix and
its transported suffix have identical full statewise lengths and exact T.

The raw selection was rebuilt without any search filter. It reproduces all
992 eligible length-six unimodular literals, 500 eligible rho-orbits,
the historical orbit exclusions, all salted hashes, and the selected 16
distinct orbits. That is a new raw/orbit panel, not an independent lineage
or an established whole-lineage/temporal holdout.

The fresh unmerged oracle also reconstructed **all 20 frozen cases** under
their exact individual caps, including every minimum-work-by-exact-depth
entry. Its 344,274 native applications reproduce the recorded totals and
the feasibility of both exhaustive arms. All 20 returned certificates were
replayed in the fresh kernel using 56 native atoms; ordered endpoints,
atom counts, peak, work and full-history digests agree. The stored sample
cross-orbit pruning witnesses were independently replayed and checked for
the literal rho relation and atom/work dominance. Only the bounded samples
are claimed rechecked; the proof handles the general rule.

The experimental conclusion is restrained. On the 16 fresh cases the two
online arms tie: 10,138 native calls, 3 found and 13 budget stops each.
Exhaustive calls drop from 32,494 to 32,326 (168 calls), with the same
3 found and 13 capped-infeasible outcomes. The larger all-case reduction
44,940 to 38,668 includes controls and calibration, so it is not presented
as fresh-panel performance. Symbolic canonicalization and orbit checks
are separate work, and no wall-clock speedup follows from native-call
counts. The geometric state quotient is genuine even though this small
online panel supplies no success-count gain.

The review's own costs are separate again. One instrumented final suite
uses 159,396 fresh-kernel and 31,764 submitted-receiver native applications;
one complete receipt computation uses 369,425 fresh-kernel applications,
including 875 for sampled pruning-prefix replay beyond the oracle, symmetry
and certificate counts above. This review executed two development suites
(six then seven tests), the instrumented seven-test suite, and two receipt
computations. The added selection test/computation uses no native steps,
so the corresponding exact total is 1,217,038 fresh-kernel and 95,292
submitted-receiver native applications. These are disclosed validation
costs, not part of either arm's 768-call online budget.

## Residual and authority

This is a receiver-local proof of a fixed-rank target-stabilizer quotient
and exact bounded computational evidence. It does not authorize row swap
or generator renaming as free native atoms, arbitrary targets, rank-changing
transport, global Andrews–Curtis completeness, optimal certificates,
runtime improvement or whole-atlas policy promotion. Reopen with changed
receiver/target or resource caps; change online quota/order after budget
stops. Main owns admission, trajectory-policy interpretation and all
authoritative publication.
