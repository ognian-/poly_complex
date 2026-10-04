# September intake phase KV: local Dold repair and the sign obstruction

Baseline `65b2b94eec7118c3d820e4ed6c5e32f85d83820d`; assignment0240 literal
SHA256 `b7595c30a84711dd3bd70de70b65d32b1b7bde3772838f84e79d8e93be97d24b`.
Root owns24544 in this phase. Earlier24562 is already committed; the remaining
eight0240 heads are assigned to a fresh bounded reader role. Allocation commit
is absent in the assignment; actual root reading and completion are at KU.
One selected-deep reading and twelve advisory cards are added,with no revisions
or atlas/grammar/coordinate promotion.

Root actually reads all1095 primary lines and791 ancillary lines in twelve
untruncated deliveries:1886 unique lines,zero reread credit. All five text
members include macros,complete proofs/comments,embedded bibliography,class,
metadata and README. Every byte/mtime,six-member tree,raw/decoded span and byte
offset,LF payload hash and complete union is reconstructed. Direct delivery
payloads add a final LF,which differs from some reader-batch conventions and
is explicit in the checkpoint. The sole archive remains opaque. No native
bitmap/PDF assets or missing includes occur; there is no image-view claim.
The mirror remains read-only with no download,extraction,build or source-program
execution. Exploratory PARI/GP and ChatGPT calculations mentioned by the source
are not independently reproduced.

Local at p means the entire p-part sequence obeys Dold divisibility for every
index n,including every prime modulus q other than p. Dold uses the integrality
of M_n/n;realizability also requires M_n>=0. All repair multipliers are positive
integers. A positive multiplier can repair denominators while preserving a
negative transform. It cannot repair that sign obstruction.

The native Lucas theorem claims minimum repair3 at2,lambda(p) for the classes
3/7 mod20,and1 otherwise. Native Fibonacci repair is3 at2,5 at5,and
phi(p)/gcd(phi(p),p-1) otherwise. Recurrence valuation/rank,Frobenius order,
quadratic reciprocity and asymptotic density inputs remain imported. All twelve
cards retain their hypotheses and exact source/main/proof scopes. The root
conditional arithmetic proof is attributed separately below.

Printed intermediate defects are preserved with exact bounded witnesses:

- Rank lemma344–347 excludes5 but wrongly includes2:phi2=lambda2=3,so phi2 is
  not2lambda2. The printed proof378 instead excludes2.
- Literal602–603 equates odd Lucas rank with constant local sequence. At11,
  lambda11=5 and the11-part of L5 is11. The correct guarded nondivisor route
  concerns odd Fibonacci rank.
- Literal439 puts c+vp(k) inside a valuation. At7,r4,k7,it predicts1 while
  the actual7-part of L28 is49.
- Literal591–600 omits the n1 delta term,which the later display609 restores.
- Intermediate623 omits2 in r/gcd(r,p-1). At7,M8=-6 and M8/8 has denominator4,
  while that formula gives2. At3 and23 the analogous denominator pairs are
  2 versus1 and12 versus6. The main theorem gives the correct rank multipliers
  for these tested primes; these failures do not refute that theorem.
- Literal634 uses a_d instead of a_(r*d),under a_d=[L_d]_p from414. At7,r4,s7,
  actual M28 is42,the rank-shifted sum is42,and the printed unshifted sum is0.
  A new notation convention would have to be explicit; it is not silently
  substituted into the old source evidence.

Undefined q in523,c_j in455,q-subscript in503 and the Binet parenthesis391
remain typing debt. Exception2/3,prime-versus-index,rank finiteness,positive
multiplier and all-index quantifiers are never discarded by a finite sample.
The native sign argument at2lambda(p) rules out both Lucas realizability and
almost realizability whenever finite rank exists. For Fibonacci the displayed
sparse coefficients are positive,so Dold-good and realizable-good sets agree
under the imported shape. Global Lucas trace realization does not imply every
local p-part is realizable:11 is Lucas Dold-good but M10=-10 is negative.

Two wholly root-written pure stdlib programs supply ten finite families,seven
passing and three preserving literal failures. Reporting assertions total62848;
AST-counted dynamic assertions total157385,including94537 positivity helper
checks in the main program. The main program has nine families,62844 reporting
assertions and157381 dynamic assertions;the separately added indexing check has
four more assertions. Full code and all rank/model/orbit/result tables are
manually reviewed. Twenty-six primes<=101 have complete modular state cycles;
actual recurrence/valuation/repair/sign checks cover every n1..800.104 abstract
rank models cover n1..192. Complete golden-mean closed binary words through
length12 agree with trace(A^n)=Ln and primitive Mobius orbit divisibility.
Fibonacci n3 already gives a nondivisible transform1. These finite results do
not prove global prefix minimality,an all-prime theorem,analytic density or
arbitrary dynamical realizability. No learned proposal or benchmark connection
is manufactured from the sequence terminology.

## Independent conditional arithmetic reconstruction

Assume p odd,r>=2,gcd(p,r)=1,e>=1. Define a_n=1 except n=rk with k odd,where a_n=p^(e+vp(k)). Write g(j)=p^(e+j)-1 and M_n=sum_(d|n)mu(n/d)a_d. The constant part contributes delta_(n=1). If r does not divide n the remaining sum vanishes. If n=rm,the remaining sum is sum_(k|m,k odd)mu(m/k)g(vp(k)). Factor m=2^s*p^j*t,with gcd(t,2p)=1. A prime dividing t cancels because g and oddness do not depend on its exponent; at s>=2 every remaining Mobius term vanishes,and s0/1 yields sign(-1)^s. At j0 the value is p^e-1;at j>=1 the difference g(j)-g(j-1)=p^(e+j-1)(p-1). Thus M1=1,Mr=p^e-1,M2r=1-p^e,M_(rp^j)=p^(e+j-1)(p-1),M_(2rp^j)=-p^(e+j-1)(p-1),and all other values vanish. For a positive K,divisibility at n=2rp requires2r|K*p^(e-1)*(p-1);since gcd(p,2r)=1,this is equivalent to2r|K*(p-1). It also suffices for every displayed coefficient because p^e-1 is divisible by p-1. Hence minimum positive repair is2r/gcd(2r,p-1),while M2r<0 excludes realizability after every positive repair. Removing the odd restriction defines the Fibonacci rank model: all non-p factors cancel,only r and rp^j remain positive,and the same argument gives minimum r/gcd(r,p-1). This is a full conditional arithmetic receiver proof,not a proof of the imported recurrence valuations or prime densities. In the Lucas nonsplit bad class,imported2r|p+1 gives gcd(2r,p-1)=2,so the correct general minimum reduces to r and agrees with the main theorem;literal623 omitted2.

This alternate full arithmetic route retains the native valuation shape as an
explicit input. It supplies a reusable guarded receiver lemma; it does not
certify the imported recurrence identities or mutate atlas relations.

Relative densities are conditional on PNT in arithmetic progressions and the
separately imported Lagarias Lucas-prime divisor density2/3. Six of eight reduced
classes mod20 give3/4 for Lucas Dold;the complement of2/3 gives1/3 for Lucas
realizability,with gap5/12. Fibonacci has two of four reduced classes mod5.
These are arithmetic consequences of imported asymptotic inputs,not density
estimates from the26-prime sample. Original cited sources/erratum/bibliographic
accuracy are not independently verified. General companion,tribonacci and
4-bonacci local good-prime classification remains an open typed research
question,with exact support/valuation/sign witnesses required before reopening.
A bounded empty search cannot decide that question.

## Provenance, authority and continuation

The source-first bounded corpus/skeptical/orthogonal/historical lanes run;three
fresh reader roles continue on0238/0239 and the remaining eight0240 heads.
Final0237 is independently byte-frozen and awaits root integration. Frozen
pre-exposure blind four-client/fifteen-gate receipts remain unchanged/open.
Trajectory policy is evaluated/no-change;exports,training and reinforcement
readiness stay closed. Formalization is a no-op at this advisory authority
boundary. All cards are source asserted,noncomposable,empty atlas hypotheses,
automatic_promotions0. Nineteen baseline pins are unchanged;the53 unchanged
backend tests are not replayed.

An administrative changed-builder diff exceeded its output cap. The whole
truncated diagnostic received zero manual mathematical credit;every changed
line and resulting main/proof-map delta was subsequently read in untruncated
outputs6e1627 andbd4692. No source delivery was truncated. The initial
publication wrapper retained stale incremental count assumptions:validation
correctly froze shard596 with combined0240 totals2 readings/22 cards,including
the prior24562 receipt,then the wrapper assertion stopped before snapshot/index.
Its original code/error are preserved. A reviewed tail checks the existing
manifest and its exact input pins,then publishes the snapshot/index without
another validation append. Original source and mathematical artifacts are
unchanged by this administrative repair.

Shard596 adds one reading/twelve cards,to2454 readings and11465 cards,686 pending
targets. Depths are2226 structural,31 selected-deep and197 incomplete,with2257
sources structurally read. The complete denominator remains3140. Final0237,
active0238/0239/eight-head0240,every other pending target and final independent
coverage/fidelity/retrieval audits and synthesis remain in the active goal.
This phase does not close it,and nothing is pushed.

Frozen untuned retrieval: 3/3 intended-source first ranks and 3/3
top-eight hits; ranks[1, 1, 1]. Exact empty-input rejection
passes. Index SHA256 `845c2d9c354e80a39c39e0d8b73e1019f348b54a8bcc7e4f37412548af8f1eda`. No native inputs or
record-to-port bindings are supplied; no queries are tuned after indexing.
