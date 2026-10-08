# Retained cosine chart, Gamma volume and a spectral receiver

This is a receiver-local construction. The prospective chart question was frozen
before source selection, and the heat branch was frozen before its exact probe.
The inherited cosine/arccos lead is disclosed; no blind discovery credit is claimed.

For `0 < theta < pi`, the map `u=cos(theta)` is a decreasing diffeomorphism onto
`-1<u<1`, with retained principal inverse `theta=arccos(u)`. Its Jacobian is
`-sin(theta)` and the inverse derivative is `-1/sqrt(1-u^2)`. The Euclidean angle
metric is therefore `(1-u^2)^(-1) du^2` in the retained target chart; the ordinary
Euclidean `du^2` pulls back to `sin(theta)^2 dtheta^2`. These are full metric
relations, not a determinant-only response transport. Normalized angle volume
pushes forward to

`dmu(u) = du/[pi sqrt(1-u^2)]`.

Substitution `u=2v-1` identifies the normalization as the beta integral
`B(1/2,1/2)=Gamma(1/2)^2/Gamma(1)=pi`. Odd moments vanish by symmetry and

`integral u^(2m) dmu = B(m+1/2,1/2)/pi
 = Gamma(m+1/2)/[sqrt(pi) Gamma(m+1)]`.

This establishes an actual metric-to-Gamma probability receiver. It does not
supply an original poly-chain map, a noncommutative trace, or an entropy bound.
Both endpoint metric singularities remain guards. A principal inverse is not a
global inverse: `arccos(cos(4pi/3))=2pi/3`. Nor is the retained angle interval
closed under subtraction: `pi/4-3pi/4=-pi/2`.

Let `Jf(theta)=f(cos(theta))`. Extending evenly and `2pi`-periodically gives an
isometric identification of `L2(mu)` with the even circle subspace carrying
normalized circle volume. The positive circle Gaussian kernel

`p_t(z) = sum_(k in Z) exp(-(z+2pi k)^2/(4t))/sqrt(4pi t)`, `t>0`,

integrates to one, composes by Gaussian convolution, and is symmetric. The even
quotient heat kernel on `(0,pi)` is `p_t(theta-phi)+p_t(theta+phi)` with respect
to `dphi`; with respect to normalized angle probability its density is `pi`
times that expression. This defines a positive, unital, probability-preserving
symmetric Markov semigroup `P_t=J^-1 exp(t d_theta^2) J`. Tensoring a classical
positive kernel with any matrix ancilla is completely positive. This claim is
about this commutative receiver, not an adapter to the original diffuse `A_a`.

The exact chain rule gives

`d_theta^2 Jf = [(1-u^2) f''(u)-u f'(u)] composed with cos(theta)`.

Thus the natural operator is `L=(1-u^2)D^2-uD`, not the unweighted target
Euclidean Laplacian. Its self-adjoint domain is transported from the Neumann
angle Laplacian: equivalently it is the spectral domain below, with no
unexamined endpoint boundary condition silently added. For polynomial `f,g`,
integration by parts gives

`-integral f Lg dmu = integral (1-u^2) f' g' dmu`.

The boundary term vanishes because it contains `sqrt(1-u^2)` times bounded
polynomial values and derivatives. This is the inverse-metric Dirichlet form,
with the transported probability measure retained.

The Chebyshev identity `T_n(cos(theta))=cos(n theta)` proves, for every `n>=0`,
`L T_n=-n^2 T_n`, and `P_t T_n=exp(-n^2t)T_n`. The cosine Fourier basis is
complete; transported norms are `1` for `n=0`, `1/2` for `n>0`, with distinct
modes orthogonal. The nonnegative self-adjoint `H=-L` has domain
`sum n^4 |a_n|^2 ||T_n||^2 < infinity`. The energy domain has `n^2` in place
of `n^4`. `E f=integral f dmu` retains the zero sector; the spectral gap is one,
and `||(P_t-E)f||_2 <= exp(-t)||(I-E)f||_2`. The exact probe computed 13 actual
polynomials and 169 Gram plus 169 Dirichlet pairs; these computations verify
the literal finite port, while the above Fourier construction proves the
all-mode statement.

Negative time is not a contraction; extending beyond `|u|<1` makes the
coefficient `1-u^2` negative and leaves the retained real chart. Dropping the
zero mode changes the unital receiver. No RDIC entropy optimum, Gamma jump law,
original poly realization or benchmark discharge follows from this construction.
An actual comparison to those receivers is the reopening producer obligation.
