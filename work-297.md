# Work 297 — Relative Square-Map Degree–Monodromy Theorem

Status: complete.

Date: 2026-08-28.

The 50-point tournament winner now supports a promoted theorem over `Q`.
For `q:A1_t -> A1_x`, `x=t^2`:

1. The relative cotangent complex is `[B --2t--> Bdt]`.  It is acyclic on
   `G_m`, while its branch fiber has `(H1,H0)=(Q,Q)`.  The total curve remains
   smooth at the branch; only the projection ramifies.
2. `H1_dR(G_m)=Q[dt/t]` and `q*(dx/x)=2dt/t`.  The cellular boundary map also
   has degree two, and the normalized period pairing is natural.
3. Root monodromy is the swap `S`.  The oriented boundary-cover matrix is
   literally `S-I`, so nearby invariants and coinvariants both have rank one.
   The filling `f0+f1` kills the boundary cycle through the branch stratum.
4. For every cyclic size `N`, symbolic elimination gives
   `delta_S ~ I_(2(N-1)) direct-sum (S-I)`.  Hence rank is `2N-1` and twisted
   `(H0,H1)=(1,1)`, including at `N=10^12` without materialization.
5. Normalized logarithm continuation sends winding `n` to root action `S^n`
   modulo parity, and the ordered factorization is equivariant.

Fifteen typed proof steps and eight nearby attacks pass.  The theorem's key
local/global consequence is deliberately asymmetric: relative cotangent
acyclicity proves local etaleness on the puncture but does not trivialize the
connected global cover or its monodromy.

Characteristic two is outside the theorem: it is the explicit nonfaithful
control.  The nonregular cofibrant resolution, polynomial-syzygy ETP cell,
general sheaf comparison, and metric conditioning theory remain named
reopening paths.

```text
report identifier  Coh_poly/work297-relative-square-degree-monodromy-theorem/v1
theorem identifier relative-square-cotangent-degree-monodromy/v1
report digest      7cb3258228fa4b52c04ac9264c340274350f10579333d173b0e396f20dd1b923
source             b5f5e29342b7d0e97cfb8ef55643d546a4432e375853272bcdff84f0e95b1673
```
