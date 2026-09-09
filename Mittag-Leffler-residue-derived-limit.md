# Mittag--Leffler completion of the residue tower

Status: scoped theorem application at Work 2370. Date: 2026-09-09.

For the countable inverse system

```text
A_n = Z/2^n,     A_(n+1) -> A_n = reduction,
```

every bonding map is surjective.  Hence the system is Mittag--Leffler.  The
standard countable-system model represents its derived inverse limit by
`product A_n --(1-shift)--> product A_n`; its kernel is the compatible-sequence
group `Z_2`, its first derived limit vanishes, and its higher derived limits in
abelian groups vanish.

The finite Work 2369 census checks the hypotheses but is not the proof of the
infinite statement.  The conclusion here uses the recorded Stacks Project
theorems after checking countability, abelian coefficients, and surjectivity.
No condensed, solid, or derived topological-group comparison is asserted.

Evidence: [certificate](evidence/Mittag-Leffler-derived-limit-v1.json).
