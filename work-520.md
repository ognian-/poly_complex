# Work 520 — cross-lineage adapter intersection

Status: complete. Date: 2026-08-31.

## One carrier, genuinely different readings

The nested carrier now supports exact ETP, EML/action, factor, valuation,
root, fold, poly-incidence, relation-module and crossed-module readings.  They
share incidence and transport; they do not share a coefficient ontology.

### ETP and root transport

Set \(t=(01)\), \(z=(012)\) on three proof states or ordered roots, with
arbitrary noncommuting tree comparisons \(F,G\).  All seven faces are flat,
the surviving root image is transitive nonabelian \(S_3\), and the tree
comparisons gauge away after their composite \(GF\) has transported every
higher relation correctly.

The three literal cells are supplied proof relations among proof relations.
The Peiffer cell has a different status: it is the structural action law of
the crossed-module presentation.  Neither is inferred from the permutation
image.

### EML decks and formal action

For \(\mathbb Z/n\), normalized characters are

\[
\operatorname{Hom}(\mathbb Z/2*\mathbb Z,\mathbb Z/n)
\cong(\mathbb Z/n)[2]\times\mathbb Z/n,
\]

with counts `(4,3,8,5,12)` for `n=2,...,6`.  Before gauge normalization the
two forest periods contribute a fiber of size \(n^2\), giving raw source
counts `(16,27,128,125,432)`.  Integer EML/action characters retain only the
free `z` deck; `f` and `g` are vertex-potential differences.  Exponentiation
forgets every integral deck shift.

### Factors, valuations and roots

The flat rational-unit panel uses

\[
F=5,\quad G=7,\quad t=-1,\quad z=2.
\]

The product \(GF=35\) is load-bearing in twisted transport but disappears
from root holonomy.  \(v_2(z)=1\) survives, while all prime valuations forget
the torsion sign.  Factor presentations `(6,35)` and `(30,7)` have equal
product `210` but different slots.  Ordered roots detect the \(S_3\) action;
their symmetric polynomial does not.

## A seven-observer separation

The exact visibility pattern is not a ladder:

- ordinary incidence sees literal column rank and the existence of a zero
  Peiffer column, but not shell order or action;
- right-Fox chains see \(F,G,GF\), but a flat zero linearization does not
  certify a Peiffer law;
- the crossed module sees the based action word, but not a chosen numeric
  realization;
- EML/action characters see root periods and torsion allowed by coefficients;
- valuations see prime exponents but not signs;
- symmetric root data sees the multiset but not monodromy;
- fold descent sees the rooted equivalence and transport proof while forgetting
  raw tree frames.

The Peiffer word and naïve face commutator have the same ordinary
linearization; only the former has trivial based boundary.  This is the
sharpest current witness that the poly complex is a high-information carrier
above incomparable observers.

Object-per-dimension gains concrete traction: dimension three now splits into
supplied literal dependencies and structural action coherence.  Decoration,
not dimension alone, distinguishes them.

~~~text
archive  evidence/nested-adapter-intersection-v1.json
sha256   2fc7cf223db5397d6b434dca2e8c22a7274f582205946af2b979fb918e36ef37
report   Coh_poly/work520-nested-adapter-intersection/v1
digest   33761b69798ec0b9794515896a477fb8f87ba72f2a1d4ab434e3e2f269d15bb9
~~~

> **Freeze evidence, not ontology.**
