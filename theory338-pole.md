# Theory338 — same-Abel relative/absolute de Rham heat and the marked-force defect

Parent closure `3355aa3a`; prospective questions commit
`67ddc9b8dee64526768f4eb3d3d7572c6022d1ba`. The frozen blind packet
`theory338-blind-halo.json` has SHA256
`9e469cf3e26d1efe08f2ae9c00196d77d91fa612c23aea54a77e355ece64c833`.
Necessary input `theory337-pole.md` has SHA256
`f6338fdd8096e75694b8df3ad7e714b8ed3adf011d1676c6169b051099de4efe`;
`apoly/theory337_pole.py` has SHA256
`ee5e47535ce01f675294f1dcb3177969690c2d55477bdd6a0cd0edc80abb1785`.
This is an advisory native reconstruction; root-local adjudication alone can
promote it, and `automatic_promotions=0`.

Scope: the same actual Abel isometry, compact interior localized inherited
circular-PV force, marked coordinate star, and noneffective cube of336/337.
Change the **supplied boundary realization**, not the carrier or interior
metric, to relative or absolute Hodge boundary conditions. Construct its
signed de Rham complex and retain the entire metric/marked-star forcing
defect. No global Kummer metric, numerical cutoff integral, effective L,
global cycle/regulator, old-A1 identification, or endpoint admission follows.

## 1. Actual mixed boundary basis and Hilbert complex

Put `Omega=(-L,L)^4` in the same parallel real Abel coordinates `Y`, and
`kappa=pi/(2L)`. In one coordinate set

```text
s_n(y)=L^-1/2 sin[kappa*n*(y+L)], n>=1,
c_n(y)=L^-1/2 cos[kappa*n*(y+L)], n>=1,
c_0(y)=(2L)^-1/2.
```

Both respective families are complete orthonormal interval bases. For an
increasing q-wedge I, the relative basis uses `c_n` in axes in I and `s_n`
in axes outside I; the absolute basis uses `s_n` in I and `c_n` outside I.
Thus a relative frequency n permits I exactly when every zero-frequency
axis belongs to I; absolute permits I exactly when no zero axis belongs
to I. Each coefficient has its indicated scalar mixed Laplacian domain.
At a face normal to axis j, relative components not containing j have
Dirichlet trace and those containing j have Neumann derivative; absolute
interchanges those conditions. These are the actual flat relative/absolute
Hodge operator conditions, not all-component Dirichlet conditions.

Let `epsilon_j` insert `dY_j` and `iota_j` contract it, with the sign
`(-1)^(#{i in I:i<j})`. At fixed n, writing `b=+1` for relative and `b=-1`
for absolute, differentiation of the displayed sine/cosine functions gives

```text
d_B = b*kappa*sum_j n_j epsilon_j,
delta_B = b*kappa*sum_j n_j iota_j.                 (1)
```

Only insertion in an absent axis and contraction in a present axis occur.
Terms with `n_j=0` vanish, rather than introducing an inadmissible sine-zero
basis vector. The signs in delta include its expression `-sum iota_j
partial_j`; they are not unsigned incidence data. On finite sums,
epsilon and iota are adjoints and satisfy the exterior anticommutation
identities. Consequently

```text
d_B^2=delta_B^2=0,
d_B delta_B+delta_B d_B=kappa^2*|n|^2 Id.             (2)
```

Define d_B by closing its finite-basis graph and delta_B as its Hilbert
adjoint (equivalently the closed displayed contraction). Frequency blocks
are finite-dimensional; their orthogonal direct sum proves the adjoint
and closed-domain assertions without a formal-expression shortcut.
The Hodge form domain is `D(d_B) intersect D(delta_B)`, and (2) gives

`a_B(u,u)=||u||^2+||d_B u||^2+||delta_B u||^2
          =sum_(n,I) (1+kappa^2|n|^2)|u_nI|^2`.       (3)

This also describes the mixed H1 form domain with its primary traces:
relative tangential trace zero or absolute normal trace zero. Odd/even
reflection in each component proves density of the displayed finite
mixed sums in that H1 space; Parseval proves the identity first for finite
sums and then by closure. The operator domain additionally has the other
Neumann conditions in the spectral/weak sense, including at cube corners.
The diagonal realization

```text
A_B,q u=sum lambda_n u_nI e_B,nI,
lambda_n=1+kappa^2|n|^2,
D(A_B,q)={u:sum lambda_n^2 |u_nI|^2<infinity}        (4)
```

is positive selfadjoint by the coefficient adjoint argument of336. Its
interior expression is `1+Delta_Hodge=1+nabla* nabla`. The mass1 shift
retains positivity even for the relative degree4 or absolute degree0
zero-frequency harmonic form. No unshifted inverse through that mode is
asserted. Pulling this complex back by the actual Abel isometry supplies
the covariant realization on the same actual pole chart.

## 2. Differential heat commutation, and the Dirichlet falsifier

Equation (1) preserves n; (4) has the same lambda_n in every degree.
Therefore for fixed B and every t>0,

```text
d_B exp(-t A_B,q/2)=exp(-t A_B,q+1/2)d_B,
delta_B exp(-t A_B,q/2)=exp(-t A_B,q-1/2)delta_B.      (5)
```

Here `A_B,q+1` means the operator in degree q+1, and `A_B,q-1` the
operator in degree q-1; neither means adding/subtracting a scalar.
These equalities first hold on finite sums. The bound
`||d_B u||^2+||delta_B u||^2<=||A_B^(1/2)u||^2`
extends them to the graph domains and to spectral distribution scales,
where either differential maps `H_A^s` continuously to `H_A^(s-1)`.
Interior compact finite-order distributions have polynomially bounded
basis coefficients; the exponential renders all differentiated series
absolutely convergent. Hence (5) applies to these actual forces. On
interior support, the closed-complex distribution differential equals the
ordinary distribution exterior derivative, by integration by parts
against tests; no boundary distribution was introduced.

All-component Dirichlet is an exact hostile control. Take a product of
first sines times `dY_I` and an absent axis j. Its j contribution to d
has first cosine in j and nonzero face trace. It is not in the target
all-Dirichlet form domain. The derivative of its Dirichlet heat evolution
has that nonzero trace, whereas the positive-time Dirichlet heat evolution
of its L2 derivative has zero trace. Thus the latter realization does
not commute with d. The same example with a present axis supplies the
delta failure. Flatness of the interior expression does not repair this
domain mismatch.

## 3. Interior current leading coefficients and first residues persist

The scalar Neumann interval kernel is the plus-reflection companion of337:

`k_N(t;y,y')=sum_m [g_t(y-y'+4mL)+g_t(y+y'+(4m+2)L)]`.

Relative/absolute q-components use the products of the prescribed D/N
kernels, times `e^-t`. Their eigenexpansions are exactly the normalized
mixed bases above, including c_0. On the same compact force support K
inside Omega, every image term other than the direct Gaussian has a
displacement at least2d in some coordinate. Changing reflection signs
does not change the differentiated Gaussian estimate in337. For a
normal-order-J force and every required derivative pair of total order
at most2J, the same bound is

`partial^alpha partial'^beta(K_B-G_4)=
 O(t^(-2-J) exp(-c_K/t)) on K times K`.              (6)

Distribution-kernel pairing therefore gives

`E_B(t)-E_Dirichlet(t)=O(t^(-2-J) exp(-c_K/t))`.       (7)

It does not identify the boundary domains or whole spectra. It identifies
their local interior energy asymptotics to this precision. With all lower
jets and tangential coefficients retained,337's Fourier/parity proof now
gives

`E_B(t)=C t^(-J-1)+O(t^-J)`; `Res_(s=J+1) Z_B=C/J!`.  (8)

All actual constants are preserved:

| Force | J | C | First residue |
| --- | ---: | --- | --- |
| ordinary divisor | 0 | `W/(4pi)` | `W/(4pi)` |
| R_Q | 2 | `pi*|a4|^2*T/576` | `pi*|a4|^2*T/1152` |
| H_dR_Q | 3 | `pi*|a4|^2*T/384` | `pi*|a4|^2*T/2304` |

The same `a4=A[-4]/r`, `T=int|rho|^2 dnu`, and
`W=int|rho|^2/|r|^2 dnu` remain symbolic. Initial convergence is
`Re(s)>J+1`, one-term continuation is `Re(s)>J`, and the positive norm
integral at `s=J+1` still diverges logarithmically. No finite part becomes
admission, and no trace/determinant coefficient is imported.

## 4. Full metric/marked-star defect: commutation is not a force identity

Write `R=R_Q`, `H=dR`, retaining the entire inherited contact coefficients.
Let `T_q=(A^-1)^*` be natural distribution-form transport. In original
real z coordinates the **actual** metric form-density matrix is

`M_q=D*exterior_q(G^-1)`, `G=J^T J`, `D=det_R J>0`.

The full marked-star coefficient force of336 is exactly

`F_R=T_1(M_1^-1 rho R)`, `F_H=T_2(M_2^-1 rho H)`.      (9)

This identity includes the density in the distribution pullback and all
form minors; it is equivalent to `F_Y(w)=F_z(A^*w)`. Natural distribution
form transport commutes with d. Consequently the **exact retained defect**
is

```text
D_force=F_H-dF_R
 =T_2[ rho*M_2^-1*dR-d(rho*M_1^-1*R) ]
 =T_2[ rho*(M_2^-1*dR-d(M_1^-1*R))
                    -d rho wedge M_1^-1*R ].        (10)
```

The first bracket is a genuine degree-dependent metric/marked-star
adapter defect, not merely a cutoff correction. No matrix has been moved
through d without its derivatives. Equation (10) defines the whole
distribution; the calculation below only extracts its principal order.

Here are explicit full-chart ingredients for independently reconstructing
that extraction. In complex coframes let `b=X_sigma`,
`h1=|alpha1|^2`, `h2=|alpha2|^2`, and `s=h2+h1|b|^2`.
Real matrix multiplication gives

```text
M_1^-1 dbar_sigma=(1/h1+|b|^2/h2)dbar_sigma
                                  +(b/h2)dbar_nu,
G d_sigma=s d_sigma+h1*bar_b d_nu,
G dbar_sigma=s dbar_sigma+h1*b dbar_nu,
G d_nu=h1*b d_sigma+h1 d_nu,
M_2^-1=(h1*h2)^-1 exterior_2(G).                     (11)
```

These retain the full variable coefficients, not just central values.
Along the entire divisor, `b=0`, `h2=1`, `h1=|r(nu)|^2`,
`partial_sigma b=beta=X_sigma_sigma(0)=2(a^2-1)/a^2`.
Moreover h1 and h2 have no first normal derivatives, b is holomorphic
with `b=beta*sigma+O(sigma^3)`, and
`c(nu)=-pi*A[-4](nu)/6` is holomorphic and nonzero. R has top
`c partial_sigma^2 delta dbar_sigma`; H has normal top
`c partial_sigma^3 delta d_sigma wedge dbar_sigma` and tangent top
`-c' partial_sigma^2 delta dbar_sigma wedge d_nu`.
At normal order3, (11) scales both normal top terms by1/h1; those terms
cancel in (10). All other terms have normal order<=2, including matrix
derivatives, tangent integration by parts, and the actual cutoff term.

More sharply, the complete normal-order2 symbol of the bracket in (10)
in the original complex chart is

```text
-rho*beta*c *partial_sigma^2 delta d_sigma wedge dbar_nu
+[partial_nu(rho*c/h1)-rho*c'] *partial_sigma^2 delta
                                      dbar_sigma wedge d_nu
+partial_bar_nu(rho*c/h1) *partial_sigma^2 delta
                                      dbar_sigma wedge dbar_nu
+2*rho*beta*c *partial_sigma partial_bar_sigma delta
                                      dbar_sigma wedge dbar_nu. (12)
```

To check the shear terms, `b*partial_sigma^3 delta=-3*beta*
partial_sigma^2 delta+lower`, while the tangent component of the R force
is `b*c*partial_sigma^2 delta dbar_nu=-2*beta*c*
partial_sigma delta dbar_nu+lower`. Its d has both the sigma and barsigma
derivatives. Thus their difference gives the coefficients -beta*c and
+2*beta*c, not zero. Factors containing bar_sigma multiply pure
holomorphic delta jets to zero; the remaining terms in (11) either start
in normal degree2 or are tangent derivatives, giving precisely the other
terms displayed. A normal cutoff identically1 near D contributes nothing.
All undisplayed coefficients of order<=1 remain in (10).

Because beta and c are nonzero in the supplied punctured parameter sector
and rho is not identically zero, the first wedge in (12) is nonzero on a
positive-measure tangent set. Natural Abel transport is invertible and
preserves the principal normal order. Therefore `D_force` has **exact
normal order2**, not merely an upper bound. This persists where d rho=0:
at nu0 with rho locally constant, `ell=F_a'(1/a)/(2F_a(1/a))` gives the
three pure-sigma coefficients `-beta*c`, `ell*c`, `bar_ell*c`, plus the
mixed coefficient `2*beta*c`. The metric defect cannot be called only a
cutoff term, nor can a central identity metric suppress its derivatives.

For either fixed boundary family B, the correct heat transition is now

`exp(-t A_B,2/2)F_H = d_B exp(-t A_B,1/2)F_R
                         +exp(-t A_B,2/2)D_force`.  (13)

This supplies a differential-compatible receiver **with** the actual
forcing correction. It does not alter the selected rho H to d(rho R).
The defect has a smooth compact tangent coefficient representation of
order2, including its mixed normal symbol.337's general top-symbol formula
therefore gives `E_defect=C_defect*t^-3+O(t^-2)`, with
`C_defect=(2pi)^-2 int_du int exp(-|v|^2)|P_defect,2(u,v)|^2 dv>0`.
The first defect residue is `C_defect/2`, and its negative-scale admission
threshold is strictly `s>3`. This symbolic general coefficient is not an
evaluated cutoff integral. H and dF_R have the same order3 principal
coefficient and the same first residue; (13) does not erase the correction.

## 5. Exact companions, guards and successor frontier

`apoly/theory338_pole.py` exposes `fixture`, `receive_packet`, `execute`,
`analyze`, and `certificate`, with the sort boundary
`AbelDeRhamHeatInput -> NativeAbelDeRhamHeat` and three literal modes.
Exact companions retain signed insertion/contraction, zero-frequency
eligibility, d^2/delta^2, the anticommutator, boundary pattern, the inherited
top normalization, and actual central first-metric-jet shear values.
Full inherited PV/test transport remains addressable by reconstruction
call and canonical digest; it is not replaced by a long copied array.
Finite checks do not prove selfadjoint domains or the analytic remainder.

Cheapest falsifiers are: derivative of a first sine escapes all-Dirichlet
trace; absolute d carries the negative sine/cosine sign; a zero cosine
mode must not create a sine-zero state; marked-star forcing is not natural
de Rham current transport; the shear coefficient -beta*c is nonzero even
for locally constant rho; scalar image-kernel value estimates do not by
themselves bound polar-jet derivatives. All strict carrier, branch, PV,
cutoff, mass, boundary and authority guards remain part of the interface.

The strongest immediate successor is the full subleading current-energy
expansion and its exact adapter-sensitive coefficients. For finite normal
jets with smooth compact tangential coefficients, the already derived
Fourier expression has finite normal Gaussian moments times
`<a_alpha,exp(t Delta_tan)a_beta>`, multiplied by e^-t. Tangential Taylor
remainders can in principle yield arbitrary finite asymptotic orders;
parity restricts the normal powers to integers. An actual all-orders
remainder proof, bookkeeping of lower metric/cutoff jets, and the reciprocal
Gamma zeros are still needed before claiming a farther or entire
forcing-Mellin continuation. This is a research question, not a transported
heat-trace/determinant theorem or a present338 result. Independent global
geometry/realization and cycle/regulator debt remain open.

## 6. Post-proof primary-source challenge

After the native proof above was written, the actual read-only mirrored
TeX of `2609.20339v1` was inspected; exact source, archive and passage
pins are in `theory338-corpus-pole.md/json`. Its relative-Hodge
quadratic-form domain and explicit warning against replacing the combined
graph domain by compact smooth closure provide useful domain controls.
Its three-dimensional Maxwell essential-spectrum and smooth-boundary
operator claims are not transported onto our four-dimensional cube. It
does not supply the marked-star defect or any polar heat coefficient.
The native spectral closure, image derivatives and full metric forcing
calculation remain receiver-local; the source read is not independent
native evidence and cannot authorize automatic promotion.
