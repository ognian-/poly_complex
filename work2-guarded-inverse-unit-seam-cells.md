# Guarded inverse-unit cells for Work2 seams

Status: finite native construction complete at Work 2052.

The addressed seam atlas contains 87 reduced cores of the form

\[
(\texttt{1-3}(F,\lambda);\texttt{3-1}(v_{\rm fresh}),\;\mathrm{id}).
\]

Replaying the descriptor-allocation guards from the fixed ten-vertex torus
shows in every case that `F` is present, the birth allocates the next fresh
vertex, and the following death removes exactly that vertex.  The published
guarded inverse/unit law therefore supplies a native 2-cell.  Eighty-five
instances have the zero stellar label and two have a nonzero label, so the
construction is not an artifact of the alpha-renamed zero-label registry
examples.

Whiskering each inverse cell by the recorded left and right contexts repairs
87 of the 239 nonliteral seams.  Fourteen of the 157 composite boundaries
then have both seam attachments supplied—one literal and one inverse/unit—and
become explicit higher-horn candidates.  The other 143 boundaries retain 152
nonliteral seams in 23 oriented alpha classes.  No 3-filler is inferred.

The decisive distinction is between *reusing a registered face* (which Work
2051 showed impossible) and *instantiating a natural constructor law after
checking its full freshness guard*.  The latter is a new native cell.

Evidence: [inverse-unit construction](evidence/Work2-guarded-inverse-unit-seam-cells-v1.json).
