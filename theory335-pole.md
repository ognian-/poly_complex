# Theory335 — same-surface Abel metric and integer receivers for polar jets

Baseline `356588eb99e2352a48da994fb4ac23d5d40635b0`. Necessary inherited
inputs, not ritual replays: Theory334's actual all-frequency jet admission
and Theory331's actual pole chart. Their current file pins are
`theory334-pole.md` SHA256
`18f976fc3bd98551a691b4cff808f0c3064eb644e338eaee113fe7c0a8363913`,
`apoly/theory334_pole.py` SHA256
`7d273b385de22e0a21a3c50affb8705e2d274fe1575c6ba71043fc11cd372a16`,
`theory331-hodge.md` SHA256
`89a3c07764d3b08f16e2233c5966cc0eeabd37686cdff15e98c0196c7f7ff578`.
The root's fresh blind JSON was frozen first, SHA256
`aeb3d40a86513e781e0d718737e54f2472e1eaf4bb604b95320ee70060e13dd0`.
This bounded conditioned metric attacker is subsequently also a source
reader, not two independent roles or samples. Main-agent receiver-local
adjudication remains required; `automatic_promotions=0`.

Scope: construct a genuinely supplied positive metric on the **same** actual
polar chart, prove integer local Sobolev transport, and construct a coercive
high-order variational inverse for the actual localized currents. Written
proof, exact rational/algebraic companions and source-scoped observations
have distinct authority. No Lean analytic proof, numerical PDE solution,
global regulator, native geometric order-zero realization, or old Poisson
gate discharge is claimed.

## 1. First reject the tempting cross-carrier metric cast

The A1 coefficients of `theory331-metric.md` concern the marked resolution
of `X=C²/BZ⁴`, with `theta=sqrt(2)`, explicitly constructed in
`theory328-geometric.md` §3. The actual pole belongs to
`S_a=resolution((E_a times E_a)/±1)`, with
`E_a: w²=F_a(x)=x(x-1)(x-a)` and `0<|a+1|<1/8`, `Im a>0`.
The repository does not provide an identification of these marked carriers,
nor a map taking the pole chart into the old A1 domain with its metric.
The pole is a free quotient point: its first elliptic coordinate is not
two-torsion. It is not an exceptional A1 point.

Setting `u=sigma,v=nu` and attaching the old metric as though it were the
inherited metric on S_a would therefore be an unauthorized geometric cast.
The old A1 Dirichlet and boundary-flux receivers are unchanged. They remain
valid in their own domains; no statement about their coefficients is refuted.
Pinned unchanged records: `theory331-metric.md` SHA256
`744f3e08059f2783c11ae8870d1aa381c8e45f04c8ee87106c18260ddfb39ae0`,
`theory328-geometric.md` SHA256
`0b0de4fd0ee1c23c5f4787592e69b4bd5f37a75f0a662aaee8f0a23581d14798`.

## 2. Construct the metric from the actual elliptic functions

Retain the actual Theory331 chart and sheet:

```text
X(sigma)=(a sigma²+1)/(sigma²+a), Y(sigma)=1/X(sigma),
Psi(sigma,nu)=(x1=X(sigma)+nu,w2=w2(sigma)),
w1²=F_a(x1), w2²=F_a(Y), w2=y/(X w1) along nu=0.
```

The chart has complex Jacobian `-w2'(sigma)`, nonzero after shrinking, and
its real Jacobian is `|w2'|²>0`. The first elliptic factor is unramified;
on the second, `dx2/w2=2 dw2/F_a'(x2)` is regular and nonzero at `x2=a`
because `F_a'(a)=a(a-1)!=0`. These are genuine holomorphic Abel
differentials, not independently assigned square roots.

Supply the positive product Hermitian metric

`g_a=|F_a(1/a)| |dx1/w1|² + |a|/(4|a+1|) |dx2/w2|²`.        (1)

Each factor is a positive constant multiple of the elliptic Abel metric.
Simultaneous involution changes the signs of the differentials, not their
norms, so (1) descends to the free quotient neighborhood of our actual point.
No extension across the exceptional curves of S_a is asserted. It is locally
a flat Kähler product metric; that geometric fact does not identify our
coordinate-derivative operator below with a covariant Laplacian power.

In `(sigma,nu)` put `b=X_sigma`. The actual pullback is

`g_a=h2 |d sigma|² + h1 |d nu+b d sigma|²`,                  (2)

where

```text
h1=|F_a(1/a)|/|F_a(X+nu)|,
h2=|a|/(|a sigma²+1| |sigma²+a| |sigma²-1|),
b=2 sigma(a²-1)/(sigma²+a)².
```

Here is the full branch-point cancellation, rather than a positivity label.
For sigma!=0,

```text
Y_sigma=2 sigma(1-a²)/(a sigma²+1)²,
F_a(Y)=(sigma²+a)(1-a)(sigma²-1)(1-a²)sigma²/(a sigma²+1)³,
|Y_sigma|²/|F_a(Y)|
 =4|a+1|/(|a sigma²+1| |sigma²+a| |sigma²-1|).
```

Multiplication by the second normalization in (1) gives h2 in (2), which is
smooth positive at sigma=0 since none of its remaining denominators vanish.
Equivalently it is the regular `2 dw2/F_a'(Y)` formula. In particular

`h1(0,0)=h2(0,0)=1`, `b(0)=0`.                             (3)

Squared coefficients `h1²,h2²,|b|²` are exact rational functions of the
real coordinates and Gaussian-rational a. The positive roots select metric
weights, not new elliptic sheets. The backend retains those roots unless
they are exactly rational; it never substitutes floating-point guesses.

## 3. Uniform positive bounds on a genuinely available subchart

By (3), continuity and the proved local chart, choose a relatively compact
product-disk neighborhood U of `(0,0)` whose closure is inside the actual
Psi chart and such that, **throughout U**,

`1/4<=h1²,h2²<=4`, `|b|²<=1/4`.                            (4)

The inequalities are initially strict at the center. Shrinking therefore
constructs such a nonempty U. This is an existence proof of an a-dependent
chart, not an effective radius or a uniform tube as a approaches -1. A
rational probe can check (4) at one point, never its uniform quantifier or
containment in the chosen U. Constants below apply to every U chosen by this
construction; no unverified finite mesh supplies a premise.

Write real coordinates `(x,y,p,q)=(Re sigma,Im sigma,Re nu,Im nu)`, real
metric G, inverse B=G^-1 and density D. With `b=A+i T`,

```text
G=[[h2+h1|b|²,0,h1 A,h1 T],
   [0,h2+h1|b|²,-h1 T,h1 A],
   [h1 A,-h1 T,h1,0],[h1 T,h1 A,0,h1]],
B=[[h2^-1,0,-A/h2,-T/h2],
   [0,h2^-1,T/h2,-A/h2],
   [-A/h2,T/h2,h1^-1+|b|²/h2,0],
   [-T/h2,-A/h2,0,h1^-1+|b|²/h2]],
D=h1*h2, det_R G=D², dV_g=D dx dy dp dq.
```

For the shear `T_b(z_sigma,z_nu)=(z_sigma,z_nu+b z_sigma)`, both
`||T_b||` and `||T_b^-1||` are at most `1+|b|<=3/2`. Since the diagonal
weights lie in `[1/2,2]`, (2) gives

`l Id<=G<=L Id`, `l Id<=B<=L Id`, `1/4<=D<=4`,              (5)

with `l=2/9`, `L=9/2`. The reciprocal bounds coincide here. The lower G
bound uses the inverse shear, not just trace/determinant: it is
`(1/2)/(3/2)²=2/9`. This is why the stronger constant is justified.

For degree q use increasing **real coordinate wedges**, not a discarded
scalar proxy. Their metric Gram matrix is
`C_q=exterior_q(B)`, whose entries are q-by-q minors. Its eigenvalues lie
in `[l^q,L^q]`. The degree-q L2 density matrix is `M_q=D C_q`.
The fixed conversion from the inherited complex wedges retains, for example,
`d sigma wedge dbar sigma=-2i dx wedge dy` and
`dbar sigma=dx-i dy`. Realification changes fixed norm factors, not a jet
order, form degree, forcing, orientation or branch.

## 4. Integer coercive energy and the complete formal operator

For a positive integer m, set `V_mq=H0^m(U;Lambda^q C^4)`, defined as the
closure of compactly supported smooth q-forms in the coordinate Hm norm.
This definition retains every higher zero-trace boundary condition; it is
not H0^1 with a new exponent tag. Use zero extension to define that norm by
the Theory334 real Fourier convention. For compactly supported fields,

```text
||u||_Hm²=sum_(k=0)^m binom(m,k) integral |partial^k u|_Euclidean² dz,
```

where `partial^k` is the full ordered derivative tensor. Plancherel gives
this identity: summing ordered k-indices yields `|xi|^(2k)`, and the binomial
sum is `(1+|xi|²)^m`. It extends by closure; no boundary regularity theorem
is needed for the norm definition.

Define the genuinely supplied sesquilinear energy

`B_mq(u,v)=sum_(k=0)^m binom(m,k)`
`           *integral_U D <partial^k u,partial^k v>_(B^tensor-k tensor C_q) dz`. (6)

Ordinary marked coordinate derivatives, not Levi-Civita covariant
derivatives, appear in (6). All metric derivative-covector and form factors
are retained. From (5), termwise tensor positivity gives

`c_mq ||u||_Hm²<=B_mq(u,u)<=C_mq ||u||_Hm²`,                 (7)

`c_mq=(1/4)(2/9)^(m+q)`, `C_mq=4(9/2)^(m+q)`.

Indeed the kth term is bounded between `(1/4)l^(k+q)` and `4 L^(k+q)`
times its flat term. As `l<1<L` and `k<=m`, the stated extrema apply to all
terms. Cauchy--Schwarz for each positive contraction also proves bilinear
continuity. The k=0 term is a positive mass; the full energy has zero kernel.

Let I,J denote increasing q-form index sets and i,j ordered derivative
k-tuples. The **coordinate distribution-valued** variational operator is

`(P_mq u)_J=sum_(k=0)^m binom(m,k)(-1)^k`
`             *partial_j[D (C_q)_(J,I) B_(i1,j1)...B_(ik,jk) partial_i u_I]`. (8)

Repeated indices are summed. Integration by parts k times proves
`<P_mq u,v>=B_mq(u,v)` on compact smooth tests, and continuity extends the
map `P_mq:V_mq->V_mq*`. The derivatives in (8) act on the **entire variable
coefficient**. They retain all lower-order terms. Its principal symbol is

`D C_q (xi^T B xi)^m`,                                    (9)

a positive matrix for xi!=0, so the order is 2m and the operator is strongly
elliptic in this marked chart. It is not asserted to be `Delta_g^m` or
`(1+Delta_g)^m`; even their lower terms and boundary domains are different.
No fractional functional calculus is used in this argument.

For the actual metric L2 inner product, the formal adjoint of a coordinate
derivative on q-form coefficient vectors is

`partial_i^dagger v=-partial_i v-M_q^-1(partial_i M_q)v`.    (10)

This follows by one integration by parts with the matrix density M_q.
Consequently the metric-L2 expression of (8) is `L_mq=M_q^-1 P_mq`.
Density and form weights are not silently absent from its right-hand side.

## 5. Actual forcing, local Sobolev transport and solution construction

Retain exactly the inherited circular-PV currents, coefficient germs and
orientation. Localize inside U by a nonzero compact tangential rho and a
normal cutoff equal1 near the divisor. In complex components,

```text
R_Q=pi[-A[-4]/6 partial_sigma²delta-A[-2]delta] dbar sigma,
H=dR_Q=pi[-A[-4]/6 partial_sigma³delta-A[-2]partial_sigma delta]
        d sigma wedge dbar sigma
      +pi[A[-4]'/6 partial_sigma²delta+A[-2]'delta]
        dbar sigma wedge dnu.
```

Theory334 proves net leading coefficients nonzero on the actual analytic
germ, after retaining `A[-4]=-3 i a R0/(2(a-1)(a+1)²)`. The localized
highest orders are respectively 2 and 3. An ordinary divisor current has
highest order0 and degree2. These are three actual forcings, not three
admission labels assigned to unknown currents.

Fix the component test adapter explicitly: for a q-form field v, let the
original q-current act on `star_flat(conjugate(v))`, with the Euclidean
coordinate star and positive chart orientation. The resulting functional
is `F_f(v)=sum_I <f_I,conjugate(v_I)>`. This does not change the current;
it supplies the missing degree-(4-q) test form, and is not the old real
scalar-Poisson input. The metric enters the energy (6), not a covert forcing
renormalization. We solve `P_mq u=f`. In the metric-L2 coefficient convention
the same equation is **explicitly** `L_mq u=M_q^-1 f`, not `L_mq u=f`.

From (7), the energy dual and coordinate `H^-m(U)=(H0^m(U))*` contain
exactly the same distributions, with

`C_mq^-1/2 ||f||_Hminus-m <= ||F_f||_Bdual`
`                                     <=c_mq^-1/2 ||f||_Hminus-m`. (11)

Theory334's all-frequency transverse Fourier argument now proves, for the
same actual localized force,

`F_f continuous on V_mq iff m>J+1`.                        (12)

For completeness, the upper direction restricts the whole-coordinate
H^-m distribution to H0^m(U), using zero extension. For the converse, if
F_f were continuous on H0^m(U), multiplication of whole-space tests by a
smooth cutoff eta supported in U would make eta*f a whole-space H^-m
distribution. Bounded multiplication follows by integer Leibniz and its
compactly supported coefficient bounds. Choose eta preserving a nonzero
leading tangential coefficient. Theory334's normal radial lower bound then
contradicts this continuity when `m<=J+1`; it diverges logarithmically at
`m=J+1`. Thus the converse is not inferred from a finite metric probe.

This also supplies integer covariance under any verified smooth chart
diffeomorphism between compact subcharts. Chain rule expresses each
derivative through order m as a finite bounded-coefficient combination of
derivatives through order m. Change of variables supplies a bounded positive
Jacobian, and the inverse map proves the converse bound. Form pullback
adds smooth Jacobian minors; Leibniz handles these. Negative orders follow
by duality with the actual Jacobian/test-form transformation. In particular
the actual Psi and its inverse meet these premises, so membership is the
same current's local property on S_a. This is not an isometry of (6), an
operator identity under coordinate replacement, or permission to compute a
fresh PV in another coordinate and declare it the same extension.

When (12) holds, V_mq with B_mq is a complete Hilbert space by (7).
Riesz representation supplies the unique actual `u_f in V_mq` satisfying

`B_mq(u_f,v)=F_f(v)` for every v in V_mq,
`P_mq u_f=f in H^-m(U)`,
`||u_f||_Hm<=c_mq^-1 ||f||_Hminus-m`.                       (13)

It is linear in the supplied forcing. Uniqueness follows from the positive
energy, and testing by u proves the bound. If (12) fails, an H0^m solution
would make `f=P_mq u` continuous, a contradiction. This is a native
variational construction of a solution from the actual distribution, not a
forcing manufactured from a preselected potential. No explicit solution
function or numerical error bound is produced by the symbolic receiver.

The useful bounded pilots are:

| Actual force | q | m | Admission / receiver |
| --- | ---: | ---: | --- |
| ordinary divisor | 2 | 3,4,5 | admitted; order-zero threshold remains m>1 |
| R_Q | 1 | 3 | rejected, logarithmic endpoint |
| R_Q | 1 | 4 | unique H0^4 solution, order8, inverse bound59049/8 |
| H | 2 | 4 | rejected, logarithmic endpoint |
| H | 2 | 5 | unique H0^5 solution, order10, inverse bound4782969/32 |

These are new higher-zero-trace, high-order, positive-mass local receivers.
The old second-order H0^1/H^-1 gate still rejects all three forces, including
the ordinary codimension-two divisor at its logarithmic endpoint. A
localized solution's extension to a larger surface generally acquires
outer-boundary distributions; no global equation with forcing f alone is
claimed.

## 6. Cutoff and metric transport keep every lower jet

For any smooth scalar chi,

`chi partial_sigma^j delta`
` =sum_(r=0)^j(-1)^r choose(j,r)(partial_sigma^r chi)|D partial_sigma^(j-r)delta`. (14)

The same identity holds with a smooth matrix M multiplying a coefficient
vector. On U, M_q and M_q^-1 are smooth invertible. Their product with a
highest-order vector `a_J(y)!=0` has leading vector
`M_q|D*a_J(y)!=0`, plus exactly the lower terms of (14). Thus switching to
the explicit metric-density coefficient convention does not improve the
admission threshold. It is a declared transport, not an unchanged numeric
forcing. A normal factor with zero divisor trace can lower/remove the force:
`sigma partial_sigma^j delta=-j partial_sigma^(j-1)delta`. Such a changed
force is rejected by the supplied cutoff guard.

The exterior derivative cutoff transition is still

`d(rho R_Q)=rho H+d rho wedge R_Q`.

Its extra transverse order is at most2. The packet binds rho H, not a
silently closed derivative. Binding the different force `d(rho R_Q)` would
retain that transition and the same order3 leading term, but requires an
explicitly changed input.

The exact central germ is independently retained. Put
`beta=2(a²-1)/a²`, `ell=F_a'(1/a)/(2F_a(1/a))`. Then

```text
X_sigma_sigma(0)=beta,
partial D(0)=(0,0,-2 Re ell,2 Im ell),
G(0)=B(0)=Id.
```

Normal first cross-block derivatives are the realification of beta and
i beta. Together with the displayed density derivative these determine
`partial_i M_q(0)` and hence the actual nonzero lower formal-adjoint
coefficients in (10). A second exact construction retains pure sigma
Taylor series through degree3, with conjugate sigma and nu set to0:

```text
h1=1-ell*(a²-1)/a²*sigma²+O(sigma⁴),
h2=1-(a+1/a-1)*sigma²/2+O(sigma⁴),
b=beta*sigma-2*beta/a*sigma³+O(sigma⁵).
```

The backend checks their normalized square identities, the inverse matrix
identity in the truncated ring, the exterior-form minors, and the full
matrix Leibniz action on the inherited real R/H components. Its first
normal derivative agrees with the independent four-real-direction germ.
Both directions are frozen: forward `M_q*f` and the actual metric-L2
right-hand side `M_q^-1*f`. The inverse normal jets use
`M_q^-1=D^-1 exterior_q(G)` and their product with M_q is checked through
order3, retaining every binomial Leibniz term.
Lower coefficients do change; the actual highest-order vector is retained.
These exact central receipts do not extrapolate a finite jet to all of U.

## 7. Source stress, executable scope and residuals

The post-blind source packet is `theory335-corpus-pole.md/json`. Its two
pinned papers confirm the need to supply an operator/domain/positive mass
before spectral powers, and to distinguish positive integrability from a
finite approximation. Neither is used to assert a variable metric heat
asymptotic or an order3-current Sobolev theorem on S_a. The primary argument
above is receiver-local; the source comparisons have their own lower-order,
dimension and connection guards.

The entire Theory334 Gamma normal-integral constants and Mellin boundary
residue remain **flat-only**. We have proved equivalent integer local
membership, not an identical norm, residue, or variable coefficient heat
leading term. The product metric's local flat geometry alone does not make
the coordinate operator (8) a flat Bessel multiplier. A fractional spectral
or native Hodge heat branch requires a specified selfadjoint realization,
form domain, chart comparison and independent heat analysis. None is
assumed merely because the coefficients are smooth.

`apoly/theory335_pole.py` exposes `fixture`, `analyze`, `receive_packet`,
`certificate`. Sorts are `VariablePolarMetricInput` and
`NativeVariablePolarMetric`; modes are `admission`, `variational`,
`old-poisson-hostile`. Literal regularities are1,3,4,5; the constructive
high-order pilots are3,4,5 with strict actual admission. Parameter and
coefficient branches inherit their exact pole guard. Central current
germs stay at nu0; separately entered metric probes have bounded canonical
rational coordinates, retained squared weights and pointwise rejection of
(4). Four rational frequency coordinates have magnitude<=16. A central
principal symbol probe is a companion, not an ellipticity proof.

Sixteen tests check the actual branch cancellation, real metric inverse and
density, shear bounds, positive algebraic roots, actual q-form adjoint and
normal jets, orientation factors, lower metric/cutoff terms, all nine integer
pilots, both constructive solutions and endpoints, full form coercivity,
old receiver and carrier-mismatch controls, strict literals/guards, JSON
roundtrip and no aliases. Recurrent halo, orthogonal surprise, overall
trajectory-policy evaluation and authoritative publication belong to the
root campaign; this specialist makes no atlas, grammar, mirror, or commit
mutation. The two positive constructors are one metric-current family, not
independent training samples.

Remaining debt: effective chart radius or degeneration uniformity; intrinsic
covariant/Hodge realization and boundary domain; genuinely variable heat
asymptotics; global metric extension and a global inverse on S_a; normalized
regulator/geometric-source comparison. The strongest next bounded frontier
is an intrinsic form-domain receiver in actual Abel coordinates together
with exact pullback/cutoff transport, followed only then by a justified
fractional/heat branch. The old A1 receiver and all unrelated clients remain
unchanged.
