# Theory 77 — Derived formal relation folds

Status: proved in the stated linear, integral, formal-graph, and finite
pressure-test scopes. Date: 2026-09-05.

## 1. The carrier is a filtered derived boundary behavior

For finite-dimensional vector spaces $U,X$ and a symmetric block

\[
L=\begin{pmatrix}D&B^*\\B&A\end{pmatrix},
\]

put

\[
E_L=[U\oplus X\xrightarrow{[B\ A]}X^*],\qquad
S=H^0(E_L).
\tag{77.1}
\]

The cycle space has a boundary witness map

\[
\beta:S\longrightarrow U\oplus U^*,\qquad
(u,x)\longmapsto(u,Du+B^*x).
\tag{77.2}
\]

Its image is the pivot-free boundary relation $\mathcal R_U(L)$, and

\[
0\longrightarrow H\longrightarrow S\xrightarrow{\beta}\mathcal R_U(L)
\longrightarrow0,
\qquad H=\ker A\cap\ker B^*.
\tag{77.3}
\]

Writing $M=B^*\ker A$, projection to boundary potential gives the exact
field sequence

\[
0\longrightarrow M\longrightarrow\mathcal R_U(L)
\longrightarrow U\longrightarrow M^*\longrightarrow0.
\tag{77.4}
\]

The cokernel $H^1(E_L)$ is the internal equation obstruction.  Equations
(77.1)–(77.4), their maps, and their filtration—not merely the homology of one
bare complex—form the **derived behavior flag**.

This richness is necessary.  The Euler complex can remain unchanged when
$D$ changes while the boundary graph changes.  Conversely, silent
contractible or zero stabilizations can preserve the endpoint relation while
changing internal homology.  Boundary relation, hidden lift space, and
presentation are different observers of one filtered object.

## 2. Relation folding is derived intersection

For a linear canonical relation $R\subset\overline V\oplus W$, its mismatch
complex is

\[
C_W(R)=[R\xrightarrow{\ \omega_W(w,-)\ }W^*].
\tag{77.5}
\]

$H^0$ is the space of composable trajectories before endpoint projection.
Its kernel under endpoint projection is composition excess $E$; $H^1$ is the
matching obstruction and is canonically dual to $E$ in the finite-dimensional
symplectic setting.  Projecting $H^0$ gives the ordinary composed canonical
relation.

For a chain of relations, the total mismatch complex is independent of
parenthesization.  Binary composition orders select filtrations of this one
complex.  Along a nested boundary flag $B\supset C\supset D$, excess obeys

\[
0\longrightarrow E_{D,C}\longrightarrow E_{D,B}
\longrightarrow E_{C,B}\longrightarrow0.
\tag{77.6}
\]

Therefore

\[
\det E_{D,B}\cong\det E_{D,C}\otimes\det E_{C,B},
\tag{77.7}
\]

with the Koszul sign $(-1)^{\dim E_{D,C}\dim E_{C,B}}$ when stages are
interchanged.  For a full flag, total excess has a canonical filtration whose
graded pieces are the stage excesses.  Splittings are choices of trajectory
history; the filtration and determinant associator are canonical.

Over $\mathbb F_q$, every endpoint with excess $e$ has $q^e$ lifts.  Unit
pushforward therefore forces $q^{-e}$, and a sequence of $m-1$ equal finite
fibres forces $c^{-(m-1)}$.  This is the same cardinality law as Theory 75's
coefficient-fibre filler, in a measure coefficient ring where $c$ is
invertible.

## 3. Arithmetic base change creates derived trajectories

For a perfect two-term integral fold complex $C$ and an abelian group $S$,

\[
0\to H^0(C)\otimes S\to H^0(C\otimes^{\mathbf L}S)
\to\operatorname{Tor}_1^{\mathbb Z}(H^1(C),S)\to0,
\tag{77.8}
\]

while $H^1(C\otimes^{\mathbf L}S)=H^1(C)\otimes S$.  Thus
$[\mathbb Z\xrightarrow c\mathbb Z]$ has no integral trajectory, but modulo
$p\mid c$ it acquires one Tor trajectory paired with one tensor obstruction.
Specializing the image relation alone loses that generator.

Smith factors count these paired jumps.  Fitting ideals give a searchable
hierarchy but not complete parented history.  For

\[
M(a,b,t)=\operatorname{coker}
\begin{pmatrix}a&t\\0&b\end{pmatrix},
\]

\[
\operatorname{Fitt}_0=(ab),\qquad
\operatorname{Fitt}_1=(\gcd(a,b,t)),
\tag{77.9}
\]

while the marked extension class is $-t\bmod\gcd(a,b)$.  Couplings $t=1,2$
for $(a,b)=(5,5)$ have the same Smith and Fitting data but different marked
classes.

Normalization is affine rather than homogeneous.  The equation $cw=1$ is
soluble exactly when $[1]$ vanishes in $\operatorname{coker}(\mu_c)$; Tor
records $\ker(\mu_c)$ and cannot remove a nonzero affine obstruction.  Value
coefficients and correspondence-measure coefficients must therefore be
typed separately.

## 4. Formal folds are pro-relations

A formal fold carries an adic base, its levelwise derived behavior flags,
bonding maps and compatibility, ordinary or derived limit mode with guards,
contact and Fitting filtrations, provenance, and an optional analytic
realization.

For finite-free graph relations over a complete separated $(A,I)$,

\[
\operatorname{Hom}_A(U,V)
\cong\varprojlim_N
\operatorname{Hom}_{A/I^{N+1}}(U/I^{N+1}U,V/I^{N+1}V).
\tag{77.10}
\]

Hence all compatible graph jets determine a unique formal relation.  No fixed
level does.  In the star family $a=t$, $b=t+t^k$,

\[
c_k(t)=\frac t2+\frac14t^k+O(t^{2k-1}),
\tag{77.11}
\]

so level $k-1$ misses the first difference.  Similarly,
$\mathbb Z[q]/(p,q^{n_1})$ and $\mathbb Z[q]/(p,q^{n_2})$ first separate over
$\mathbb F_p[\epsilon]/(\epsilon^{k+1})$ at
$k=\min(n_1,n_2)$.

Under $t=s^e$, target level $N$ reads source level $\lfloor N/e\rfloor$,
contact order multiplies by $e$, and $(t^d)$ becomes $(s^{ed})$.  Formal
existence does not imply analytic convergence: $\sum n!t^n$ is a compatible
formal tower of radius zero.

Inverse limits require their own type.  The perfect tower of
$[\mathbb Z\xrightarrow{p^r}\mathbb Z]\otimes\mathbb Z/p^n$ derives to
$[\mathbb Z_p\xrightarrow{p^r}\mathbb Z_p]$; finite kernel classes die while
the cokernel stabilizes.  By contrast, the non-Mittag–Leffler tower
$\mathbb Z\xleftarrow2\mathbb Z\xleftarrow2\cdots$ has a nonzero
$\varprojlim^1$ class.

## 5. Four geometric pressure tests

The native carrier survives four orthogonal tests and learns a new residual
from each boundary.

1. For a quadratic phase over an odd finite field, zero modes are precisely
   fold excess.  If the source annihilates them, the sum is $q^e$ times the
   quotient Gauss sum; otherwise it cancels.  Determinant and excess do not
   retain source phase, additive character, or measure.
2. Y–Delta is one cell shared by Schur reduction, boundary relation, and
   grove factorization.  The star packet
   $(s,ab,ac,bc,abc)$ is $s$ times the triangle packet.  At $s=0$ the rational
   triangle chart fails while the cleared projective packet can survive.
3. On the product Morse model of $T^2$, four compactified index-two moduli
   intervals have eight broken-trajectory endpoints.  Removing an endpoint
   preserves the zero Morse differential and $d^2=0$ but destroys the flow
   category.  Relative attachment rank $r$ and moduli dimension $r-1$ are
   separate object-per-dimension coordinates.
4. The $p$-adic comparison nerve relates integral presentation, finite
   reductions, completed complex, and generic fibre by guarded commuting
   faces.  Completed homology still does not recover a marked extension.

## 6. Consequences for the unified lineages

- **Poly complex:** cleared determinant and grove packets are robust
  degree-zero/K-theoretic shadows of the derived carrier, surviving where
  rational graph charts fail.
- **Fold:** endpoint elimination becomes derived composition with trajectory,
  obstruction, determinant, arithmetic, and formal layers.
- **Factorization:** forest terms, Smith/Fitting factors, determinant lines,
  and finite-fibre measures are compatible shadows, while marked extension
  remains extra history.
- **ETP:** proof occurrences can inhabit filtrations and higher composition
  cells; endpoint equality cannot synthesize the missing constructor.
- **EML:** a uniform analytic macro can attach through compatible formal jets,
  but domain, logarithm branch, and convergence remain separate.
- **Work2:** parented squares and higher cells acquire a native homological
  interpretation as filtrations, resolutions, and compactified composition
  boundaries.
- **Object-per-dimension:** homological degree, filtration stage, relation
  rank, and flow-relative rank are now operational axes, not names assigned
  to absolute dimensions.

## 7. Reflective discovery and theorem authority

The homological observer API declares signature, applicability, cost, loss,
and authority.  Adaptive search generalized to held-out residue primes,
primary depths, support placements, network weights, and presentation
splittings.  It generated the Y–Delta and Smith/Fitting review requests and
minimized their zero-pivot and prime-$7$ guards.  Neither entered the theory
until a native proof production and the independent clean-room review were
attached.

Thus reflection is a question generator over the global relation complex,
not its source of truth.

## 8. Exact boundary of Theory 77

Theory 77 does not prove a universal derived stack of all computation, an
arbitrary-submodule algebraization theorem, analytic continuation from formal
data, a shifted-Lagrangian or microlocal equivalence, a Floer spectrum, a
continuum path integral, or a condensed-perfectoid comparison theorem.  It
does supply explicit source objects and comparison maps from which those
questions can now be posed without analogy alone.

> **Freeze evidence, not ontology.**
