# Work 302 — Cyclic Nearby/Branch Stalk Data

Status: complete. Date: 2026-08-28.

For the regular cyclic permutation `P_n` on `V=k^n`, the maps

```text
0 -> k --eta--> V --(P_n-I)--> V --epsilon--> k -> 0
eta(1)=(1,...,1),                     epsilon(v)=sum_i v_i
```

form an exact sequence in every tested characteristic and, by the incidence
formula, for every `n>=1`.  Thus `ker(P_n-I)` and `coker(P_n-I)` both have
dimension one.  A permutation with `c` cycles instead gives dimensions
`(c,c)`; in particular the trivial `n`-sheet control gives `(n,n)`.

The subtlety is in splitting, not rank.  Since `epsilon eta=n`, normalized
specialization exists only when `n` is invertible.  If `char(k)|n`, the
invariant line lies in the augmentation kernel and averaging fails: the
regular representation is not semisimple even though its two homology ranks
remain one.  This is bounded stalk evidence, not a general sheaf theorem.

```text
report  Coh_poly/work302-higher-power-cyclic-stalk/v1
digest  711ade7dcf5439bbbacbaddf7d68dbb4afe6dabbeb4146b182e2375f457a4ac3
source  4e2e058f0fcc84d9b09da4f5a1cab0f9ae68f524e76ee10402bb34fbd453b9a9
```
