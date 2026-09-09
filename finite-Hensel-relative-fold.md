# Hensel lifting is an addressed relative fold

Status: exhaustive finite tower. Date: 2026-09-09.

For `f(x)=x^2+x+2`, the root beginning at `0 mod 2` lifts uniquely through
`mod 2^8` because `f'(x)=2x+1` is always a unit.  Each stage is the previous
root plus one addressed binary correction at the new precision rank.  The
sequence is `0,2,2,10,26,26,90,90` in its respective residue rings.

Evidence: [certificate](evidence/Finite-Hensel-relative-fold-v1.json).

