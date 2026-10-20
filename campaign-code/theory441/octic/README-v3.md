# Octic manuscript and exact supplement

Start with [manuscript-v3.md](manuscript-v3.md). Its central result is the
explicit integral and arithmetic comparison for a degree-128 surface and its
rank-36 residual sector. The moving section includes the actual 16-term recipe
with coefficient bound 128. Section 10 makes the partition dependence of
arithmetic plane-orbit descent explicit. The author manuscript and its linked
supplement should be read together; large polynomial and integer matrices are
serialized rather than printed in the prose.

Read [prior-art-v1.md](prior-art-v1.md) for the precise source comparison and
[claim-crosswalk-v1.md](claim-crosswalk-v1.md) for each proof dependency.
[companion-results-v2.md](companion-results-v2.md) preserves reviewed later
results deliberately omitted from the first paper's main argument.

The whole-paper mathematical review and its narrow repair acceptance passed
for the stated claims; see the [independent review manifest](../review-octic-independent/manifest-v2.json).
The narrow acceptance checks the corrected coefficient extraction in equation
(16), the exact Stacks ideal-descent citation, and the associated guide links.
It does not certify priority, external peer review, submission readiness, or
user acceptance. Novelty remains bounded by the inspected sources. No submission
or external outreach has been performed or authorized by this packet.

## Reproduction

The installed runtime used for these checks reports SageMath 10.9.
[SETUP.md](../../../SETUP.md) describes the environment and retains its
historical SageMath 10.7 entry; that entry is not the current execution version.
The new supplied-input checker needs only Python's standard library:

```sh
python3 campaign-code/theory441/octic/partition_cycle_checker_v2.py \
  --input campaign-code/theory441/octic/requests/positive.json
python3 campaign-code/theory441/octic/partition_cycle_checker_v2.py \
  --input campaign-code/theory441/octic/requests/changed-partition-h.json
python3 campaign-code/theory441/octic/partition_cycle_checker_v2.py \
  --input campaign-code/theory441/octic/requests/adjoin-h.json
```

The first realizes \(h^2\) in the original orbit image. The second returns
the least multiplier eight for \(h^2\) in the other partition's orbit image.
The third includes the separately defined \(h^2\) generator and realizes it
with multiplier one. Each result checks immutable input digests, an integral
dual certificate for the fixed coordinates, both directions of the image
basis, unimodular Smith transformations and the supplied target's exact
cycle expression. Failure of membership concerns only the displayed image.

To reconstruct the entire new arithmetic calculation in a disposable
directory, preserving frozen evidence:

```sh
python3 campaign-code/theory441/octic/reproduce_v2.py
```

This reruns literal plane containment, all arithmetic group laws, the
512-plane coordinate systems, orbit matrices, fixed-lattice saturation,
Smith factors, rational orbit ideals and the wrong-sign control. It compares
the mathematical payload with the frozen certificates, ignoring only elapsed
time and producer bookkeeping. It also checks the public valid and hostile
requests. The report prints to standard output and does not overwrite
historical proof artifacts.

The inherited central proof was independently reviewed in Theory438; its
[accepted review](../../theory438/review-math-octic/paper-review-v2.json)
and [input manifest](../../theory438/paper/draft-manifest-v2.json) identify
the normalized periods, integral duals, full-character original marking,
central residual lifts and ideal certificates. The inherited moving
[stabilizer output](../../theory439/moving/stabilizer-output-v1.json)
and [independent review](../../theory439/review-moving/mathematical-review-v1.md)
support the newly incorporated bound 128. Those historical calculations
are not rerun merely to refresh a trust receipt.

For new targets in the existing receivers, the original supplied-input
checkers remain callable:

```sh
python3 campaign-code/theory438/octic/full36_checker_v1.py \
  --input campaign-code/theory438/octic/requests/changed-valid.json
python3 campaign-code/theory439/moving/compressed_recipe_checker_v1.py \
  --input campaign-code/theory439/moving/requests/changed-rational.json
```

Exact graph equations and parameter exclusions remain in
[the native source-graph specification](../../theory418/root/octic/native-source-graph-output-v1.json)
and [the exact moving map](../../theory418/root/octic/exact-moving-isogeny-output-v1.json),
both pinned as manuscript dependencies. Algebra uses exact number fields;
the embedding \(c=\zeta_8\,2^{1/4}\), with the positive real fourth root,
fixes the period convention.

Finite checks do not establish the cited analytic period theorems, topological
generation, proper intersection, smooth family transport or descent by
themselves. Those are written mathematical dependencies. There is no new Lean
proof or native atlas constructor in this paper package.
