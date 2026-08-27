# Work 144 — colored occurrence and factorization fibers

Status: complete. Tenth work of the witnessed operation-fold geometry
campaign.

Date: 2026-08-26

Artifacts:

- `apoly/colored_factorization_fibers.py` — six exact finite panels for
  circuits, AC paths, colored occurrence folds, representation factorization,
  and ordered quadratic roots;
- `apoly/colored_factorization_fibers_review.py` — independent reconstruction
  and ontology-collapse attacks;
- `env-lean/EnvLean/ColoredFactorizationFibers.lean` — generic disjoint-axis,
  boundary, AC-soundness, distributivity, and quadratic lemmas;
- `experiments/exp159_colored_factorization_fibers.py` — frozen release gate;
  and
- this log.

## 1. Six adjacent charts, not one factorization ontology

This work tests whether several notions that look like “factorization” meet
through literal maps:

1. distributive refactoring of a two-operation circuit;
2. associativity/commutativity paths between bracketed one-operation terms;
3. independent colored occurrence folds;
4. a coupled colored-fold counterexample;
5. Work 127's source/guarded/Exp-Minus-Log compiler factorization; and
6. an ordered quadratic root relation over \(\mathbb F_3\).

They remain separately typed.  Equality of evaluated polynomials does not
make raw circuits identical; a representation factorization is not a chain
factorization; a root relation is not a choice of root; and the ETP language
does not acquire addition/multiplication semantics merely because its
commutativity and associativity laws are useful structural controls.

## 2. Distributivity and sharing

The source circuit

\[
x(y+z)
\tag{144.1}
\]

has five reachable nodes: three variable occurrences and two operation
nodes.  One certified distribution step produces a shared DAG for

\[
xy+xz
\tag{144.2}
\]

with six reachable nodes, three variable nodes, three operation nodes, and
maximum fanout two.  Building the displayed expression afresh as a tree uses
seven nodes and four variable occurrences.

The shared and fresh presentations have the same canonical polynomial key
and value, but different raw DAG fingerprints.  After dead-region pruning,
explicit-copy insertion gives seven nodes with exactly one `COPY` node.  It
does not insert a copy at every variable and does not identify copying with
multiplication.

The control is sharp.  Genuine addition and multiplication in
\(\mathbb Z/3\mathbb Z\) satisfy all 27 distributivity valuations.  If both
operations are collapsed to the single \(C_3\) addition law, 18 of the 27
valuations fail.  Consequently the selected one-operation ETP signature has
no literal semantic adapter for this distributive circuit.

## 3. The finite AC/bracketing graph

There are exactly

\[
2\cdot 3!=12
\tag{144.3}
\]

planar binary bracketings of the distinct variables \(x,y,z\).  Contextual
applications of E43 (commutativity) give 12 undirected edges, while E4512
(associativity) gives six.  The combined graph is connected and 3-regular,
with 18 edges, diameter three, and unordered-pair distance census

\[
d_1^{18},d_2^{30},d_3^{18}.
\tag{144.4}
\]

As a graph it has

\[
H_0\cong\mathbb Z,
\qquad
H_1\cong\mathbb Z^7.
\tag{144.5}
\]

The E43 subgraph consists of three four-cycles.  The E4512 subgraph consists
of six two-vertex components.  No square, hexagon, associahedron face, or
comparison cell is inferred from these cycles: the edges are contextual
one-step witnesses only.

Work 129's \(C_3\) multiplication supplies a genuine semantic control whose
selected ETP profile contains both E43 and E4512.  By contrast, \(S_3\)
multiplication has 18 commutativity failures among 36 valuations, so the AC
graph is not assigned unrestricted group multiplication semantics.

## 4. Four independent colored occurrence axes

The Work-132 shared-square source has four pairwise-disjoint occurrence pairs
in the fixed order

\[
(x,\log,y,\mathrm{add}),
\tag{144.6}
\]

plus one unpaired multiplication root.  Rebuilding every subset fold from
the common Work-135 source produces 16 source-lifted states.  Their class
counts have census

\[
9^1,8^4,7^6,6^4,5^1,
\tag{144.7}
\]

and their projected incidence counts have census

\[
13^8,12^5,11^2,10^1.
\tag{144.8}
\]

The colored cubical chain ranks are

\[
(16,32,24,8,1),
\tag{144.9}
\]

with boundary nonzero counts

\[
(64,96,48,8)
\]

and boundary ranks

\[
(15,17,7,1).
\tag{144.10}
\]

Every nonzero Smith factor is one, so

\[
H_*\cong(\mathbb Z,0,0,0,0).
\tag{144.11}
\]

All 32 edges, 24 squares, eight cubes, and the four-cell have exact common
endpoints.  Every order of executing a pending subset reaches the same
quotient payload.  The chain is the tensor product of four interval chains.

This is a newly declared quotient-state complex with complete source-lifted
faces.  It is not retroactively inserted into Work 135's native-cell
registry, and it is not Work 138's \(P_4\) complex.

## 5. Coupled colors change the topology

The coupled control begins with the three colored edges

\[
01,02,12
\]

on three ports and retains the original color lineage after contraction.
Its exact chain ranks, boundary nonzero counts, and boundary ranks are

\[
(5,9,3),
\qquad
(18,12),
\qquad
(4,3).
\tag{144.12}
\]

Thus

\[
H_*\cong(\mathbb Z,\mathbb Z^2,0).
\tag{144.13}
\]

The triple has eight subsets but only five quotient outcomes, so there is no
three-cell.  Forgetting color gives a surjective chain map to Work 138's
neutral \(P_3\) chain of ranks \((5,6,3)\), degreewise ranks \((5,6,3)\).

For the three-square combination \(z=(1,-1,1)\), the colored boundary is the
nonzero parallel-edge difference

\[
g_{01}-g_{02}+g_{12},
\tag{144.14}
\]

while its color-forgotten image is the closed \(P_3\) top generator.  Hence
neutral \(H_2\cong\mathbb Z\) cannot be transported back to colored
\(H_2=0\).  This is the decisive counterexample to a naive all-color product
theorem.

The earned generic statement is only: fixed pairwise-disjoint occurrence
pairs give an injective subset-to-partition map and hence a bare Boolean
quotient-state carrier.  Typed context compatibility remains supplied
evidence.

## 6. Work-127 representation factorization

The frozen multiplication row factors through exactly

\[
R0\text{-source}
\longrightarrow R1\text{-guarded}
\longrightarrow R2\text{-EML}.
\tag{144.15}
\]

Direct and factored R2 syntax agree.  Its rank is exactly
`representation:1`; the selected cost is

\[
(361\text{ gates},723\text{ tokens},31\text{ depth},79\text{ hash roots}).
\tag{144.16}
\]

Chain, geometric, phantom, active-face, and rank-skip fields remain absent.
This is a compiler factorization, not a factorization of a polynomial into
prime elements and not a carrier decomposition.

## 7. Ordered quadratic relation over \(\mathbb F_3\)

For each coefficient pair \((s,p)\), retain every ordered pair \((u,v)\)
satisfying

\[
s=u+v,
\qquad
p=uv.
\tag{144.17}
\]

The literal relation table is

\[
\begin{array}{c|c}
(s,p)&(u,v)\\
\hline
(0,0)&(0,0)\\
(0,1)&\varnothing\\
(0,2)&(1,2),(2,1)\\
(1,0)&(0,1),(1,0)\\
(1,1)&(2,2)\\
(1,2)&\varnothing\\
(2,0)&(0,2),(2,0)\\
(2,1)&(1,1)\\
(2,2)&\varnothing.
\end{array}
\tag{144.18}
\]

The fiber-size census is \(0^3,1^3,2^3\), with image size six: three
diagonal fibers, three free two-sheet fibers, and three nonsplit fibers.  The
bipartite relation-incidence graph has chain ranks \((18,9)\), boundary rank
nine, degree census \(0^3,1^{12},2^3\), and

\[
H_*\cong(\mathbb Z^9,0).
\tag{144.19}
\]

On the simple split locus the factor swap is free, involutive, and has three
orbits, exactly the three coefficient fibers.  No canonical ordered root is
chosen.  This finite relation is not promoted to a scheme-level étale cover,
complex branch selection, or monodromy theorem.

## 8. Formal surface

The Lean companion proves the reusable implications only:

- disjoint axes give injective subset outcomes and Boolean independence;
- the standard colored cubical boundary squares to zero;
- the color-forgetting chain map commutes with boundary;
- contextual E43 and E4512 steps preserve evaluation under their stated
  laws, without manufacturing comparison cells;
- typed two-operation multiplication distributes over addition;
- \((t-u)(t-v)=t^2-(u+v)t+uv\);
- factor swap preserves the quadratic coefficients and is involutive;
- in an integral domain, equal sum and product determine an ordered pair up
  to swap; and
- the discriminant is \((u-v)^2\).

Finite enumerations and Smith reductions remain executable evidence.

## 9. Frozen claims and nonclaims

Promoted only in the named finite scopes are the six panels, their literal
adapters, their displayed chain data, and the generic implications above.

Retained nonclaims include:

- no all-arity colored occurrence theorem;
- disjoint support is sufficient, not necessary, for Boolean independence;
- no global AC coherence, completion, convergence, or finite derivation type;
- no evaluator equality implies carrier identity;
- no neutral homology class lifts through a color-forgetting quotient without
  a separate theorem;
- no representation factorization is a chain, polynomial, or geometric
  factorization;
- no canonical factorization or factorization-completeness theorem;
- no rank-kind identification;
- no ETP-to-EML, ETP-to-circuit, or ETP-to-quadratic semantic arrow; and
- no scheme-level cover, étaleness, branch, or monodromy promotion.

## 10. Reproducibility

Run:

```bash
PYTHONDONTWRITEBYTECODE=1 python experiments/exp159_colored_factorization_fibers.py
```

The frozen production artifacts are:

```text
apoly/colored_factorization_fibers.py
  0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951
env-lean/EnvLean/ColoredFactorizationFibers.lean
  b3cd11573bde9c4c97acbc22a856470e580e8288fa37bf00142d3afded3d916e
production report
  646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505
```

The independent implementation is frozen at:

```text
apoly/colored_factorization_fibers_review.py
  10d35c6e1934ab383981c34f7274c03f8908dca1538cc3028d6734ea65a0a48e
clean reconstruction
  246d39abbe28d73d7f2408aa1d548886a863c1471310c1a5cc622690e77e9c04
public comparison
  b6f23a3b34db3563279718280d76e9ba1f43a3a2b1f206d30eda82d3ff72428a
combined review
  c7c1343f3459fa0a55d54a1aff628857fd8e30b3b0dde9365111411114f63b2c
```

The production rejected 18 focused mutations and the clean implementation
rejected 16.  The final release gate passed 104 checks with zero failures and
rejected all 35 named attacks.  Its focused changed-cone Lean build contains
no `sorry`, `admit`, `axiom`, `native_decide`, or related proof escape.
