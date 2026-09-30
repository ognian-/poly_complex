# Theory336 — actual Abel selfadjoint spectral realization for polar jets

Baseline `3ce7f0e559c0edfaf59bebc8e2f060825c047b4e`. Necessary inputs:
`theory335-pole.md` SHA256
`36cd55d53d7f376f1b061573af2d709a4cbba68676e92950bc0d129bb7b6a050`,
`apoly/theory335_pole.py` SHA256
`70f7625fb56799840f10cdfabeb646292efce74ec85cdf640052498f1d3595b3`,
`theory334-pole.md` SHA256
`18f976fc3bd98551a691b4cff808f0c3064eb644e338eaee113fe7c0a8363913`,
`apoly/theory334_pole.py` SHA256
`7d273b385de22e0a21a3c50affb8705e2d274fe1575c6ba71043fc11cd372a16`,
and `theory331-hodge.md` SHA256
`89a3c07764d3b08f16e2233c5966cc0eeabd37686cdff15e98c0196c7f7ff578`.
The root's prospective questions and producer-search packet were frozen
before implementation. Its fresh blind halo was frozen before literature
intake: `theory336-blind-halo.json` SHA256
`fbe3c00aa5c31da3bafb32866fce3a637c6236c98c721b7d116643bfbb984a98`.
This native mathematical attacker is subsequently one source reader, not
two independent samples. This record is advisory pending root-local
adjudication; `automatic_promotions=0`.

Scope: on the **same actual free pole chart of S_a**, construct a covariant
positive selfadjoint connection operator with a supplied form domain;
transport the original current and coordinate-star forcing exactly; prove
all-mode fractional negative-scale admission and supply a local spectral
inverse. The theorem below is a written receiver-local proof. Exact finite
germs are companions, not proofs of chart size, Sobolev membership, or a
computed solution. No global Kummer metric, period/cycle/regulator, old A1
receiver identification, unchanged PV coefficient cast, or heat-leading
constant is claimed.

## 1. Actual normalized Abel coordinates, not an old metric cast

Use the same `0<|a+1|<1/8, Im(a)>0`, elliptic equation
`w^2=F_a(x)=x(x-1)(x-a)`, sheet and free quotient point as335:

```text
X(sigma)=(a sigma^2+1)/(sigma^2+a), Y(sigma)=1/X(sigma),
x1=X(sigma)+nu, x2=Y(sigma),
w1^2=F_a(x1), w2^2=F_a(x2), w2=y/(X w1) on nu=0.
```

The first factor is unramified at the pole; the second Abel differential
is the regular nonzero `dx2/w2=2 dw2/F_a'(x2)` through its branch point.
Let `w10=w1(0,0)`, with the inherited sheet. The first normalized Abel
differential is

`d tau=(w10/w1(x1)) dx1=alpha1(d nu+b d sigma)`,
`alpha1=w10/w1`, `b=X_sigma`.

Its squared norm coefficient is precisely335's `h1`, since
`|w10|^2=|F_a(1/a)|`. Normalize the second **actual** Abel differential by
its nonzero coefficient at sigma0. That coefficient has modulus1 under
335's second normalization. Multiplying by its inverse changes only a
constant unit phase, not an elliptic sheet. It gives

```text
d zeta=alpha2(sigma) d sigma, alpha2(0)=1,
alpha2^2=a/[(a sigma^2+1)(sigma^2+a)(1-sigma^2)],
alpha1^2=F_a(1/a)/F_a(X(sigma)+nu), alpha1(0,0)=1.
```

The normalized square identities follow from the actual Abel differential
and the branch cancellation in335. Their local roots are fixed by those
differentials and central value1; no new elliptic sheet is selected.
Choose their local primitives with center0:

`zeta=int_0^sigma alpha2(t)dt`,
`tau=int_(1/a)^(X(sigma)+nu) (w10/w1(x))dx`.

Both are single-valued on a sufficiently small simply connected chart.
The map `A:(sigma,nu)->(zeta,tau)` is holomorphic, has differential Id at
the center, and is therefore a biholomorphism after shrinking. Moreover
`D={sigma=0}={zeta=0}` there. Precisely the supplied335 metric is

`g_a=|d zeta|^2+|d tau|^2=A^*(Euclidean metric)`.             (1)

This proves local flatness and an actual isometry, not an identification
with the irrational Kummer A1 carrier. The latter remains absent.

Write `z=(Re sigma,Im sigma,Re nu,Im nu)`,
`Y=(Re zeta,Im zeta,Re tau,Im tau)`, `J=dY/dz` and `D_J=det_R J`.
Holomorphy gives `D_J>0`, `G=J^T J`, and335's density `D=D_J=h1 h2`.
For increasing real q-wedges the pullback coefficient matrix is
`K_q=exterior_q(J^T)`. The inherited metric L2 matrix therefore satisfies

`M_q=D_J K_q^(-T) K_q^(-1)`, `M_q K_q K_q^T=D_J Id`.       (2)

Thus the coordinate transformation retains the actual q-form weights and
positive orientation. It does not scalarize the current.

## 2. Supplied local domain and genuinely covariant operator

Choose `L=L(a)>0` so that the closed cube
`Omega=(-L,L)^4` in actual Y coordinates lies in the Abel image, with its
inverse image compactly contained in the actual pole chart. Such an L
exists since the image is open about0. This is a noneffective a-dependent
choice, not a rational probe radius or a degeneration-uniform tube.

On `U=A^-1(Omega)`, take the Hilbert space of complex q-forms
`H_q=L2(U,Lambda^q;g_a)` for q1 or2. Define the closed positive form

```text
a_q(u,v)=int_U [<u,v>_g+<nabla u,nabla v>_g] dV_g,
V_q=H0^1(U;q-forms;g)=closure of Cc-infinity in the displayed form norm.
```

Here `nabla` is the Levi-Civita connection of the actual metric (1).
Under the unitary form isometry `T u=(A^-1)^*u`, the parallel orthonormal
coframe is `dY`, and this is exactly

`a_q(u,v)=sum_I int_Omega [u_I conjugate(v_I)+`
`                         sum_k partial_k u_I conjugate(partial_k v_I)] dY`,
`T V_q=H0^1(Omega;C^binom(4,q))`.                         (3)

The mass is1, so `a_q(u,u)>=||u||_L2_g^2`. Completeness follows from the
definition by closure. All components have Dirichlet trace; this is not
the usual relative or absolute Hodge boundary condition. In a flat
interior the differential expression also equals `1+Delta_Hodge`, but
that fact does not replace the supplied boundary realization.

To exhibit the realization without hiding a domain theorem, set

```text
e_n(Y)=L^-2 product_(k=1)^4 sin[pi n_k(Y_k+L)/(2L)], n_k>=1,
lambda_n=1+pi^2 sum_k n_k^2/(4L^2),
e_nI=e_n dY_I.
```

The one-dimensional sine expansion, iterated four times and over form
components, is an orthonormal complete L2 basis. It diagonalizes (3):
`a_q(u,u)=sum_(n,I) lambda_n |u_nI|^2`. First on finite sine sums this
is integration and orthogonality. Closure gives the form domain; finite
sums converge there exactly when the displayed weighted sum is finite.
Finite sine sums are in H0^1 and are approximable by interior smooth
functions. Conversely Cc-smooth functions have the identity by integration
by parts and Parseval, so this closure is exactly the defined V_q.

Define

```text
A_q u=sum lambda_n u_nI T^-1(e_nI),
D(A_q)={u:sum lambda_n^2 |u_nI|^2<infinity}.
```

This diagonal operator is selfadjoint: its adjoint has the same coefficient
condition, since testing every basis vector forces the adjoint coefficient
to be lambda_n u_nI and requires its square summability. It is positive
with `A_q>=1`, and its associated closed form is (3). On compact smooth
tests its differential expression is `1+nabla^*nabla`; its Dirichlet
realization is consequently the Friedrichs connection realization.
This proves positivity, selfadjointness, domain, and covariant origin,
not merely a symmetric formal expression.

## 3. Fractional scale and actual operator powers

For every real s set

`||u||_H_A^s^2=sum_(n,I) lambda_n^s |u_nI|^2`.               (4)

For s>=0 this is `D(A_q^(s/2))`; for s<0 it is the completion using the
metric L2 pivot, and is the dual of H_A^-s. The definition by the complete
basis gives the spectral powers directly. Thus

`A_q^r:H_A^r -> H_A^-r` is an isometric isomorphism, r>0,
`A_q^-r F=sum lambda_n^-r F(e_nI) T^-1(e_nI)`.              (5)

The form domain of A_q^r is H_A^r, while its **L2 operator domain** is
H_A^2r. These are not assigned H0^r or H0^2r tags. At a noninteger r this
is a genuinely fractional spectral operator, not a differential operator
of integer order2r. Its interior order is2r; the supplied spectral boundary
domain remains part of the receiver.

## 4. Push the existing current and the complete marked test adapter

Keep the circular-PV extension, actual analytic coefficients and complex
orientation from334/335. Localize with a nonzero smooth tangential rho and
a normal chi identically1 on a neighborhood of the divisor over rho's
support. Choose their total support compactly inside U. Their existence
follows after shrinking; no cutoff changes the top jet.

The actual R_Q and H still have normal orders2 and3 respectively:

```text
R_Q=pi[-A[-4]/6 partial_sigma^2 delta-A[-2]delta] dbar_sigma,
H=pi[-A[-4]/6 partial_sigma^3 delta-A[-2]partial_sigma delta]
        d_sigma wedge dbar_sigma
  +pi[A[-4]'/6 partial_sigma^2 delta+A[-2]'delta]
        dbar_sigma wedge dnu.
```

An ordinary divisor has order0 and degree2. The top actual coefficient is
nonzero on the inherited analytic germ. Localization still obeys
`d(rho R_Q)=rho H+d rho wedge R_Q`; the extra term has normal order<=2.
The selected rho H is not silently changed to a closed derivative.

As335 did, let the current C_f act on the **marked coordinate** test form
`star_flat,z(conjugate v)`, giving
`F_z(v)=sum_I <f_z,I,conjugate(v_z,I)>`. Preserve that functional, rather
than replace star_flat,z by star_g. Define its exact Abel transport by

`F_Y(w)=F_z(A^*w)`.                                      (6)

Equivalently, if `A_* C_f(beta)=C_f(A^*beta)`, its degree-(4-q) test form
is the explicitly transported adapter

`beta=(A^-1)^*[star_flat,z(conjugate(A^*w))]`.               (7)

This is the same geometric current with the same declared marked adapter.
It is generally not `star_flat,Y(conjugate w)`. Equation (6), including
all form minors, is the definition on every test, not a new PV extension
computed in zeta. In coefficient notation

`F_Y(w)=sum_I <f_z,I,conjugate[(K_q w_Y) o A]_I>`.          (8)

For a smooth coefficient force only, its Abel L2 coefficient is
`f_Y=D_J^-1 K_q^T f_z o A^-1`. For distributions (8) defines the same
operation and includes every density/composition derivative. In marked
metric L2 coordinates the forcing is `h_z=M_q^-1 f_z`, not f_z. Indeed
(2) gives `K_q^-1 M_q^-1=D_J^-1 K_q^T`. The intrinsic equation solved by
(5) is therefore

`A_q^r u=Riesz_metric(F_z)` in H_A^-r,                     (9)

not `A_q^r u=f_z` with an omitted density/form adapter.

Any scalar or matrix multiplier retains the full jet Leibniz formula
`B partial_sigma^j delta=sum_l (-1)^l binom(j,l)`
`                  (partial_sigma^l B)|D partial_sigma^(j-l)delta`.
The nonlinear test composition in (8) retains chain-rule terms as well.
At sigma0 the complex Abel differential is block diagonal with normal
derivative1 and an invertible tangential alpha1(0,nu). Thus the top normal
jet is a nonzero smooth invertible form/tangential-density transport of
the original coefficient times `partial_zeta^J delta`. Lower terms have
normal order<J; they may initially contain tangential test derivatives.
After tangential integration by parts they have smooth compact tangential
coefficients. They cannot cancel the nonzero highest normal order.
The transformed force is still supported on the actual divisor zeta0.

For clarity, the exact central slice shows why tangent derivatives cannot
be discarded. With `x2=(a^2-1)/a^2`, `c=a+1/a-1`, and
`ell=F_a'(1/a)/(2F_a(1/a))`,

```text
zeta=sigma-c sigma^3/6+O(sigma^5),
tau=x2 sigma^2+O(sigma^4) at nu0,
alpha1=1-ell*x2*sigma^2+O(sigma^4),
alpha2=1-c*sigma^2/2+O(sigma^4),
tau_sigma=2*x2*sigma+[-4*x2/a-2*ell*x2^2]*sigma^3+O(sigma^5).
```

The backend acts with the complete `K_q` on all real test monomials through
degree3 before applying the actual delta derivatives. It retains the
resulting tangent **test** derivatives at the frozen tangential section.
Those rows are not a delta source at nu0: the full tangential germs and
rho remain integrated in the actual force. It also checks (2) in the
truncated ring against335's independently computed M_q jets.
These checks verify finite companion algebra, not chart-wide isometry or
unchanged normalized PV/Gamma constants.

## 5. Interior spectral negative-scale comparison: all modes, not a mesh

For a distribution F with compact support strictly inside Omega, prove

`F in H_A^-s iff F in H^-s(R^4)`, for every real s,           (10)

componentwise in the Abel parallel frame. No global identification of
H_A^s with H0^s is used.

First make the odd reflection of each coefficient across each face of
the cube and periodically extend with period4L in every direction. Its
16 reflected copies have disjoint support away from faces. This is an
auxiliary coefficient extension for the spectral proof, not a change of
the current. The odd periodic subspace has precisely the product sine
basis above. Fourier expansion on the torus, grouped by the 16 sign choices
of each positive frequency index, shows that its Bessel weighted norm is
a fixed positive normalization times `sum lambda_n^-s |F(e_nI)|^2`.
This holds for distributions as well: equality of Fourier coefficients
defines both sides, so finite sums and completion give the equivalence.

Second, multiplication by a smooth cutoff is bounded in every periodic
or Euclidean H^t, t real. Here is the estimate needed rather than an
integer-only assertion: the Fourier matrix is convolution by a rapidly
decreasing sequence/kernel. Its weight ratio is bounded by
`C_t (1+|k-l|)^|t|`; multiplying rapid decay by this polynomial remains
summable/integrable. Young's inequality (or the two Schur bounds) proves
the weighted L2 estimate. The same argument transfers between local torus
and Euclidean Fourier transforms: the kernel is
`hat_eta(pi*n/(2L)-xi)`, and its row sums and column integrals are bounded
after the same weight estimate. A cutoff supported within a fundamental
coordinate patch therefore transfers H^t in both directions.

If F is Euclidean H^-s, reflect each compactly supported copy by Euclidean
isometries and apply this transfer; its odd extension is periodic H^-s.
Conversely choose an interior cutoff equal1 near the original support and
0 near all reflected copies. Applying it to the periodic odd extension
and transferring to Euclidean space recovers exactly F. This proves (10),
including both endpoint rejection and fractional indices. Support strictly
away from all faces is indispensable. It does not authorize an arbitrary
global fractional chart/domain cast.

## 6. Actual sharp admission and native fractional inverse

By §4 the actual Abel force is a finite normal-jet sum along zeta0 with
smooth compact tangential coefficients and nonzero highest holomorphic
normal jet of order J. The334 all-frequency normal Fourier proof applies
to this force, not to a claimed numerically unchanged old coefficient.
For completeness, the highest polynomial has size `|xi_normal|^J/2^J`
times a nonzero tangential Fourier vector on a positive-measure bounded
set of tangent frequencies. All lower normal degrees are O(|xi|^(J-1))
there; shrinking that bounded set if needed supplies a positive leading
lower bound. Its radial square tail is
`int^infinity R^(2J+1-2s)dR`. Upper bounds use the rapid tangent decay and
finite lower degrees. Hence, using (10),

`F_Y in H_A^-s iff s>J+1`.                                (11)

At s=J+1 the divergence is logarithmic. The theorem concerns this actual
transported, compactly interior force. General Sobolev covariance under
arbitrary diffeomorphisms is not substituted for its proved jet structure.

If s>J+1, (5) constructs from the actual force the unique
`u=A_q^-s Riesz_metric(F_z) in H_A^s` solving (9), with

`||u||_H_A^s=||F_Y||_H_A^-s`.                              (12)

This follows term by term: `u_n=lambda_n^-s F_Y(e_n)`. The norm identity
proves convergence, testing finite sums proves the weak equation, their
density proves it for all H_A^s tests, and positive diagonal eigenvalues
prove uniqueness. It is an actual distribution-to-solution constructor,
not forcing reverse-engineered from a chosen potential. If s<=J+1 no
solution in H_A^s can satisfy that equation: A_q^s maps that space
continuously into H_A^-s, contradicting (11).

| Actual force | q | s | Native result |
| --- | ---: | ---: | --- |
| ordinary divisor | 2 | 1 | logarithmic rejection; old Hminus1 remains closed |
| ordinary divisor | 2 | 3/2 | unique local H_A^(3/2) solution |
| R_Q | 1 | 3 | logarithmic rejection |
| R_Q | 1 | 7/2 | unique local fractional H_A^(7/2) solution |
| H | 2 | 4 | logarithmic rejection |
| H | 2 | 9/2 | unique local fractional H_A^(9/2) solution |

At integer4/5 the R/H spectral solutions are also supplied, but remain
different boundary receivers from335. Formula (12) is an isometry in its
declared spectral scale; it does not say that marked Fourier or Gamma
norms are identical. No actual sine coefficient integral, norm value,
solution function, or numerical PDE error is evaluated by the backend.

## 7. Honest comparison with the marked335 energy

The marked energy B_mq used ordinary coordinate derivatives of coefficient
vectors, with domain H0^m in those marked coordinates. The present
connection form uses covariant derivatives and domain H0^1 for A_q,
and the spectral scale of that realization for powers. For q>0 already
at m1 its connection coefficients supply lower terms absent from the
marked ordinary-derivative formula. At higher orders its operator powers
and boundary conditions are not the marked P_mq. Even flat coefficients
do not erase that domain distinction: a sine eigenform lies in H_A^m for
every m, but has nonzero normal derivative at a face and is not H0^2,
therefore not H0^m for m>=2. This exact hostile example disproves the
global domain cast independently of any numerical probe.

On compact interior smooth fields their integer norms are equivalent by
bounded metric coefficients, connection coefficients, ordinary Leibniz
and chain rules on a smaller subchart. Equivalent local membership does
not assert equal energies, inverses, lower terms, or coefficient norms.
Both335 constructions remain valid in their own domains. The old
irrational-Kummer A1 receiver, old second-order Poisson gate, and all
unrelated clients remain unchanged.

## 8. Executable scope, authority, and remaining debts

`apoly/theory336_pole.py` exposes `fixture`, `execute`, `analyze`,
`receive_packet`, `_certificate`, and `certificate`. Its new sorts are
`AbelSpectralRealizationInput -> NativeAbelSpectralRealization`; bounded
modes are `admission`, `spectral-inverse`, and `old-poisson-hostile`.
Regularities are canonical half-integers1..6, actual current names and
inherited exact parameter guards are strict, and a companion mode has four
literal Dirichlet indices1..8. L remains an existence-selected chart
parameter; a numerical radius is neither accepted nor certified.
The spectral constructor's form/L2 domains, actual star/PV/cutoff adapter,
positive mass, boundary gauge, branch and same-carrier guards are immutable.

Written analytic proof, exact truncated-ring companions, and source-scoped
observations are distinct authority classes. No Lean analytic proof or
kernel-checked selfadjoint theorem is asserted. This is one actual
metric-current lineage, not multiple independent training examples.
Root recurrent halo, corpus, trajectory-policy evaluation and authoritative
publication remain the root's responsibility; this specialist makes no
atlas/grammar/registry/commit mutation.

The debt reduced is the missing **local covariant positive selfadjoint
realization, fractional scale and actual-current local spectral inverse**.
Open debt remains: effective chart/cutoff radii and degeneration-uniform
control; global metric extension across exceptional curves; global
selfadjoint/topological zero modes and cycles; native geometric order-zero
source comparison; normalized regulator/period comparison; full heat
asymptotics and exact Mellin/residue normalization for the transported
actual force. The flat Gamma constants of334 are not automatically these
constants. Extending the local solution across the cube faces generally
introduces boundary-supported distributions, so it is not a global equation
with the original force alone. The strongest successor is an exact
operator-specific heat/current normalization on this supplied local
receiver, followed separately by global geometry, not a cast between them.

## 9. Operator-specific positive Mellin identity; no heat residue cast

There is a useful heat statement that does follow from the supplied
operator, without a pointwise heat asymptotic. Each actual F_Y is a compactly
supported finite-order distribution. Differentiating the bounded sine
tests in (8) therefore bounds its mode coefficients by a polynomial in n.
Consequently for every t>0 the series
`exp(-t A_q/2) F_Y=sum exp(-t lambda_n/2) F_Y(e_nI)e_nI`
converges in L2. For every s>0, positivity and Tonelli give the
**extended-value** identity

```text
Gamma(s)^-1 int_0^infinity t^(s-1)
              ||exp(-t A_q/2) F_Y||_L2^2 dt
 =sum_(n,I) |F_Y(e_nI)|^2 Gamma(s)^-1
              int_0^infinity t^(s-1) exp(-lambda_n t)dt
 =sum_(n,I) lambda_n^-s |F_Y(e_nI)|^2
 =||F_Y||_H_A^-s^2, with +infinity permitted.
```

The middle equality follows directly from `u=lambda_n t` and the positive
Gamma integral. The positive mass controls the t-infinity boundary:
for t>=1 the L2 square is bounded by
`exp(-(t-1))*sum exp(-lambda_n)|F_Y(e_nI)|^2`.
Thus the actual positive Mellin integral is finite exactly when s>J+1;
it is infinite at the endpoint and below. This is an operator-specific
Mellin **admission boundary**, not an analytic-continuation assignment to
a divergent norm. It does not identify the pointwise t-zero leading
coefficient, a logarithmic heat-time coefficient, or the residue of a
meromorphic continuation. Those normalization debts remain open.

Post-blind `theory336-corpus-pole.md/json` pins the actual read-only TeX
passages. The21972 source stresses supplying a closed form, selfadjoint
domain and positive shift before defining a spectral scale, and separates
comparison estimates from equality. Its carrier is a2D torus with a gauge
connection, not our4D same-S_a local Dirichlet chart. The17472 Gamma identity
and zero-boundary integrability guard stress the distinction between a
positive identity and finite approximation. Neither source supplies (1),
(6), (10), or (11); those are reconstructed above on this receiver. The
new operator-specific Tonelli argument also is written locally, rather
than promoting a source theorem about a different carrier or forcing.
