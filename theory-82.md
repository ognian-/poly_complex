# Theory 82 — Equivariant strictification, relative Fredholm rank, and the first painted analytic fill

Status: proved in the integral equivariant-algebraic, local rank-skip,
positive-scale Fredholm, and fixed-positive mod-$2$ sectors; open at integral
adiabatic reflection-equivariant closure and geometric secondary comparison.
Date: 2026-09-06.

## 1. The strictification fibre is an equivariant object

Let $H=H^1(T^2;\mathbb Z)$ and retain the normalized arity-three sequence of
Theory 81,

$$
 \mathbb Z^{12}\xrightarrow{\delta}\mathbb Z^8
 \xrightarrow{\operatorname{Sym}}\mathbb Z^4\longrightarrow0.
\tag{82.1}
$$

The natural $GL(H)$ actions on the exterior algebra induce integral
unimodular actions on both port lattices. They satisfy

$$
 \rho_3(g)\delta=\delta\rho_2(g),
 \qquad
 \rho_{\rm cub}(g)\operatorname{Sym}
 =\operatorname{Sym}\rho_3(g).
\tag{82.2}
$$

Thus the boundary, kernel, quotient, and every solution fibre are genuine
integral representation objects, not basis-dependent coefficient tables.

The zero-cubic panel

$$
 q=(0,u,v,w,-u-v,z,-w-z,0)
\tag{82.3}
$$

has the unimodular coordinates

$$
 (a_1,b_1,a_2,b_2)=(u+v,w,-v,z),
\tag{82.4}
$$

which identify it equivariantly with

$$
 \boxed{H^\vee\oplus H^\vee.}
\tag{82.5}
$$

There is no nonzero vector fixed by all of $GL(H)$; equivariance organizes
variation rather than forcing coefficientwise invariance.

## 2. Gauge freedom is exactly bilinear-operation freedom

Restriction to degree-one inputs gives an integral equivariant isomorphism

$$
 \boxed{
 \ker\delta\cong\operatorname{Hom}(H\otimes H,H).}
\tag{82.6}
$$

The four ports involving the top class are forced by the two signed trace
covectors of the bilinear law. Hence the comparison gauge group is precisely
an ETP operation space: changing $F_2$ by a Hochschild cycle means changing
an arbitrary bilinear operation on $H$ together with its forced higher-degree
trace data.

The intrinsic mixed-degree summand is an integral equivariant complement to
this kernel. On it, $\delta$ is an isomorphism onto (82.3), yielding an
explicit equivariant section $S_0$. In Cartan-pair coordinates its
multiplicity part is

$$
 L=\begin{pmatrix}0&-1\\1&1\end{pmatrix},
 \qquad L^3=-I,
 \qquad L^6=I,
\tag{82.7}
$$

with no smaller positive power equal to the identity.

The section is not unique. All integral equivariant sections form the
saturated affine lattice

$$
 \boxed{S_0+\operatorname{Mat}_{2\times2}(\mathbb Z).}
\tag{82.8}
$$

The four directions are the natural insertion laws
$\lambda(y)x$ and $\mu(x)y$ from either copy of $H^\vee$. The old sparse
section has a raw swap/shear defect, but that defect is exactly the
coboundary of its gauge difference from $S_0$. There is no algebraic
symmetry-anomaly class. Geometry must still choose a point, if it chooses
one at all.

## 3. Cartan history and the ternary panel share a representation

Translation loops act on the invariant exterior algebra through the two
degree-$-1$ Cartan derivations

$$
 K_x(\alpha)=1,\quad K_x(\omega)=\beta,
 \qquad
 K_y(\beta)=1,\quad K_y(\omega)=-\alpha.
\tag{82.9}
$$

Their module is $H^\vee$. Equations (82.4) and (82.9) therefore give an
integral equivariant adapter

$$
 \boxed{\ker(\operatorname{Sym})
 \cong \operatorname{Cartan}\oplus\operatorname{Cartan}.}
\tag{82.10}
$$

On the mixed $F_2$ complement, $\delta$ is identity in each Cartan direction
and $L$ in multiplicity. This is a representation theorem. It does not
identify a de Rham contraction integral with a Morse or Floer polygon count.

## 4. A rank-skipping exact-graph laboratory

An explicit cyclic family of four exact graph branes over
$[-1/2,1/2]\times S^1$ retains four transverse generators for every one of
its six pairs, with a common Hessian margin at least $3/4$. One generic
potential tuple supplies the Morse and Floer endpoint dictionaries
simultaneously, including action, grading, orientation, and $K_3/K_4$
operation species.

The local affine quadrilateral admits the exact unfolding parameter
$0\le r\le1/4$. In cyclic order its vertices, after fibre rescaling, are

$$
 (-1,0),\quad(0,-1),\quad
 \left(1+\frac r2,\frac{r(3+r)}2\right),\quad
 \left(\frac r{2-r},\frac2{2-r}\right).
\tag{82.11}
$$

The collision coordinate is

$$
 \boxed{c(r)=\frac{r(4+r)}{2(2-r)}.}
\tag{82.12}
$$

At $r=0$, $c(r)=0$ while the scaled polygon area is $2$. Thus a zero-length
base feature does not delete the positive-area polygon or merge its four
incidences. This is a concrete rank-skipping fold: lower-rank metric data
degenerates while the higher relative carrier retains the lost semantics.
The available theorems cover $r=0$ and each fixed $r>0$ separately; they do
not give a joint $(r,\varepsilon)$ estimate.

## 5. Relative dimension carries the painted relation

For every one of the eight normalized ternary ports, the fixed-domain
Cauchy--Riemann operator has index

$$
 \operatorname{ind}D_u=-1.
\tag{82.13}
$$

Adding relative $J_3$ ranks $2,1,0$ gives

$$
 \boxed{
 \dim\mathcal M_{\rm int}=1,
 \qquad
 \dim\mathcal M_{\rm edge}=0,
 \qquad
 \dim\mathcal M_{\rm vertex}=-1.}
\tag{82.14}
$$

This is the object-per-dimension mechanism in analytic form. The same
operator semantics becomes a relation in the interior, a coefficient on a
facet, and generically empty boundary-of-boundary data at a vertex solely
through its attachment rank. External coupling, translation, and scale
directions remain family parameters and are not silently counted as
coefficients.

For every positive scale, coherent ordinary data can be chosen by a
boundary-relative Sard--Smale induction. Translation-equivariant data follow
by cotangent-lift conjugacy. Exactness and the explicit fibre box give
energy/no-escape compactness with only breaking, $J_3$ splitting, stable
ghosts, and the separately constructed Morse limit as possible boundary
types. Reflection-fixed regularity remains the signed isotypic cokernel test
PA-Z2.

## 6. Adiabatic uniformity changes the metric

The slow asymptotic block contains

$$
 A_{\varepsilon,\lambda}=\partial_\tau+\varepsilon\lambda.
\tag{82.15}
$$

Its inverse in fixed Sobolev norms grows at least as
$1/(\varepsilon|\lambda|)$. Hence a fixed-norm uniform inverse is impossible.
This is a no-go theorem, not a missing technical estimate.

With $\sigma=\varepsilon\tau$, retained gap
$\lambda_0=7/108$, and weight
$\delta_\varepsilon=\varepsilon(7/216)$, the scalar operator becomes
$\partial_\sigma+\lambda$ and has the uniform bound

$$
 \boxed{(\lambda_0-7/216)^{-1}=216/7.}
\tag{82.16}
$$

The full analytic residual PA-LIN is the tree-spliced version of this
estimate modulo matching modes, uniform across $J_3$ collars, reflection
blocks, and all $r/\varepsilon$ regimes. PA-NL is the corresponding uniform
approximate-map and quadratic estimate. Once constants $A,C,L$ and residual
order $\alpha$ are supplied, the Newton gate gives

$$
 \varepsilon_0=\min\left\{\varepsilon_{\rm cap},
 (4AC^2L)^{-1/\alpha}\right\}.
\tag{82.17}
$$

## 7. Orientation reduces to five squares; mod two already fills

The positive-scale determinant bundle is oriented after fixing graph-brane
gradings, relative-spin data, generator lines, parameter order, and
outward-normal convention. Translation monodromy is trivial. After
normalizing port-dependent Koszul signs, let $d_i\in\{\pm1\}$ be the six
facet discrepancies. Vertex compatibility gives

$$
 d_i=d_{i+1}\qquad(i\bmod6).
\tag{82.18}
$$

The constraint matrix is the hexagon incidence matrix over $\mathbb F_2$;
it has rank five. Thus all discrepancies are one global sign, and one fixed
oriented $K_4$ anchor chooses that sign. Analytically, this reduces integral
orientation closure to five independent determinant-gluing squares, DET5.
It does not prove those squares commute.

At each fixed positive ordinary datum, regularity, compactness, relative
index, the six-facet dictionary, and conditional gluing do give a
one-dimensional compactified moduli boundary over $\mathbb F_2$. Therefore

$$
 \boxed{
 q_3^{\rm source}-q_3^{\rm target}-\delta F_2^{\rm geom}=0
 \quad\text{over }\mathbb F_2}
\tag{82.19}
$$

for an unnamed geometric point of the mod-$2$ solution fibre. Equation
(82.19) selects neither a coordinate nor $S_0$, supplies no integral signs,
and has no adiabatic or reflection authority.

## 8. Secondary curvature transfers additively

For de Rham, Morse, and Floer comparison maps $P,C$ and loop operators
$K_D,K_M,K_F$, set

$$
 \begin{aligned}
 \kappa_{DM}&=K_MP-PK_D,\\
 \kappa_{MF}&=K_FC-CK_M,\\
 \kappa_{DF}&=K_FCP-CPK_D.
 \end{aligned}
\tag{82.20}
$$

Direct expansion gives the exact fold law

$$
 \boxed{\kappa_{DF}=\kappa_{MF}P+C\kappa_{DM}.}
\tag{82.21}
$$

Only SEC-DM and SEC-MF are independent. Folding out the Morse vertex adds
their residuals rather than erasing them. In the selected minimal sector,
$q_1=0$ makes these literal defects, and the derivation law reduces each
from four raw ports to two Cartan coordinates. Their geometric values remain
open.

## 9. The stratified prism theorem

The comparison prism now has eight of nine edges filled in their stated
scope and three of five faces filled. Its Morse--Floer face has five authority
layers:

$$
\begin{array}{c|c}
\text{layer}&\text{status}\\ \hline
\text{finite integral carrier}&\text{filled}\\
\text{fixed-positive ordinary analytic }\mathbb F_2&\text{filled}\\
\text{fixed-positive normalized integral}&\text{open on DET5}\\
\text{uniform adiabatic}&\text{open on PA-LIN and PA-NL}\\
\text{reflection-equivariant}&\text{open on PA-Z2 and spin/domain character}.
\end{array}
\tag{82.22}
$$

The full integral adiabatic equivariant relative $3$-cell is therefore open.
The four primary residuals are

$$
 \boxed{\text{PA-LIN},\ \text{PA-NL},\ \text{PA-Z2},\ \text{DET5},}
\tag{82.23}
$$

and the two independent secondary residuals are SEC-DM and SEC-MF.

## 10. Unified consequence

Theory 82 establishes the common typed-complex route

$$
\boxed{
\begin{aligned}
\text{equivariant coefficient sequence}
&\longrightarrow \text{operation-law gauge fibre}\\
&\longrightarrow \text{rank-skipping relative carrier}\\
&\longrightarrow \text{metric-rescaled Fredholm problem}\\
&\longrightarrow \text{oriented boundary fold}\\
&\longrightarrow \text{authority-stratified analytic fill}.
\end{aligned}}
\tag{82.24}
$$

- **Poly and factorization** now control an equivariant exact sequence, its
  kernel operation laws, and the collision divisor of a geometric unfolding.
- **ETP** gains a canonical role: its bilinear operations are exactly the
  gauge transformations of a higher comparison.
- **Fold** retains collapsed-edge polygon incidence, determinant boundary
  signs, and additive secondary defects under removal of an intermediate
  model.
- **Object-per-dimension** becomes load-bearing analytic mathematics through
  the relative index shift (82.14).
- **Work2** secondary history meets the ternary panel through two Cartan
  representation channels and the transfer law (82.21).
- **Metrics** distinguish a false fixed-norm theorem from the correct
  rescaled adiabatic problem and retain area lost by the base fold.
- **EML** gains a uniform higher-operation and derivative interface through
  the Cartan adapter and typed Fredholm cell. No new elementary-function
  identity is asserted.
- **Reflection** now searches a richer chart whose quotient losses are
  symmetry type, gauge coordinate, Banach metric, determinant coherence, and
  fill authority; every proposed relation still requires native review.

The independent reconstruction recovers this finite spine from definitions
and rejects all tested shortcuts. An actual `PaintedPrismFiller`, not the
existence of its carrier or residual interface, remains necessary before
$J_4/K_5$ can open.

> **Freeze evidence, not ontology.**
