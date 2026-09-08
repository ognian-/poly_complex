# Matrix-Schubert ETP critical coherence

Status: complete at Work 2038.

Retaining every legal reducer turns the 222 S-pair cells into a finite proof
fibre with 327 states, 139 edges, and 256 complete reduction paths.  Twenty-six
fibres have more than one path.

At each local fork with leading term (m), two reducers (g_i,g_j) satisfy

\[
p_j-p_i
=c\,\frac{m}{\operatorname{lcm}(\operatorname{lm}g_i,
                                  \operatorname{lm}g_j)}S(g_i,g_j).
\]

All 34 critical peaks obey this identity exactly.  Hence each local comparison
is a monomial/scalar whiskering of a primary ETP S-pair cell, and all 46 pairs
of parallel complete paths acquire derived higher comparisons.  No route is
discarded.

Removing a required generator from the `1342` packet leaves a nonzero
remainder, so the constructor does not fill an incomplete presentation by
endpoint fiat.

Evidence: [coherence certificate](evidence/matrix-Schubert-ETP-critical-coherence-v1.json).
