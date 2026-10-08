# Theory355 — actual fixed-algebra-relative finite quantum entropy

This is the advisory finite-quantum discovery packet at repository baseline
`52bd98d4025c07a32714eeb6282bd5df09f7ed95`, extending current Theory354. The
fresh blind packet `theory355-blind-halo.json` was frozen at SHA256
`d1d9581ab16d5c1c813e49143b15c7fa522bf07b9274f2ba858bee638ace22d0` before
new literature conditioning. Its primary producer is
`apoly/theory355_entropy.py`; exact computations support the following written
proof, and neither replaces the other. Root alone adjudicates promotion;
`automatic_promotions = 0`. No Lean/kernel verification is claimed.

## 1. Pinned receiver and the actual expectation

The inherited actual carrier is
\[
 G=(\mathbb Z/3)^4,\quad U_ve_x=e_{x+v},\quad
 M=M_{81}(\mathbb C),\quad \tau=\operatorname{Tr}_{81}/81.
\]
The original lexicographic vertex addresses, all 81 literal translation
permutations, the original normalized determinant increment
\(\Psi=F_{353}-F_{353}(0)\), the negative Laplace sign, and the matched
principal upper-Gamma/Log branches are retained. Theory354's actual positive
law and rates are necessary proof inputs:
\[
 T_u(X)=\sum_{v\in G}p_u(v)U_vXU_v^*,\qquad
 G_0(X)=\frac{d}{du}T_u(X)\big|_{u=0}
       =\sum_{v\ne0}q(v)(U_vXU_v^*-X),                         \tag{1}
\]
where \(p_0=\delta_0\), every \(p_u(v)>0\) when \(u>0\), and all 80
off-identity \(q(v)\) are strictly positive and finite. The inherited positive
Laplacian-sign generator is \(L=-G_0\). The symbol \(G_0\) here denotes the
evolution generator, not the finite group or a value of the density.

Define the actual map
\[
 E(X)=\frac1{81}\sum_{v\in G}U_vXU_v^*.                       \tag{2}
\]
Its literal Kraus matrices are \(U_v/9\). Thus it is completely positive,
unital and trace preserving. The actual group multiplication implies
\(E^2=E\) and \(E\operatorname{Ad}U_v=\operatorname{Ad}U_v E=E\).
Its range is the actual translation commutant
\[
 N=\operatorname{span}_{\mathbb C}\{U_v:v\in G\},\quad\dim N=81.
\]
If \(a,b\in N\), commuting them through the sum proves
\(E(aXb)=aE(X)b\). For \(a\in N\), trace invariance gives
\(\tau(E(X)a)=\tau(Xa)\). This proves the conditional expectation and its
trace pairing on this receiver, rather than assigning that name by source
proximity. Also \(ET_u=T_uE=E\), hence the reference \(E(\rho)\) will remain
constant along the clock.

The exact matrix construction groups positions by their native displacement:
\[
 E(X)_{ij}=\frac1{81}\sum_{x\in G}X_{x+(i-j),x}.
\]
Here each index in the summand is its actual vertex address. The 81
displacement supports are the actual \(U_v\) supports, each containing 81
matrix positions. This is an explicit map on the original \(81\times81\)
carrier, without a \(6561\times6561\) superoperator allocation.

For every PSD density \(\rho\) with \(\tau(\rho)=1\), put
\(\sigma=E(\rho)\). The identity term in (2) gives
\[
 \sigma\ge\rho/81,\qquad \operatorname{supp}\rho
                      \le\operatorname{supp}\sigma.             \tag{3}
\]
Write \(P=\operatorname{supp}\sigma\). Since \(\sigma\in N\), its spectral
projection \(P\) commutes with all translations. Every channel and every
matrix used for this density therefore restricts to the finite corner
\(PMP\). On this corner \(\sigma\) is strictly positive. The trace remains
the restriction of \(\operatorname{Tr}_{81}/81\); it is not silently
renormalized to \(\operatorname{Tr}_{\operatorname{rank}P}/\operatorname{rank}P\).

## 2. Relative entropy, convexity, and Klein with explicit premises

For PSD \(A\) set \(F(A)=\tau(A\log A)\), with \(0\log0=0\). For equal
trace PSD \(A,B\), with \(\operatorname{supp}A\le\operatorname{supp}B\),
define Umegaki relative entropy on \(\operatorname{supp}B\) by
\[
 D_\tau(A\Vert B)=\tau(A\log A)-\tau(A\log B).                 \tag{4}
\]
It is finite when \(B\) is positive definite on that support. No full-matrix
finite \(\log A\) is asserted when \(A\) has a zero eigenvalue.

The finite matrix facts used below can be reconstructed locally. On a strictly
positive matrix \(A\), scalar spectral calculus gives the convergent log
resolvent identity and its derivative
\[
 \log A=\int_0^\infty\bigl[(1+s)^{-1}I-(A+sI)^{-1}\bigr]ds,
 \quad D\log_A(H)=\int_0^\infty(A+sI)^{-1}H(A+sI)^{-1}ds.      \tag{5}
\]
The first formula is verified on each positive scalar eigenvalue by elementary
integration. The second follows from differentiating the inverse; the
positive smallest eigenvalue provides an integrable uniform majorant near
zero and the integrand is \(O(s^{-2})\) at infinity. Along a Hermitian
direction \(H\), cyclicity and the scalar identity
\(\int_0^\infty \lambda(\lambda+s)^{-2}ds=1\) give
\[
 DF_A(H)=\tau(H(\log A+I)),\qquad
 D^2F_A(H,H)=\int_0^\infty
       \tau(H(A+sI)^{-1}H(A+sI)^{-1})ds\ge0.                  \tag{6}
\]
The last integrand is the squared Hilbert--Schmidt norm, with the named
normalized trace, of
\((A+sI)^{-1/2}H(A+sI)^{-1/2}\). It is positive for nonzero Hermitian
\(H\). Thus \(F\) is strictly convex on positive matrices. Continuity of
\(x\log x\) at zero extends convexity to the PSD cone. Unitary invariance
follows directly from spectral calculus and trace cyclicity.

The tangent inequality for this convex function gives
\[
 F(A)-F(B)-\tau((A-B)(\log B+I))\ge0.                         \tag{7}
\]
When traces agree this is exactly \(D_\tau(A\Vert B)\ge0\). Restrict to
\(\operatorname{supp}B\), regularize a singular \(A\), and pass to the limit
to obtain the same result. Equality forces \(A=B\): unless the direction is
zero, the line from positive \(B\) to \(A\) has a strictly positive Hessian
for every interior parameter. This is the needed finite Klein inequality
and equality condition. No quantum data-processing theorem is imported.

Since \(\log\sigma\) on \(P\), extended by zero on \(P^\perp\), is in
\(N\), the trace pairing in section 1 gives
\[
 D_\tau(\rho\Vert E\rho)=F(\rho)-F(E\rho)\ge0,
 \qquad D_\tau(\rho\Vert E\rho)=0\Longleftrightarrow\rho=E\rho. \tag{8}
\]
This also proves finiteness at rank-deficient initial densities by (3).
The reference is input dependent, and is the actual 81-dimensional fixed
algebra expectation. It is not the scalar state \(I\).

For a random-unitary channel \(B(A)=\sum_jb_jV_jAV_j^*\), if every \(V_j\)
commutes with \(\sigma\), convexity and unitary invariance give
\[
 D_\tau(B(A)\Vert\sigma)\le\sum_jb_jD_\tau(V_jAV_j^*\Vert\sigma)
                          =D_\tau(A\Vert\sigma).               \tag{9}
\]
The first inequality only requires convexity in the first argument of (4),
because the second argument is fixed. This specialized proof is sufficient
for the actual residual channel below; no generic DPI or joint convexity
claim is required.

There is also a sharp finite entropy capacity. For positive matrices
\(A\ge B>0\), congruence with \(B^{-1/2}\) and scalar spectral calculus prove
\(A^{-1}\le B^{-1}\); apply the same argument to \(A+sI,B+sI\) in (5) to
obtain \(\log A\ge\log B\). Thus (3), on faithful densities, gives
\(\log\sigma\ge\log\rho-\log81\,P\). Pairing this positive matrix
inequality with positive \(\rho\) proves
\[
                0\le D_\tau(\rho\Vert E\rho)\le\log81.       \tag{8a}
\]
For singular data use the trace-preserving support regularization (12);
\(E\rho_\epsilon\ge\rho_\epsilon/81\) still holds, so continuity in (8)
extends the bound. The actual pure-vertex density
\(\rho=81|e_0\rangle\langle e_0|\) has \(E\rho=I\), and its entropy is
exactly \(\log81\). Hence the bound is sharp on the original native carrier.

## 3. Actual entropy production and the rank-deficient endpoint

Suppose \(A_u=T_u\rho\) is positive definite on \(P\). Differentiating
finite-dimensional functional calculus in (6), using
\(\tau(G_0 A_u)=0\) and \(E(G_0 A_u)=0\), gives
\[
 \begin{split}
 -\frac d{du}D_\tau(A_u\Vert\sigma)
 &=\sum_{v\ne0}q(v)\tau((A_u-U_vA_uU_v^*)\log A_u)\\
 &=\sum_{v\ne0}q(v)D_\tau(U_vA_uU_v^*\Vert A_u)\ge0.          \tag{10}
 \end{split}
\]
The last equality uses \(F(U_vA_uU_v^*)=F(A_u)\), and each term is
nonnegative by (7). The reference-log contribution vanishes because
\(\log\sigma\in N\). All 80 coefficients are positive. By the equality
condition in (7), production is zero exactly when \(A_u\) is fixed by every
translation, equivalently \(A_u=E(A_u)\).

When \(u>0\), let \(m_u=\min_vp_u(v)>0\). The actual positive law gives
\[
 A_u\ge m_u\sum_vU_v\rho U_v^*=81m_u\sigma,                    \tag{11}
\]
so \(A_u\) is automatically faithful on \(P\). Therefore (10) is valid
for every positive finite time, including initial rank-deficient densities.
At \(u=0\) it is valid only when \(\rho\) is faithful on \(P\). For example
a rank-one \(\rho\) with full-rank \(E\rho\) has finite (8), but a translated
rank-one state can have support outside its own support. The corresponding
\(D_\tau(U_v\rho U_v^*\Vert\rho)=+\infty\). A finite full-matrix log or a
finite initial production must not be substituted there. Formula (10)
has an extended-valued endpoint interpretation, not a native finite-log
receipt.

One useful regularization, retaining both the actual trace and support, is
\[
 \rho_\epsilon=\frac{\rho+\epsilon P}{1+\epsilon\tau(P)},\qquad
 E\rho_\epsilon=\frac{\sigma+\epsilon P}{1+\epsilon\tau(P)}.
                                                                    \tag{12}
\]
Both are faithful on \(P\), have trace one, and converge to their original
matrices. Equation (8) and continuity of \(x\log x\) permit passage to the
limit for finite-time entropy and its decay. They do not assert convergence
to a finite initial logarithmic derivative.

## 4. Strict native rate order and an explicit rational certificate

The inherited actual353 density and actual354 heat law are
\[
 k(t)=\frac1{2t}\int_0^\infty e^{-x-(4t/3)x^2}dx,
 \quad h_t(v)=A(t)^{4-r}B(t)^r,
 \quad A(t)=\frac{1+2e^{-3t}}3,
 \quad B(t)=\frac{1-e^{-3t}}3,
 \quad r=\#\{j:v_j\ne0\}.                                   \tag{13}
\]
For \(v\ne0\),
\[
 q(v)=\int_0^\infty h_t(v)k(t)dt
     =-\sum_{s=1}^4\Psi(3s)E_s(0,v),\quad0<q(v)\le6.          \tag{14}
\]
The exact finiteness and \(\le6\) guard are inherited354 inputs. As
\(A(t)>B(t)>0\) for every \(t>0\), subtracting consecutive shells in (13)
proves the new strict order
\[
 q_1>q_2>q_3>q_4>0,\qquad\min_{v\ne0}q(v)=q_4.               \tag{15}
\]
The differences are integrable since the two individual rates are finite.
Exactly 16 native vertices attain the minimum. The actual Hamming-projector
polynomial \((1+2z)^{4-r}(1-z)^r\) at \(r=4\) is \((1-z)^4\), so
\[
 q_4=\frac{4\Psi(3)-6\Psi(6)+4\Psi(9)-\Psi(12)}{81}>0.        \tag{16}
\]
Positivity of this alternating Gamma expression follows from its positive
integral, not the signs of its individual coefficients.

An explicit rational lower bound is available without evaluating Gamma,
quadrature, or an exponential. On \(1\le t\le2\), the exponential series
gives \(e^3>1+3+9/2>8\), hence
\(B(t)>7/24\) and \(A(t)\ge1/3>7/24\). Thus every \(h_t(v)\) is at least
\((7/24)^4\). Restrict the positive integral in (13) to \(0\le x\le1/2\),
use \(1/(2t)\ge1/4\) before lowering the integral, and use
\(e^{-z}\ge1-z\). This yields
\[
 \begin{split}
 k(t)&\ge\frac14\int_0^{1/2}e^{-x-(8/3)x^2}dx\\
     &\ge\frac14\int_0^{1/2}(1-x-(8/3)x^2)dx
      =\frac{19}{288}.                                     \tag{17}
 \end{split}
\]
The polynomial can be negative near the right endpoint; this does not
invalidate its pointwise lower bound for the positive exponential. Keeping
the prefactor step before this lower bound avoids multiplying an inequality
with a variable prefactor against a negative lower integrand.
Integration over the interval of length one proves
\[
 q(v)\ge\frac{19}{288}\left(\frac7{24}\right)^4
       =\frac{45619}{95551488},\qquad
 c:=81q_4\ge\frac{45619}{1179648}>0.                          \tag{18}
\]
These are rational certified lower bounds for the actual rates, not numerical
evaluations or approximations of (16).

The \(v=0\) integral \(\int h_t(0)k(t)dt\) diverges: \(h_t(0)\to1\) and
\(tk(t)\to1/2\) at zero. It is never an off-identity jump rate. The identity
generator coefficient is the finite negative exit rate
\(-\sum_{v\ne0}q(v)\), exactly as in (1).

## 5. Actual Doeblin channel decomposition and quantitative entropy decay

Set \(r=q_4\). Since there are 80 off-identity translations, (2) gives
\[
 \sum_{v\ne0}r(\operatorname{Ad}U_v-I)=81r(E-I)=c(E-I).
\]
Consequently the actual generator decomposes exactly as
\[
 G_0=c(E-I)+R,\qquad
 R=\sum_{v\ne0}(q(v)-q_4)(\operatorname{Ad}U_v-I).              \tag{19}
\]
Each residual coefficient is nonnegative by the native integral order (15).
Let \(\lambda=\sum_{v\ne0}(q(v)-q_4)\). If \(\lambda>0\), put
\(C=\lambda^{-1}\sum_{v\ne0}(q(v)-q_4)\operatorname{Ad}U_v\).
The convergent expansion
\[
 B_u=e^{uR}=e^{-\lambda u}\sum_{n=0}^\infty
                         \frac{(\lambda u)^n}{n!}C^n          \tag{20}
\]
is a random-unitary unital trace-preserving channel on this actual finite
translation group. Its coefficients are positive and have sum one; products
of its actual translations are again actual translations. If \(\lambda=0\)
the same channel is the identity. Every translation fixes \(\sigma\), and
\(EB_u=B_uE=E\). Thus \(R\) commutes with \(E\), while
\[
 e^{cu(E-I)}=e^{-cu}I+(1-e^{-cu})E.
\]
Using the semigroup exponential and (19) proves the exact receiver-local
factorization
\[
 T_u\rho=e^{-cu}B_u\rho+(1-e^{-cu})\sigma.                    \tag{21}
\]
Apply convexity with the fixed reference \(\sigma\) and (9):
\[
 \boxed{D_\tau(T_u\rho\Vert E\rho)
       \le e^{-cu}D_\tau(\rho\Vert E\rho)
       \le e^{-45619u/1179648}D_\tau(\rho\Vert E\rho),
 \quad c=4\Psi(3)-6\Psi(6)+4\Psi(9)-\Psi(12).}                \tag{22}
\]
This holds for every PSD \(\tau\)-normalized density, all finite real
\(u\ge0\). It is equality at \(u=0\); the single identity channel there
still has 6561 fixed dimensions, whereas the semigroup fixed algebra remains
the 81-dimensional \(N\). The reference in (22) does not change at zero.
Together with (8a), it also gives the uniform bound
\[
 D_\tau(T_u\rho\Vert E\rho)\le(\log81)e^{-cu}
                    \le(\log81)e^{-45619u/1179648}.            \tag{22a}
\]

There is also a full differential proof path. On the faithful corner, the
dephasing part of production is
\[
 c\tau((A-\sigma)\log A)
     =c\bigl[D_\tau(A\Vert\sigma)+D_\tau(\sigma\Vert A)\bigr]. \tag{23}
\]
The identity follows because \(\tau((A-\sigma)\log\sigma)=0\). Residual
production is a sum of nonnegative relative entropies weighted by
\(q(v)-q_4\), so
\[
 \boxed{\mathrm{EP}(A)\ge cD_\tau(A\Vert E A).}               \tag{24}
\]
Here the convention is exactly \(\mathrm{EP}\ge cD\). In a convention
\(\mathrm{EP}\ge2\alpha D\), this gives \(\alpha\ge c/2\), not \(c\).
Gronwall gives the first bound in (22) for faithful data; (12) extends it to
all PSD data. The direct convex-mixture proof remains an alternate path that
avoids differentiating rank-deficient initial data.

The coefficient \(c=81q_4\) is the maximal coefficient for this particular
uniform-translation Doeblin decomposition: subtracting a larger constant
from every off-identity rate makes a weight-four residual rate negative.
It is not claimed to be the optimal relative entropy-production constant.
No spectral-gap-only inference, primitive hypercontractivity, or conditional
tensorization theorem is used here.

## 6. Uniform written theorem at every finite amplification

The preceding proof also constructs an explicit family of mathematical
receivers, without extending native density ingress or allocating an ancillary
matrix through the native API. For every positive integer \(n\), name
\[
 M_n^{\rm amp}=M_{81}\otimes M_n=M_{81n}(\mathbb C),\quad
 \tau_n=\operatorname{Tr}_{81n}/(81n),\quad
 V_{v,n}=U_v\otimes I_n,
\]
and define \(E_n=E\otimes\operatorname{id}_{M_n}\),
\(T_{u,n}=T_u\otimes\operatorname{id}_{M_n}\) using the same 81 actual
translation matrices with an identity ancillary factor. Their fixed algebra
is \(N\otimes M_n\), of dimension \(81n^2\); in the actual character basis
it consists of 81 diagonal \(n\times n\) blocks. It is not generally
commutative. At the single zero-time channel the full fixed space has
dimension \(6561n^2\). These are expressly different receivers from the
native \(M_{81}\) port.

Every proof step remains valid with this explicitly named finite trace:
\(E_n\) is a trace-preserving bimodule conditional expectation,
\(E_n\rho\ge\rho/81\), its support commutes with each \(V_{v,n}\), and its
support logarithm lies in \(N\otimes M_n\). Convexity (5)–(7) requires only
finite positive matrices, not an abelian reference. Since a fixed matrix
commutes with every \(V_{v,n}\), (9) and the same residual random-unitary
proof still apply. No rate is changed; (19) now reads
\(G_n=c(E_n-I)+R_n\), with the very same \(c=81q_4\). It follows that
\[
 \boxed{\begin{aligned}
 D_{\tau_n}(T_{u,n}\rho\Vert E_n\rho)
   &\le e^{-cu}D_{\tau_n}(\rho\Vert E_n\rho)
    \le(\log81)e^{-cu},\\
 \mathrm{EP}_n(A)&\ge cD_{\tau_n}(A\Vert E_nA),
 \qquad c\ge45619/1179648.
 \end{aligned}}                                                \tag{24a}
\]
The decay and capacity statements apply to every PSD normalized density and
every finite real nonnegative time at each finite \(n\). The production
statement has the same faithful-reference-support guard as (10). The constant
is uniform in \(n\), but is not claimed optimal, either natively or completely.
This is a written complete finite-amplification bound with no DPI premise.
It asserts no infinite von Neumann tensor-product, unbounded-domain, or
ancillary native allocation theorem.

One exact \(n=2\) entangled witness verifies the changed trace and support
mathematically. Use addresses \(2i+a\), where \(i\) is the original vertex
address and \(a\in\{0,1\}\), and put
\[
 b=|e_0,0\rangle+|e_1,1\rangle,\quad P_0=bb^*/2,
 \quad\rho_2=162P_0=81bb^*.
\]
The normalized physical pure state is \(P_0\). Its physical ancilla reduction
is \(I_2/2\), so it is entangled; the normalized-density ancilla reduction
using \(\operatorname{Tr}_{81}/81\) is \(I_2\). The 81 actual translated
\(P_v=V_{v,2}P_0V_{v,2}^*\) have pairwise disjoint two-position supports,
so are mutually orthogonal rank-one projections. Their explicit sum gives
\[
 E_2\rho_2=2\sum_vP_v,\quad\operatorname{rank}(E_2\rho_2)=81,
 \quad D_{\tau_2}(\rho_2\Vert E_2\rho_2)=\log162-\log2=\log81. \tag{24b}
\]
The producer supplies the 4-entry \(\rho_2\), 324-entry reference matrix,
trace and positive-spectrum receipts for this one hardcoded witness. Exact
tests reconstruct its actual 81-term average, projection identities, nested
support, trace and ancilla reduction independently. Its entire trajectory is
also explicit symbolically:
\(T_{u,2}\rho_2=162\sum_vp_u(v)P_v\), with entropy
\(\sum_vp_u(v)\log(81p_u(v))\), taking \(0\log0=0\).

## 7. Native density admission, actual spectral log witnesses, and hostiles

Native ingress admits bounded exact \(\mathbb Q(\zeta_3)\) Gram factors
\[
 H=BB^*+\epsilon I,\quad\epsilon\ge0,\quad
 \rho=H/\tau(H),\quad\tau(H)>0.                               \tag{25}
\]
Thus positivity is certified by an actual factorization, never a numerical
eigenvalue tolerance. A positive \(\epsilon\) proves global faithfulness;
for \(\epsilon=0\), sparse exact Gaussian elimination computes
\(\operatorname{rank}B=\operatorname{rank}\rho\). The inherited field
conventions are \(\zeta^2+\zeta+1=0\) and
\(\overline{a+b\zeta}=(a-b)-b\zeta\), so its norm is
\(a^2-ab+b^2\ge0\).

Let \(f_\chi(v)=\zeta^{\chi\cdot v}/9\) be the actual unitary character
basis. The exact rational spectrum of the constructed reference is
\[
 \lambda_\chi(E\rho)=\frac{\epsilon+
       81^{-1}\sum_j|\sum_v\zeta^{-\chi\cdot v}B_{vj}|^2}
                   {\epsilon+81^{-1}\sum_{v,j}|B_{vj}|^2}.    \tag{26}
\]
Every norm in (26) is computed exactly in the field and is a rational
nonnegative real. The producer returns all 81 eigenvalues with character
addresses, their trace sum, and the actual matrices \(\rho,E\rho\). Their
positive eigenvalue count is \(\operatorname{rank}\sigma\). Since (3)
gives nested supports, equality of the two exact ranks admits faithfulness
on the reference support. The native logarithm stays symbolic; matrix
spectral calculus defines it on this explicit carrier.

The default actual noncommutative witness is
\(b=e_0+\zeta e_1\), \(B=b\), \(\epsilon=1\), so
\[
 \rho=\frac{81}{83}(I+bb^*),\quad
 P_b=bb^*/2,\quad
 \log\rho=\log(81/83)I+\log3\,P_b.                            \tag{27}
\]
Its spectrum is \(243/83\) once and \(81/83\) eighty times. Its reference
has exact eigenvalues \(85/83\) 27 times and \(82/83\) 54 times. These
spectra are checked on the actual factor and character basis, giving an
exact scalar-log expression for its relative entropy.
For each actual translation,
\[
 D_\tau(U_v\rho U_v^*\Vert\rho)
   =\frac2{83}\bigl(1-\operatorname{Tr}(U_vP_bU_v^*P_b)\bigr)\log3.
\]
The overlap is \(1/4\) for the two displacements \(\pm(0,0,0,1)\) and
zero for the other 78 nonidentity translations. Computing these overlaps
on the native matrices and summing actual rates yields
\[
 \mathrm{EP}(\rho)=\log3\left[
 \frac7{2241}\Psi(3)+\frac2{249}\Psi(6)
 +\frac{20}{2241}\Psi(9)+\frac8{2241}\Psi(12)\right].          \tag{28}
\]
This is a validated exact finite witness, not a Gamma/log numerical value.
Changing only \(\epsilon\) to zero gives a rank-one density with full-rank
reference; native dissipation ingress with \(u=0\) explicitly withholds the
finite-log formula, while positive time admits it by (11).

An independent faithful nonscalar fixed witness uses the actual factor
\(B=I+\frac12U_w\), \(w=(0,0,0,1)\), \(\epsilon=0\). It yields
\[
 \rho_{\rm fix}=I+\frac25(U_w+U_w^*),\quad E\rho_{\rm fix}=\rho_{\rm fix},
 \quad T_u\rho_{\rm fix}=\rho_{\rm fix}\ \hbox{for all }u.    \tag{29}
\]
Its actual Fourier eigenvalues are \(9/5\) 27 times and \(3/5\) 54 times,
so it is positive definite, trace one, and nonscalar. Its scalar-reference
entropy is strictly positive:
\[
 D_\tau(\rho_{\rm fix}\Vert I)
       =\frac35\log(9/5)+\frac25\log(3/5)>0.                 \tag{30}
\]
Strictness follows from (7) since \(\rho_{\rm fix}\ne I\), without a log
evaluator. Any uniform positive-rate decay of this entropy to scalar
identity, or convergence of every density to \(I\), fails on (29). Its
correct relative entropy to \(E\rho_{\rm fix}\) is exactly zero. The fixed
dimension 81, diagonal fixed dimension 1, and single-channel-at-zero fixed
dimension 6561 remain distinct receipts.

## 8. Port, authority, falsifiers, and successor frontier

The unique input/output sorts are `Theory355FixedAlgebraEntropyInput` and
`Theory355FixedAlgebraEntropyConstruction`. The five native modes are
`conditional-expectation`, `relative-entropy`, `entropy-dissipation`,
`entropy-decay`, and `nonprimitive-hostile`. Fixtures contain the actual
Theory354 quantum-channel parent packet and canonical rational time.
The ingress budget is 81 row addresses, 1–81 factor columns, at most 256
nonzero factor entries, and canonical rational strings of length at most 64
with numerator/denominator magnitudes at most one million. Time ingress is
the inherited interval `[0,64]`; the theorem itself covers all finite real
nonnegative times. Derived exact arithmetic is not capped, and each derived
matrix has at most 6561 entries. Duplicate/zero factor entries, floats,
booleans, changed normalization/trace/reference/sign/branch, unbounded factor
allocations, and zero total density are rejected before the corresponding
construction. The hostile mode admits only its named frozen factor.

Exact new-purpose tests independently reconstruct the expectation average,
Fourier eigenvalues, Gram positivity/rank witnesses, rank-one matrix-log
production, coefficientwise generator decomposition, sharp entropy capacity,
and the actual entangled two-dimensional amplification witness. They test support
corners, zero and positive times, boundary budgets, and malformed/primitive
casts. No inherited incidence or top-period census is replayed. The frozen
evidence is `theory355-entropy.json`; `theory355-entropy-validation.json`
binds its focused test receipt. All modes are one correlated mathematical
family, not five independent learning examples.

The receiver-local written conclusions are (2)–(3), (8), the supported
production identity (10), sharp capacity (8a), strict rate order (15), certified
constant (18), conditional entropy decay/production (22)–(24), the uniform
written finite-amplification theorem (24a), and its exact witness (24b), with the actual
hostile (29)–(30). The finite arithmetic receipt is computational evidence;
the manuscript is analytic proof; neither is a formally verified kernel.
New literature can challenge assumptions or suggest successors, but is not
a premise of this reconstruction. Source-reader compatibility and authority
remain in the separate root corpus receipt.

The strongest immediate entropy successors are the optimal relative and
complete production constants on these actual nonprimitive finite carriers,
conditional tensorization, and a reviewed native ancillary allocation port.
The executable input remains exactly the original \(M_{81}\) density port;
`written_complete_finite_amplification_entropy_bound=True` and
`native_ancilla_allocation_api=False` are separate authority receipts.
Certified Gamma/log evaluation, sampling, infinite or nonabelian native
carriers, unbounded diffuse domains, normalized diffuse RDIC, and every
standing hard benchmark gate remain separate obligations. The proof never
casts this finite relative theorem into those clients. A failure of positive
actual rates, trace preservation, fixed-algebra bimodule/trace pairing, or
the native density support guards would reopen the affected conclusion;
changing receiver, coefficient, metric, branch or reference requires a new
local proof rather than retrospective promotion.
