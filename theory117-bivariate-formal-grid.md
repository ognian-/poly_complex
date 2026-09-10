# Filtration axes and bivariate formal residuals

Status: native finite theorem with guarded source comparisons.
Date: 2026-09-10.

## 1. Six filtration degrees are not one rank

Theory 117 uses the typed registry

\[
\begin{array}{c|l}
\text{axis}&\text{meaning}\\ \hline
j& t\text{-adic/Rees depth of a coefficient object}\\
q& \text{HKR/cotangent degree}\\
\nu& \text{Nygaard or motivic degree in a p-complete theory}\\
b& \text{bar/skeletal degree}\\
n& \text{Tor or homological degree}\\
r& \text{formal/conductor stage}.
\end{array}                                                 \tag{117.20}
\]

Identical integer labels do not identify these axes. A comparison requires a
filtered functor, spectral sequence, or an explicit bicomplex.

Raksit's source theorem supplies a complete HKR filtration with cotangent
complex exterior powers as graded pieces. It does not supply the
\(t\)-adic filtration. On the smooth control

\[
C=R[z],\qquad R=\mathbb Q[t]_{(t)},
\]

the simultaneous associated-graded pieces are

\[
\operatorname{gr}_t^j\Omega^q_{C/R}\cong
\begin{cases}
\mathbb Q[z],&q=0,\\
\mathbb Q[z]\,dz,&q=1,\\
0,&q>1,
\end{cases}
\qquad j\geq0.                                             \tag{117.21}
\]

Both HKR degrees occur at every Rees depth. This rectangular control proves
that the two indices are independent even where the characteristic-zero HKR
filtration splits. It does not deny the existence of useful comparison
spectral sequences on richer inputs.

## 2. A legal p-adic side control

For a prime \(p\), the finite products

\[
C_{13}=\mathbb Z/p\times\mathbb Z/p^3,\qquad
C_{22}=\mathbb Z/p^2\times\mathbb Z/p^2
\]

are p-complete quasisyntomic \(\mathbb Z_p\)-algebras: each factor has
cotangent complex concentrated in the permitted two-term range, and finite
products preserve the condition. The BMS filtered `THH`/cyclotomic
construction is therefore source-legal for these rings.

Their p-adic layer profiles are \((2,1,1)\) and \((2,2,0)\), so the inputs
remain a valid hostile pair. No BMS output is computed here, and no result is
transported to the rational DVR. This is a licensed experiment, not a
p-adic Smith-recovery theorem.

## 3. The nodal residual at every conductor stage

Let

\[
A=\mathbb Q[x,y]/(xy),\quad
B=\mathbb Q[x]\times\mathbb Q[y],
\]

with conductor powers \(I^r=(x^r,y^r)\) and
\(J^r=(x^r)\times(y^r)\). The inclusion identifies

\[
A/I^r=\{(f,g)\in B/J^r:f(0)=g(0)\}.
\]

Hence the stage residual

\[
\Delta_r=\operatorname{coker}(A/I^r\to B/J^r)
\]

is canonically \(\mathbb Q\), measured by the difference of the two constant
terms. Reduction from stage \(r+1\) to \(r\) induces the identity on this
coordinate:

\[
\{\Delta_r\}_{r\geq1}\cong
\{\mathbb Q\xleftarrow{\mathrm{id}}\mathbb Q
\xleftarrow{\mathrm{id}}\cdots\}.                           \tag{117.22}
\]

The tower is Mittag--Leffler and has \(\lim^1\Delta_r=0\). This is more
precise than the earlier observation that the dimensions differ by one.

## 4. The finite conductor/Tor grid

Theory 114 computed

\[
T_n=\operatorname{Tor}^A_n(\mathbb Q[y],\mathbb Q[x])
\cong
\begin{cases}
\mathbb Q,&n=0\text{ or }n>0\text{ even},\\
0,&n\text{ odd}.
\end{cases}                                                \tag{117.23}
\]

Define the **separable residual grid**

\[
G_{r,n}=\Delta_r\otimes_{\mathbb Q}T_n.                     \tag{117.24}
\]

This is a genuine bivariate vector-space receiver built from the two
canonical residuals. For \(1\leq r\leq6\) and \(0\leq n\leq12\), every even
cell has dimension one, every odd cell dimension zero, and every
\(r\)-transition on an even cell is the identity. Its dimension series is

\[
\sum_{r\geq1,n\geq0}\dim G_{r,n}\,p^rq^n
=\frac{p}{1-p}\frac{1}{1-q^2}.                             \tag{117.25}
\]

The factorization of this series records independence of the two residual
axes. It does not identify Morrow pro-excision with the Land--Tamme repair,
nor does it construct a comparison of their spectra.

## 5. What does and does not interchange

For the grid (117.24), the \(r\)-tower is constant with identity maps in each
degree. Inverse limit therefore commutes with every finite homological
truncation, and also with the displayed direct-sum totalization. This is a
special theorem of the separable control.

There is no universal interchange theorem. Let

\[
V_{r,n}=
\begin{cases}
\mathbb Q,&0\leq n\leq r,\\
0,&n>r,
\end{cases}
\]

with the projection \(V_{r+1,*}\to V_{r,*}\). The row towers are surjective,
so they are Mittag--Leffler, but

\[
\varprojlim_r\bigoplus_nV_{r,n}\cong\prod_{n\geq0}\mathbb Q,
\qquad
\bigoplus_n\varprojlim_rV_{r,n}\cong
\bigoplus_{n\geq0}\mathbb Q.                               \tag{117.26}
\]

Thus Mittag--Leffler alone does not commute inverse limit with an unbounded
direct-sum realization. A uniform homological bound, compactness, or another
source theorem is still required for the actual spectral receiver.

## 6. The wall factorization supplies a second bivariate grid

The two parity homologies of the wall factorization are both
\(M=\mathbb Q[t]\). Complete them at finite stage:

\[
P_{r,\epsilon}=
\begin{cases}
\mathbb Q[t]/(t^r)\{x-ty\},&\epsilon=\overline0,\\
\mathbb Q[t]/(t^r)\{x\},&\epsilon=\overline1.
\end{cases}                                                \tag{117.27}
\]

The reduction maps are surjective, each cell has dimension \(r\), and the
inverse limits are two copies of \(\mathbb Q[[t]]\). The parity-resolved
receiver is nonzero, but its Euler fold is

\[
[P_{r,\overline0}]-[P_{r,\overline1}]=0                    \tag{117.28}
\]

at every stage. This gives an exact factorization/formal bridge and a new
loss theorem: a parity or \(K_0\) fold can erase a bivariate object which is
nonzero in both components.

## Theorem 117.C -- bivariate residuals require transition-aware typing

1. Rees and HKR degrees form an explicit rectangular bicomplex control and
   cannot be identified by their labels.
2. The nodal stage residual is the constant pro-object \(\mathbb Q\), and
   its external product with the derived Tor tail gives the exact grid
   (117.24).
3. Limit/realization interchange holds for that constant separable grid but
   fails in the explicit triangular grid (117.26), even with surjective
   row transitions.
4. The wall factorization and its \(t\)-adic stages form the parity/formal
   grid (117.27); its Euler fold vanishes while the resolved grid survives.

The first genuinely promoted bivariate objects are therefore finite or
explicitly separable residual grids. A universal pro-derived comparison of
the underlying categorical repairs remains open.

> **Freeze evidence, not ontology.**
