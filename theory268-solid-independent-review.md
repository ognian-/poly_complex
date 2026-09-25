# Theory268 — independent review of the two solid defects

Advisory receiver-local reconstruction; `automatic_promotions=0`.
The companion JSON pins the proof, implementation, source and inherited
inputs. The entire 163-line mirrored `general_solid.tex` was read after the
frozen blind packet; the mirror was not modified. Source-scoped foundations,
mathematical deductions and finite arithmetic checks remain distinct.

## Verdict

The outer-defect triangle, bounded-above exchange theorem, coherent growing
coefficient tower, and three denominator receivers survive independent
review under the named hypotheses. No mathematical counterexample was found.
The important positive result is an actual solid-category equivalence, not
an inference from its ordinary global sections.

The strongest new distinction is between a nonzero E-local, t-invertible
completion defect and a nonzero E-acyclic product-localization defect.
Their similar denominator symptoms do not justify identifying their maps
or obstruction objects. None of the four hard condensed-perfectoid gates is
discharged; no perfectoid tower or effective descent datum is constructed.

## Source and inherited dependency check

Brav–Konovalov, *Beilinson–Parshin adeles via solid algebraic geometry*,
[arXiv:2403.08472v3](https://arxiv.org/abs/2403.08472v3),
`general_solid.tex`, lines 117–125, `lem-tensor-vs-prods`, assumes a compact
tensoring coefficient and a uniformly cohomologically bounded-above family
of factors. It does not assume those factors compact or uniformly bounded
below. Lines 140–163 preserve that upper bound in the proof. Lines 15–34
fix a static finite-type base and solid products; the discrete embedding
does not preserve arbitrary products. Lines 137–138 supply complete
t-structures and exact products/filtered colimits.

The campaign sets the lemma's compact coefficient to E, not to its possibly
noncompact ordinary localization ring C. Theory266's Sections 2–3 supply
E compact/idempotent and its unit-compatible reductions. Theory267 supplies
dualizability of K_n, the completion localization map and its E-local,
t-invertible defect. These are necessary inputs to the new proof; their
old numerical tests were not replayed.

## Triangle and canonical maps

Write `X=Rlim M_i`, `Y=Rlim LM_i`, `Z=Lambda X=Rlim Lambda M_i`.
The equality defining Z is valid for arbitrary objects: each K_n is
dualizable, so tensoring with it preserves all limits, and the two derived
limits commute. This step requires no amplitude guard.

The actual composition is

```
L X --alpha--> Y --Rlim(theta_i)--> Z,
```

and equals theta_X by naturality and the unit-compatible localization
factorization. The stable-category cofiber-of-composition triangle is

```
cofib(alpha) -> cofib(theta_X) -> cofib(Rlim(theta_i)) -> cofib(alpha)[1].
```

Limits preserve finite cofibers in a stable category, so the third object
is `Rlim D(M_i)`, with the stated orientation. These are functorial stable
cofibers, not a noncanonical triangulated-category octahedron.

Both LX and Y are E-local; closure of local objects under limits follows
from the mapping-space characterization of localization, not a hidden
unbounded product theorem. Tensoring alpha with any dualizable K_a makes
it an equivalence by `K_a tensor E=K_a`. Consequently its cofiber is
E-local and t-invertible. The other terms inherit the same properties.
If all stage defects vanish then `D(X)=cofib(alpha)`, establishing the
claimed all-object iff without an upper-bound assumption.

## Where the upper bound is actually used

For a countable tower eventually in `S^{<=N}`, discard the finite prefix.
The source lemma gives the canonical E/product equivalence on its stages.
Naturality identifies the two shift operators; exactness of tensor
identifies their Roos fibers. Therefore alpha is an equivalence, and the
triangle gives `D(X)=Rlim D(M_i)`.

No lower bound, rank bound or stage compactness entered this argument.
An absent upper-bound certificate means this sufficient test abstains,
not that alpha fails. The zero-bond tower with every stage `iota(B[1/p])`
is an essential hostile control: the stage defects are nonzero, but the
Roos operator is the identity and both the object and defect limits vanish.
Thus requiring every stage comparison to succeed would be falsely strong.

## Growing coefficient tower

For `q_m=1+(m+1)t`, `C=B[q_m^{-1}:m>=1]`, and
`M_m=sum_{0<=k<m} iota(C)[k]`, the shifts lie in degrees `-k`.
The common upper bound is zero, although ranks and negative amplitude grow.
With `f_m=q_m^{-1}r_m` and `h_m=product_{r<m}q_r^{-1}`, one has
`h_m f_m=r_m h_(m+1)`. This is the correct gauge orientation and is an
all-index identity in C, not a finite-precision guess.

After this tower isomorphism, each coordinate is eventually constant and
limits commute with products, giving `X=product_k iota(C)[k]` in S.
Every q_m acts invertibly on E via its compatible reductions, so the gauge
persists after L and Lambda. Stage theta equivalences and bounded-above
outer exchange give `L X=Lambda X=product_k E[k]` canonically.

The q_m are primitive pairwise nonassociate primes, none associated to
`1+t`; they remain nonassociate in the localized UFD B. A denominator uses
only finitely many such primes. Hence no finitely generated B-subalgebra
contains the full coefficient inverse family. The array `(q_i^{-1})_i`
also proves iota(C) noncompact by applying the source lemma *under the
contrary compactness assumption* and then observing failure on Gamma.
This negative use needs no conservativity of Gamma.

## Three denominator maps and two different defects

For `A=Z[[t]]`, the three section modules have respectively

```
exists e, for all i,j: p^e x_(i,j) integral;
for all i, exists e_i, for all j: p^e_i x_(i,j) integral;
for all i,j: x_(i,j) in Z[1/p].
```

The array `x_(i,0)=p^(-i)`, other coefficients zero, separates the first
two. A single row with coefficient `p^(-j)` separates the second and third.
For every proposed bound e, degree or row `e+1` is a witness. Every finite
rectangle has a common bound and thus cannot establish the infinite
claim. Representability supplies Gamma/product compatibility; compactness
of B supplies Gamma/filtered-localization compatibility. No solid product
was replaced by the discrete image of an ordinary product.

The first map localizes an already formed product. Its defect is visible
modulo t. The second is the actual theta comparison for the product of
p-localized coefficient objects; its defect is E-local and t-invertible,
so all derived t-power reductions vanish. For `q=2-t`, a single inverse
already produces unbounded linear coefficient denominators; the necessary
bound for `f/q^e` is `e+j`, not a constant bound. The hostile coefficient
`2^(-j^2)` with `j=e+2` correctly violates it.

For the unit-constant ring C, the natural
`delta:(product B) tensor iota(C) -> product iota(C)` fails on Gamma by
the missing-prime array. But after tensoring with E, both sides canonically
identify with `product E` and every projection is the identity. Its nonzero
cofiber is E-acyclic. Since `K_n tensor E=K_n`, every K_n kills that cofiber,
and so does Lambda. This proves the distinction from the E-local completion
defect at the object level.

## Checks and bounded implementation observation

All twelve current solid tests passed under ordinary Python. A separate
standard-library rational check tested the hostile bound witnesses for
`e=0..1000` and primes `2,3,5,7`, plus the quadratic nonconstant witness in
that exponent range. These finite checks support their formulas; the
all-index proofs above remain the mathematical justification.

The registered `family_guard` is a closed proof-backed family interface,
not a classifier of arbitrary finite tower samples. Its positive-amplitude
family correctly abstains, and the code disclaims a native solid-category
evaluator. The low-level `multiply` helper currently accepts floating-point
coefficients: `multiply((0.1,),(0.1,),1)` returns the float
`0.010000000000000002`. Every registered proof check supplies exact integers
or Fractions, so this is not a failure of the admitted arithmetic receipts.
If that helper is exposed as an exact manual API, reject other coefficient
types before using it. This is an implementation-scope warning, not a new
mathematical obstruction.

Remaining work: genuinely upper-unbounded outer defects, classification of
defect towers with vanishing derived limit, and actual perfectoid/descent
comparisons. Source, proof, code and companion receipts form one lineage,
not independent learning examples. No Lean or automatic theorem promotion
is asserted.
