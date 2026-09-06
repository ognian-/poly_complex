# Theory 83 — Defect-completed correspondences and the irreducibility of admissibility

Status: proved for finite prescribed-marginal receivers, the frozen
marked-grove corpus, abstract Schur/Newton/isotypic/determinant reductions,
and the six-axis comparison packet; open on the selected painted analytic
family, geometric secondary counts, stable framing, and unrestricted
marked-grove stability. Date: 2026-09-06.

## 1. A receiver is a linear complex plus a cone

For a finite bipartite support \(G\subseteq X\times Y\), let

\[
 A_G:\mathbb Q^{E(G)}\longrightarrow\mathbb Q^X\oplus\mathbb Q^Y
\tag{83.1}
\]

send an edge to the sum of its endpoints. If \(G\) has \(c\) connected
components, including isolated vertices, then

\[
 \operatorname{rank}A_G=|X|+|Y|-c,
\]

\[
 \dim\ker A_G=|E|-|X|-|Y|+c,
 \qquad
 \dim\operatorname{coker}A_G=c.
\tag{83.2}
\]

A target \((a,b)\) is in the rational image precisely when left and right
mass agree on every component. This describes signed transports. For
nonnegative rational marginals of equal total mass, a nonnegative transport
exists precisely when

\[
 a(S)\le b(N(S))\qquad(S\subseteq X).
\tag{83.3}
\]

Thus the homological obstruction and the Hall--Farkas obstruction are
different typed data: the former is linear, while the latter belongs to an
admissibility cone.

## 2. Natural selection curves, but parented composition is strict

Whenever the transportation polytope \(\mathcal T_G(a,b)\) is nonempty,
its vertex average

\[
 W_G(a,b)=\frac1{|V_G(a,b)|}\sum_{v\in V_G(a,b)}v
\tag{83.4}
\]

is a rational receiver natural under typed shore relabellings. Given
receivers \(W(x,y)\), \(V(y,z)\) with positive common marginal \(b\), the
joint-history cell

\[
 J(x,y,z)=\frac{W(x,y)V(y,z)}{b_y}
\tag{83.5}
\]

composes strictly and retains both parent transports. Marginalizing \(y\)
is its fold.

The selector (83.4) need not preserve that fold. Its defect

\[
 \kappa(f,g)=s(f)\star s(g)-s(fg)\in\ker A_{fg}
\tag{83.6}
\]

is a zero-marginal circulation satisfying

\[
 \kappa(fg,h)+\kappa(f,g)\star s(h)
 =\kappa(f,gh)+s(f)\star\kappa(g,h).
\tag{83.7}
\]

Hence naturality and functoriality are different ranks. The first tested
nonzero curvature occurs on a \(2\times3\times2\) support; every tested
active \(2\times2\) pair is flat.

Conditional expectation supplies a compatible metric residual. With
\(T:L^2(a)\to L^2(b)\), put \(R_W=I-T^*T\). Then

\[
 \langle f,R_Wf\rangle
 =\mathbb E[\operatorname{Var}(f(X)\mid Y)]\ge0,
 \qquad
 \operatorname{rank}R_W=|X|-c,
\tag{83.8}
\]

and parented composition obeys

\[
 R_{XZ}=R_{XY}+T_{XY}^*R_{YZ}T_{XY}.
\tag{83.9}
\]

The joint history therefore carries both coherent selector curvature and
positive information loss; neither is visible from outer marginals alone.

## 3. Marked-grove stability has an exact guarded boundary

Let \(\mathcal B\) be a homogeneous marked-grove support. If a full-row-rank
real matrix \(A\) has maximal minors

\[
 |\det A_B|=\begin{cases}1,&B\in\mathcal B,\\0,&B\notin\mathcal B,
 \end{cases}
\tag{83.10}
\]

then Cauchy--Binet gives

\[
 \sum_{B\in\mathcal B}z^B
 =\det(A\operatorname{diag}(z)A^T).
\tag{83.11}
\]

The imaginary part is positive definite when every
\(\operatorname{Im}z_e>0\), so (83.11) is real stable and every positive
external-field measure is strongly Rayleigh.

For

\[
 f=A+x_iB+x_jC+x_ix_jD,
\]

the exact Rayleigh difference is

\[
 \Delta_{ij}f=BC-AD.
\tag{83.12}
\]

A negative value at a positive field refutes stability. On the
prospectively frozen corpus, 215 distinct supports (378 ensembles) satisfy
(83.10); the remaining 47 supports (58 ensembles) each have both a failed
basis exchange and a negative unit-field value of (83.12). This partitions
all 262 supports and 436 ensembles. It does not assert that basis exchange
characterizes arbitrary marked-grove stability.

## 4. The painted horn becomes a dependency complex

After rescaled slow/fast splitting and removal of matching modes, write

\[
 D=\begin{pmatrix}A&B\\C&F\end{pmatrix},
 \qquad S=A-BF^{-1}C.
\]

If \(F\) and \(S\) are invertible, then

\[
 D^{-1}=\begin{pmatrix}
 S^{-1}&-S^{-1}BF^{-1}\\
 -F^{-1}CS^{-1}&F^{-1}+F^{-1}CS^{-1}BF^{-1}
 \end{pmatrix}.
\tag{83.13}
\]

After chart, fast-inverse, and coupling bounds, PA-LIN is therefore one
actual uniform reduced Schur gap. Pointwise invertibility does not imply
this gap: \(\operatorname{diag}(t,1)^{-1}\) grows like \(t^{-1}\).

If \(DF(x_0)\) has right inverse norm at most \(C\), the derivative is
\(L\)-Lipschitz, and \(\|F(x_0)\|\le R\), the Newton map on the right-inverse
slice is contractive in radius \(\rho=2CR\) whenever

\[
 2C^2LR\le\frac12.
\tag{83.14}
\]

For \(R\le A\varepsilon^\alpha\), one exact sufficient scale is

\[
 \varepsilon_0=\min\{\varepsilon_{\rm cap},
 (4AC^2L)^{-1/\alpha}\}.
\tag{83.15}
\]

Consequently PA-NL reduces to an approximate-map residual, a uniform
quadratic estimate, a positive chart radius, and PA-LIN on the selected
family.

For a \(\mathbb Z_2\)-equivariant operator, the domain and target split into
signed summands. Surjectivity is equivalent to surjectivity of both blocks,
and the uniform gap is

\[
 \gamma_{\mathbb Z_2}=\min\{\gamma_+,\gamma_-\}.
\tag{83.16}
\]

A right inverse of the same equivariant operator can be averaged
equivariantly; perturbation data for another operator cannot. The
spin/domain/determinant character remains an independent orientation input.

Finally, a determinant vertex square is coherent exactly when

\[
 \operatorname{sgn}\det T\;\operatorname{sgn}\det R
 =\operatorname{sgn}\det L\;\operatorname{sgn}\det B.
\tag{83.17}
\]

Five such squares plus the fixed anchor suffice around the hexagon. The
criterion is executable and rejects a one-arrow sign mutation, but the
twenty actual gluing transitions are not yet constructed.

These reductions turn the four historical labels into six productions over
ten primitive leaves:

\[
\begin{array}{c}
\text{four linear leaves}\to\mathrm{PA\!-!LIN},\\
\mathrm{PA\!-!LIN}+\text{three nonlinear leaves}\to\mathrm{PA\!-!NL},\\
\mathrm{PA\!-!LIN}+\text{family scope}+\text{character}\to\mathrm{PA\!-!Z2},\\
\mathrm{PA\!-!LIN}+\mathrm{PA\!-!NL}+\text{transitions}\to\mathrm{DET5}.
\end{array}
\tag{83.18}
\]

Only all four outputs authorize the painted filler. None of the ten leaves
is currently closed on the actual family; the live constructor therefore
returns a horn, not a filler.

## 5. Secondary curvature is a gauge presentation

For comparison maps \(P,C\) and loop operators \(K_D,K_M,K_F\), define

\[
 \kappa_{DM}=K_MP-PK_D,
 \quad \kappa_{MF}=K_FC-CK_M,
 \quad \kappa_{DF}=K_FCP-CPK_D.
\tag{83.19}
\]

Changing \(K_M\) to \(K_M+H\) changes the first two defects by
\(HP\) and \(-CH\) and leaves \(\kappa_{DF}\) fixed. Moreover,

\[
 \boxed{\kappa_{DF}=\kappa_{MF}P+C\kappa_{DM}.}
\tag{83.20}
\]

Thus the split pair is an affine gauge presentation of the direct folded
curvature. Once geometry chooses \(K_M\), SEC-DM and SEC-MF remain literal
tests. An oriented chain complex still does not supply a stable realization:
\(\mathbb CP^2\) and \(S^2\vee S^4\) have the same cellular chain groups and
differentials but are separated by the stable Hopf attachment and
\(Sq^2\). The current painted data therefore authorize no Floer spectrum.

## 6. The common object is a defect packet, not a bare complex

The receiver, painted, and secondary lanes admit the typed packet

\[
 \boxed{\mathfrak D=(C_\bullet,\mathcal A,\rho,
 \det C_\bullet,\partial,\Gamma),}
\tag{83.21}
\]

where the entries are a two-term linear complex, admissibility structure,
symmetry representation, determinant line, relative boundary, and guards.
For a finite equivariant complex \(D:X_0\to X_1\),

\[
 \det X_0\otimes(\det X_1)^\vee
 \cong\det H_0\otimes(\det H_1)^\vee,
\tag{83.22}
\]

and the raw and homology determinant characters agree. Index and determinant
are additive and tensor-multiplicative under direct sum. This is the common
equivariant determinant-homology core.

That core is not conservative. On the three-edge support

\[
 E=\{(0,0),(1,0),(1,1)\},
\]

the targets

\[
 (1/3,2/3;2/3,1/3),
 \qquad(2/3,1/3;1/3,2/3)
\tag{83.23}
\]

both have zero component-cokernel class and unique signed solutions

\[
 (1/3,1/3,1/3),
 \qquad(2/3,-1/3,2/3).
\tag{83.24}
\]

Their Hall slacks at \(\{0\}\) are \(1/3\) and \(-1/3\). Therefore no
adapter through only linear homology, index, symmetry, and determinant data
can decide admissibility.

Five packet axes support exact structural comparison at the tested
resolution. Relative curvature also has a common *cell shape*: two compared
composites, a vertical or closed defect, triple coherence, and retained
choice history. But receiver curvature is circulation-valued and secondary
curvature is closed-Hom-valued with a different gauge action. Their values
are not identified.

This proves the scoped defect-completed correspondence theorem:

\[
\boxed{
 \text{common linear/determinant/boundary shape}
 +\text{ retained admissibility and curvature residuals}.}
\tag{83.25}
\]

The maximality claim is only over the six tested axes and named adapters.

## 7. Prospective reflection is useful but nonauthoritative

The campaign froze its split, constructors, grammar, and observer costs
before developing the mathematics. Adding only 25 proof-linked productions
to the old 387-production grammar yielded, on sealed holdouts,

\[
\begin{array}{c|c}
\text{measurement}&\text{value}\\ \hline
\text{new reachable target queries}&70\\
\text{infeasible selector routes rejected}&4\\
\text{painted residuals retained}&12\\
\text{arithmetic curvature review requests}&10\\
\text{forbidden filler or spectrum routes}&0.
\end{array}
\tag{83.26}
\]

Seven schema charts store 44 derivations in place of 432 repeated instances,
saving 388 while deleting no proof path. Fifteen prospective attacks and
twenty independent cleanroom attacks are rejected. Search exposes and packs
relations; native proof and reconstruction alone ingest them.

## 8. Unified consequence

Theory 83 supplies the global route

\[
\boxed{
\begin{aligned}
\text{poly support/factorization}
&\longrightarrow\text{admissible correspondence}\\
&\longrightarrow\text{parented fold and metric residual}\\
&\longrightarrow\text{equivariant determinant core}\\
&\longrightarrow\text{relative defect cell}\\
&\longrightarrow\text{guarded reflective chart}.
\end{aligned}}
\tag{83.27}
\]

- **Poly and factorization** gain a complete guarded stability fork and a
  determinant realization of every positive frozen case.
- **Fold** gains strict joint-history composition, positive residual transfer,
  selector-curvature coherence, and the gauge-invariant secondary total.
- **ETP** gains a multi-axis defect object whose operation and admissibility
  decorations cannot be recovered from its linear shadow.
- **Object-per-dimension** gains two independent rank ladders: existence
  obstruction versus section curvature, and analytic leaves versus the
  filler authority cell.
- **Work2** gains an exact gauge law and a sharp stable-realization boundary.
- **Metrics** gain conditional variance, Rayleigh difference, Schur gap, and
  Newton radius as compatible but noninterchangeable residual observers.
- **EML** gains a guarded correspondence/dependency interface; no new
  elementary-function identity is asserted.
- **Reflection** gains 25 certified productions and a lossless chart, while
  theorem authority remains outside search.

The next analytic work is no longer “prove PA-LIN/PA-NL/PA-Z2/DET5” as four
opaque tasks. It is to construct the actual selected-family chart, fast and
coupling estimates, reduced gap, approximate maps, quadratic radius,
equivariant family/character, and determinant transitions. In parallel, the
finite frontier is to find a presentation-level curvature law and test
whether the marked-grove stability dichotomy extends beyond the frozen
corpus.

> **Freeze evidence, not ontology.**
