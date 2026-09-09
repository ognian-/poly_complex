# The fixed-boundary strong-matching complex

Status: finite definition and containment theorem at Work 2350. Date: 2026-09-09.

For a simplicial pair `(K,B)`, let `W_B` be the Hasse-pair vertices whose two
simplices both lie outside `B`.  Define

\[
 SM(K;B)=SM(K)[W_B]
       =\downarrow\{M\cap W_B:M\text{ is a source-strong output}\}.
\]

This is a subcomplex of `SM(K)` and is contravariantly monotone in `B`.
Trimmed outputs need not themselves be source-strong outputs, so those types
remain distinct.

The stricter construction that rejects a complete output as soon as one pair
touches `B` is retained as `strict-output-relative`.  On `P2` with both
endpoints fixed it is void, whereas the canonical induced complex is two
points.  That hostile control prevents the stricter object from silently
replacing the natural relative complex.

Evidence: [certificate](evidence/Relative-strong-matching-definition-v1.json).
