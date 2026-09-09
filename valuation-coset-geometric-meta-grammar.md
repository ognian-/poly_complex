# A geometric meta-grammar ranks reconstruction recipes without pruning

Status: heuristic experiment at Work 2249.

Six rule schemas are allowed:

\[
\{\texttt{Clip},\texttt{Excess},\texttt{Address},\texttt{Stabilizer},
\texttt{DegreeDescent},\texttt{StokesCorrection}\}.
\]

All nonrepeating recipes of lengths one through four are generated: 516
candidates.  A geometric score uses four interpretable features:

- missing reconstruction coordinates;
- order/inversion distance from the typed fold packet;
- degree-flow violations;
- curvature correction without a boundary-current witness.

The unique top recipe is

\[
\texttt{Clip}\to\texttt{Excess}\to\texttt{Address}
\to\texttt{Stabilizer},
\]

which matches the native global residual packet.  But the score is not a
proof: all 516 candidates, including incomplete, alternate, and hostile
recipes, are retained with their dispositions.  Semantic validity is audited
after ranking from Works 2229--2231.

This is the first use of valuation distance, degree descent, and curvature/
Stokes admissibility in one rule-level heuristic.  It improves visibility;
it does not extend the grammar or global relation complex until independent
reconstruction succeeds.

