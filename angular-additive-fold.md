# Angular precision makes addition a relative fold

Status: exact finite result. Date: 2026-09-09.

For equal-valuation terms `2^v u` and `2^v w`, the new valuation is
`v+v_2(u+w)`.  Residues modulo `2^k` recover that cancellation depth whenever
the sum is nonzero modulo `2^k`; zero reports only the lower bound `>=k`.
The pairs `(1,1),(1,3),(1,7)` have the same first angular bit but depths
`1,2,3`.

Thus the additive fold packet is

\[
(v,u\bmod2^k,w\bmod2^k,k;\;\text{depth or lower-bound receipt}).
\]

Evidence: [certificate](evidence/Angular-additive-fold-v1.json).

