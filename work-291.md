# Work 291 — The dlog–EML–Factor Monodromy Squares

Status: complete.

Date: 2026-08-28.

Five typed squares were checked on winding numbers `-4,...,4` with zero
failures.  Their common integer is winding, but their arrows remain distinct:

- `Log` continuation adds `2 pi i n`; the EML gate
  `E(a,b)=exp(a)-Log(b)` acquires the normalized cocycle `-n`;
- the germ `r(x)=exp(Log(x)/2)` acquires multiplier `(-1)^n`, so odd winding
  swaps root sheets;
- `y^2-x=(y-r)(y+r)` sends that sheet swap to a swap of the two ordered
  factors;
- `q_*` sends a source loop to winding `2n`, explaining why the root sheet
  closes upstairs;
- pullback of `dlog` and pushforward of the cellular cycle both multiply the
  normalized period by two.

This is the first explicit commuting comparison spanning algebraic de Rham,
cellular degree, EML analytic continuation, root monodromy, and ordered
factorization.  It also locates the losses: unordered factorization forgets
the swap, principal-value evaluation forgets continuation, a trivial cover
fails the parity square, and characteristic-two coefficients cannot reflect
the integral topological swap.

```text
report identifier  Coh_poly/work291-dlog-eml-factor-monodromy/v1
report digest      f45e76ca3b185bb7e96f68a9baf21b7be19d1f50219cca9bb97cd94a6cffde80
source             1c39a71a6519f2cb49aa399a9e9d0a6bc3af54a193eb53fa2db208c4cb311a31
```
