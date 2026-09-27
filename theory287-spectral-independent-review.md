# Theory287 spectral independent review

Advisory independent reconstruction by the Hodge/cycles attacker. Frozen
review design: theory287-spectral-independent-review-design.md. Verdict:
PASS in the stated named-operator, known-frame and first-response-oracle
scopes. automatic_promotions=0. Main author added the requested M>0 and
integer R>=0 guards before this final review digest.

## Universal negative remainder, not a finite-order guess

Let D(x)=product_j(1+t_j x). Multiplying R_k(x)-x by D gives a polynomial
of degree at most k+1. The interpolation identities cancel its coefficients
of x through x^k; its constant coefficient is already zero. The leading
coefficient comes only from -xD, since the other summands have degree at
most k. It is -product_j t_j. This proves the stated negative remainder
for EVERY positive integer k, not an alternating-sign expansion.

For x>=0 all denominators are >=1, so functional calculus gives the
claimed operator bias. A coefficient functional tau(v^-1(-)12) is
norm-contractive. Each raw error is multiplied by |w_j|/t_j, yielding
gamma_k eta/t, with t_j=t/2^j. Differentiating At^k+B/t gives the
displayed optimizer when M>0 and eta>0. At eta=0 only the infimum as
t decreases to0 follows. The known named operator has c>0 and valid
M=(8+c)^2, from ||L||<=8 and ||B||<=8+c.

Independent symbolic calculation checked orders1-8 (the author checks1-5).
The noise constants were
1, 5, 15, 255/7, 561/7, 36465/217, 522665/1519, 134324905/192913.
These checks support, and do not replace, the all-order proof above.

## Support window and the lower-bound scope

Delta12=c alpha Lw has coefficient4c alpha at w and -c alpha at the
four distinct LEFT neighbors. The integer ball B_R includes the center,
and every other queried coefficient has modulus at most c. Therefore
4c-E>c+E is exactly the sufficient strict margin E<3c/2. Omitting
neighbors outside B_R is harmless for this center detector, not a claim
that the full coefficient support lies in B_R.

Independently constructed reduced-word balls by right extensions through
radius5, then computed left-neighbor supports. Counts were
1,5,17,53,161,485. Every support had five distinct addresses; every center
was the unique maximum in its query ball. At any address, at most five
candidate centers had nonzero response.

For a deterministic adaptive exact first-response algorithm, the
all-zero adversarial branch leaves at least |B_R|-5q candidates. If at
least two remain it cannot identify the center, giving the stated
ceil((|B_R|-1)/5) worst-case bound. The same argument applies to a
zero-error algorithm with a deterministic worst-case query cap after
fixing its random seed. No bounded-error randomized complexity result is
claimed, and no lower bound transfers automatically to finite-time
resolvents or heat: their nonlocal tails destroy the sparse-incidence
premise. Alpha is fixed to1 in this lower-bound receiver.

## Frame noise and the independent measurement count

Scalar 2x2 unitary conjugation commutes with taking the inserted
group-algebra coefficient matrix. Four entrywise errors bounded by eta
give Frobenius norm at most2eta, hence operator norm at most2eta;
unitary conjugation preserves it. Thus the noise factor2 is justified,
while FOUR scalar measurements per address/time are required.

The factor2 can really reach an off-diagonal output under this error
model. With

    U=(1/sqrt(2))*[[1,1],[1,-1]], E=[[1,-1],[1,-1]],

all entries of E have modulus1, but U* E U=[[0,2],[0,0]].
This was checked exactly. An arbitrary inserted coefficient matrix need
not be Hermitian, so this hostile is legitimate. Bias does not acquire
an additional factor2 from frame conversion: the exact functional
calculus is conjugated back before applying the original bias estimate.

An unknown diagonal unitary changes alpha and leaves the unframed
equivalence class unchanged; phase identifiability is therefore genuinely
guarded. The pre-normalization alpha estimate is exactly the one asserted;
no unproved unit-circle normalization bound has been added.

## Validation and remaining scope

The independent script imported SymPy but did NOT call the author's
build(), which would rewrite its JSON. It performed exact symbolic,
free-word and unitary calculations, with no finite quotient used as an
analytic substitute. Checked hashes and command/runtime scope are in
the JSON. Finite-time oracle lower bounds, noise-cost design and
unframed intrinsic recovery remain open. No general inverse-spectral
or standing Discrete-Lie benchmark theorem follows.

