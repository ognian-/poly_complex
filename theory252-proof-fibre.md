# Theory 252 — proof-fibre filtration and endpoint descent

The native [Matrix–Schubert ETP archive](evidence/matrix-Schubert-ETP-critical-coherence-v1.json)
still carries 222 proof fibres, 26 multiroute fibres and 256 ordered complete
paths. In the first multiroute fibre,
`ETP-Coh-4-1-4-3-2-0-2`, the paths `[2,0]` and `[2,3]` have a common
endpoint but remain distinct addressed histories with higher comparison data.
The [Theory 252 receipt](theory252-proof-fibre.json) reads that one fibre and
adds an exact **synthetic** filtration test; it does not replay the old
archive merely as a trust exercise.

Take (R=\mathbf Z[t]/(t^3)), (X=Re_a\oplus Re_b), (F^rX=t^rX),
and the endpoint-forgetting map (q(e_a)=q(e_b)=e). The return
\(R_s=t\operatorname{diag}(1,-1)\) has an honest one-grade gain on (X).
Nevertheless, for (b=e_a-e_b\in\ker q),
\(qR_s b=2te\ne0\). Hence (R_s) does **not** descend to the endpoint
quotient; the three-step finite solution has (q x=2te) while the
endpoint-only input is zero. By contrast, (R_u=tI) has the same positive
grade but preserves \(\ker q\), so its finite solution descends. The exact
necessary-and-sufficient guard for a linear return to induce a quotient map
is \(R(\ker q)\subseteq\ker q\) modulo the target. A positive grade on
histories alone cannot replace this guard.

This obstruction is **not** a counterexample to a particular ETP reduction:
the signed linear receiver is a controlled adjacent model, not a claimed
interpretation of the archived polynomial proof steps. The actual ETP record
retains a well-founded leading-term reduction order and ordered path
coherence but has no certified receiver-local additive return gain or
effective quotient presentation. Its FilteredSPC status remains a bounded
**no-grade-certificate** verdict, not an impossibility theorem. Reversible
prefix sharing from Theory 249 may still save traversal while retaining all
256 expansions and 34 critical cells; endpoint collapse cannot be inferred
from common terminal polynomials.

The next productive test is to construct an actual path-sensitive coefficient
or chain receiver for one archived ETP fibre, establish its grade and target
quotient operations, and check the kernel-stability condition there. Until
then no FilteredSPC compression or runtime gain is claimed for ETP.
