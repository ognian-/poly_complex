# Theory354 — native Gamma clocks retain the original top periods

This is an advisory receiver-local construction at repository baseline
`9ef0e2609e53f266b7eb6433288313f7a7193581`, after the fresh blind packet
`theory354-blind-halo.json` was frozen at SHA256
`536d997013d5d5f5adc0e76b754a6ecfc1761e6a06179fe0dcc96edb910f1148`.
Root alone adjudicates the resulting claims; `automatic_promotions = 0`.
The proof below constructs operators on actual native carriers. The exact
producer is `apoly/theory354_clock.py`; its arithmetic checks support, but do
not replace, the written analytic proof. There is no Lean/kernel proof claim.

## 1. Original cells, differential, metric, and Fourier reconstruction

Let \(G=(\mathbb Z/3)^4\), with its historical lexicographic vertex order. The
original attached degree-\(p\) cubical cell is \([v,I]\), where \(v\in G\),
\(I\subset\{0,1,2,3\}\) is an increasing \(p\)-tuple, and \(0\le p\le3\).
Its address is \(\binom4p\operatorname{index}(v)+\operatorname{index}(I)\).
The increasing-axis orientation gives the actual signed integral incidence
\[
 \partial[v,(i_0,\ldots,i_{p-1})]
 =\sum_{k=0}^{p-1}(-1)^k
 \bigl([v+e_{i_k},I\setminus i_k]-[v,I\setminus i_k]\bigr).       \tag{1}
\]
These are the actual Theory345/348 cells and boundary columns. This producer
reconstructs every column from (1), then compares both inherited native
producers. It retains
\[
 (\dim C^0,\dim C^1,\dim C^2,\dim C^3)=(81,324,486,324),\qquad C^4=0.
\]
There is no ambient four-cell in this complex. The differential is
\(d=\partial^{\mathsf T}\) with the original integer entries. We extend scalars
to complex Hilbert cochains and give every addressed cell its ordinary unit
norm, with distinct cells orthogonal. Adjoints and all clocks below refer to
this particular metric. The original integral differential and period
quotient remain unchanged; the clock is a complex observer, not an integral
cell map or a changed integral complex.

Set \(\zeta=e^{2\pi i/3}\). For \(\chi\in G\), write
\(e_\chi(v)=\zeta^{\chi\cdot v}\), \(s(\chi)=\#\{j:\chi_j\ne0\}\), and
\(\delta_j=\zeta^{\chi_j}-1\). On a cochain
\(f(v,I)=e_\chi(v)a_I\), evaluating (1) gives, literally,
\[
 (d_\chi a)_J=\sum_{k=0}^{p}(-1)^k
          \delta_{j_k}a_{J\setminus j_k},\qquad |J|=p+1\le3.    \tag{2}
\]
This directly verifies the Fourier/Koszul description on the retained
incidence; no completed-torus spectrum is used as a producer. Fourier
orthogonality follows from the product of four finite sums
\(\sum_{r=0}^2\zeta^{kr}=3\mathbf1_{k=0}\). Thus
\[
 \widehat f(\chi,I)=\frac1{81}\sum_{v\in G}e_{-\chi}(v)f(v,I),\qquad
 f(v,I)=\sum_{\chi\in G}e_\chi(v)\widehat f(\chi,I).             \tag{3}
\]
The unitary normalization uses \(1/9\) in both directions; (3) uses a scalar
multiple of that unitary transform, so gives the same block operators and
adjoints. All block arithmetic is in \(\mathbb Q(\zeta)\), encoded as
\([a,b]=a+b\zeta\), with \(\zeta^2+\zeta+1=0\) and
\(\overline{a+b\zeta}=(a-b)-b\zeta\).

Let \(\varepsilon_j\) denote exterior multiplication by \(e_j\) and
\(\iota_j=\varepsilon_j^*\) its unit-metric contraction. The basis-level
relations
\[
 \iota_j\varepsilon_k+\varepsilon_k\iota_j=\delta_{jk}I,
 \quad\varepsilon_j\varepsilon_k+\varepsilon_k\varepsilon_j=0
\]
follow by inserting/removing an axis in its increasing position. Hence the
full algebraic Koszul pair \(d_\chi=\sum_j\delta_j\varepsilon_j\) and
\(d_\chi^*=\sum_j\overline\delta_j\iota_j\) satisfies
\[
 d_\chi^*d_\chi+d_\chi d_\chi^*=\|\delta\|^2I=3s(\chi)I.        \tag{4}
\]
In degrees 0, 1, 2 all terms in (4) are attached, so the actual Laplacian
\(\Delta_p=d_{p-1}d_{p-1}^*+d_p^*d_p\) equals (3sI) in each nonzero
character. In degree 3 the actual complex has \(d_3=0\); therefore
\[
 \Delta_{3,\chi}=d_{2,\chi}d_{2,\chi}^*,\qquad
 P_{3,\chi}=\Delta_{3,\chi}/(3s),\quad s>0.                     \tag{5}
\]
Equation (4), or a unitary change of the four-dimensional axis space taking
\(\delta/\|\delta\|\) to its first basis vector, shows \(P_{3,\chi}\) is an
orthogonal rank-3 projection. Its complement has rank 1. This use of the
four-dimensional exterior algebra proves a local matrix identity; it does
not attach a degree-4 cell. The producer checks (2), (4), (5), Hermitian
symmetry and idempotence on every actual character block. At the constant
character all differentials are zero, with degrees of dimension (1,4,6,4).
There are
\[
 N_s=\binom4s2^s=(1,8,24,32,16),\quad0\le s\le4,
\]
characters of each weight. Consequently the actual harmonic dimensions are
\((1,4,6,4+80)=(1,4,6,84)\), totalling 95, while the positive dimensions are
((80,320,480,240)), totalling 1120. The rank calculation is a consequence
of the actual attached maps, not the construction itself.

## 2. The actual normalized Gamma law and an explicit cochain homotopy

Use precisely the normalized Theory353 determinant increment
\[
 \Psi(a)=F_{353}(a)-F_{353}(0)
 =\frac12\int_0^\infty e^{-x}\log(1+3a/(4x^2))\,dx
 =\int_0^\infty(1-e^{-at})k(t)\,dt,\quad a\ge0,                 \tag{6}
\]
where the actual positive density and normalized law are
\[
 k(t)=\frac{\sqrt3}{8t^{3/2}}e^{3/(16t)}
                 \Gamma\!\left(\frac12,\frac3{16t}\right)>0,
 \qquad\int e^{-at}\mu_u(dt)=e^{-u\Psi(a)},\quad \mu_u([0,\infty))=1.
                                                                    \tag{7}
\]
Theory353 supplies the independent positive jump-annuli construction, finite
almost-sure jump sum, convolution law and weak continuity. These are necessary
inputs to the present proof, so their proof/code digests are pinned. In
particular \(\Psi(0)=0\), \(\Psi(a)>0\) for \(a>0\), and \(\Psi\) is strictly
increasing. For positive \(a\), put \(c=\sqrt{3a/4}\). The exact symbolic
coefficient is
\[
 \Psi(a)=\log c+\gamma+\operatorname{Re}(e^{ic}\Gamma(0,ic)).     \tag{8}
\]
Log and upper Gamma use the matched principal branches, with the paired
conjugacy at \(\pm ic\); at zero use (6), not separate singular terms in
(8). There is no numerical Gamma evaluation, quadrature, CDF or sampler.
Using the unnormalized \(F_{353}\), a positive Laplace sign, or a changed
branch would change the clock and is rejected by the native port.

For every finite real \(u\ge0\), finite-dimensional continuous functional
calculus defines the clock, while finite-spectrum Borel calculus (equivalently
polynomial interpolation on the actual finite spectrum) defines the
homotopy coefficient:
\[
 S_u=e^{-u\Psi(\Delta)},\qquad
 g_u(0)=0,\quad
 g_u(\lambda)=\frac{1-e^{-u\Psi(\lambda)}}\lambda\;(\lambda>0),
 \qquad K_u=d^*g_u(\Delta).                                    \tag{9}
\]
The maximal domain is all cochains because this carrier is finite. In each
nonzero character block let \(P=\Delta/(3s)\), \(H=I-P\), and
\(e_s=e^{-u\Psi(3s)}\). The actual operators are
\[
 S_{u,\chi}=H+e_sP,
 \qquad K_{u,\chi}^{p}=\frac{1-e_s}{3s}d_{p-1,\chi}^*;(p>0),
 \quad K^0=0.                                                  \tag{10}
\]
At the constant character \(S=I\), \(K=0\). The value \(g_u(0)=0\) is a
finite-spectrum convention on the isolated harmonic eigenspace, not a
continuous extension from positive \(\lambda\). In fact Theory353's
\(\Psi\(\lambda\)\sim\pi\sqrt3\sqrt\lambda/4\) implies
\(g_u\(\lambda\)\sim u\pi\sqrt3/\(4\sqrt\lambda\)\) for \(u>0\), so the
positive-side limit is infinite. No continuous-at-zero or unbounded-carrier
domain claim is made. The formula for \(K\) agrees
with (9): \(d^*\) kills the harmonic line and its nonzero inputs have the
positive eigenvalue \(3s\). All matrices \(H,P,d^*/(3s)\) are emitted, so
(3) and (10) give an executable exact symbolic producer, not a list of
spectral multiplicities.

From \(d^2=0\), one has \(d\Delta_p=\Delta_{p+1}d\), hence \(dS=Sd\).
Coefficientwise in \(1,e_s\), the actual matrix identity is
\[
                 dK_u+K_ud=\Delta g_u(\Delta)=I-S_u.            \tag{11}
\]
The producer checks both sides on every character and degree. It also
checks \(P^2=P=P^*\), proving the semigroup multiplication law directly
from (10). Thus \(S_0=I\), \(S_uS_w=S_{u+w}\), \(S_u=S_u^*\), and
\(\|S_u\|\le1\). The generalized heat trace by degree is
\[
 (1+q,4+4q,6+6q,84+3q),\qquad q=\sum_{s=1}^4N_se^{-u\Psi(3s)}.  \tag{12}
\]
It is an optional consequence of the full operator construction.

For a closed cochain \(f\), (11) says \(f-S_uf=dK_uf\). If \(Z\) is any
original integral cycle, its period satisfies
\[
 \langle f-S_uf,Z\rangle=\langle dK_uf,Z\rangle
                       =\langle K_uf,\partial Z\rangle=0.       \tag{13}
\]
Complex coefficients in \(K_uf\) suffice: this is an observer identity,
not an assertion that this correction is integral. All degree-3 cochains
are closed in the retained source. Its full primitive integral top basis
has 80 classes \(B_v=\partial^{ambient}[v,0123]\) with one omitted root,
and four coordinate three-tori. These \(B_v\) are actual retained cycles,
not retained boundaries. The exact producer additionally transforms each
of the 84 explicit native cycles, checks \(d_2^*Z=0\), and verifies
\(P_{3,\chi}Z=0\) in all 81 character blocks. Consequently every such cycle
is fixed by the selfadjoint \(S_u\), establishing (13) for every top cochain
against the entire original integral period basis. This strengthens mere
dimension preservation to an actual period-preserving homotopy.
The originally entered top period family has all 81 ambient-boundary rows
and four torus rows, for 85 rows with the single relation
\(\sum_{v\in G}B_v=0\). The omitted root row is checked separately. Thus
all 85 entered rows are preserved, while 84 primitive coordinates describe
the unchanged integral period quotient. These counts are different receipts.

Neither (11) nor Hilbert contraction improves the historical original
infinity norm or integral period-radius benchmark. Unit metric, complex
coefficients, attached degrees, and the original integral quotient are
essential guards.

## 3. Completion before the clock is a genuine hostile

Consider the explicit nonzero signed cycle
\(B_0=\partial^{ambient}[0,0123]\), an eight-term combination of actual
attached 3-cells. Its retained primitive coordinate is exactly
\((\mathrm{boundary},0)=1\) at the inherited root 79; \(C^4=0\), so its
retained class is nonzero. The actual retained top Laplacian kills \(B_0\),
hence \(S_uB_0=B_0\).

The independently named completed four-torus attaches the 81 ambient
four-cells. Then \(B_0\) is the boundary of the actual four-cell at 0, and
the completed degree-3 block is (3sI) at every nonzero character. The
Fourier coefficients of \(B_0\) have no constant component, and lie in the
retained missing harmonic line. The producer checks that the added term
\(d_3^*d_3\) acts on these coefficients by \(3s\). Therefore the completed
clock damps \(B_0\) for every \(u>0\), instead of fixing it. The completed
Betti vector is ((1,4,6,4,1)), and precisely 80 original top classes are
lost. Completion and this observer construction do not commute on the
original top periods. The hostile mode returns the actual eight terms,
retained coordinate and explicitly unadjoined comparison filler; it never
silently completes the source.

## 4. A positive law on the actual 81 vertices and finite jump rates

The actual degree-0 Laplacian is the Cayley graph Laplacian
\[
 \Delta_0f(x)=\sum_{j=0}^3\{2f(x)-f(x+e_j)-f(x-e_j)\}.
\]
Its weight-\(s\) eigenvalue is \(3s\), as already verified using actual
incidence. The projector entries are
\[
 E_s(x,y)=\frac1{81}\sum_{s(\chi)=s}e_\chi(x-y)
          =\frac{K_s(r)}{81},\qquad r=d_H(x,y),                  \tag{14}
\]
because a zero difference coordinate contributes (1+2z), while a
nonzero difference contributes \(1+(\zeta+\zeta^2)z=1-z\). Thus
\[
 \sum_{s=0}^4K_s(r)z^s=(1+2z)^{4-r}(1-z)^r.                    \tag{15}
\]
The code verifies this against the actual character sum at every vertex,
and checks all 25 convolution projector identities exactly over rationals.

The original ordinary heat law is the product of four three-state laws:
\[
 h_t(v)=\left(\frac{1+2e^{-3t}}3\right)^{4-r}
        \left(\frac{1-e^{-3t}}3\right)^r,
 \quad r=s(v).                                                 \tag{16}
\]
For \(t\ge0\) it is nonnegative with mass 1, and for \(t>0\) it is positive
at every vertex. These facts follow directly from its nonnegative factors
and the mass identity \((1+2e^{-3t})/3+2(1-e^{-3t})/3=1\); its transform is
\(e^{-3st}\). Subordinate this actual law using the actual positive law (7):
\[
 p_u(v)=\int_{[0,\infty)}h_t(v)\,\mu_u(dt)
       =\sum_{s=0}^4 E_s(0,v)e^{-u\Psi(3s)}.                    \tag{17}
\]
The integral proves positivity and mass 1 despite the signed individual
projector coefficients. For \(u>0\), Theory353 proved \(\mu_u(\{0\})=0\),
so (16) proves \(p_u(v)>0\) for all 81 vertices. At \(u=0\), it is exactly
\(\delta_0\). Fourier injectivity and scalar multiplication prove
\(p_u*p_w=p_{u+w}\). Finite sums give continuity in \(u\) directly. This
is an actual positive Markov law on the native vertices, rather than a
positive law inferred from an arbitrary spectral multiplier.

For \(v\ne0\), the jump rates are
\[
 q(v)=\int_0^\infty h_t(v)k(t)\,dt
     =-\sum_{s=1}^4\Psi(3s)E_s(0,v)>0.                         \tag{18}
\]
The integral is finite. The ordinary graph heat has total exit rate 8,
and its positive walk expansion, or the probability of at least one jump,
gives \(h_t(v)\le1-e^{-8t}\le\min(1,8t)\) for \(v\ne0\). Theory353's
rational bounds imply
\[
 q(v)\le8\int_0^1tk(t)dt+\int_1^\infty k(t)dt\le6.             \tag{19}
\]
For the spectral equality in (18), use
\(\sum_sE_s(0,v)=0\), \(v\ne0\), and write the finite sum as
\(-\sum_{s\ge1}(1-e^{-3st})E_s(0,v)\). Each individual term is integrable
against \(k\), by (6), which justifies the finite signed interchange. Strict
positivity follows from (16) and \(k(t)>0\) for \(t>0\). The identity entry
of the generator is the negative number \(-\sum_{v\ne0}q(v)\), rather than
a positive identity jump rate. Indeed
\[
 \sum_{v\ne0}q(v)=\frac1{81}\sum_{s=1}^4N_s\Psi(3s)>0.         \tag{20}
\]
The subordinator has infinite activity and mean, but this fixed finite
carrier has finite total jump activity. No contradiction arises: tiny
time increments are absorbed by the finite heat carrier, and the rates
in (18) have the extra small-\(t\) factor. This receiver-specific
regularization is a new construction, not a change to the diffuse law.

## 5. Actual finite von Neumann carrier and its whole fixed algebra

On \(\ell^2(G)\) define the actual sparse permutation matrices
\(U_ve_x=e_{x+v}\). They have one coefficient 1 per column; the producer
returns all 81 column-to-row arrays and verifies all \(81^2\) multiplication
identities \(U_vU_w=U_{v+w}\). Their inverses are \(U_{-v}\), so they are
unitary. The named finite von Neumann algebra is
\[
 M=M_{81}(\mathbb C),\qquad\tau(X)=\operatorname{Tr}_{81}(X)/81,
 \quad\tau(I)=1.
\]
All matrices and all Hilbert--Schmidt vectors are in the domain. Define
\[
 T_u(X)=\sum_{v\in G}p_u(v)U_vXU_v^*.                          \tag{21}
\]
Its actual Kraus family is \(\sqrt{p_u(v)}U_v\). Positivity of (17) proves
complete positivity, including all matrix amplifications; mass 1 proves
unitality, and unitary invariance of the named normalized trace proves
trace preservation. Convolution gives \(T_uT_w=T_{u+w}\), \(T_0=I\).
The law is symmetric, since (14) depends only on Hamming distance, so the
semigroup is selfadjoint on \(L^2(M,\tau)\).

The diagonal restriction is the actual vertex Markov clock (17), with
one-dimensional stationary space. The **whole** fixed algebra for any
\(u>0\), or for the semigroup, is
\[
 M^T=\{X:U_vX=XU_v\text{ for all }v\}
    =\operatorname{span}_{\mathbb C}\{U_v:v\in G\},\qquad\dim M^T=81.
                                                                    \tag{22}
\]
For the first equality, averaging is a contraction, and equality in its
Hilbert--Schmidt norm identity gives
\[
 \|X\|_{2,\tau}^2-\operatorname{Re}\langle X,T_uX\rangle
 =\tfrac12\sum_vp_u(v)\|U_vXU_v^*-X\|_{2,\tau}^2.
\]
Since all \(p_u(v)>0\) when \(u>0\), a fixed \(X\) must commute with every
translation. Conversely every commuting \(X\) is fixed. Simultaneous
translation has exactly 81 orbits on matrix positions ((x,y)), classified
by (x-y). A commuting matrix has a constant coefficient on each orbit;
the matrices \(U_v\) have distinct orbit supports and form its explicit
basis. In the character basis this is the algebra of all diagonal matrices,
so it is an abelian algebra of dimension 81. Its original vertex-diagonal
intersection consists of scalar matrices. The conditional expectation is
\(\Phi_0(X)=81^{-1}\sum_vU_vXU_v^*\). At the single parameter \(u=0\), the
identity channel fixes all \(81^2=6561\) dimensions. Its individual fixed
space must not be substituted for the semigroup fixed algebra.

For an actual sparse matrix, conjugation moves ((x,y)) to ((x+v,y+v)).
The exact producer operates on sparse dictionaries and never constructs a
\(6561\times6561\) array. On each of the 81 position orbits the conjugation
representation is a regular representation of \(G\). Hence
\[
 \Phi_s(X)=\sum_vE_s(0,v)U_vXU_v^*,\quad
 T_u=\sum_{s=0}^4e^{-u\Psi(3s)}\Phi_s,                          \tag{23}
\]
are orthogonal projections of ranks \(81N_s\). This also proves (22), the
6480-dimensional orthogonal complement, and the positive gap \(\Psi(3)\).
The source reader's orthogonal QMS warning about nonscalar fixed algebras is
compatible with this locally proved obstruction; source proximity supplies
no entropy theorem or automatic promotion.

## 6. Exact quadratic dissipation, and the entropy boundary

Let \(L=-\left.\frac{d}{du}T_u\right|_{u=0}\). The actual finite rates give
\[
 L(X)=\sum_{v\ne0}q(v)(X-U_vXU_v^*)
     =\sum_{s=1}^4\Psi(3s)\Phi_s(X).                           \tag{24}
\]
Set \(D_v(X)=U_vXU_v^*-X\). Trace invariance, paired rates
\(q(v)=q(-v)\), and expansion of the two squares show
\[
 \mathcal E(X)=\tau(X^*L(X))
 =\tfrac12\sum_{v\ne0}q(v)\tau(D_v(X)^*D_v(X))
 =\sum_{s=1}^4\Psi(3s)\|\Phi_sX\|_{2,\tau}^2\ge0.            \tag{25}
\]
This is an actual quadratic Dirichlet form; the middle expression uses the
adjoint on its first factor. On a noncommutative sparse witness the code
checks equality coefficient by coefficient in the four independent symbolic
values \(\Psi(3),\Psi(6),\Psi(9),\Psi(12)\), using actual permutations and
the actual normalized trace. Positivity of the full form follows from the
integral positive rates, not from the signs of individual \(E_s\).

Differentiating the finite-dimensional semigroup gives exactly
\[
 \frac d{du}\|T_uX-\Phi_0X\|_{2,\tau}^2=-2\mathcal E(T_uX),
 \quad\mathcal E(X)\ge\Psi(3)\|X-\Phi_0X\|_{2,\tau}^2,
\]
and therefore
\[
 \|T_uX-\Phi_0X\|_{2,\tau}
 \le e^{-u\Psi(3)}\|X-\Phi_0X\|_{2,\tau}.                      \tag{26}
\]
The same gap holds for the scalar vertex clock off constants. An actual
quantum entropy-production theorem, log-Sobolev inequality, hypercontractivity
statement, primitive convergence to the scalar identity, or normalized
diffuse RDIC entropy closure is not supplied by (25)--(26). Any primitive
cast would be false here because the fixed algebra is 81-dimensional. An
entropy successor must use the actual conditional expectation (22) and
its own coefficient/domain/trace proof.

## 7. An actual strongly lumpable radial quotient and its weighted trace

The fresh orthogonal corpus role raised a useful strong-lumpability control.
We resolve it here by actual local counting rather than promoting that
literature suggestion. Partition the 81 vertices into the five Hamming
shells \(C_r=\{v:s\(v\)=r\}\), of sizes
\(N_r=(1,8,24,32,16)\). Let
\[
 \pi_r=N_r/81,\qquad Jf(v)=f(s(v)).                              \tag{27}
\]
This is an isometry from \(\ell^2\(\{0,\ldots,4\},\pi\)\) into the original
uniform vertex Hilbert space. The normalized diagonal-algebra trace is
\(\bar\tau\(f\)=\sum_r\pi_rf\(r\)\); it is **not** the uniform five-state trace.

For any origin \(v\in C_i\), define the integer count
\[
 B_{ijh}=\#\{w\in C_j:s(w-v)=h\}.                               \tag{28}
\]
Coordinate permutations and the independent permutations of the two
nonzero values act transitively on each shell and preserve all Hamming
distances. Thus (28) is independent of the chosen \(v\in C_i\). The actual
producer counts all 81 targets from every one of the 81 origins and checks
this independence; the complete small \(5\times5\times5\) tensor is emitted.
Every shell indicator therefore has a shell-constant image under each
distance kernel, so the partition is strongly lumpable for the actual heat
and for its Gamma-subordinated clock.

In particular the ordinary radial Laplacian on shell functions is
\[
 (\bar\Delta f)_r=(8-r)f_r-2(4-r)f_{r+1}-rf_{r-1},              \tag{29}
\]
with nonexistent terms omitted at 0 and 4. There are \(2(4-r)\) neighbors
entering the next shell, \(r\) entering the previous shell, and \(r\) moving
inside the same shell. The diagonal hence becomes \(8-r\), although the
original graph exit rate is 8. This same matrix is independently rebuilt
from the actual signed edge incidence and all 405 entries of
\(\Delta_0J=J\bar\Delta\) are checked.

The exact quotient projectors and clock are
\[
 (\bar E_s)_{ij}=\sum_{h=0}^4B_{ijh}\frac{K_s(h)}{81},\qquad
 \bar P_u=\sum_{s=0}^4e^{-u\Psi(3s)}\bar E_s,\quad P_uJ=J\bar P_u.
                                                                    \tag{30}
\]
Their five rational \(5\times5\) matrices are emitted and checked for all
25 projector products, rank one, identity decomposition, row mass and
\(\bar\Delta=\sum_s3s\bar E_s\). Since \(E_s\) is selfadjoint on the
original uniform vertex space and \(J\) is an isometry, these projectors are
selfadjoint for the weights \(\pi\); directly the code verifies
\(\pi_i\(\bar E_s\)_{ij}=\pi_j\(\bar E_s\)_{ji}\). Counting ordered pairs in
(28) also gives \(N_iB_{ijh}=N_jB_{jih}\), an alternate proof of detailed
balance. The stationary projector has every row equal to \(\pi\).

The actual coarse jump rates are, for \(i\ne j\),
\[
 \bar q(i,j)=\sum_{h=1}^4B_{ijh}q_h
            =-\sum_{s=1}^4\Psi(3s)(\bar E_s)_{ij}>0,             \tag{31}
\]
where \(q_h\) is the positive finite rate (18) at any displacement of
weight \(h\). Distinct nonempty shells contain targets from every origin,
so the positivity is strict. Diagonal entries are the negative off-diagonal
row sums. Aggregating (17) proves mass, positivity, the semigroup identity
and detailed balance for \(\bar P_u\), including \(\bar P_0=I_5\).
Functional calculus commutes with this actual invariant-subspace embedding;
it is not an arbitrary coarse-graining claim.

Uniform shell weights fail already in (29):
\(\bar\Delta_{0,1}=-8\ne-1=\bar\Delta_{1,0}\). Replacing isotropic unit
axis rates by anisotropic ones also breaks the shell partition: for
weight-one vertices \(e_j\), the rate to the zero shell is the axis rate
at \(j\), which differs when axes have distinct rates. These are explicit
falsifiers of unguarded trace and receiver casts. This port pins isotropic
original unit incidence and the actual weights \(\pi\); those casts are
rejected. A new anisotropic or differently weighted receiver requires its
own partition and producer.

## 8. Native port, evidence, falsifiers, and reopening

The native `gamma-clock-finite-carrier` constructor exposes five modes:
`cochain-clock`, `vertex-law`, `quantum-channel`, `radial-quotient`, and
`completion-hostile`. The quotient mode produces the actual five-state
weighted quotient, target-counting tensor, small projectors and intertwiner.
Input time is a canonical rational string `u` in `[0,64]`, of length at most
64 and numerator/denominator at most `10^6`; booleans, floats, noncanonical
fractions, negative values, extra fields and changed guards are rejected.
In particular `automatic_promotions=False` is rejected despite equality to
integer zero. These are finite ingress budgets, while the written results
hold for all finite real \(u\ge0\). Derived exact arithmetic is uncapped.
The port retains the original signed cells, \(C^4=0\), complex observer
coefficients, ordinary unit metric, axis orientation, finite domain,
normalized trace `Tr81/81`, actual normalized determinant increment,
negative sign, mass-1 positive annulus realization, zero drift/killing,
matched Gamma/Log branch, and root-only adjudication. All emitted operator
matrices and translations are concrete; Gamma and exponential expressions
remain symbolic.

Frozen evidence includes the baseline, fresh blind packet, old actual-law
and cell/period proof/code digests, this proof, full new producer, focused
test source digest, explicit actual incidence and Fourier blocks, vertex
laws/rates, all translation permutations, exact quadratic witness and
completion counterexample. All companion receipts belong to one mathematical
family. Frozen evidence creation refuses overwrite. Reproducible recipes:

```sh
PYTHONPATH=apoly:tests python -m unittest test_theory354_clock -v
PYTHONPATH=apoly python apoly/theory354_clock.py --mode cochain-clock
PYTHONPATH=apoly python apoly/theory354_clock.py --mode quantum-channel
PYTHONPATH=apoly python apoly/theory354_clock.py --certificate
```

Concrete falsifiers include an incorrect actual face sign, a discrepancy in
Fourier intertwining, non-idempotent top projection, loss of one primitive
retained period, failed vertex positivity/mass, changed normalized trace,
incorrect translation multiplication, or a Dirichlet coefficient mismatch.
The hostile completion and primitive-fixed-space casts have explicit local
counterexamples and should reopen only for a changed receiver with its own
map/period comparison, or a different honest fixed-algebra target.

This lane supplies new finite Hodge, Markov and von Neumann realizations of
the actual normalized law, and an explicit period-preserving complex
homotopy. The strongest successor is a native finite nonabelian carrier or
a conditional-expectation entropy theorem on this actual nonprimitive
quantum carrier, with a real producer and receiver-local proof. Certified
Gamma numerics/sampling, unbounded diffuse `Psi\(A\)` domains, original norm
and period-radius improvement, normalized RDIC closure, general geometric
or Floer realization, and all standing hard benchmark gates remain debts.
Recurrent halo/corpus/policy integration and authoritative atlas changes
belong to the root campaign; this bounded lane changes only its four new
artifacts, and rewrites no old evidence, ontology, source mirror or history.
