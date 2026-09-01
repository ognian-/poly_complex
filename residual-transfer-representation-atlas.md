# Residual-transfer representation atlas

Status: companion map to Theory 46. Date: 2026-09-01.

## 1. Core theorem

For finite $H$-sets $X,Y$ over a commutative ring $R$,

\[
\boxed{
\operatorname{Hom}_H(R[X],R[Y])
\cong R^{H\backslash(Y\times X)}.}
\]

| source geometry | kernel coordinate | composition | retained boundary |
|---|---|---|---|
| finite $H$-sets | diagonal orbitals in $Y\times X$ | orbital convolution | linear, finite, declared action |
| regular $H$-set | relative group element | group convolution | no preferred kernel |
| unbased $H$-torsor | commuting torsor automorphism | intrinsic group algebra | basepoint labels conjugate |
| affine $Q\rtimes U$ torsor | $U$-orbit of a difference | invariant convolution $R[Q]^U$ | actual topological action unknown |
| root deck torsor | winding/deck difference | cyclic convolution | away from branch locus |

The point quotient $H\backslash X$ and orbital quotient
$H\backslash(X\times X)$ are different observers. Transitivity collapses the
first to rank one but need not collapse the second.

## 2. Correspondence presentation

\[
\frac{\{H\text{-equivariant weighted spans }X\leftarrow S\to Y\}}
{\text{equal total weight over each }(y,x)}
\simeq
\operatorname{Hom}_H(R[X],R[Y]).
\]

| operation | complex-side construction | operator-side image |
|---|---|---|
| identity | diagonal span | identity matrix |
| composition | fibre product, multiply weights | matrix/orbital composition |
| fold | finite pushforward | sum over a fibre |
| base change | cartesian pull-push square | Beck–Chevalley identity |
| close path | diagonal pullback then fold | trace of a transfer power |

Linearization is full and compositional, but not faithful. Parallel witnesses,
their placement, and cancellation history are provenance lost by the operator.

## 3. Universality ladder

| rung | exact result | additional datum needed for next rung |
|---|---|---|
| typed | action, coefficient ring, observable category | none inferred from cardinality |
| representation | orbital kernels classify equivariant maps | spectral coordinates optional |
| spectral | abelian characters / nonabelian matrix blocks | perfect pairing for internal self-duality |
| correspondence | weighted-span quotient presents maps | higher target to retain provenance |
| groupoid | convolution blocks survive up to Morita class | presentation if literal coordinates matter |
| profinite | compatible finite kernels act on cylinder observables | topology/norm/positivity for analysis |
| derived | orbital end dg algebra; $H^0$ modulo homotopy | coefficient and duality data remain typed |
| lineage | source-selected actions, phases, measures, dynamics | an external proof for each adapter |

## 4. Spectral atlas

| regime | complete coordinates | incomplete shortcut |
|---|---|---|
| finite abelian regular | one multiplier per character of $\widehat H$ | identify $H$ with $\widehat H$ without a pairing |
| finite nonabelian regular | full irreducible matrix blocks | scalar characters for noncentral kernels |
| discriminant quadratic | pairing-Fourier $S$ and phase $T$ | infer $q$ from abstract group type |
| profinite cylinder | characters factoring through finite quotients | arbitrary measurable multiplier |

Fourier decomposition represents the same regular orbital algebra in another
basis. It is not required for the orbital theorem.

## 5. Groupoid atlas

For one connected component with $n$ objects and isotropy $G_x$,

\[
R[\mathcal G]\cong M_n(R[G_x]).
\]

| quantity | value | invariance level |
|---|---|---|
| averaging trace | number of components | representation/action level |
| groupoid mass | $\sum_{[x]}|G_x|^{-1}$ | groupoid equivalence |
| convolution algebra | $M_n(R[G_x])$ | presentation-dependent literally |
| isotropy algebra | $R[G_x]$ | Morita core |

## 6. Derived object-per-dimension atlas

For $C_n=R[X_n]$,

\[
\operatorname{End}_H^r(C)
\cong\prod_nR^{H\backslash(X_{n+r}\times X_n)},
\qquad
\delta\phi=d\phi-(-1)^r\phi d.
\]

| degree | object | interpretation |
|---:|---|---|
| $n$ | residual/permutation module $R[X_n]$ | alternatives placed in dimension |
| $-1$ | incidence/differential kernel | boundary transfer |
| $0$ cycle | compatible orbital operators | chain transfer |
| $0$ boundary | $delta$ of degree-one kernel | null-homotopic transfer |
| $1$ | homotopy kernel | witness between transfers |
| $H^0$ | cycles modulo boundaries | transfer up to chain homotopy |

Integral transfer commutes with coefficient reduction and the Bockstein.
This strengthens ETP and the main poly line without inventing a pairing.

## 7. Lineage map

| lineage | new representation strength | source-selected enrichment | live gate |
|---|---|---|---|
| poly complex | incidence and symmetry-compatible linear maps live in one orbital dg object | geometric witnesses retained before quotient | characterize useful intrinsic actions on complexes |
| fold | finite pushforward, base change, path composition, trace | supplied weight or measure | analytic/oscillatory completion |
| ETP | coefficient-natural chain transfers and homotopy classes | future pairing/quadratic refinement | prove source duality or obstruction |
| EML | root-cover deck transfer; log value/jet/descent observers | branch cover and lift data | infinite $\mathbb Z$ operator completion |
| $X_A$ | full affine orbital algebra $\mathbb C[Q]^U$ | signed-square difference basis | actual topological commutant |
| factorization | Weil transfer is functorial through Gram/discriminant | scalar $q$-isometry projectors | correspondences beyond one Gram object |
| Work2 topology | action groupoids, Morita strata, transfer homotopies | actual self-equivalence actions | compute topology rather than affine envelope |
| path/dynamics | finite trace and formal zeta from a transition span | declared transition/action | Ruelle/Lorenz/Fredholm hypotheses |

## 8. Arithmetic Weil panel

\[
S^2=J,
\quad S^4=1,
\quad(ST)^3=\gamma S^2,
\quad
S C_wS^{-1}=G(q)T^{-1}.
\]

| quantity | bounded result |
|---|---:|
| lattice panels | 120 |
| discriminant elements | 2,726 |
| Fourier entries | 92,266 |
| projective modular relations | 120 |
| transfer/phase conjugacies | 120 |
| scalar $q$-isometries | 291 |
| isometry projectors | 120 |
| embedding fibres repaired | 0 |

The zero is structural: the package factors through Gram/discriminant data.
A Hecke theory needs correspondences between arithmetic objects.

## 9. Analytic and dynamics boundary

| supplied object | exact finite output | not inferred |
|---|---|---|
| root cover | deck action and regular commutant | global branch through zero |
| logarithm cover | $mathbb Z$-torsor and monodromy | finite replacement or bounded completion |
| EML context | branch-sensitive value, branch-blind jets, possible descent | external phase-space dynamics |
| weighted transition | path powers and closed traces | naturality of the transition |
| finite transfer $T$ | $\det(I-zT)^{-1}=\exp(\sum_m\operatorname{tr}(T^m)z^m/m)$ | Fredholm convergence or hyperbolicity |
| profinite cylinder system | exact Haar cylinder integration | continuum oscillatory path measure |

## 10. Evidence panel

| stage | result |
|---|---:|
| candidate-free typed families | 23 |
| literal panels | 2,531 |
| property routes | 13 |
| representation-complete routes | 9 |
| proved reflective constructors | 35 |
| candidate-only constructors | 8 |
| promoted typed routes | 19 |
| theorem parts | 32 |
| adversarial attacks | 192 / 192 |
| independent clean-room checks | 79 / 79 |
| historical Work replays | 0 |

## 11. Reopening map

| frontier | current obstruction | external discharge |
|---|---|---|
| topological $X_A$ commutant | only affine envelope known | compute full self-equivalence action |
| ETP Weil-like transfer | no source pairing or $q$ | prove chain-level duality/refinement |
| arithmetic Hecke | no inter-object correspondence | construct arithmetic moduli correspondence |
| logarithm transfer | infinite deck group, operator class unspecified | choose topology and classify equivariant operators |
| path integral | no analytic/oscillatory measure | construct measure and convergence control |
| external dynamics | finite $T$ lacks hyperbolic source | prove coding, transfer space, and Fredholm theory |
| faithful geometry | operator quotient forgets witnesses | categorified/2-linear universal property |
| nonlinear transfer | kernel theorem is linear | classify a declared nonlinear natural category |

> **Freeze evidence, not ontology.**
