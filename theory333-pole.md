# Theory333 — signed local current-cone transport and geometric order separator

Baseline `1c60af2fcaa8c462a83e342c850bb5debbe3ff3b`; manifest SHA256
`4cd427b0c54cf78ba0f3bf946313060b646c50e150ee73d2d7baf153b96b861d`.
The Theory332 pole specialist is **reused**, conditioned only after the
Theory333 fresh blind sentinel was frozen: `theory333-blind-sentinel.json`,
SHA256 `d2778bcc9517a543dc2875f37f68034009115f10d7f5ded783f6011c1bbcef5b`.
This is advisory native mathematics; main-agent adjudication alone publishes
atlas authority. `automatic_promotions=0`. No child, commit, atlas/grammar
mutation, or corpus-mirror write was made by this role.

Inherited necessary input: `theory332-pole.md`, SHA256
`9d9f5155c15abcc085fe524e430ab75619151077c241c27dbc308566a056dcdd`, and
`apoly/theory332_pole.py`, SHA256
`ad15dc0aafc427782d7dc08eee2cf812b5abc5ce5e9a79d5822c9c9cdf0f3105`.
The actual analytic coefficient germs and current convention are inputs to
a new signed-cone/representability proof, not replayed as a trust ritual.

## 1. Actual currents, degrees and retained native guards

Work on the same actual Kummer bidisc `(sigma,nu)` with
`x1=X(sigma²)+nu`, `x2=1/X(sigma²)`, the inherited w2 product sheet,
negative-axis branch and cut orientation. Retain `0<|a+1|<1/8`, `Im(a)>0`,
the normal disc off the three first-elliptic branch values, and the unique
analytic root germ `R0(nu)`, with `R0(0)=1`. The radius exists locally but
is not effective, uniform in a, or global. All A and N below are the actual
analytic nu germs of Theory332, not values extrapolated from cut samples.

Set

`Q=-A[-4](nu)/(3sigma³)-A[-2](nu)/sigma`,
`eta=(N[-5]/sigma⁵+N[-3]/sigma³+N[-1]/sigma)dnu`,
`beta_reg=beta-d_hol Q-eta`.

Theory332 proved beta_reg holomorphic on this actual bidisc, with the exact
changed meromorphic curvature `d_hol beta_reg=d_hol beta-d_hol eta`.
The three removed curvature powers remain sigma^-6,-4,-2 with coefficients
`-5N[-5],-3N[-3],-N[-1]`. The nonzero leading coefficient is retained;
nothing here restores scalar-exact smoothing with the old curvature.

Use exactly the circular transverse PV extension with Euclidean area and
`dbar(1/sigma)=pi delta_0 dbar sigma`. All exterior derivatives of currents
use the ordinary signed current differential. Introduce **actual** currents

`q=PV(Q)` of degree0,
`P=PV(d_hol Q)` of degree1 and bidegree(1,0),
`R=dbar PV(Q)` of degree1 and bidegree(0,1),
`E=PV(eta)` of degree1 and bidegree(1,0),
`S=[beta_reg]` of degree1 and bidegree(1,0),
`H=dR`, `K=dE`, `Omega=dS`, each of degree2.

These are distributions on all compactly supported smooth test forms by the
inherited derivative/PV construction. The identities are literal:

`dq=P+R`, `dP=-H`, `dR=H`, `dE=K`, `dS=Omega`,
`dH=dK=dOmega=0`,
`PV(beta)=P+E+S`.                                    (1)

In particular

`PV(beta)-dq-E=S-R`,
`d(PV(beta)-E)=Omega-H`.                              (2)

K is not an arbitrary curvature symbol: it is the actual distributional
derivative `PV(d_hol eta)+R_eta`. Its meromorphic part has the three N
curvature coefficients above, and its supported part has exactly the
Theory332 normal-contact coefficients `pi(N[-5]partial_sigma^4delta/24`
`+N[-3]partial_sigma²delta/2+N[-1]delta)dbar sigma wedge dnu`.
Consequently `dPV(beta)=Omega+K-H`; every nonexact curvature change and
every supported contact is retained separately in (1)–(2).

## 2. Differentiate the supported residual with the correct wedge signs

The actual scalar-correction residual is

`R=pi[-A[-4]/6 partial_sigma²delta_0-A[-2]delta_0]dbar sigma`.

Because A is analytic in nu and `dbar R=0`, direct differentiation gives

`H=pi[-A[-4]/6 partial_sigma³delta_0-A[-2]partial_sigma delta_0]`
`                                      *d sigma wedge dbar sigma`
`  +pi[A[-4]'/6 partial_sigma²delta_0+A[-2]'delta_0]`
`                                      *dbar sigma wedge dnu`. (3)

The normal-germ derivative includes R0', exactly as in Theory332. The plus
sign in the second line comes from reordering `dnu wedge dbar sigma`.
Differentiating (3) yields two opposite degree-three terms: the nu derivative
of its first line and the sigma derivative of its second line, both in
`d sigma wedge dbar sigma wedge dnu`. They cancel, hence dH=0 independently
of the abstract d² argument. H has bidegree(1,1), not (2,0), and is supported
on the actual divisor `D={sigma=0}`.

Crucially, `H=dR` is exact in the full local current complex. Any obstruction
below is to its **native order-zero representation**, not a nonzero de Rham
or Hodge cohomology class, global algebraic impossibility, or Hodge proof.

## 3. Supply the signed local current-cone equations

Let J be the actual local complex of complex-valued currents, and let F1 J
be its subcomplex of currents whose holomorphic degree is at least1. F1 is
preserved by d. First use the local all-current source receiver J, with its
identity map into J. In degree n define

`C_loc^n=J^n direct-sum F1 J^n direct-sum J^(n-1)`,
`D(A,B,C)=(-dA,-dB,dC-B+A)`.                          (4)

The scalar C-leg is **unfiltered**. Applying (4) twice gives zero: the third
component is `-dB+dA+dB-dA`. This is a real complex of actual currents, not
only a sign pattern. A geometric source would instead be a specifically
provided ordinary chain complex A with its signed chain map `j:A->J`,
replacing the final A by j(A). Merely allowing arbitrary currents in the
first slot does not supply that geometric receiver or map.

All five following degree-two packets close in the local current cone:

`Y_raw=(0,Omega+K-H,P+E+S)`,
`Y_eta=(0,Omega-H,P+S)`,
`Y_exact=(0,Omega-H,S-R)`,
`Y_smooth=(0,Omega,S)`,
`Y_keep=(H,Omega,S-R)`.                              (5)

The B-legs have type(2,0)+(1,1), hence are genuinely in F1. For the first
four packets, the source is the actual zero chain/current. For Y_keep,
the first slot is the actual supported derivative current H; it has not
been produced from an ordinary geometric chain. Each closure follows by
substituting (1). In particular the packet `(0,Omega,S-R)` has residual
`-H`; keeping the smooth curvature forces the all-current source to be H.

The following degree-one homotopies give actual signed transport:

`Y_raw-Y_eta=D(0,-E,0)`,
`Y_eta-Y_exact=D(0,0,q)`,
`Y_exact-Y_smooth=D(0,-P,-q)=(0,-H,-R)`,
`Y_raw-Y_smooth=D(0,-P-E,0)`.                         (6)

Every B-leg in (6) is a type(1,0) current and is genuinely F1; q remains in
the unrestricted scalar C-leg. In particular no illegal F1 cast of R,
which has type(0,1), is needed. These homotopies are actual current-cone
equations, including the supported signs; dropping R or H breaks them.

None of these balanced packets asserts a KLM regulator class. Local current
balance does not create an integer/Tate chain, a specified F^p regulator
complex, admissible proper real cuts/faces, a global cover comparison, or the
raw-to-Asakura F2/period gauge. Indeed the zero-source smooth local packet
is itself a boundary `D(0,-S,0)`. It would be especially wrong to present
that taut local balance as global cycle production.

## 4. A native ordinary-cycle separator from a transverse third jet

An ordinary divisor integration current means a locally finite-mass,
order-zero geometric integration current supported on D, with its ordinary
complex orientation. Finite or locally finite sums with scalar/Tate weights
are still order-zero where the sum has locally finite mass. Every such
current annihilates a test form all of whose coefficients vanish on D.
Non-locally-finite formal chains and derivative-of-delta currents are not
silently included in this native receiver.

Fix an entered nu value nu0 in the analytic chart. Choose a smooth sigma
cutoff chi equal1 near0 and a compactly supported radial smooth bump rho
about nu0, supported inside the chart, normalized by `integral rho darea=1`.
Take the actual compact test two-form

`phi=sigma³ chi(sigma) rho(nu) dnu wedge dbar nu`.      (7)

Its pullback to D is identically zero, so every ordinary divisor integration
current gives zero. But the second line of H in (3) wedges to zero against
phi because it already contains dnu. The first-line delta' term also gives
zero. The remaining term uses

`partial_sigma³delta_0(sigma³ chi)=(-1)³*3!=-6`.

With the explicit orientation

`d sigma wedge dbar sigma wedge dnu wedge dbar nu=-4 dvolume`,

one obtains

`H(phi)=-4pi integral A[-4](nu)rho(nu)darea_nu`
`      =-4pi A[-4](nu0) !=0`.                         (8)

The last equality is exact, not numerical: the radial average of a
holomorphic germ is its value at the center, by termwise angular integration
of its convergent Taylor series. Nonvanishing follows from the inherited
explicit coefficient germ

`A[-4]=-3 i a R0/[2(a-1)(a+1)²] !=0`.

Thus H cannot be the current of an ordinary geometric divisor cycle or any
locally finite-mass order-zero geometric chain with that support. A nonzero
Tate/scalar rescaling does not remove the separator. This does not say that
some larger jet-current, distributional chain or different receiver cannot
realize it; such a producer must be named and checked as a receiver change.

In fact the transverse distributional order is **exactly3**. Formula (3)
gives the upper bound. For the lower bound replace chi in (7) by
`chi(sigma/epsilon)`. All test-form seminorms through order2 tend to zero
like at least epsilon, on one fixed compact set, whereas (8) is unchanged.
An order-at-most2 current could not have that action. This scaling argument
also independently rules out order0. It is an all-test-form distribution
proof; the finite entered jet tests are exact companions, not its substitute.

Therefore Y_keep in (5) closes only in the enlarged all-current source
receiver. If its source is required to be an ordinary geometric divisor
integration current, the required source j(A)=H is impossible in that
specified local class. Changing the B-leg to Omega-H instead gives Y_exact
with zero source, recording the curvature change rather than inventing a
native chain. Since H is exact, this is a representability separator and
not a cohomological algebraicity obstruction.

## 5. Bounded chart/cutoff covariance and native backend

For a constant nonzero holomorphic scale `tau=c sigma`, with nu unchanged,
the same scalar Q and circular PV convention transform exactly:

`A_new[-4]=c³ A[-4]`, `A_new[-2]=c A[-2]`,
`N_new[-5]=c⁵ N[-5]`, `N_new[-3]=c³ N[-3]`,
`N_new[-1]=c N[-1]`.

The nu derivatives transform with the same factors, so (1)–(6) are
transported identities of the same currents. Circular punctures remain
circular under this constant complex scale. The order-zero nonrepresentation
of a fixed transported current is invariant under any actual smooth chart
diffeomorphism: a pullback transports both the witness and the class of
order-zero geometric currents. This is not a claim that independently
reapplying different nonlinear PV prescriptions gives the same current or
counterterm. Such a new regularization can add supported terms and requires
its own comparison.

A cutoff change equal1 on one common neighborhood of D leaves this germ
separator and cone identities unchanged there. If its derivatives are
supported away from D, the extra terms `(dbar chi)PVQ` are ordinary smooth
transition terms there. Nothing establishes global overlap independence,
canonical PV extension, a full nonlinear-coordinate transformation formula,
or admissibility at the Eold attachments.

`apoly/theory333_pole.py` exposes strict `fixture(mode)`, `analyze(packet)`,
`receive_packet(packet)` and `certificate()` for `cone`, `separator`,
`rescale`. The cone mode executes the signed graded shadow of the actual
current bindings. Separator mode accepts literal, unique, canonical Gaussian
rational polynomial coefficients in sigma,barsigma of total degree1..3,
whose divisor trace is zero, with precisely the test receiver of (7).
It does not pretend every entered lower jet separates; those actions can
be zero. The universal cubic witness is separately retained. Rescale mode
handles only constant c with `1/4<=|c|<=4`; other chart changes are not cast
to this operation. Parameter/normal guards are the inherited analytic ones.

The15 tests independently reconstruct d and the signed cone differential,
check all closed packets and four homotopies, omitted-contact/curvature
hostiles, actual-germ derivative cancellation, complex volume/third-jet
actions and zero-action lower jets, constant-scale covariance, and strict
source/filter/branch/sign/domain/budget/authority/no-mutation rejection.
Local proof and computational companion authority remain distinct; no Lean
proof of this analytic/current theorem is claimed.

## 6. Source restrictions, orthogonal mechanism and successor

The post-blind read-only KLM intake is pinned in
`theory333-corpus-pole.md/json`: proper real-cut/face intersections and actual
chain/filter/Tate data precede regulator passage. Our all-current source
cone is not a transported higher-Chow source object. The historical reopening
is a native jet-current receiver carrying exact supported fillers, with a
subsequent separately checked comparison to ordinary geometric chains.

Multiplicity/normal-jet language supplies only a typed mechanism: an
order-zero evaluation receiver forgets transverse jets that an order-three
current detects. No atlas factorization object, multiplicity theorem, or
source binding is identified with H without an actual producer and maps.

Strongest successor: supply and check an actual metric/current receiver
that accepts these transverse jets, with its coefficient, support, filter,
degree and orientation maps, then derive an admissible geometric/global
comparison or a sharper obstruction in that receiver. Fourier/Sobolev
thresholds have not been admitted or computed here; they require a fresh
native metric proof rather than being inferred from the distribution order
or substituted for the old H^-1 forcing receiver. Global normalization,
moving-boundary, chain/Tate and Hodge obligations remain open.

Corpus and local source/receiver work ran. Fresh four-client halo,
trajectory-policy evaluation and authoritative integration remain main-agent
lanes; this packet is one mathematical family, not one sample per receipt.
