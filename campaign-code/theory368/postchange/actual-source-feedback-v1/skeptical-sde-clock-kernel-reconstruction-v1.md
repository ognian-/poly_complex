# Independent explicit heat-kernel and all-clock reconstruction

Private advisory for the existing Gamma-real-normal-matrix-minorization
subtest. The new skeptical-sde-clock-kernel-goal-v1.json was frozen before
this reconstruction. No Source/backend/index, owner, cache, current query,
publication, native output, new facet or incidence is used. Root alone
adjudicates the following mathematical proposal.

## The actual diffusion and its quotient

Fix the actual positive parameters h and ell and the unit-lattice quotient
from root-contact-full-Gamma-trace-proof-v1.md. Set

\[
 \sigma_x=\sqrt{2/(h\ell^2)},\quad
 \sigma_y=\sqrt{2\ell^2/h},\quad \sigma_c=\sqrt{h/2}.
\]

For three independent standard real Brownian motions, define on the
universal cover, starting at (x,y,c),

\[
 X_t=x+\sigma_xB^1_t,\quad Y_t=y+\sigma_yB^2_t,\quad
 C_t=c+\int_0^t X_r\,dY_r+\sigma_cB^3_t.
\]

These paths exist for every finite time. The integral is the actual Ito
integral; the Stratonovich correction vanishes because X and Y have zero
quadratic covariation. Applying Ito to a smooth function gives precisely

\[
 L=\frac{\ell^{-2}}h\partial_x^2+
   \frac{\ell^2}h(\partial_y+x\partial_c)^2+
   \frac h4\partial_c^2=-H.
\]

There is no additional drift: the vector field
\(\partial_y+x\partial_c\) annihilates its own coefficient x.
Starting instead at \((x+a,y+b,c+C+ay)\) translates the entire path by
that same deck element. Its central integral changes by
\(a(Y_t-y)\), giving the correct central endpoint \(C_t+C+aY_t\).
Thus this is the actual quotient diffusion, not a flat-torus surrogate.

With the Heisenberg multiplication
\((x,y,c)(r,s,t)=(x+r,y+s,c+t+xs)\), a path from p is p times a random
increment whose law is independent of p. Each such right translation
on the left lattice quotient preserves Haar: its coordinate Jacobian
is one and the group is unimodular. Averaging gives a conservative,
Haar-invariant Markov operator, hence an L2 contraction. Its density
relative to normalized Haar is the periodization described next.

## Bridge density and explicit lower bound

The joint horizontal endpoint density is

\[
 p_s^{xy}(p,q)=\frac h{4\pi s}
 \exp\left(-\frac h{4s}
 [\ell^2(x_q-x_p)^2+\ell^{-2}(y_q-y_p)^2]\right).
\]

Conditional on those endpoints and their independent horizontal bridges,
the independent central B3 contributes variance hs/2. Writing the actual
horizontal stochastic area as I, the universal-cover density is

\[
 k_s(p,q)=p_s^{xy}(p,q)\,\mathbb E_{\rm bridges}
 \left[(\pi hs)^{-1/2}
 e^{-(c_q-c_p-I)^2/(hs)}\right].
\]

This is a density in dx dy dc, the normalized-Haar coordinate volume,
not in the Riemannian measure of total mass 2 sqrt(h). Using the latter
measure would divide the density and its lower bound by 2 sqrt(h).

The quotient kernel is the nonnegative periodization

\[
 K_s(p,q)=\sum_{a,b,C\in\mathbb Z}
 k_s\bigl(p,(x_q+a,y_q+b,c_q+C+ay_q)\bigr).
\]

Conditional on each horizontal bridge, summing its vertical Gaussian over
C produces the period-one theta density

\[
 \theta_s(r)=\sum_{C\in\mathbb Z}(\pi hs)^{-1/2}
                      e^{-(r+C)^2/(hs)}.
\]

For every real r, one integer has absolute displacement at most one half,
so
\(\theta_s(r)\ge(\pi hs)^{-1/2}e^{-1/(4hs)}\).
No bounded-area hypothesis is needed: this lower bound is independent
of the arbitrary bridge-area shift. Retain just a=b=0 and represent p,q
in the actual fundamental box with x,y in [0,1). Their two horizontal
displacements have absolute value at most one. Consequently

\[
 K_s(p,q)\ge m_s=
 \frac h{4\pi s\sqrt{\pi hs}}
 \exp\left[-\frac{h(\ell^2+\ell^{-2})+h^{-1}}{4s}\right]>0.
\]

For 0<a<b and every s in [a,b], this yields

\[
 m_{a,b}=\frac h{4\pi b\sqrt{\pi hb}}
 \exp\left[-\frac{h(\ell^2+\ell^{-2})+h^{-1}}{4a}\right]>0.
\]

The endpoints of the fundamental box have alternate representatives;
the deck-invariant kernel gives the same value there. The estimate is
global on the compact quotient.

## Upper bound, continuity, and same closed operator

The Gaussian Fourier series, obtained by its elementary Fourier integral,
is
\(\theta_s(r)=\sum_{k\in\mathbb Z}
 e^{-\pi^2hs k^2}e^{2\pi ikr}\).
It gives
\(\theta_s(r)\le1+(\pi hs)^{-1/2}\), since the positive decreasing
Gaussian sum is bounded by its integral plus its zero term. On any
closed positive-time interval, this bound and the two horizontal
Gaussian sums make the full periodization locally uniformly convergent.

Continuity is also explicit rather than inferred from the spectrum.
Conditional horizontal paths are linear interpolations plus independent
standard Brownian bridges. If
\(\Delta x=x_q-x_p\), \(\Delta y=y_q-y_p\), then their area is

\[
 I=x_p\Delta y+\tfrac12\Delta x\Delta y
  +\frac{\sigma_x\Delta y}{s}\int_0^s\beta^1_rdr
  -\frac{\sigma_y\Delta x}{s}\int_0^s\beta^2_rdr
  +\sigma_x\sigma_y\int_0^s\beta^1_r d\beta^2_r.
\]

The bridge integral has finite moments, as can be seen by expressing
both bridges as Brownian paths minus their endpoint interpolation.
Scaling a single bridge on [0,1] realizes this expression continuously
in the endpoints and positive s. The continuous bounded theta density
passes through the expectation by dominated convergence. The uniform
horizontal-sum tail then gives continuity of K_s on the quotient and
positive-time intervals. Higher endpoint derivatives can also be
controlled by the Fourier series and Gaussian bridge moments, but
continuity is sufficient here. The kernel is conservative from the
projected process, with integral one, and has the semigroup law by
independent increments of the universal process.

The same-H assertion avoids an unnamed core-uniqueness theorem.
Take every actual smooth eigenfunction phi from the complete pinned
decomposition, with H phi=lambda phi. Compactness bounds the coefficients
needed for Ito. Its expectation obeys
\(P_s\phi=\phi-\lambda\int_0^sP_r\phi\,dr\), hence
\(P_s\phi=e^{-s\lambda}\phi\).
Haar invariance gives L2 contraction and the pinned eigenfunctions form
a complete orthonormal basis. Thus the diffusion semigroup equals the
spectral \(e^{-sH}\) on all L2, with the same nonnegative self-adjoint
closure. In particular it is symmetric. This is an operator
identification, not a lower bound inferred from an eigenvalue count.

## Explicit all-clock interval mass without a finite mean

Let eta_u be the actual positive probability clock law with Laplace
transform \(L_u(t)=e^{-u\Psi(t)}\), for u>0. The established identity gives

\[
 \Psi(t)\ge\tfrac12\log(3t/4)+\gamma,\qquad
 \Psi(t)\le\frac{\pi\sqrt{3t}}4.
\]

The upper bound follows independently from
\(\Psi(t)=(b/2)\int_0^\infty e^{-br}\log(1+r^{-2})dr\),
\(b=\sqrt{3t}/2\), and that logarithm's integral equal to pi. Choose

\[
 \lambda=\max\left(1,\frac43
       e^{2(\log16/u-\gamma)}\right),\qquad
 a=\frac{\log4}{\lambda}>0.
\]

Then \(u\Psi(\lambda)\ge\log16\), so \(L_u(\lambda)\le1/16\).
Markov's inequality for \(e^{-\lambda S}\) gives

\[
 \mathbb P(S<a)\le e^{\lambda a}L_u(\lambda)\le1/4.
\]

Next put

\[
 \mu=\frac1{12\pi^2u^2},\qquad
 b=\max(2a,\log2/\mu).
\]

The upper bound yields \(u\Psi(\mu)\le1/8\), hence
\(1-L_u(\mu)\le1/8\).
On S>b, \(1-e^{-\mu S}\ge1-e^{-\mu b}\ge1/2\).
Therefore \(\mathbb P(S>b)\le1/4\) and
\(\eta_u([a,b])\ge1/2\) for every u>0, with b>a. These estimates use
bounded Laplace observables and do not assume a first moment. In fact,
the preceding independent reconstruction proves that this first
moment is infinite for every positive u.

The subordinated kernel, as a nonnegative measurable extended integral,
satisfies

\[
 K_u^\Gamma(p,q)=\int K_s(p,q)\eta_u(ds)\ge\tfrac12m_{a,b}.
\]

Its integral in q is one by Tonelli; it may be infinite on a diagonal
null set. Choosing \(c_u=\min(1/4,m_{a,b}/4)>0\) gives the normal
conditional minorization

\[
 T_u\otimes\mathrm{id}_{M_k}
  =c_u E+(1-c_u)Q_u,\qquad E(f)=\int f\,d\mathrm{Haar}.
\]

Q_u is normal, unital, completely positive and Haar-trace-preserving,
and \(EQ_u=Q_uE=E\). Subtracting c_u from the scalar kernel leaves a
nonnegative kernel, the explicit CP producer at every finite matrix
amplification. Symmetry identifies its density predual with the same
map. The fixed conditional E, support and spectral-truncation argument
in the full independent reconstruction then proves, for every normal
state density, the extended estimate

\[
 D((T_u\otimes\mathrm{id})\rho\Vert E\rho)
       \le(1-c_u)D(\rho\Vert E\rho).
\]

## Falsifiers, authority, and reopening guards

The candidate lower bound and clock-mass constants survive this
reconstruction. They supply the missing receiver-local heat-kernel
premise in a written argument; numerical effectivity is limited by
potentially very small exponentials. No floating-point evaluation or
native executor was used or claimed.

Continuity and boundedness here concern heat K_s at each strictly
positive s. They do not imply a continuous bounded Gamma kernel for
all u>0. The pinned trace divergence for u<=3 excludes a continuous
positive-type Gamma kernel with finite diagonal integral in those
clocks. Nor is c_u uniform as u approaches zero. The infinite clock
mean invalidates finite-mean shortcuts. The constant matrix-density
hostile still excludes replacement of E by the full scalar-state
expectation; and the deck-sign sector has no scalar unit/Markov algebra
and does not inherit this minorization.

These remain independently reconstructed proposed consequences for the
same pending subtest. An original nonscalar von Neumann/RDIC state map,
original81 adapter, primitive-marked cover map, quantitative infinitesimal
MLSI, optimal entropy coefficient and complex-time bounded analyticity
are separate watched producers. Retain every parent and completion test.
A useful next probe is a reviewed quantitative evaluation of c_u at
selected fixed geometry/clock parameters, then an actual typed
conditional-expectation adapter to the original receiver. Neither is
manufactured by this proof.
