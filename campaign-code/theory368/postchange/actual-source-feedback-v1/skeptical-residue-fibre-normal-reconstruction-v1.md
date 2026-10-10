# Skeptical reconstruction of three retained contact/Gamma refinements

Advisory reconstruction by `/root/t368_supplement_trajectory_exporter`.
The scope and exact inputs were frozen in
`skeptical-residue-fibre-normal-goal-v1.json` before this reconstruction.
Only the already registered residue, even-fibre/spin, and normal-matrix
minorization subtests are considered. Root alone adjudicates. No current
publication, native port, broad-parent closure, new facet or incidence is
changed. The running Source owner is not queried or imported.

## 1. Counting and the critical residue

Retain the exact signed central spectrum from the pinned full-Gamma proof:

\[
 \lambda_{n,j}=\pi^2h n^2+\frac{2\pi |n|}{h}(2j+1),\qquad
 n\ne0,\ j\ge0,
\]

with multiplicity \(|n|\) in each signed sector. We count eigenvalues
**at most** \(\Lambda\). Put
\(M=\lfloor\sqrt\Lambda/(\pi\sqrt h)\rfloor\) and
\(A_n=h\Lambda/(4\pi n)-\pi h^2n/4\). For \(1\le n\le M\),
\(A_n\ge0\), and the number of nonnegative integers satisfying
\(j+1/2\le A_n\) is exactly \(\lfloor A_n+1/2\rfloor\).
This formula includes equality at a ground state and gives zero when
\(0\le A_n<1/2\). Therefore

\[
 N_c(\Lambda)=2\sum_{n=1}^M n\lfloor A_n+1/2\rfloor.
\]

The floor error \(\lfloor A+1/2\rfloor-A\) lies in \((-1/2,1/2]\).
The total error has absolute value at most \(M(M+1)/2\). Thus

\[
 N_c(\Lambda)=\frac{h\Lambda}{2\pi}M
 -\frac{\pi h^2}{2}\frac{M(M+1)(2M+1)}6+O_h(\Lambda)
 =a\Lambda^{3/2}+O_h(\Lambda),\quad
 a=\frac{\sqrt h}{3\pi^2}.
\]

The zerocentral lattice ellipse is bounded by its surrounding rectangular
lattice box, hence contributes \(O_{h,\ell}(1+\Lambda)\). Removing the
single constant mode gives a positive counting function
\(N(\Lambda)=a\Lambda^{3/2}+O_{h,\ell}(1+\Lambda)\).
There is no use of a geometric Weyl theorem.

For \(p>3/2\), split off finitely many eigenvalues below one. Stieltjes
integration of the remaining counting function gives

\[
 Z(p)=\sum_{\lambda>0}\lambda^{-p}
 =\frac{pa}{p-3/2}+O(1)\qquad(p\downarrow3/2).
\]

The error is uniformly bounded for \(p\) in a fixed right neighborhood of
\(3/2\): its integral is bounded by a constant times
\(\int_1^\infty \Lambda^{-p}\,d\Lambda\).
Consequently \((u-3)Z(u/2)\to3a\). The factor two from
\(u-3=2(p-3/2)\) is essential.

The actual unchanged clock satisfies

\[
 e^{-u\Psi(\lambda)}=C(u)\lambda^{-u/2}e^{-uR(\lambda)},\quad
 C(u)=e^{-u\gamma}(3/4)^{-u/2},\quad
 0<R(\lambda)\le4/(3\lambda).
\]

For \(3\le u\le3+\varepsilon\) and \(\lambda\ge1\),
\(0\le1-e^{-uR(\lambda)}\le4(3+\varepsilon)/(3\lambda)\).
The resulting trace difference is bounded by a constant times
\(\sum\lambda^{-5/2}<\infty\), uniformly in that clock interval.
The finitely many positive eigenvalues below one are controlled by the
fixed positive gap. The constant eigenfunction contributes no residue.
This establishes the candidate's exact receiver-local coefficient:

\[
 \lim_{u\downarrow3}(u-3)\operatorname{Tr}_{L^2(N,\mathrm{Haar})}T_u
 =\frac{\sqrt h}{\pi^2}e^{-3\gamma}(4/3)^{3/2}.
\]

The coefficient is independent of \(\ell\) at fixed \(h\). It equals
\(\operatorname{Vol}_g(N)C(3)/(2\pi^2)\); normalizing the Hilbert-space
measure does not change eigenvalue multiplicities or its operator trace.
For an explicit separation, at \(h=1\), \(\ell=1\) the spectral gap is
\(\pi^2+2\pi\); at \(\ell=2\) it is \(\pi^2\). Both metric volumes
and critical residues agree. No gap, entropy constant, or time-uniform
Ricci estimate follows from equality of residues.

The rational check uses \(\pi h^2=4\), for which the scaled spectrum is
\(n^2+nj+n/2\). It tests literal cutoff equality, both signs, the floor
bound and even-sector counting. These finite checks are companion
arithmetic evidence; the written limiting argument supplies the analytic
conclusion proposed for root review.

## 2. Degree-two circle cover, changed target metric, and spin

The source and target lattice groups have central cocycles respectively
\(ab'\) and \(2ab'\). The map
\(F(x,y,c)=(x,y,2c)\) intertwines them by sending the source central
integer \(C\) to \(2C\). Its image is the subgroup with even target
central coordinate, of index two. On the quotient it is an unramified
two-sheeted circle-bundle cover, with deck involution \(c\mapsto c+1/2\).
The primitive source central generator maps to the square of the target
generator. Indeed the target first integral homology has the torsion
summand \(\mathbb Z/2\), whereas the primitive source has none.

With \(\alpha'=dc'-2x\,dy\), \(F^*\alpha'=2\alpha\). Choosing

\[
 g'=h\ell^2dx^2+h\ell^{-2}dy^2+h^{-1}(\alpha')^2
\]

gives \(F^*g'=g\), and \(d\mathrm{vol}_{g'}=\sqrt h\,dx\,dy\,dc'\).
The target operator has the actual horizontal field
\(\partial_y+2x\partial_{c'}\) and vertical coefficient \(h\).
Its nonzero central sectors have

\[
 \lambda'_{n,j}=4\pi^2hn^2+\frac{4\pi|n|}{h}(2j+1),
 \qquad\text{multiplicity }2|n|\text{ in each sign}.
\]

Unfolding uses residues modulo \(2|n|\). This is precisely the source
sector \(2n\), with its full multiplicity; the base-torus sectors agree.
Probability-Haar pullback is an isometric injection onto deck-invariant
functions. On this subspace it intertwines the closed heat operators and
their spectral Gamma functions. It is not onto the full source Hilbert
space and does not identify the two full Hilbert traces. The same counting
argument yields half the source leading counting coefficient and half its
critical residue, with the unchanged threshold \(u>3\).

This is distinct from the holomorphic compactification map
\(P(\mathcal O\oplus L)\to P(\mathcal O\oplus L^2)\): in fibre charts
it is \(v\mapsto v^2\) and is ramified at both sections. Its differential
kills the vertical tangent there. Every smooth target Kähler form has a
degenerate vertical pullback at those sections, so it cannot globally
pull back to the positive source Kähler form.

Use the **line** projectivization convention, and set
\(\xi=c_1(\mathcal O_{S'}(1))\), the dual of the tautological line.
The exact relative tangent formula gives

\[
 c_1(TS')=2\xi+2\pi^*c_1(L),\qquad w_2(TS')=0.
\]

At the zero section \(\xi=0\), the normal degree is \(+2\); at infinity
\(\xi=-2\pi^*c_1(L)\), the normal degree is \(-2\). These checks fix
the sign in the actual two-chart convention. The quotient convention
instead gives \(2\xi'-2\pi^*c_1(L)\), still even. Spin structures are
choices: the carrier has four, and \(S^1\times S'\) has eight, as torsors
for their respective \(H^1(-;\mathbb Z/2)\). No brane or Floer choice is
supplied by vanishing of \(w_2\).

There is also a concrete **independent target Kähler construction** in the
actual Ricci range \(h\ge1\), without using a square-pullback identity.
Set \(q=\ell^{-2}\), choose the squared Hermitian line metric
\(H_2=e^{-4\pi x^2/q}\), and put
\(\rho'=H_2|v'|^2\), \(s'=\tfrac12\log\rho'\).
The actual complex coframe gives

\[
 i\partial\bar\partial s'=-2\pi\omega_0,\qquad
 i\partial s'\wedge\bar\partial s'=\pi\,ds'\wedge\alpha'.
\]

For \(a>2A>0\), take

\[
 \omega'=(a-2A\tanh s')\omega_0
       +A\operatorname{sech}^2(s')\,ds'\wedge\alpha'.
\]

Its zero and infinity chart expressions are respectively
\((a+2A)\omega_0+(A/\pi)i\partial\bar\partial\log(1+\rho')\)
and
\((a-2A)\omega_0+(A/\pi)i\partial\bar\partial\log(1+\rho'^{-1})\).
They glue exactly, extend smoothly and positively across both sections,
and give a closed form of type \((1,1)\). At \(s'=0\) the induced metric is
\(a\ell^2dx^2+a\ell^{-2}dy^2+2\pi A(\alpha')^2\).
Thus \(a=h\), \(A=1/(2\pi h)\) produces the desired target metric whenever
\(h^2>1/\pi\), in particular for all retained Ricci \(h\ge1\).
For arbitrary smaller positive \(h\), this particular profile is not
claimed positive; a changed profile remains a separate operand.

The target fibre area is \(2A=1/(\pi h)\). Its degree-two projective
pullback has fibre area \(2/(\pi h)\), whereas the published source
profile has area \(4/(\pi h)\). The local metric equality on the unit
circle therefore coexists with a global cohomological mismatch.
The target moment \(A\tanh s'\) and period-one circle action give an
actual smooth compact moment graph by the same explicit signed pullback
calculation, now on the spin target. The circle-cover intertwiner uses
doubling of the acting circle and keeps that generator change explicit.

The doubled theta section has divisor \(2[p]\), not two automatically
distinct simple points. The algebraic divisor line is \(\mathcal O_E(2[p])\)
over \(\mathbb C\). The Nielsen flat-line/two-torsion normalization,
primitive original marked chain, original81 expectation, categorical
comparison and Hodge target-cycle adapters are still missing.

## 3. Conditional normal-matrix minorization and entropy

The argument is conditional on the **same** closed elliptic operator,
metric, Haar measure and a continuous strictly positive heat kernel for
positive time. Spectrum and a gap alone do not certify this pointwise
input. The root candidate correctly exposes it instead of inferring it.

Let \(\eta_u\) be the probability heat-time law for the retained Bernstein
clock. Its Laplace transform tends to zero as \(\lambda\to\infty\), so
dominated convergence gives \(\eta_u(\{0\})=0\). The increasing union of
intervals \([1/m,m]\) covers \((0,\infty)\); some bounded positive-time
interval has positive mass for every fixed \(u>0\).
Continuity and strict positivity of the named heat kernel on that compact
interval give \(m_{a,b}>0\) and \(c_u=\eta_u([a,b])m_{a,b}>0\).
Choose \(0<c<\min(c_u,1)\). The subordinated transition measure then
dominates \(c\,d\mathrm{Haar}\). The remainder is a positive stationary
Markov kernel. Integration acts entrywise on matrices, yielding normal
UCP trace-preserving maps at every finite matrix size, with the same
dimension-independent \(c\):

\[
 P_u=cE+(1-c)Q_u,\qquad EQ_u=Q_uE=E.
\]

Here \(E\) keeps the constant matrix, not just its scalar trace. Heat
self-adjointness makes these kernels symmetric, so the predual density
map is represented by the same \(P_u\). More generally one must use the
actual predual rather than silently writing a Heisenberg map on densities.

No finite first heat-time moment is available. In fact, writing
\(b=\sqrt{3\lambda}/2\) and scaling \(z=bt\) gives

\[
 \Psi(\lambda)=\frac b2\int_0^\infty e^{-bt}\log(1+t^{-2})dt,
 \quad \int_0^\infty\log(1+t^{-2})dt=\pi.
\]

The last integral follows by integration by parts. Dominated convergence
gives \(\Psi(\lambda)/\sqrt\lambda\to\pi\sqrt3/4\) at zero.
Hence \((1-e^{-u\Psi(\lambda)})/\lambda\to\infty\) for every \(u>0\).
Monotone convergence in the Laplace formula proves
\(\int s\,\eta_u(ds)=\infty\). The bounded-interval argument is therefore
the relevant producer; a finite-mean proof would fail.

For an arbitrary normal state on \(M_k(L^\infty(N))\), write its positive
\(L^1\) density as \(\rho\) and \(M=E\rho\). Let \(e\) be the support
projection of the constant finite matrix \(M\). Positivity of the integral
implies \(\rho=e\rho e\) almost everywhere. On this corner \(M\) is
strictly positive, so \(\log M\) is bounded. Define the possibly infinite
conditional relative entropy

\[
 D(\rho\Vert M)=\tau(\rho\log\rho)-\tau(\rho\log M).
\]

For bounded densities, matrix Jensen for the operator-convex function
\(f(t)=t\log t\), trace preservation, and preservation of constant matrices
give \(D(Q_u\rho\Vert M)\le D(\rho\Vert M)\). Operator convexity can be
checked through
\(t\log t=\int_0^\infty[t/(1+s)-t/(t+s)]ds\), using convexity of the
matrix inverse for the last term. Convexity in the first state with fixed
\(M\), and \(P_u\rho=cM+(1-c)Q_u\rho\), now give

\[
 D(P_u\rho\Vert E\rho)\le(1-c)D(\rho\Vert E\rho).
\]

The extension to all normal states is explicit. Put
\(\rho_r=\min(\rho,re)\), \(z_r=\tau\rho_r\),
\(\widehat\rho_r=\rho_r/z_r\), and \(M_r=E\widehat\rho_r\).
Then \(z_r\uparrow1\), \(\widehat\rho_r\to\rho\) in \(L^1\), and
\(M_r\to M\) in finite-dimensional norm. Eventually \(M_r\) is bounded
below on \(e\) uniformly, so \(\log M_r\to\log M\) in norm.
For \(r\ge1\), the negative entropy integrand is unchanged by truncation,
while the positive part increases; normalization contributes
\(-\log z_r\). Thus
\(D(\widehat\rho_r\Vert M_r)\to D(\rho\Vert M)\), including infinity.
The density map is \(L^1\)-contractive. Finite-matrix continuity followed
by Fatou, using the uniform lower bound for \(t\log t\), gives lower
semicontinuity on its left side. Passing to the limit establishes the
displayed inequality for every normal state. An infinite right side is
understood in the extended sense, not as a finite entropy estimate.

The scalar-state hostile is exact. For a constant normalized matrix density
\(\rho=\operatorname{diag}(2,0)\), \(P_u\rho=E\rho=\rho\), whereas the
full scalar expectation gives \(I\). Then \(P_u\rho-cI\) has eigenvalue
\(-c<0\) for every \(c>0\). Scalar full-matrix minorization and strict
entropy contraction to that scalar state are false.

Nor can these minorization constants be uniformly bounded below as
\(u\downarrow0\). Strong \(L^1\) continuity applied to a nontrivial
indicator \(1_A\) would contradict the positive lower mass outside
\(A\) forced by such a uniform constant. Fixed-channel iteration gives
\((1-c)^n\) conditional entropy contraction; it does not supply an
infinitesimal MLSI, optimal constant, weak-star analytic sector, original
deck/group-von-Neumann adapter or matrix-coupled physical forcing theorem.

## Persistent residuals and reopening probes

1. Residue: retain the exact coefficient as a proposed receiver-local
   consequence; next verify its naturality under an actual marked
   trace/state transport. Uniform degenerating metrics and original81
   transport remain open.
2. Even fibre/spin: retain the actual changed target, degree2 map, independent
   compact profile and spin-choice debt. Next build the line-square/theta
   normalization and marked chain map, and compare the target moment graph
   with the declared categorical background. Global square-pullback Kähler
   equality is excluded by the explicit branch/area hostile.
3. Normal matrix: retain the conditional all-normal-state argument, with
   the same-H pointwise kernel premise explicit. Next supply a pinned
   heat-kernel construction/positivity estimate and a positive-time clock
   mass bound to make \(c\) quantitative; then test an actual original
   nonscalar receiver adapter. Scalar mixing and finite-mean shortcuts
   remain excluded.

All three are refinements of existing pending subtests. Their broader
parents and original completion tests remain pending. The fourth existing
divisor-cycle comparison is not silently discharged by \(\mathcal O_E(2[p])\).
