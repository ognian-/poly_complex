# Smooth weighted chart observer atlas

Status: Theory 52 operational map. Date: 2026-09-02.

This atlas selects the correct observer, coefficient object, adapter, and
residual. Rows are related by typed maps; they are not asserted to be
isomorphic.

> **Freeze evidence, not ontology.**

## Core observer packet

For a chart region `K`, retain only the components that are defined and
needed, but type each one explicitly:

\[
\mathcal O(K)=
(Z,\mathcal P,\mathcal F,j^1,j^2,g,\nabla,
I_{\rm rank},H_*,\rho,\operatorname{Res}).
\]

| component | meaning | minimum gate | typical residual |
|---|---|---|---|
| `Z` | value or typed relation | semantic domain | presentation fiber |
| `P` | generated smooth plots | declared generators and closure | unobserved plots |
| `F` | local plot/sheaf sections | restriction and gluing | Čech/branch obstruction |
| `j¹` | differential/Jacobian data | tangent model | value and higher jets |
| `j²` | intrinsic second jet | two-jet equivalence | higher jets |
| `g` | metric | nondegenerate bilinear form | metric choice |
| `∇` | connection | compatible transport rule | connection choice/curvature |
| `I_rank` | determinant section or maximal-minor ideal | finite rank and correct dimension | generators/codimension |
| `H_*` | topological/homological shadow | declared topology/chain model | smooth realization |
| `ρ` | path-groupoid representation | typed invertible transports | conjugacy/local-system data |
| `Res` | named information lost by an adapter | reconstruction or sufficiency statement | further unresolved fiber |

## Differential decision table

| requested object | input needed | correct construction | reject |
|---|---|---|---|
| differential | first jet | cotangent/linear map `dF` | calling it a gradient |
| gradient | differential plus metric | `g⁻¹dF` | raw vector pushforward under non-isometry |
| second jet | twice differentiable plot/germ | value, first, and second coefficients | dropping product cross terms |
| Hessian | second jet plus connection, or critical point | covariant second derivative | raw coordinate Hessian as natural |
| composite Hessian | jets of both maps | `JᵀH J + Σ(dg)H_f` | tensor term alone for nonlinear `f` |
| Jacobian determinant | equal finite dimensions | determinant-line section | determinant for rectangular map |
| rank-drop locus | arbitrary finite ranks | maximal-minor ideal | “every rank drop is a divisor” |
| ramification divisor | determinant/minor data | nonzero regular codimension-one section/ideal | unit or identically zero section |

## Fold decision table

Given `q:X→Y` and observer `F:X→Z`:

| evidence | permitted conclusion | retained datum |
|---|---|---|
| `F` constant on `X×_Y X` | global descent | optional graph/provenance |
| `F=g∘q` | descent and tangent-kernel annihilation | factor `g` |
| `ker J_q⊂ker J_F` at one point | necessary infinitesimal compatibility | no global descent conclusion |
| quotient plot locally lifts | admitted generated quotient plot | lift choice/kernel directions |
| linear surjection plus source metric | induced `Q=(qG⁻¹qᵀ)⁻¹` | vertical metric energy |
| nonlinear fold | full second-chain rule | `Σ(dg)H_q` correction |
| collapsed ambiguity cycle | endpoint quotient only | holonomy conjugacy class unless flat |
| algebraic finite cover | branched quotient | sheet local system plus ramification data |

## Weighted inside/outside

| task | operation | exact law | scope warning |
|---|---|---|---|
| evaluate weighted ambiguity | inside sum/product recursion | equals brute derivation sum | finite chart |
| differentiate weight family | jet semiring | sum and full product rules | preserve cross terms |
| local sensitivity | outside propagation | adjoint of inside composition | dual is not generally inverse |
| positive log partition | normalize positive weights | expected score plus covariance | signed weights are not probabilities |
| Catalan parameter step | convolve by `C` | `L_C A_x=A_{x+1}` | formal series/coefficient truncation |
| higher parameter jets | commute `D_x` with `L_C` | all iterates once base identity holds | requires parameter-independent `C` |
| rebracket two steps | associahedral transport | `(A*C)*C=A*(C*C)` | semantic flatness, not isometry |
| metric loss | outside dual | exact first/second variation | carries `LᵀGL-G` residual |

## Plot, sheaf, and topology comparison

| arrow | preserves | may forget | do not infer |
|---|---|---|---|
| generated plots → D-topology | plotwise continuity shadow | derivatives and parameterization | canonical full diffeology |
| topological sheaf → plot sheaf | restricted local values | smooth jet enrichment | equivalence of sites |
| plot sheaf → D-shadow sheaf | compatible value shadow | distinct jet fibers | same sheaf from same values |
| specialization order → nerve | finite topological incidence | smooth charts | manifold structure |
| nerve → homology | cycle count/classes | connection values | holonomy from `H₁` alone |

## Transport coefficient selector

The common interface is a representation `ρ:Π₁(B)→C`. Choose `C` from the
semantic question.

| phenomenon | coefficient object/category | loop residual | identity test |
|---|---|---|---|
| Catalan parameter shift | `GL_N(Q)` on truncated coefficients/jets | linear transport | matrix identity |
| smooth observer connection | `GL(V)` | conjugacy class of holonomy | identity automorphism |
| metric connection | isometries or `GL(V)` plus Gram packet | metric defect | `TᵀG_vT=G_u` |
| root branches | permutation group `S_d` | sheet permutation | identity permutation |
| logarithm branch | additive `Z` local system | winding integer | zero integer |
| discriminant section | additive divisor/winding group | vanishing order | zero order on a loop/domain |
| ETP proof transport | path/polygraphic category | proof boundary | identity 2-boundary |
| Work2 topological carrier | fundamental path groupoid | homotopy class | null-homotopic declared relator |

Do not replace the selected coefficient object by a scalar “holonomy.”
Integral logarithmic residue exponentiates to identity, and permutation cycle
defect is neither additive nor complete.

## Relative-dimension rule

| relative rank | transport interpretation | existing compatible structure |
|---:|---|---|
| 0 | fiber, local semantic object, branch sheet | poly/EML/factorization object |
| 1 | path, adapter, parallel transport | fold arrow, Work2 edge, ETP derivation |
| 2 | path relation, flatness witness, curvature residual | associahedral square/pentagon, ETP relation cell |
| `(p,q)` | attachment rank plus internal algebraic degree | relative/Koszul double complex |

The transport grading supplements the `(p,q)` bigrading. It does not assign a
single universal operation to each absolute dimension.

## Forgetful collision checklist

Before equating two observer packets, test whether the proposed equality sees:

1. derivatives beyond a common value;
2. plot jets beyond a common D-topological shadow;
3. the metric used to sharpen a covector;
4. the connection used to form a Hessian;
5. loop transport beyond common endpoints;
6. algebraic ideal/codimension beyond a real zero set; and
7. a representation on `H₁` beyond the rank of `H₁`.

Any positive answer requires a residual or a stronger key.

## Lineage routing

| lineage | new Theory 52 strength | principal open edge |
|---|---|---|
| poly | coefficient-polynomial jets and exact weighted identities | analytic parameter singularities |
| ETP | representation-relative filling | enriched 2-functor/global coherence |
| EML | additive log winding and permutation branch systems | global analytic sheaf semantics |
| fold | holonomy-bearing relative quotient | nonlinear covariant residuals |
| factorization | maximal-minor/discriminant observer | normalization and nearby-cycle bridge |
| object-per-dimension | objects/transports/relations at relative ranks 0–2 | differential forms and integration on general diagrams |
| Work2 topology | path groupoid and `H₁` probe index | stratified/global realization |
| metric | gradient/Hessian/connection/holonomy branch | Hodge and curvature functoriality |
| associahedron | flat Catalan jet transport on square/pentagon links | global higher cells |
| positive/amplituhedron | determinant-line and transport tools available | genuine residue correspondence |
| compiler/search | enriched candidate visibility | real corpus and cost experiments |

## Discovery protocol

1. Build source-blind typed feature packets.
2. Apply the homological gate only to locate independent cycle probes.
3. Rank with residual channels and explicit failed-gate penalties.
4. Promote nothing from ranking.
5. Reconstruct source mathematics with a separate implementation.
6. Search for the correct coefficient category and nearby lossy projections.
7. Attack the candidate with branch, metric, Hessian, divisor, and endpoint
   controls.
8. Formalize the generic algebraic spine when it survives.
9. Publish the exact scope and retain the failed neighbors as reopenings.

## Evidence map

| scope | Works | decisive artifact |
|---|---:|---|
| charter | 758 | `smooth-weighted-relation-chart.md` |
| weighted Catalan jets | 759–761 | exact rational and coefficient-polynomial identities |
| plots/sheaves/topology | 762–764 | finite generated diffeology and D-shadow homology |
| folds/metrics/Hessians | 765–767 | descent controls and covariant residuals |
| ramification/holonomy | 768–769 | determinant/minor and gauge-conjugacy panels |
| observer integration/search | 770–772 | residual lattice and typed path-groupoid reconstruction |
| independent/formal gates | 773–774 | standard-library clean room and 23 Lean theorems |

Theory 52 has 291 passing checks before publication. Quantitative claims
remain bounded to the frozen fixtures.
