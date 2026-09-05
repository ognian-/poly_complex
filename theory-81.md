# Theory 81 — Canonical comparison, secondary holonomy, and the geometric J3 obstruction

Status: proved in the named Morse/de Rham and integral arity-three sectors;
source-backed over the stated characteristic-zero comparison zigzag and
fixed exact-graph tuple; open at the parameterized painted Floer prism.
Date: 2026-09-05.

## 1. The oriented comparison prism

Let $D$, $M$, and $F$ denote the marked invariant-form, coupled Morse, and
small exact-graph Floer models at $s=0$ and $s=a$, where $0<a<1$. Their finite
carrier is the triangular prism

$$
 \partial\Pi=T_1-T_0-S_{DM}-S_{MF}+S_{DF}.
\tag{81.1}
$$

It has six vertices, nine oriented edges, and five oriented faces. Every
face is a cycle, $\partial^2\Pi=0$, and deletion of any one face leaves a
nonzero edge chain. Thus equality on one side cannot erase the other sides:
finite incidence and analytic filling authority are different data.

## 2. The named comparison is canonical

For

$$
 f_s(x,y)=\cos x+\cos y+s\sin x\sin y,
 \qquad |s|<1,
\tag{81.2}
$$

orient the saddle unstable eigenlines continuously from $s=0$. The $Y$ cell
winds once in the positive $x$ direction and the $X$ cell once in the
positive $y$ direction. Together with the oriented minimum and fundamental
cell this gives the named basis

$$
 1\leftrightarrow m,
 \quad \alpha=\frac{dx}{2\pi}\leftrightarrow Y,
 \quad \beta=\frac{dy}{2\pi}\leftrightarrow X,
 \quad \omega=\frac{dx\wedge dy}{(2\pi)^2}\leftrightarrow M.
\tag{81.3}
$$

Integration of the normalized invariant forms over these cells is $I_4$.
Naturality identifies the continuation-induced map on cohomology with the
identity map of the torus. Since both perfect Morse complexes have zero
differential, chain homotopy here is literal equality. The retained unary
comparison is therefore

$$
 \boxed{F_1=I_4}
\tag{81.4}
$$

in the marked basis. Under independent source and target changes of basis it
transforms covariantly; identity is not asserted in an unmarked chart. The
marked chamber local system is trivial on $(-1,1)$, while the reflection
$s\mapsto-s$ is a distinct order-two groupoid arrow with matrix
$\operatorname{diag}(-1,1)$ on $H^1$.

Consequently the $S_{DM}$ face fills by literal equality of its two $I_4$
paths, while all four boundary edges remain attached.

## 3. Primary flatness retains secondary holonomy

Introduce the translated coupled family

$$
 f_{s,t}(x,y)=\cos(x-t)+\cos y+s\sin(x-t)\sin y.
\tag{81.5}
$$

On a coupling--translation rectangle, all four unary transports and both
composite paths are $I_4$. The primary curvature is zero. Nevertheless a
closed translation loop acts on normalized invariant forms by Cartan
contraction. In the basis $(1,\alpha,\beta,\omega)$,

$$
 K_x(\alpha)=1,
 \quad K_x(\omega)=\beta,
 \qquad
 K_y(\beta)=1,
 \quad K_y(\omega)=-\alpha,
\tag{81.6}
$$

with the other generator values zero. Both are nonzero degree-$-1$ graded
derivations and square to zero. Thus

$$
 \boxed{\text{identity endpoint transport does not imply empty history.}}
\tag{81.7}
$$

This is an exact secondary statement in the invariant-form model. Its direct
identification with the geometric Morse secondary operation remains open.

## 4. The integral arity-three complex

Strict unitality and degree reduce the first comparison correction to 12
$F_2$ ports and the ternary operation to eight $q_3$ ports. With

$$
 (\delta F_2)(a,b,c)
 =(-1)^{|a|}aF_2(b,c)-F_2(ab,c)
   +F_2(a,bc)-F_2(a,b)c,
\tag{81.8}
$$

the integral matrix of

$$
 \delta:\mathbb Z^{12}\longrightarrow\mathbb Z^8
\tag{81.9}
$$

has rank four, kernel rank eight, and a unit rank-four minor. Its image is
therefore saturated. The cokernel is detected by

$$
 \operatorname{Sym}(q)=
 (q_{aaa},\ q_{aab}+q_{aba}+q_{baa},\
 q_{abb}+q_{bab}+q_{bba},\ q_{bbb}),
\tag{81.10}
$$

and there is an exact sequence

$$
 \mathbb Z^{12}\xrightarrow{\delta}\mathbb Z^8
 \xrightarrow{\operatorname{Sym}}\mathbb Z^4\longrightarrow0.
\tag{81.11}
$$

The quotient is naturally the determinant-twisted binary-cubic
representation

$$
 \operatorname{Sym}^3(H^1)^*\otimes\det(H^1).
\tag{81.12}
$$

Its classical discriminant is $GL_2(\mathbb Z)$ invariant. The divisor
$\Delta=0$ records a repeated projective direction and is a factorization
or ramification locus, not a complete orbit invariant.

## 5. All six J3 facets and the geometric obstruction

The oriented $J_3$ hexagon has the six species

$$
 F_1q_3,
 \ F_2(q_2,1),
 \ F_2(1,q_2),
 \ q_3(F_1,F_1,F_1),
 \ q_2(F_1,F_2),
 \ q_2(F_2,F_1).
\tag{81.13}
$$

Each receives its complete signed component matrix. The four $F_2$ facet
matrices sum to $-\delta$; the source $q_3$ facet is $I_8$ and the strict
target facet is $-I_8$. Specializing the target value to zero does not delete
that facet.

A source-backed characteristic-zero zigzag compares the geometric Morse
$A_\infty$ algebra to singular cochains, de Rham forms to singular cochains,
and the strict invariant exterior algebra to de Rham forms. After normalizing
$F_1=I$, the arity-three equation places the actual geometric $q_3$ panel in
$\operatorname{im}(\delta_\mathbb R)$. Hence its four binary-cubic
coordinates vanish. Since the geometric coefficients are integral and
$\operatorname{im}(\delta_\mathbb Z)$ is saturated,

$$
 \boxed{q_3^{\rm geom}=\delta F_2^{\mathbb Z}}
\tag{81.14}
$$

for at least one integral normalized $F_2$.

This determines the form, not the individual counts. Every admitted panel is

$$
 q_3=(0,u,v,w,-u-v,z,-w-z,0),
 \qquad u,v,w,z\in\mathbb Z.
\tag{81.15}
$$

One algebraic section is

$$
 F_2[0]=-u,\quad F_2[6]=-v,\quad
 F_2[8]=-w,\quad F_2[5]=-z,
\tag{81.16}
$$

with its other coordinates zero. All primitives form an affine
$\mathbb Z^8$ torsor. Equation (81.16) is a convenient gauge, not a preferred
geometric comparison and not a list of moduli counts.

## 6. What reaches the exact-graph face

The exact-graph comparison theorem matches a fixed cyclic generic function
tuple at sufficiently small scale. It conditionally supplies each endpoint
Morse/Floer face after the selected tuple and perturbation data are
identified; it does not supply a parameterized painted family.

For $|s|\le a<1$, the coupled family has uniform $C^k$ bounds, Hessian gap at
least $1-a$, and, for the flat cotangent almost-complex structure, the
maximum-principle estimate

$$
 |p_x|,|p_y|\le\varepsilon(1+a).
\tag{81.17}
$$

Thus cotangent escape is no longer the bottleneck. The six obligations have
the exact disposition

$$
 \begin{array}{c|c}
 \text{obligation}&\text{status}\\ \hline
 \text{no escape/compactness}&\text{discharged}\\
 \text{determinant orientations}&\text{partial}\\
 \text{uniform small scale}&\text{conditional}\\
 \text{parameterized regularity}&\text{open}\\
 \text{painted gluing}&\text{open}\\
 \text{both painted facet species}&\text{open}.
 \end{array}
\tag{81.18}
$$

The remaining completion horn is therefore: choose the endpoint dictionary;
construct the regular universal painted section; obtain a uniform right
inverse and one scale; orient and glue the compactification; identify both
painted facet species and signs.

The prism verdict has four filled edges, two conditional endpoint edges, one
open painted edge, and two derived-pending edges. Only $S_{DM}$ is filled;
$T_0,T_1$ are conditional, $S_{MF}$ is the analytic horn, $S_{DF}$ is
derived-pending, and the relative three-cell is open.

## 7. The unified relation

Theory 81 sharpens the common typed-complex pattern:

$$
 \boxed{
 \text{carrier}
 \to\text{oriented coefficient}
 \to\text{quotient obstruction}
 \to\text{secondary/history residual}
 \to\text{guarded comparison}.}
\tag{81.19}
$$

- **Fold** reads $K_4$, $J_2$, $J_3$, and the prism as relative folds. A zero
  primary boundary retains Cartan history, ordered $q_3$ panels, and unfilled
  faces.
- **Poly and factorization** read the exact lattice sequence, the binary
  cubic, and its discriminant divisor. Factorization now classifies failure
  directions of a higher comparison rather than only polynomial factors.
- **ETP and Work2** read colored operation histories and every painted facet
  as parented higher incidence. Two histories with the same endpoint map can
  differ at secondary rank.
- **Object-per-dimension** separates Morse degree, operation arity,
  continuation rank, paint rank, moduli dimension, prism dimension, and
  attachment rank. Relative dimension preserves which boundary point a
  coefficient came from.
- **Metrics** supply the uniform Hessian gap and cotangent no-escape control,
  while the marked two-jet continues to distinguish the reflection-odd
  coupling invisible to intrinsic metric data.
- **EML** gains a concrete higher-morphism template: unary transport,
  binary correction, ternary residual, and painted coherence can decorate a
  uniform operation-cell network. No new EML functional identity is claimed.
- **Reflection** learns three reusable observer refinements: quotient fibre
  after obstruction collision, secondary transgression after endpoint
  collision, and fill authority after incidence collision. All 36 heldout
  requests were independently reviewed and none was promoted by search.

## 8. Exact frontier

Theory 81 does not compute the four integers $u,v,w,z$, select a preferred
geometric $F_2$, identify Cartan contraction with the geometric Morse
secondary map, prove a parameterized Fukaya--Oh theorem, construct coherent
painted orientations or gluing, fill $S_{MF}$, $S_{DF}$, or the prism
three-cell, prove all-arity integral formality, or establish $J_4/K_5$.

The immediate high-value successor is the five-step painted analytic horn.
Only after it closes should the grammar promote the guarded $J_4/K_5$
candidate. The algebraic arity-three spine is now sufficiently rigid that a
future geometric computation has a four-parameter target and an eight-rank
gauge fibre rather than an unstructured search space.

> **Freeze evidence, not ontology.**
