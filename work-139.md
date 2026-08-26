# Work 139 — Native cells, declared path quotient, and semantic Čech completion

## 1. Outcome

Work 139 separates three objects that earlier language could too easily call
the same "quotient":

\[
X_x
\longrightarrow
\operatorname{FreeG}(X_x^{(1)})/P
\xrightarrow{\ \cong\ }
\check C(Z_x).
\tag{139.1}
\]

Here:

- \(X_x\) is Work 44's proof-relevant native cellular 2-complex;
- \(\operatorname{FreeG}(X_x^{(1)})/P\) is the Work-120 quotient of the free groupoid on the
  native 1-skeleton by exactly the 83 stored path-pair relations; and
- \(\check C(Z_x)\) is the kernel-pair groupoid, and then nerve, of the
  constant semantic map from the 50 frozen terms to the value \(x\).

The middle arrow is a bounded isomorphism of groupoids.  The first arrow is
not an equivalence of cellular complexes.  It is a 1-type truncation and
forgets Work 44's

\[
H_2(X_x;\mathbb Z)\cong\mathbb Z^{21}.
\]

This is the main discovery:

> The 83 native cells are complete for all path equalities in this frozen
> groupoid, but their 21 identities-among-relations remain genuine native
> higher topology.  Semantic completion resolves those classes with formal
> 3-simplices; it does not retroactively make the fillers native.

The implementation is split between:

- `apoly/semantic_cech.py`, for sparse normalized Čech chains and the symbolic
  contraction;
- `apoly/native_declared_cech.py`, for the three frozen layers and exact maps;
- `env-lean/EnvLean/NativeCechSeparation.lean`, for the generic quotient,
  contraction, and non-reflection theorems; and
- `apoly/native_declared_cech_review.py`, for an independent reconstruction.

## 2. The three layers have different types

The native chain complex is

\[
0\longrightarrow\mathbb Z^{83}
\xrightarrow{d_2^N}\mathbb Z^{111}
\xrightarrow{d_1^N}\mathbb Z^{50}
\longrightarrow0.
\tag{139.2}
\]

Its edge basis retains rewrite law, constructor path, and operand slot.  Its
2-cell basis retains two explicit composable paths.  There are no native
3-cells.  Exact Smith computation gives

\[
\operatorname{rank}(d_1^N,d_2^N)=(49,62),
\qquad
H_*(X_x;\mathbb Z)=(\mathbb Z,0,\mathbb Z^{21}).
\tag{139.3}
\]

The declared layer does not reattach 83 cellular disks to a quotient graph.
It starts with the free **groupoid** on the 111 positive generator tokens and
uses Work 120's categorical quotient to impose

\[
p_c^L=p_c^R
\qquad(c=0,\ldots,82).
\tag{139.4}
\]

Formal inverses belong to groupoid completion.  They are not reverse native
rewrite operations.  Endpoint equality supplies no primitive relation.

The semantic layer is thinner still.  Since every object evaluates to \(x\),
its kernel-pair groupoid has one arrow for each ordered pair of objects:

\[
50^2=2500.
\tag{139.5}
\]

Taking its nerve creates formal simplices in every degree.  These are
semantic coherence data, not an enlargement of the native-cell inventory.

## 3. Exact bounded path completeness

The native graph is connected.  Contracting either of two independently
chosen maximal trees leaves 62 generators and the same 83 relators.  The
first presentation has relator-length census

\[
1^{27},\quad2^{31},\quad3^{24},\quad4^1.
\tag{139.6}
\]

Exact nonabelian Tietze reduction sends both presentations to the empty
presentation.  Hence the vertex group is trivial.  A connected groupoid with
trivial vertex group has exactly one arrow between every ordered pair, so the
declared quotient is thin on its 50 objects.

The deterministic normal object is vertex 49, the term \(x\).  All 50 stored
sections

\[
\eta_u:u\longrightarrow49
\]

have length at most three.  For every one of the 111 native edges, both
spanning-tree presentations verify the exact naturality word

\[
e;\eta_{t(e)}=\eta_{s(e)}.
\tag{139.7}
\]

The quotient-to-kernel-pair functor sends a path class from \(u\) to \(v\) to
the unique semantic arrow \((u,v)\).  Its bounded inverse is explicit:

\[
(u,v)\longmapsto[\eta_u;\eta_v^{-1}].
\tag{139.8}
\]

This proves the second arrow in (139.1) for the frozen Work-44 fixture.  It is
not promoted to a completeness theorem for unrestricted rewriting systems.

## 4. The forward path category is a sharp wrong model

The 111 rewrites form a directed acyclic graph.  Its forward path category
has only 273 reachable ordered vertex pairs, including identities.  The
semantic kernel pair has 2500.

Thus a quotient of forward paths cannot be the semantic Čech groupoid.  The
formal inversion step in Work 120 is mathematically load-bearing, and the
executable record stores it as an explicit requirement.

## 5. Symbolic normalized Čech chains

For a constant map from an \(N\)-point set, a normalized ordered
\(q\)-simplex is a tuple

\[
(v_0,\ldots,v_q),\qquad v_{i-1}\ne v_i.
\]

Consequently

\[
\operatorname{rank}C_q=N(N-1)^q,
\qquad
\operatorname{rank}d_q=(N-1)^q\quad(q>0).
\tag{139.9}
\]

For \(N=50\), Work 139 stores rather than materializes:

| degree | normalized chain rank | outgoing boundary rank |
|---:|---:|---:|
| 0 | 50 | — |
| 1 | 2,450 | 49 |
| 2 | 120,050 | 2,401 |
| 3 | 5,882,450 | 117,649 |

Prepending a selected root gives the extra-degeneracy identity

\[
\partial h+h\partial=1.
\tag{139.10}
\]

It is replayed exhaustively for every normalized simplex through degree three
on one-, two-, three-, and four-point controls.  The generic sparse augmented
identity is proved in Lean.

A necessary warning is also frozen: the 2-skeleton alone is not
contractible.  It has

\[
H_2\cong\mathbb Z^{117649}.
\]

The formal degree-three layer has boundary rank 117649 and kills exactly this
group.  Work 139 therefore stores a symbolic all-degree contraction rather
than pretending that a materialized 2-skeleton is the whole nerve.

## 6. An explicit native-to-Čech chain policy

The categorical quotient does not canonically say where an individual native
2-cell generator should go in a cellular chain complex.  Work 139 therefore
names a separate, deterministic **path-fan policy**.

For a native path with vertex sequence

\[
p=(v_0\to v_1\to\cdots\to v_r),
\]

define

\[
T(p)=\sum_{i=1}^{r-1}[v_0,v_i,v_{i+1}].
\tag{139.11}
\]

Normalized degeneracies vanish, and direct boundary calculation gives

\[
\partial T(p)
=\sum_{i=1}^r[v_{i-1},v_i]-[v_0,v_r].
\tag{139.12}
\]

Set

\[
F_0(v)=[v],\qquad
F_1(e)=[s(e),t(e)],\qquad
F_2(c)=T(p_c^L)-T(p_c^R).
\tag{139.13}
\]

Then

\[
\partial F_1=F_0d_1^N,
\qquad
\partial F_2=F_1d_2^N
\tag{139.14}
\]

for all 111 edges and all 83 cells.

The full matrix shapes, ranks, and nonzero counts are

\[
\begin{array}{c|c|c|c}
&\text{shape}&\text{rank}&\text{nonzeros}\\
\hline
F_0&50\times50&50&50\\
F_1&2450\times111&81&111\\
F_2&120050\times83&34&91.
\end{array}
\tag{139.15}
\]

Only 59 normalized 2-simplices occur in the sparse support of \(F_2\).  The
83 native cells split as

\[
33\text{ zero images},\qquad
9\text{ one-triangle images},\qquad
41\text{ two-triangle images}.
\tag{139.16}
\]

## 7. What happens to the 21 native classes

Applying (139.13) to the deterministic saturated integral basis of
\(\ker d_2^N\) produces a rank-two lattice of Čech 2-chains, with Smith
factors \((1,1)\).  In that chosen basis, 19 generators map literally to zero
and two map to nonzero six-term cycles.

The 19/2 split is basis-dependent and is not promoted as an invariant.  What
is invariant is the induced map:

\[
F_*:H_2(X_x;\mathbb Z)\longrightarrow H_2(\check C(Z_x);\mathbb Z)=0.
\tag{139.17}
\]

For every one of the 21 stored source cycles, Work 139 retains the literal
target chain and its root-coned formal 3-chain.  Direct sparse boundary
replay verifies

\[
\partial h(F_2z)=F_2z.
\tag{139.18}
\]

The nonzero rank-two chain shadow is useful: semantic completion does not
merely erase every class at the comparison map.  Some native relations among
relations remain visible until formal degree three fills them.

## 8. Endpoint cellular shadows are neither quotient

Two tempting linear constructions are retained as negative controls:

| cellular object | chain ranks | boundary ranks | homology |
|---|---:|---:|---|
| native | \((50,111,83)\) | \((49,62)\) | \((\mathbb Z,0,\mathbb Z^{21})\) |
| endpoint-project edges; retain all cells | \((50,81,83)\) | \((49,32)\) | \((\mathbb Z,0,\mathbb Z^{51})\) |
| additionally deduplicate signed cell columns | \((50,81,36)\) | \((49,32)\) | \((\mathbb Z,0,\mathbb Z^4)\) |

After endpoint projection, 33 cell columns are zero.  The 83 columns occupy
only 36 signed boundary classes, including the zero class.  These results are
valid cellular shadows, but neither is the Work-120 path-groupoid quotient.
Calling all three a "declared quotient" would destroy the theorem's type
boundary.

## 9. Formal horns remain non-native

Two controls make non-reflection literal.

First, the Čech 2-simplex

\[
(49,0,49)
\]

fills the formal inverse-bigon horn based at the normal object.  Vertex 49 has
native outdegree zero.  Neither its formal inverse arrow nor its filler is a
native rewrite cell.

Second, all three edges of the boundary

\[
11\xrightarrow{e_{27}}20
\xrightarrow{e_{46}}10,
\qquad
11\xrightarrow{e_{29}}10
\tag{139.19}
\]

are native, but no native cell has signed boundary

\[
(28,47,-30).
\tag{139.20}
\]

The Čech nerve supplies the formal simplex \((11,20,10)\) because it sees
only endpoints.  Native cell 23 instead uses \(e_{45}\), and cells 23 and 24
have distinct native boundaries even though their endpoint-projected images
coincide.  This is a compact witness of lineage loss.

## 10. Deleting one declaration

Delete native cell 6 while leaving the vertices, edges, and semantic map
unchanged.  Then

\[
\operatorname{rank}d_2:62\longrightarrow61,
\qquad
H_1:0\longrightarrow\mathbb Z,
\qquad
H_2:\mathbb Z^{21}\longrightarrow\mathbb Z^{21}.
\tag{139.21}
\]

The semantic Čech nerve is still contractible.  Therefore semantic equality
does not restore a missing declared cell.  This is the precise reason the
completion is useful as a target but unsafe as an inventory of native
evidence.

## 11. Formal generic promotions

`NativeCechSeparation.lean` proves without proof escapes:

1. the semantic-kernel functor respects every supplied typed cell;
2. it descends through Work 120's actual quotient and factors the original
   semantic functor exactly;
3. equality of all parallel quotient arrows follows only under a separately
   named generated-parallel-completeness hypothesis;
4. sparse augmented ordered Čech chains satisfy \(\partial^2=0\) and the
   prepend-root contraction;
5. every closed sparse Čech chain has an explicit formal filler; and
6. an empty typed presentation gives a countermodel in which formal semantic
   equality exists but no native cell does.

The formal file deliberately does not claim that the frozen Work-44
presentation satisfies the generic completeness hypothesis; that finite
fact remains the exact Tietze-and-section certificate above.

## 12. Independent review and release cut

The clean-room reviewer reconstructs the native matrices, both group
presentations, normalized Čech chains, path fans, integral \(H_2\) image,
formal fillers, endpoint shadows, and all three controls without importing
either Work-139 production module.  Only after sealing that evidence does it
compare the public artifacts field-for-field.

It independently recovers:

- the \(59/91/34\) path-fan support, nonzero, and rank census;
- native \(H_2\) rank 21, image/kernel ranks \(2/19\), and Smith factors
  \((1,1)\);
- every one of the 21 formal filler boundary equations;
- both endpoint-shadow homologies;
- the two maximal-tree quotient presentations; and
- the inverse-horn, missing-filler, and deleted-cell controls.

Eight independently resealed reviewer mutations and seven production
mutations are rejected.  Four further public-boundary attacks reject forged
chains, type lookalikes, and an endpoint shadow impersonating the categorical
quotient.  The focused release gate reports

```text
Summary: 64 passed, 0 failed; 19 attacks rejected
```

The frozen source commitments are

```text
apoly/semantic_cech.py
  9ff9063e6a9a1485abba4633d984d55f4c48134b32ac4c60fd988ca902eaae23
apoly/native_declared_cech.py
  a69f006c4f936679cf92110497c7d39d49104effae88a34711982ed5bc0ccacb
apoly/native_declared_cech_review.py
  c193bceeefa9c8544c6842b51ad6944f1d85f3bc9677165956d2e9b2368800b3
env-lean/EnvLean/NativeCechSeparation.lean
  b96d0878f13a55bb4880b879dc9cf502e29ecd4d87f995e4ca790d3fd3edaec8
experiments/exp154_native_declared_cech.py
  9049921f45613de208b0bf4f6a59a70e85f2f6c8907e78e516e7cad7ab06ff36
```

The canonical report digests are

```text
production
  c7c5cb141cd0680b2a9b2c9f31bdba4bfe31e4a38fc3793997678a3a08a3c015
independent review
  7e33eb9e5c0d4ebee3344d383253fade2726b46c93d4805453b8236512c957ce
```

## 13. What is promoted

Within the frozen Work-44 fixture:

1. the native, declared path-groupoid, and semantic Čech layers are connected
   by correctly typed, literal maps;
2. the declared quotient is the thin 50-object groupoid and hence isomorphic
   to the constant semantic kernel pair;
3. the path-fan policy is an integral chain map through degree two;
4. all 21 native \(H_2\) basis cycles have explicit formal degree-three
   fillers after semantic completion; and
5. native and formal higher geometry are not interchangeable.

## 14. What remains deliberately unpromoted

- No native contractibility is claimed.
- No formal inverse arrow is called a native rewrite.
- No formal horn or Čech filler is called a native cell.
- The categorical quotient is not called a cellular boundary quotient.
- The path-fan extension is a stated policy, not canonical quotient data.
- No unrestricted rewriting system is claimed path-complete.
- No finite complete EML Reidemeister theory is claimed.
- No Work-44, Work-132, or \(P_4\) carrier equivalence is claimed.
- No relative filler theorem is claimed here; that is Work 140's question.

## 15. Consequence for the unified direction

Work 139 identifies a reusable three-level pattern:

\[
\boxed{
\text{native proof geometry}
\longrightarrow
\text{generated 1-type}
\longrightarrow
\text{semantic completion}.
}
\tag{139.22}
\]

The first level remembers which operations and interactions actually exist.
The second remembers exactly the path equalities generated by declared cells.
The third supplies canonical formal coherence from semantic equality.

This clarifies the role of a global theory.  A semantic completion is not the
final ontology; it is a comparison object.  The mathematically interesting
residue is often the relative information lost between levels—in this case,
21 native identities-among-relations, a rank-two chain shadow under one
explicit map, and a precise family of formal fillers.  Work 140 can now ask
for that relative residue without confusing it with an inclusion of cell
complexes.
