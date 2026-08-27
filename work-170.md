# Work 170 — tokenized Boolean cells and monotone routes

Status: complete.

Date: 2026-08-27.

Second work of the Witnessed Route / Cell Geometry campaign.

## 1. Outcome

Work 170 constructs the campaign's generic route core and realizes it in both
primary sectors.  A complete Boolean cell retains:

```text
one root-cell occurrence token
q root-axis occurrence tokens
2^q corner occurrence tokens
q! maximal monotone route occurrence tokens.
```

The construction does not identify tokens when displayed states coincide.
It does not yet add comparison cells between routes or turn the route
collection into a chain complex.

The executable census is:

| carrier | cells | corner occurrences | route occurrences |
|---|---:|---:|---:|
| generic \(Q_0\) through \(Q_4\) | 5 | 31 | 34 |
| Work-159 factor \(Q_4\) | 1 | 16 | 24 |
| occurrence \(P_1\) through \(P_4\) | 113 | 371 | 229 |

Across the generic laws and both concrete sectors, 3,503 route-section,
endpoint, face, symmetry, correction, and release checks pass with no
failure.

## 2. The generic core

Let \(A(c)=\{a_0,\ldots,a_{q-1}\}\) be the occurrence-rich axis set of a
complete Boolean cell.  Its corner occurrence indexed by \(I\subseteq A(c)\)
is retained as

\[
(c,I,\chi_c(I)),
\tag{170.1}
\]

not merely as the displayed value \(\chi_c(I)\).  A permutation \(\pi\in S_q\)
defines the route occurrence

\[
r(c,\pi)=
\left(
c;
\varnothing,
\{a_{\pi(1)}\},
\ldots,
A(c)
\right).
\tag{170.2}
\]

Reading the crossed axis token at each step recovers \(\pi\).  Therefore the
map from permutations to maximal monotone routes has a literal inverse:

\[
S_q \simeq \operatorname{Route}(c),
\qquad
|\operatorname{Route}(c)|=q!.
\tag{170.3}
\]

The same record verifies:

- every route begins at the declared base corner and ends at the full corner;
- fixing an axis to zero or one selects exactly the corresponding
  \((q-1)\)-face corner occurrences;
- reordering the local axis presentation transports routes bijectively while
  preserving their root-axis order and corner tokens; and
- all root corner occurrences survive face restriction without being
  regenerated from their displayed labels.

These are laws of a supplied complete Boolean corner table.  They do not turn
an arbitrary topological cell or a merely named operation family into a cube.

## 3. A literal factor-normalization \(Q_4\)

Work 159 gives the coordinate

\[
R_{\mathrm{fresh}}\simeq S_{\mathrm{named}}\times\mathbb F_3,
\qquad
(q,\delta)(r)=
((x_L,y,z,\mathrm{out}-\delta z),x_R-x_L).
\tag{170.4}
\]

Work 170 chooses a guarded `Map_4` seed with defects `(1,2,1,2)`.  Axis \(i\)
replaces only the \(i\)-th defect by zero using the actual Work-159 inverse:

\[
N_i((s_j,\delta_j)_j)
=
((s_j,\delta'_j)_j),
\qquad
\delta'_j=
\begin{cases}
0,&j=i,\\
\delta_j,&j\ne i.
\end{cases}
\tag{170.5}
\]

Every one of the 32 directed correction edges changes exactly its named
coordinate, lands at defect zero there, and preserves all four released
named traces.  The 16 subset states are distinct; the 24 route paths are
distinct; all routes have one fully corrected endpoint and one released
trace.  The full endpoint passes the four zero-section checks.

This is the factor carrier that Work 169 left unbuilt.  It is made from
Work-159 records.  Work 144's separate source-lifted \(Q_4\) remains an
adjacent calibration and is not reused as this carrier.

## 4. Every occurrence cell through \(P_4\)

For each Work-138 occurrence cell

\[
(s;h_0\wedge\cdots\wedge h_{q-1}),
\tag{170.6}
\]

the released Boolean outcome table supplies the corners, while the ordered
proposal occurrences supply the route axes.  The exact census is:

| complex | chain ranks | source cells | corner occurrences | route occurrences |
|---|---|---:|---:|---:|
| \(P_1\) | `(1)` | 1 | 1 | 1 |
| \(P_2\) | `(2,1)` | 3 | 4 | 3 |
| \(P_3\) | `(5,6,3)` | 14 | 29 | 17 |
| \(P_4\) | `(15,31,33,16)` | 95 | 337 | 208 |

For each source cell the counts are computed degreewise as

\[
\sum_q \operatorname{rank}(C_q)2^q
\quad\text{and}\quad
\sum_q \operatorname{rank}(C_q)q!.
\tag{170.7}
\]

All 229 route-section and endpoint checks pass.  More significantly, 748
corner comparisons show that fixing a proposal to `skip` or `execute`
agrees with the actual Work-138 native face after its proposal transport and
canonical reordering.  Thus the route construction is not only a count on
abstract cubes: it respects the existing occurrence faces through \(m=4\).

Orientation coefficients and the global chain boundary are intentionally
deferred to the staircase construction.

## 5. Why tokens are structural

A two-axis control projects every corner to its cardinality:

```text
corner occurrences       4
displayed states          3
route occurrences         2
route tokens              2
displayed route paths      1
```

Both routes display `(0,1,2)`, yet their crossed axis occurrences are
opposite.  Quotienting by the displayed path would destroy the inverse in
(170.3).  This cheap control makes the campaign's token rule operational
rather than stylistic.

## 6. Formal core

[RouteCellCore.lean](env-lean/EnvLean/RouteCellCore.lean) proves without proof
escapes:

- \(2^q\) corners and \(q!\) permutations;
- empty, full, and monotone route prefixes;
- executed/skipped face membership and preservation away from the fixed
  axis;
- cardinality preservation under axis relabelling;
- injectivity of route tokens that retain their order;
- preservation of pointwise release by coordinate correction; and
- idempotence and pairwise commutation of coordinate corrections.

The formal statements quantify over the finite axis type or arbitrary index,
base, and defect types.  They do not mention either concrete sector.

## 7. Independent reconstruction

The clean reviewer enumerates subsets and permutations, reconstructs the
factor states directly from Work 159, and independently checks all occurrence
endpoints and 748 native face corners without importing Work-170 production.
It then compares twenty typed public projections and replays all production
attacks.

```text
clean     c99000fb90f7e5b970f49e9b4a8c5e08a674922c5fad9c46c5aa1d7c85c11026
public    a35fc419e458a897dddc8000ceb68f29de46a6c0e183da08beaae19a0ebd24db
combined  d20baa3ccaef95ba4e52187e04a16823e0d09f99af66c6d1b7257bd1003ebccc
```

Frozen sources:

```text
production  8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e
review      44b7addf376726c3fd8509bf7735e3b26b401f0354087121ad295a2d80d4227c
Lean        2fc5ccb61d332de9cc5693de4c823ec90ee4c430085196ac7aacc93a4a99e11c
gate        2d2862061a4d8c4bc4c8e1e41c27525f935a69980b574ca10ce009a2cce37c26
```

The production identifier and digest are:

```text
Coh_poly/work170-route-cell-core/v1
1f5ece8a4a8a52166e08890b00bcbd7891bd330a64a9fc128ff39e6ef9ed5d83
```

The release gate passes:

```text
RESULT: 102 passed, 0 failed; 20 attacks rejected
```

No predecessor experiment is replayed.

## 8. Retained boundary

Work 170 does not claim:

- (2^q) or (q!) data for non-Boolean cells;
- that named operations form a cell without a complete corner table;
- that \(q!\) tokenized routes give \(q!\) distinct displayed paths;
- a permutohedral comparison cell merely from axis reordering;
- witnessed swap squares merely from endpoint commutation;
- a semi-simplicial, cellular, or Čech route complex;
- a staircase chain or signed boundary identity;
- identification of the factor carrier with Work 144's calibration;
- factorial materialization for symbolic `Map_N`;
- adapter naturality, topology transfer, or preservation of \(P_4\) torsion;
- route metrics, curvature, or Hodge statements; or
- a global path fibration or route-cell ontology.

## 9. Next construction

Work 171 now has concrete route fibers to compare.  It must add adjacent-swap
edges only where an actual square face witnesses the exchange, assemble the
resulting permutohedral geometry through (q=4), and keep pairwise-squares /
missing-cube controls visible.  Endpoint equality alone is not a witness.
