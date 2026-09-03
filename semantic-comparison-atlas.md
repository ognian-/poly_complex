# Semantic ComparisonNerve atlas

Status: operational selector through Theory 62. Date: 2026-09-03.

This atlas selects a local comparison chart, a residual observer, and the
next admissible repair question.  It is not a global ontology and it never
turns equality of outputs into an arrow.

> **Freeze evidence, not ontology.**

## 1. Minimal typed packet

A semantic comparison problem should expose

\[
\mathfrak C=
(T,W,w,G,q,\mathcal O,\mathcal R,\Gamma,\Pi).
\]

| field | meaning |
|---|---|
| `T` | target or observed semantic values |
| `W` | presentations, witnesses, branches, or realizations |
| `w:W->T` | declared target map |
| `G` | actual comparison category/groupoid/higher chart |
| `q:G->Codisc_T(W)` | realization-to-formal-envelope map |
| `O` | coefficient and observer packet |
| `R` | semantic/total/coverage residual triangle |
| `Gamma` | domains, branches, source hypotheses, and legality guards |
| `Pi` | provenance and retained proof paths |

If `G` is absent, construct only `ComparisonNerve(w)` and mark every formal
simplex as an address awaiting realization.

## 2. Chart selector

| observed evidence | selected local chart | do not infer |
|---|---|---|
| directed arrows, unique strict composition | strict category | inverses |
| every arrow has a supplied inverse | strict groupoid | trivial isotropy |
| independent 2-cells or weak composition | mapping-space/Segal/bicategorical chart | strict uniqueness |
| some compositions or fillers absent | partial incidence object | completion by equality |
| only common output values | witness map plus formal codiscrete envelope | semantic arrows |

Horn tests and composition select the chart.  Homology only reports a
linearized obstruction.

## 3. Residual selector

Given

\[
A=N(G)\longrightarrow B=\mathsf{ComparisonNerve}(w)\longrightarrow C=T,
\]

form

\[
R_{\rm sem}=\operatorname{cofib}(A\to B),\qquad
R_{\rm tot}=\operatorname{cofib}(A\to C),\qquad
R_{\rm cov}=\operatorname{cofib}(B\to C).
\]

| question | inspect | interpretation |
|---|---|---|
| are formal comparisons semantically realized? | `R_sem` | missing or forgotten comparison structure |
| are targets represented at all? | `R_cov` | noncoverage/descent defect |
| what does the actual presentation fail to realize globally? | `R_tot` | extension of semantic and coverage defects |
| does a map transport the defect? | morphism of residual triangles | requires commuting source squares |
| did an observer quotient erase topology? | residual before and after observer | value equality is insufficient |
| did a finite tower hide an infinite obstruction? | `Rlim` and `lim^i` receipts | finite acyclicity is insufficient |

## 4. Homological repair sieve

Find the first nonzero relative homology degree `d`.  Request a native cell
in relative degree `d+1` whose boundary represents that class.

| first class | likely missing structure | requested object |
|---:|---|---|
| `H_-1` | target witness | degree-0 witness or descent datum |
| reduced `H_0` | path between components | degree-1 semantic arrow |
| `H_1` | relation among arrows, proof loop, isotropy | degree-2 filler or a retained group action |
| `H_2` | coherence among relations | degree-3 filler |
| `H_d` | higher comparison topology | relative `(d+1)`-cell |

The chain lemma proves what degree could kill the class.  It does not prove
that a cell of the correct semantic species exists.  When topology is
meaningful—monodromy or isotropy, for example—the correct action may be to
retain the class rather than kill it.

## 5. Lineage adapters

| input sector | objects in `W` | actual arrows/cells in `G` | principal observer loss |
|---|---|---|---|
| polynomial | expression or carrier presentations | certified algebraic rewrites | syntax, factorization, proof path |
| factorization | ordered/signed/partitioned factors | unit, permutation, and refinement moves | stabilizer and direction |
| ETP | derivations or macro presentations | declared rewrite constructors | equal-endpoint gaps |
| Work2/HDAG | graph/higher-history presentations | parented histories and joint-event cells | ancestry and higher filler |
| EML | branch-decorated expression networks | continuation/deck/domain-compatible adapters | winding and common domain |
| fold | decompositions before and after collapse | certified fold/refinement maps | fibre, residual, and proof multiplicity |
| metric | embeddings or realizations | isometries, guarded distortions, transports | length/angle/curvature residual |
| perfectoid descent | labelled local restrictions | actual pullback/descent equivalences | hypercompletion and derived limits |

## 6. Factorization decision table

Use two charts rather than merging them.

| phenomenon | chart | residual to retain |
|---|---|---|
| splitting a block of factors | directed refinement category | refinement depth/path |
| reordering or multiplying by units | action groupoid | isotropy and orbit data |
| repeated factors | stabilizer stratum | coefficient-sensitive group homology |
| expansion to one polynomial | observer quotient | full presentation fibre |
| suspected ramification | geometric realization request | stabilizer jump is only a shadow until realized |

## 7. EML decision table

Before comparing two EML networks, require:

1. a common input domain;
2. valid nonzero logarithm inputs at every internal node;
3. a declared branch/continuation convention;
4. a chosen observer—scalar value, analytic germ, exponentiated value,
   retained path, or monodromy object; and
5. derivative/jet data if differential behavior is part of the claim.

| equality observed | still possibly different |
|---|---|
| same scalar on samples | domain and analytic germ |
| same exponentiated value | integral deck path |
| same first derivative | higher jets and branch transport |
| same root value locally | global monodromy |

## 8. Fold and refinement selector

Treat independent directions as a multicomplex.

| direction | degree | differential/morphism |
|---|---:|---|
| comparison | `p` | actual or formal comparison faces |
| presentation refinement | `q` | projection/refinement maps |
| chain/cochain degree | `r` | native boundary or differential |
| inverse-tower stage | pro-index | bonding maps and derived limit |

For the first two directions use

\[
d_{\rm tot}=d_{\rm comp}+(-1)^p d_{\rm ref}.
\]

For additional directions, insert the corresponding Koszul signs.  Test in
odd characteristic; characteristic two cannot expose every sign error.

A product/refinement is semantic only after all decorations and guards pull
back compatibly.

## 9. Perfectoid/solid selector

| case | earned status |
|---|---|
| finite integral ComparisonNerve | honest finite-free solid chain complex |
| split cover `coprod_I X -> X` | actual codiscrete comparison nerve on restrictions of a global object |
| category-valued split descent | sourced from hypercomplete `v`-descent |
| declared nonsplit quadratic `C2` torsor | actual semilinear action groupoid; sourced category descent |
| arbitrary nonsplit `v`-cover | open semantic realization problem beyond the declared model |
| profinite witness set | requires solid measure object, not finite-free substitution |
| declared Catalan `C2` tower | `Rlim`/totalization interchange from surjectivity, `lim^1=0`, and uniform contraction |
| arbitrary inverse tower of totalizations | requires its own `Rlim/lim^i` receipt |
| affinoid algebra computation | retain the source theorem's tilt/dimension hypothesis |

## 10. Reflection selector

The search layer may perform:

- anonymous coordinate matching;
- grammar composition;
- first-residual-degree ranking;
- coefficient changes;
- path diversity and Pareto ranking;
- counterexample search; and
- requests for native maps or higher cells.

It may not:

- create a semantic arrow from a formal pair;
- infer an ontology from homology alone;
- erase coefficient-sensitive classes;
- promote source-backed statements as local proofs;
- discard non-shortest derivations; or
- ingest its own candidate as a theorem.

The admissible loop is

\[
\text{freeze typed evidence}
\to\text{blind visibility}
\to\text{restore semantics}
\to\text{reconstruct}
\to\text{attack}
\to\text{ingest with scope}.
\]

## 11. High-value frontier matrix

| pair or layer | next decisive object | cheap falsifier |
|---|---|---|
| higher/nonabelian perfectoid cover × actual nerve | descent groupoid/Segal map in completed-solid categories | formal Cech pair lacking a morphism |
| residual triangle × arbitrary inverse towers | Milnor/derived-limit residual tower | levelwise zero with nonzero `lim^1` |
| factorization × geometry | intrinsic stabilizer/ramification divisor | equal product with unequal stabilizer |
| EML × algebraic covers | common sheaf of branches and roots | same quotient value with different monodromy |
| Work2 × ETP | weak comparison bicategory | equal shell without source parent |
| metrics × fold | functorial distortion cofiber | scalar energy equality with unequal Gram data |
| reflection × generalized homology | multi-theory sieve | vanishing in one coefficient only |
| global relation complex × local charts | fibred ComparisonNerve atlas | incompatible observers packed by interface alone |

Theory 62 adds the tree--triangulation incidence isomorphism, braided
coherence selectors, the GKZ metric observer, and the declared nonsplit
completed descent chart.  See
[braided-associahedral-descent-atlas.md](braided-associahedral-descent-atlas.md)
for those selectors, [theory-61.md](theory-61.md) for the residual theorem,
and [theory-62.md](theory-62.md) for the enriched carrier.

Theory 63 upgrades that finite bridge to an all-arity operadic incidence
theorem and supplies a residual Segal atlas. Its new selectors distinguish
structural paths from semantic fillers, strict horizontality from connection
flatness, effective metrics from positive vertical residuals, factor orbits
from fixed labels, and product-chart moves from seam-crossing collar moves.
The residual-Gram projector law now gives an explicit adapter among
conditional covariance, harmonic Schur elimination, and rational Reynolds
splitting. See
[residual-segal-fibration-atlas.md](residual-segal-fibration-atlas.md) and
[theory-63.md](theory-63.md).
