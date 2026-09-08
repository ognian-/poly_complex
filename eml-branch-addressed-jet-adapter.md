# EML branch-addressed jet adapter

Status: complete at Work 2042.

The EML local system and the Bott proof-profile local system share a Cech
carrier without sharing coefficients.  Bott profile transitions are exact
and have zero cycle holonomy; the logarithm deck has one integral turn.

The combined search object retains eight fields:

\[
(\text{germ},\text{domain},\text{deck},\text{cell address},
  \nabla,\operatorname{Hess},\text{mass},\text{Cech provenance}).
\]

All 243 bounded changes of branch trivialization preserve both the local
triple cocycle and fundamental monodromy.  Values are deck-covariant, while
Jacobians and Hessians are deck-invariant.  Accordingly, search should ask
for a cell address and branch transition after a scalar collision rather
than merely taking more scalar derivatives.

Evidence: [adapter certificate](evidence/EML-branch-addressed-jet-adapter-v1.json).
