# Theory 80 — Coupled Morse transport and the first painted compatibility cell

Status: proved in the native coupled chamber and signed algebraic sectors,
source-backed in the stated two-coloured Morse scope, and explicitly open at
the parameterized exact-cotangent and geometric higher-coefficient horns.
Date: 2026-09-05.

## 1. A genuinely coupled chamber

On the oriented flat torus let

$$
 f_s(x,y)=\cos x+\cos y+s\sin x\sin y,
 \qquad |s|<1.
\tag{80.1}
$$

The critical equations imply

$$
 |\sin x|\le |s||\sin y|,
 \qquad |\sin y|\le |s||\sin x|.
$$

Hence both sines vanish and the only critical points are
$M=(0,0)$, $X=(\pi,0)$, $Y=(0,\pi)$, and $m=(\pi,\pi)$. Their value/index
pairs are

$$
 (2,2),\quad(0,1),\quad(0,1),\quad(-2,0).
\tag{80.2}
$$

At a corner the Hessian is

$$
 \begin{pmatrix}
 -\cos x&s\cos x\cos y\\
 s\cos x\cos y&-\cos y
 \end{pmatrix}.
\tag{80.3}
$$

The extremal eigenvalues are $\mp1\pm s$ and the saddle eigenvalues are
$\pm\sqrt{1+s^2}$. The walls $s=\pm1$ are exactly the two extremal
degeneracies. Outside the chamber four additional critical points appear.
The total determinant $(1-s^4)^2$ forgets how the wall contribution splits;
the resolved spectral-flow packet retains it.

The diagonal Fourier modes of $\sin x\sin y$ cannot be produced by translating
a separable sum, so $s\ne0$ is not translation-conjugate to $s=0$. This does
not claim inequivalence under arbitrary diffeomorphisms. Indeed
$R_x(x,y)=(-x,y)$ sends $f_s$ to $f_{-s}$.

## 2. Action, intrinsic metric, and the marked two-jet

For

$$L_{\varepsilon,s}=\operatorname{graph}(\varepsilon,df_s)$$

the primitive is $\varepsilon f_s+C$. The critical actions are
$2\varepsilon,0,0,-2\varepsilon$, so

$$
 \varepsilon=\frac{\mathcal A(M)-\mathcal A(m)}4.
\tag{80.4}
$$

At a critical point the graph metric is
$I+(\varepsilon\operatorname{Hess}f_s)^2$. Its intrinsic volume data are even
in $s$. The marked extrinsic entry is not:

$$
 H_{xy}^{\rm graph}(M)=\varepsilon s,
 \qquad
 s=\frac{4H_{xy}^{\rm graph}(M)}{\mathcal A(M)-\mathcal A(m)}.
\tag{80.5}
$$

Thus action fixes scale and a marked two-jet fixes signed coupling. Metric
data gain a precise observer role without becoming a complete invariant.

## 3. What continuation supplies

For a monotone cutoff $s(r):0\to a$, $0<a<1$, the four critical points give
constant tracks and

$$
 E(u)=f_0(p_-)-f_a(p_+)
      +\int s'(r)\sin x(r)\sin y(r)\,dr.
\tag{80.6}
$$

Consequently endpoint action alone cannot exclude the two cross-saddle
ports. Mazuir's two-coloured perturbed Morse-tree theorem supplies a Morse
$A_\infty$ morphism $F$. Its unary component is a graded integral
quasi-isomorphism. Higher Morse homotopy makes $F_1$ independent of the
admissible perturbation choice for fixed endpoints, and reverse transport is
its inverse because both endpoint differentials vanish.

These facts do not identify the named saddle basis. Before multiplication is
used,

$$
 F_1=\operatorname{diag}(\pm1,A,\pm1),
 \qquad A\in GL_2(\mathbb Z).
\tag{80.7}
$$

In even dimension the integer source construction retains its explicit
twisted Morse sign convention. Moreover, fixed-Hom Kan contractibility is
not a theorem of continuation-path composition.

The corresponding parameterized pseudoholomorphic $J_2$ family in
$T^*T^2$ is **not** obtained by relabelling this Morse result. It still
requires parametric regularity, a uniform small scale, no escape/compactness,
coherent determinant-line orientations, gluing of every facet, and
identification of both multiplihedral facet species.

## 4. The signed product and complete K4 relation

The four-generator torus Morse complexes are perfect, hence $q_1=0$. Choose
the oriented basis

$$1,\alpha,\beta,\omega,
\qquad \alpha\smile\beta=\omega.$$

Since the geometric product induces cup product and the chain module equals
its cohomology, its aggregate chain coefficients are exactly

$$
 q_2(\alpha,\beta)=\omega,
 \qquad q_2(\beta,\alpha)=-\omega,
 \qquad \alpha^2=\beta^2=0,
\tag{80.8}
$$

with $1$ as unit. This determines all 16 entries without pretending to list
each smooth tree or triangle component.

Orienting $K_4$ by right minus left gives

$$
 \partial[K_4]
 =[q_2(a,q_2(b,c))]-[q_2(q_2(a,b),c)].
\tag{80.9}
$$

All 64 ordered basis triples agree in output and integer coefficient. This is
a complete signed component relation, not a degree-port census. It says
nothing about the value of geometric $q_3$.

## 5. Unary transport is an exterior representation

The arity-two morphism relation is

$$
 F_1q_2-q_2(F_1,F_1)
 =q_1F_2+F_2(q_1\otimes1+1\otimes q_1).
\tag{80.10}
$$

The right side vanishes. Applying (80.10) to $(1,1)$ forces the degree-zero
sign to be $+1$; applying it to $(\alpha,\beta)$ forces the top sign to be
$\det A$. Conversely every $A\in GL_2(\mathbb Z)$ has a unique extension.
Therefore

$$
 \boxed{F_1=\Lambda^*A.}
\tag{80.11}
$$

This is the first representation-theoretic compression of continuation in
the project: four chain generators reduce to one rank-two integral local
system and its exterior powers. It is a major rigidification, but it does not
choose $A=I$.

## 6. The first painted compatibility cell

The multiplihedron $J_2$ is an oriented interval with

$$
 \partial[J_2]=[q_2(F_1,F_1)]-[F_1q_2].
\tag{80.12}
$$

The compactified Morse carrier also retains output breaking and both input
breaking species. Their aggregate coefficients vanish because $q_1=0$; their
incidences are not deleted. With (80.11), every decorated endpoint component
of (80.12) cancels.

Define the derived mismatch

$$
 \delta_F(a,b)=F_1q_2(a,b)-q_2(F_1a,F_1b).
\tag{80.13}
$$

Its entire obstruction is detected by two ports: $(1,1)$ and
$(\alpha,\beta)$. Once they vanish, the top determinant line is derived from
the $H^1$ transport rather than forgotten. The reflection $R_x$ gives the
nontrivial zero-defect example $A=\operatorname{diag}(-1,1)$: it flips
$\det A$, $\omega$, and the marked mixed Hessian together.

## 7. The legal J3 probe

Only after $J_2$ closes do we attach the six facets of the hexagonal disk
$J_3$:

$$
 F_1q_3, F_2(q_2,1), F_2(1,q_2),
 q_3(F_1,F_1,F_1), q_2(F_1,F_2), q_2(F_2,F_1).
\tag{80.14}
$$

There are 20 degree-admissible $F_2$ ports and 56 $q_3$ ports. The invariant
forms on $T^2$ give a strict exterior DGA comparison model in which all
higher $q_k$ and $F_k$ vanish and all six facets close. This shows there is
no algebraic obstruction to strictification. It does not identify the
geometric Morse coefficients. A geometric comparison map or explicit signed
counts remain necessary.

## 8. Unified consequences and exact boundary

- **Fold:** $K_4$ and $J_2$ are oriented relative folds whose zero aggregate
  retains parent facets, break strata, and determinant lines.
- **ETP and Work2:** colored trees, continuation histories, and painted ranks
  are operation histories with genuine higher incidence.
- **Factorization/poly:** the torus product becomes an exterior algebra, and
  continuation becomes its $GL_2(\mathbb Z)$ representation; the determinant
  is forced rather than separately attached.
- **Object-per-dimension:** critical degree, parameter rank, paint rank,
  moduli dimension, associahedral/multiplihedral dimension, and attachment
  rank coexist without collapse.
- **Metrics:** intrinsic and marked extrinsic observers split magnitude from
  signed coupling, and meet the determinant line through reflection.
- **EML:** two-coloured homogeneous operation cells provide a working model
  for morphisms between uniform computational networks, but Theory 80 proves
  no EML functional identity.
- **Reflection:** an unchanged kernel rediscovered the metric/two-jet,
  incidence/orientation, and strict/geometric authority ladders on heldouts;
  all 30 requests were decided independently and none was promoted by search.

Theory 80 does not prove named-basis identity transport, continuation-path
composition coherence, an untwisted integer identification without the
declared parity convention, a parameterized exact-cotangent Floer $J_2$,
individual tree/polygon counts, geometric $F_2$ or $q_3$, a $K_5/J_4$
theorem, or an all-arity equivalence. Those are typed interfaces for the next
campaign, not failures of this one.

> **Freeze evidence, not ontology.**
