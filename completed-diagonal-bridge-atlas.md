# Completed Diagonal Bridge Atlas

Status: Work 442 publication companion. Date: 2026-08-30.

## Carrier atlas

```text
End(K) Hochschild/negative cyclic                         [open source]
              |
              | dg cyclic Morita/evaluation bimodule missing
              v
MF diagonal --Hodge^-1--> curved diagonal Koszul
                              |
                              | I-hat, bar-length completed
                              v
                    completed two-sided curved bars
                              |
                              | diagonal trace
                              v
twisted forms --J_!--> completed Hochschild bars --factorial HKR P--> twisted forms
                 P J_! = identity
```

The bottom row is split.  It is not yet an SDR because no contraction of
`ker(P)` is known.

## Typed object registry

| Object | Carrier | Differential/curvature | Completion | Semantic port |
|---|---|---|---|---|
| MF diagonal | rank-four exterior module over `A^e` | square `f_L-f_R` | finite | identity kernel |
| diagonal Koszul | exterior rank four over `A^e` | contraction plus divided wedge | finite | Hodge-equivalent MF diagonal |
| two-sided bars | normalized `A^e` bars | `b+beta_f` | product by bar length | diagonal resolution |
| Hochschild bars | normalized cyclic bars | `b+beta_f+uB` | bar-length product and `u`-adic | completed cyclic carrier |
| twisted forms | `Omega_A[[u]]` | `df wedge+u d` | `u`-adic | analytic/Jacobian fold |
| E6 summand | six completed top cycles | zero on classes | inherited product | `H_E6` |
| HKR kernel | complement of split image | inherited | completed | representation history/gauge sector |

## Map registry

| Map | Source → target | Literal status | Key equation | Nonclaim |
|---|---|---|---|---|
| Hodge | diagonal Koszul → MF diagonal | exact `4x4` conjugacy | `S D_K S^-1=D_MF` | not Morita |
| completed comparison | curved Koszul → two-sided bars | all-order | `I_n=-hR_n` | generally not direct-sum valued |
| trace | two-sided → Hochschild | exact | intertwines `b,beta` | not a categorical trace comparison |
| ordered projection | bars → forms | strict chart | divided differences | coordinate-order dependent |
| factorial HKR `P` | completed bars → twisted forms | strict continuous | `P(b+beta+uB)=(df∧+ud)P` | kernel not contracted |
| ordered section `J` | forms → completed bars | all-order | chain map | `P J=F`, not identity |
| corrected section `J_!` | forms → completed bars | all-order | `J_!=J F^-1` | not canonical under coordinate order |
| augmentation `q` | completed top prefix → `H_E6` | rank six | `q s=I` | radical upstairs is large |

## Completion registry

| Completion | Carrier | Evidence | What it does not imply |
|---|---|---|---|
| word | `prod_n` of perturbation histories | `2^n` finite schemas | convergence after evaluation |
| bar length | `prod_r C_r` | finite-band differential | ordinary direct-sum membership |
| `u`-adic | `[[u]]` | coefficientwise mixed equation | analytic convergence in `u` |
| curvature `t` | `[[t]]` | order-raising recursion | legal `t=1` automatically |
| `t=1` | bar-length product | local finiteness per coordinate | categorical sourcing |

## Perturbation-cell atlas

```text
depth 0:       empty
depth 1:       f       u
depth 2:      ff      fu      uf      uu
depth n:             2^n virtual histories
```

At depth two:

| History sector | Separate equations | Summed equation | Geometric meaning |
|---|---:|---:|---|
| `ff` | 4/4 close | close | pure curvature filler |
| `uu` | 4/4 close | close | pure Connes filler |
| `fu` | 1/4 close | — | incomplete mixed route |
| `uf` | 1/4 close | — | incomplete mixed route |
| `fu+uf` | — | 4/4 close | intrinsic coupled 2-cell |

The filler is `I_fu+I_uf`.  Depth three and above remain virtual; their
closure is supplied by the bar-degree theorem, not by materialization.

## Analytic-gauge atlas

```text
F_x = id-(u/2)partial_x partial_y(-)dxdy,
F_y = id+(u/2)partial_x partial_y(-)dxdy,
F_y = F_x^-1,
N^2=0.
```

| Feature | Count/result |
|---|---:|
| strict factorial-HKR chain samples | 363 |
| monomial/form gauge samples | 64 |
| nonzero first-Connes shadows | 9 |
| nonzero curvature shadows | 0 |
| depth `>=2` shadows | 0 by degree |
| inverse-composition failures | 0 |
| corrected order-change difference at weight two | 26 bar terms |
| HKR image of that difference | 0 |

## Pairing atlas

| Carrier | Ambient coordinates | Pairing rank | Radical | Status |
|---|---:|---:|---:|---|
| depth-two completed E6 prefix | 1782 | 6 | 1776 | exact pullback along `q` |
| six completed cycles | 6 | 6 | 0 | Grothendieck residue |
| raw End(K) trace image | 4 | 2 | 2 | not a categorical pairing |
| unary socle trace | 1 | 0 | 1 | isotropic |
| full diagonal Jacobi port | 6 | 6 | 0 | source port, not Morita image |

The radical raw modes are `y^2,xy^2`; their absent residue duals are `x,1`.

## Transport atlas

```text
nabla_factorial = F nabla_ordered F^-1
                 = nabla_ordered+A_lambda,

A_lambda=(u/12)
 (4y partial_x^2-lambda(y partial_y^2+partial_y))(-)dxdy.
```

`A_lambda` is nonzero off top degree and zero on all six semantic modes.

| Transport | Full analytic chart | Completed rank-six image | Whole completed bars |
|---|---|---|---|
| Moser | strict upstairs | inherited | strict family differential, section naturality not globalized |
| Gauss–Manin | Cartan-homotopic | inherited | no global categorical source |
| Coxeter | spectral chart | order twelve | no slotwise action constructed |
| polarization | spectral polynomial | commutes with Coxeter | only pulled back through split image |

## Falsifier atlas

| Mutation | Survives | Changes | Frozen conclusion |
|---|---|---|---|
| reverse coordinate order | split factorial projection | sign of gauge and completed representative | invariance without canonicity |
| `E6 -> A2` | all-order degree mechanism and universal gauge | Milnor rank `6 -> 2`, residue determinant | not E6-specific |
| unscaled HKR | chain carrier | top normalization | pairing incorrectly scales by four |
| bare global projection triangle | — | fails already on `xy` | triangle only on split image |
| raw categorical rank four | partial mode reach | pairing rank drops to two | dg cyclic source still required |

## Side-port atlas

| Port | Typed input | Typed output | Earned relation | Retained boundary |
|---|---|---|---|---|
| ETP gauge proof | `End(Omega[[u]])` | same | `F_yF_x=id` from `N^2=0` | external proof, not internal filler |
| ETP mixed proof | completed comparison maps | same | certified mixed-square boundary | does not replace `I_fu+I_uf` |
| EML presentation jet | guarded safe-real germ | coordinate tangent | `V_0=-W_0` | no complex branch lift |
| EML transport jet | coordinate tangent | factorial connection chart | correction `-A_0` | no EML-to-bar chain map |

## Object-per-dimension registry

| Coherence degree | Completed-bridge object | Necessity witness |
|---:|---|---|
| 0 | representations/classes | endpoints of the comparison |
| 1 | chain maps and colored histories | local differential equations |
| 2 | mixed square filler | six separate-route nonclosures |
| 3 | gauge/perturbation prism | strict commutation of gauge with both source colors |
| higher | virtual word schema | all-order recursion without materialization |

## Open-facet registry

| Frontier | Required witness | Why current evidence is insufficient |
|---|---|---|
| completed HKR kernel | continuous contraction or surviving homology class | split epimorphism is not quasi-isomorphism |
| categorical Morita source | dg cyclic evaluation bimodule/map | diagonal identity kernel is not `HH(End(K))` by declaration |
| categorical pairing | trace-compatible pairing comparison | raw rank-four restriction is degenerate |
| whole-carrier symmetry | slotwise family/Coxeter action | current action is transported on split image |
| coordinate-gauge homotopy | filler for 26-term difference | HKR-vanishing does not imply nullhomotopy |
| complex EML | `LogLift`/cover and branch coherence | safe-real jet has no monodromy |
| rapid decay | global thimble comparison | all current constructions are local/algebraic |

> **Freeze evidence, not ontology.**

