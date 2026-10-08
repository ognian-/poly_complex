# Positive clock and the source resolvent convention

This fresh source-adapter reconstruction uses the original Psi, not the
stable-clock examples of 2609.23481. It challenges the root Mellin proof only
at its declared probability-clock premise. The root proof's two-sided moment
strip and contour argument are compatible with the representation below.

Let beta(x)=4x^2/3. Positive Tonelli and
`log(1+a/beta)=integral_0^infty (1-e^{-at}) e^{-beta t} dt/t` give

`Psi(a)=integral_0^infty (1-e^{-at}) nu(t) dt`,

`nu(t)= (1/(2t)) integral_0^infty e^{-x} e^{-4x^2 t/3} dx`.

For 0<t<=1, nu(t)<=1/(2t); for t>=1, discarding e^-x and substituting
y=sqrt(t)x bounds it by C t^-3/2, with a finite Gaussian constant C.
Thus `integral min(1,t) nu(t) dt<infty`. The Levy-Khintchine construction
therefore supplies, for every u>0, a probability subordinator S_u with
Laplace transform exp(-u Psi(a)), zero killing and zero drift. This is a
written analytic construction, not a native random sampler. Since Psi(a)
diverges as a tends to infinity, S_u>0 almost surely. Infinite first moment
and the sharp positive-moment bound remain as in the root proof.

The *rate* Thorin measure is the pushforward of e^-x dx/2 by beta(x):
`tau(d beta)=sqrt(3)/(8 sqrt(beta)) exp(-sqrt(3 beta)/2) d beta`.
Its total mass is 1/2. In source2609.24681's *scale* convention the atom/point
parameter is s=1/beta; converting this convention is mandatory before using
its characteristic-function or jump formulas. The original tau is continuous;
finite atomic charts give approximations or probes, not the same law.

For the exact CBF convention of source2609.24892,
`psi(a)=c1*a+c0+(1/pi) integral a/(a+s) mu(ds)`, another positive Tonelli
calculation using `log(1+a/beta)=integral_beta^infty a/[s(a+s)] ds` yields

`c0=c1=0`,
`mu(ds)=pi/(2s) (1-exp(-sqrt(3s)/2)) ds`.

The source's 1/pi factor is essential. The measure has strictly positive
density on all s>0, so its support has accumulation points throughout that
interval. The source equality-rigidity lemma then applies to an actual
ordered pair of selfadjoint closed forms on one Hilbert space: equality of
their Psi-forms on a vector forces equality of their resolvents on that
vector, and agreement of the original forms on its common cyclic subspace.
This is a guarded route for metric/attachment loss; it requires actual form
order and a fixed Hilbert/state realization. It does not identify two
determinant-equal metrics, normalize another RDIC trace, supply entropy, or
prove that the Mellin coefficient is a finite Gamma quotient/Fox-H function.

The source also characterizes meromorphic continuation of a CBF by a discrete
atomic resolvent measure. The displayed continuous mu fails that criterion
for Psi. This is a source-scoped warning about Psi itself, not a proof that
its Laplace transform has no special-function representation.
