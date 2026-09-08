# Local EML logarithm-branch sheaf

Status: complete at Work 2041.

A five-chart finite cover of a punctured annulus has six pair overlaps, one
filled triple overlap, and a rank-one Cech cycle.  Local logarithms satisfy

\[
\operatorname{Log}_j=\operatorname{Log}_i+2\pi i n_{ij},
\qquad n_{ij}\in\mathbb Z.
\]

The chosen transition cochain closes on the triple overlap but evaluates to
one on the fundamental cycle.  It is therefore a cocycle but not a
coboundary.  For local EML cells,

\[
E_i(x,y)=e^x-\operatorname{Log}_i(y),
\]

the values differ by (-2\pi i n_{ij}), while the Jacobian
((e^x,-1/y)) descends exactly.  Thus value, derivative, domain, and branch
address are distinct typed coordinates.

This is the corrected local version of the old EML frontier.  It explains,
rather than removes, why global single-valued `R15` is false.

Evidence: [finite Cech certificate](evidence/local-EML-log-branch-sheaf-v1.json).
