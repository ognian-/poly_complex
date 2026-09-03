# Braided associahedral descent atlas

Status: operational selector for Theory 62. Date: 2026-09-03.

Use this atlas when a computation has parenthesized presentations, braids,
metric data, or completed descent.  It selects the smallest justified chart
and the residual that must survive.  It never creates an arrow from equality
of observed values.

> **Freeze evidence, not ontology.**

## 1. Carrier selector

| supplied data | admitted carrier | required witness | forbidden shortcut |
|---|---|---|---|
| binary parenthesizations | tree rotation graph | explicit rotation | Catalan count determines incidence |
| polygon triangulations | flip graph/associahedron | explicit diagonal flip | equal count identifies carriers |
| both | common associahedral carrier | tree-to-triangulation incidence isomorphism | cardinality-only merge |
| colored crossings | fixed-arity parenthesized braid chart | Artin or equally faithful arrow | endpoint permutation is the braid |
| only common scalar | witness fibre over the value | no arrow yet | scalar equality creates comparison |

For the common finite carrier use

\[
\operatorname{Tree}_n\simeq\operatorname{Tri}_{n+1},
\qquad
\text{rotation}\leftrightarrow\text{flip},
\]

only in the reconstructed arities `n=4,5,6`, unless a general proof is
supplied.

## 2. Coherence selector

| boundary | cell requested | local test | does not imply |
|---|---|---|---|
| two independent reassociations | square | commute around four edges | pentagon |
| associator iteration | pentagon | five-edge boundary | hexagon |
| three crossings | Yang--Baxter cell | `sigma1 sigma2 sigma1 = sigma2 sigma1 sigma2` | block compatibility |
| crossing past a tensor block | left/right hexagon | additivity in each grade | arbitrary scalar crossing |
| coherence among these fillers | relative degree-three cell | complete typed shell | filler from a formal horn |

For scalar phases on `Z_N`, a bicharacter is sufficient for both hexagons.
Yang--Baxter alone is not: scalar commutativity can make it vacuous.

## 3. Braid observer selector

| observer | sees | can forget |
|---|---|---|
| scalar value | evaluated output | every non-scalar arrow feature |
| endpoint permutation | strand endpoints | pure braids |
| writhe | signed crossing total | zero-writhe commutators |
| branch/graded phase | selected coefficient quotient | kernel of the grade map |
| crossing signature | chosen local crossing counts | higher relations |
| Artin free-group action | exact tested braid | no claim beyond the fixed arity/representation |

If two diagrams agree under a coarse observer, retain the observer kernel
pair.  Do not replace it by equality.

## 4. Chain branch selector

| branch | coefficient law | differential law | required control |
|---|---|---|---|
| ordinary | Koszul sign | `d^2=0` | odd-characteristic sign test |
| braided `N`-complex | primitive phase and q-binomial cancellation | `d^N=0` | local `d^N=0` plus braided tensor law |
| phase local system | holonomy representation | twisted cochain complex | exact holonomy, not energy alone |

Never infer `d^N=0` from `q^N=1`.  Never identify an ordinary chain complex
with an `N`-complex merely because one is a specialization of its
coefficients.

## 5. Metric selector

For a positive finite feature family `g_T` with weights `a_T`, use

\[
F(\theta)=\log\sum_Ta_Te^{\langle\theta,g_T\rangle},
\quad
\nabla F=\mathbb E[g_T],
\quad
\nabla^2F=\operatorname{Cov}(g_T).
\]

| operation | data to transport | residual if omitted |
|---|---|---|
| relabel triangulations | features and weights | false isometry |
| fold all presentations to one value | covariance/Gram packet | metric rank loss |
| product of independent charts | both blocks | lost block and rank |
| braid HN factors | ordered slopes and equal-slope blocks | illegal order despite equal energy |
| quotient phase | exact holonomy | opposite phases with equal energy |

Positive semidefinite covariance certifies the finite metric chart.  It does
not certify amplituhedron positivity, source curvature, or categorical
Kähler identities.

## 6. Catalan coefficient selector

| level | object | justified map | retained boundary |
|---|---|---|---|
| finite polynomial | `Z[z]/z^(n+1)` | lower-triangular Catalan unit | coefficient tail |
| inverse tower | compatible truncations | continuous Catalan unit | `lim^i` receipt |
| completed abelian object | `product Z z^k` | coefficientwise continuous map | coefficient species |
| split cover | labelled identity restrictions | explicit Cech contraction | source category-valued descent |
| nonsplit quadratic cover | semilinear `C2` action groupoid | invariants/Reynolds projection | torsor class and group cohomology |

Keep finite free, adically complete, solid, and profinite-measure objects as
different types.

## 7. Nonsplit descent selector

For the declared quadratic `C2` torsor:

1. verify the nontrivial field-extension class;
2. identify `Y^[n]` with `Y x C2^n`;
3. supply the semilinear action and its cocycle;
4. prove Catalan equivariance;
5. recover invariants;
6. use `(1+sigma)/2` only where two is invertible; and
7. cite category-valued `v`-descent separately.

| evidence present | earned conclusion |
|---|---|
| tuple counts only | formal Cech incidence |
| action and cocycle | actual action groupoid |
| invariant projector | finite descent of the coefficient model |
| source theorem hypotheses | completed-solid category descent |
| global section | split extra degeneracy; absent in the nonsplit case |

## 8. Inverse-limit selector

Authorize Cech/`Rlim` interchange only with a receipt containing all three:

\[
(\text{surjective bonding},\quad \lim{}^1=0,\quad
\text{uniform compatible contraction}).
\]

| missing gate | control |
|---|---|
| surjectivity/`lim^1` | finite-support tail tower |
| uniform contraction | characteristic-two sign action |
| cochain naturality | operator need not descend through totalization |

Levelwise exactness is not a receipt.

## 9. p-adic and tilting selector

For `A_x(n)=binom(2n+x,n)`, transport continuity with the guarded bound

\[
v_p(A_y(n)-A_x(n))\ge v_p(y-x)-v_p(n!).
\]

Do not use one-Lipschitz continuity without the factorial correction.  Across
a tilt, separate:

- multiplicative/valuation/topological data, which the sourced tilting
  interface controls; and
- additive Catalan convolution, which requires Witt or prismatic
  reconstruction.

The Teichmüller lift modulo nine is the cheap falsifier for accidental
additive transport.

## 10. Object-per-dimension selector

The present chart uses two independent degrees.

| relative attachment degree | role |
|---:|---|
| 0 | presentation, coefficient, or local value |
| 1 | rotation, flip, braid, transport, or descent arrow |
| 2 | square, pentagon, Yang--Baxter, hexagon, or curvature/holonomy residual |
| 3 | coherence among fillers or the associahedral bulk class |
| pro-index | truncation/completion direction |
| `N`-degree | amplitude differential direction |

Do not collapse relative attachment degree, chain degree, pro-index, and
`N`-degree to one integer.

## 11. Reflection selector

The newly admitted grammar production is:

\[
\texttt{TreeParenthesization}
\xleftrightarrow[\text{flip}]{\text{rotation}}
\texttt{PolygonTriangulation},
\]

with explicit incidence proof and finite arity guard.

Reflection may now search across the attached observers:

- Catalan value and coefficient tower;
- square/pentagon coherence;
- exact braid and graded phase;
- GKZ feature, moment, and covariance;
- HN order strata; and
- completed action-groupoid descent.

It may rank cardinality matches, residual ranks, observer collisions,
coefficient changes, and derived-limit gates.  It must retain all derivations
and send every candidate to an external semantic reconstruction.

## 12. Source-authority selector

| claim | authority |
|---|---|
| finite incidence, braid, matrix, covariance, tower, and `C2` identities | locally proved |
| general stable/braided/`N`-complex interpretation | standard theorem under stated hypotheses |
| perfectoid and completed-solid `v`-descent | sourced theorem |
| categorical Kähler conjecture or question | open |
| additive transport across tilting | open adapter |

The campaign earned six independent success layers and did not earn the
seventh Kähler-source layer.

## 13. Frontier matrix

| under-connected pair | next decisive object | cheap falsifier |
|---|---|---|
| Work2/ETP × associahedral braid | weak semantic Segal functor | equal shell without parent or filler |
| metric × semantic residual | covariance/Gram-valued cofiber | scalar fold with rank-three loss |
| factorization × descent | factorwise equivariant map | equal total rank with shuffled factors |
| factorization × geometry | intrinsic ramification divisor | stabilizer jump without geometric Cartier data |
| p-adic Catalan × tilting | Witt/prismatic additive adapter | Teichmüller defect six |
| `N`-complex × Cech totalization | typed multicomplex comparison | root-of-unity-only nilpotence |
| nonsplit descent × higher groups | nonabelian action-groupoid tower | loss of averaging contraction |
| Kähler interfaces × completion | native harmonic norm/path or nested-ball replacement | bounded toric metric alone |

See [theory-62.md](theory-62.md) for the theorem and [work-955.md](work-955.md)
for its verification surface.
