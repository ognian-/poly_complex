# Work 345 — Wild Grothendieck–Ogg–Shafarevich Descent

Status: complete. Date: 2026-08-29.

Nineteen global curve profiles—ten tame or unramified and nine wild
Artin–Schreier covers—now satisfy one local-to-global adapter relation:

```text
chi_c(U,V) = d chi_c(U) - sum_y Swan_y(V)
chi(X)     = chi_c(U,V) + sum_y dim V^(I_y)
           = d chi(Y) - sum_y a_y(V)
           = d chi(Y) - deg R_f.
```

This extends Theory 21's master Euler bridge rather than replacing it. Its
tame rows are exactly the `Swan=0` face. Three wild twin pairs have identical
degree, boundary invariant rank, and unweighted punctured Euler term but
different Swan and source Euler characteristic.

The characteristic-
`p` one-branch Artin–Schreier profiles also give a sharp topological boundary:
finite étale covers of the affine line need not have Euler characteristic
multiplied by degree. The Swan correction measures precisely that failure.

```text
report  Coh_poly/work345-wild-gos-euler/v1
digest  96b805415a2ada2f525e42d1ad92d527cd2df9029aeca06f49890b429f3117bd
source  678ceffe39fcfbdd0278e3a1759c409815bddf8ea3714512d554f6491e7e4dda
```

Only Euler characteristics are concluded; individual cohomology groups are
not reconstructed.

> **Freeze evidence, not ontology.**
