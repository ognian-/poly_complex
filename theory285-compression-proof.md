# Theory285 — a separator for density, nesting and interest

Advisory reconstruction. `automatic_promotions=0`. Source read online:
[Compression is all you need: Modeling Mathematics, arXiv:2603.20396v1](https://arxiv.org/html/2603.20396v1).
The paper's Definition in Section2 measures uniform containment of word balls;
Theorem4 bounds it for sparse free-monoid macros. Section3.7.4 then makes a
stronger density-to-shallow-nesting inference for individual macros. The
following user-supplied example separates those assertions. Theorem4 is not
refuted. No claim about human mathematics' ambient growth follows from this
example or the repository experiment.

## Exact all-index counterexample

In the free monoid on a,b let `M={a^(2^j),b^(2^j):j>=1}` and retain the
primitive alphabet G={a,b}. At each ordinary length there are at most two
macros. The cumulative count through radius r is `2 floor(log2 r)` for
r>=2. Thus M satisfies the polynomial sphere-density hypothesis with
c=2,p=0, and is even logarithmically sparse cumulatively.

For j>=1, exclude the macro a^(2^j) itself when measuring its proper wrapped
length. No b-containing factor can occur in a factorization of this word,
since there is no cancellation or relation. No longer a-macro can occur,
since ordinary lengths add. Every admissible remaining factor has length at
most 2^(j-1). Consequently at least two factors are required; two copies of
a^(2^(j-1)) attain the bound. A two-factor optimum must use precisely those
two factors. At j=1 they are primitives. Induction therefore gives depth j,
proper wrapped length2, and expanded primitive length2^j. The b sequence is
identical. This deterministic hierarchical family has no probability law
under which a generic-position assertion about macros could automatically
exclude it.

Yet every alternating word of length r has augmented length exactly r:
every nonprimitive macro contains two consecutive identical letters, which
cannot appear as a contiguous factor of that word. Hence no macro can be
used. Every word of ordinary length at most s already has a primitive
representation of length at most s, while an alternating word of length
s+1 is absent from the augmented s-ball. Therefore **f(s)=s exactly**.

The example simultaneously has sparse macros, unbounded nesting, exponential
occurrence-tree expansion of individual macros, and merely linear uniform
ball expansion. Keeping these four observables separate is the mathematical
repair. Finite code instances are diagnostics of this all-j proof, not its
quantifier justification.

## Representation costs

For both power chains through depth j, the explicit shared dependency DAG
has `2(j+1)` nodes and `4j` ordered edges (parallel uses count twice), whereas
the two root occurrence trees have `2^(j+1)` primitive leaves. A dictionary
must additionally pay its definitions, typed ports, guards, and references.
Expanding a shared DAG and then charging the resulting duplication as new
compression benefit would double-count existing sharing.

The implemented net objective is `DL(D,C)=definitions(D)+encoded(C|D)`.
At each greedy step the candidate score is the exact difference before and
after adding that candidate to the current dictionary, with all costs paid.
It is not a theorem about optimal dictionaries, submodularity, mathematical
importance, or discovery quality. In particular no intrinsic ratio can turn
a wrong receiver, unresolved coinput, or guard debt into a proof.

## All-degree detection is a different quantifier

For `W=C·1 ⊕ C<<e0,e1>>e1` with its separated total-degree topology, two
series agree iff their images agree in every degree quotient. Likewise all
bi-degree quotients detect equality in `W completed-tensor W`: a nonzero
coefficient on a finite word pair survives once both cutoffs exceed its
degrees. This is a direct coefficient argument; existence of a compatible
limit also uses completeness, whereas uniqueness needs separation.

No fixed cutoff N is enough for arbitrary series. The nonzero word
`e0^N e1` belongs to W and vanishes through degree N. A supplied finite
degree bound can make a finite check sufficient, but that bound is an input,
not inferred from finite agreement. An arbitrary representation may have an
additional kernel, so all-degree truncation checks in that representation
need a separating/faithfulness argument as well.

This is the precise reusable question exposed by the conditioned Markarian
reading: its universal Kummer quotients supply the source's separating
family. A scalar or single finite-dimensional response does not. The
source-local right-action and harmonic-coproduct hostiles in the finite probe
keep noncommutative order and the `y1 tensor y1` term visible. They do not
construct a Hodge or solid receiver, identify two receivers, or prove the
analytic KZ comparison.
