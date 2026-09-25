# Theory263 — strict filtered/Roos interchange and specified bond homotopies

Baseline: `c8c47569e3a0f4c495f30f99e07b3e9d25bd68f9`.
This is the construction lane's receiver-local argument, submitted for main
adjudication. Its artifacts are `apoly/theory263_transport.py`, its test file,
this note, and `theory263-transport.json`. The parent owns campaign integration
and recurrent lanes. There is no new literature input or Lean verification.

## 1. Scope, actual receiver, and separate smallness mechanisms

Put R=Q[[t]]. At each n>=0 let C_n and H_n be finite free graded R-modules,
with a supplied normalized cochain contraction

\[
 (C_n,d_n)\underset{i_n}{\stackrel{p_n}{\rightleftarrows}}(H_n,e_n),
 \quad p_ni_n=1,\quad 1-i_np_n=d_nh_n+h_nd_n,
 \quad h_ni_n=p_nh_n=h_n^2=0.                           \tag{1}
\]

Here e_n is an arbitrary square-zero differential, not assumed zero;
d_ni_n=i_ne_n and p_nd_n=e_np_n. Maps are R-linear, with h of degree -1.
Supply δ_n of degree +1 with δ_n(C_n) contained in t C_n, and require
D_n=d_n+δ_n to square to zero. Supply degree-zero bonding maps

\[
 f^0_n:C_{n+1}\to C_n,\quad d_nf^0_n=f^0_nd_{n+1},
 \qquad f_n:C_{n+1}\to C_n,\quad D_nf_n=f_nD_{n+1},
 \qquad(f_n-f^0_n)(C_{n+1})\subseteq t C_n.             \tag{2}
\]

Neither f_n nor f^0_n itself needs positive t-gain. No compatibility of
i,p,h with the bonds is imposed. Give the degreewise products of the C_n and
H_n their **uniform t-adic** filtration t^a product. These products are
complete and separated: compatible finite coefficient vectors modulo every
t^a uniquely assemble coordinatewise. R-linear stage maps preserve every
t^a, so they assemble to continuous maps of these actual products. All
positive gains in (2) are the same gain one at every stage.

Write d,e,i,p,h,δ for the product maps and
F(x)_n=f_n x_(n+1), F0(x)_n=f^0_n x_(n+1). These shift operators are
continuous and preserve filtration. The stationary polynomial executor below
is narrower than this nonstationary theorem.

There are **two independent mechanisms**:

- Geometric inverses involving δ, or the perturbed Roos differential minus
  its base, converge because their successive terms gain t-order uniformly.
- A lower-left Roos column perturbation has square-zero return with any
  diagonal homotopy. Its inverse is a two-term polynomial, irrespective of
  t-order. The constant `1-F0` is not mislabeled t-small.

## 2. Normalized perturbation with nonzero base target differential

For any normalized SDR (1), let D=d+δ square to zero and suppose the
resolvents U=1+hδ and V=1+δh are invertible. Define

\[
 I=U^{-1}i,\quad P=pV^{-1},\quad K=U^{-1}h=hV^{-1},
 \qquad Q=e+pδI.                                      \tag{3}
\]

These give a normalized SDR from (C,D) to (H,Q). Here is an algebraic
derivation retaining the nonzero e, rather than applying the earlier
zero-target interface outside its contract.

The identities I=i-hδI and pI=1 imply

\[
 DI=i(e+pδI)+hdδI=iQ-hδDI,
\]

where dδ=-δD. Thus DI=IQ, and D²I=0 with pI=1 gives Q²=0.
Similarly P=p-Pδh gives

\[
 PD=(e+Pδi)p-PDδh=(e+Pδi)P=QP,
\]

using δU^-1=V^-1δ. To check the homotopy, multiply
DK+KD+IP on the left by U and the right by V. The result is

\[
 UDh+hDV+ip
 =1+δh+hδ+h(δD+Dδ)h
 =1+δh+hδ+hδ^2h=UV.
\]

Thus 1-IP=DK+KD. The normalized base equations imply hU^-1=h and
V^-1h=h. Consequently Ph=0, Pi=1, PI=P(i-hδI)=1, KI=PK=K²=0.
All identities make sense in a complete filtered receiver whenever the
displayed inverses converge; no zero-differential target assumption remains.

## 3. Corrected Roos formulas with Q nonzero

Use the cochain totalization R(C,D,F)^k=C^k plus C^(k-1), with

\[
 \mathcal D_F=\begin{pmatrix}D&0\\1-F&-D\end{pmatrix}.
                                                               \tag{4}
\]

The lower-right minus sign is essential. From the stage contraction (3),
the corrected SDR has target and maps

\[
 \mathcal Q_F=\begin{pmatrix}Q&0\\1-PFI&-Q\end{pmatrix},\quad
 \mathcal I_F=\begin{pmatrix}I&0\\-KFI&I\end{pmatrix},
 \quad\mathcal P_F=\begin{pmatrix}P&0\\PFK&P\end{pmatrix},
 \quad\mathcal K_F=\begin{pmatrix}K&0\\-KFK&-K\end{pmatrix}.
                                                               \tag{5}
\]

In particular Q(PFI)=(PFI)Q because F commutes with D. The bond need not
commute with K or carry I(H) into I(H). To prove (5), apply (3) to the
diagonal SDR with lower-left perturbation 1-F. Both homotopy-return squares
vanish by their column support. Substitution and KI=PK=K²=0 give exactly
(5). This proves every chain, retraction, homotopy and side identity,
including the degree-minus-two lower-left correction -KFK.

## 4. Strict interchange theorem

**Theorem.** Under (1)--(2), the following constructions give identical
target differential, inclusion, projection and normalized homotopy on the
actual complete countable product:

1. Transfer δ stagewise by (3), then apply the corrected Roos construction
   (5) using the perturbed bond F.
2. First apply corrected Roos to the unperturbed stage SDR using F0;
   then apply filtered perturbation to

\[
 \mathcal V=\begin{pmatrix}δ&0\\F0-F&-δ\end{pmatrix}.       \tag{6}
\]

The two constructions commute with reduction modulo t^a for every a.
This is strict equality of the chosen normalized formulas, not merely
existence of a quasi-isomorphism or agreement of finite samples.

**Proof.** Begin with the diagonal base SDR and write k=diag(h,-h),
a=diag(δ,-δ), b_F=lower(1-F), b_0=lower(1-F0). Both paths have the same
total perturbation

\[
 w=a+b_F=b_0+\mathcal V.
\]

For a first perturbation x and second y, define k_x=(1+kx)^-1 k.
The noncommutative resolvent factorization is

\[
 1+k(x+y)=(1+kx)(1+k_xy),\qquad
 1+(x+y)k=(1+yk_x)(1+xk).                              \tag{7}
\]

The second identity uses k_x(1+xk)=k. Consequently sequential perturbation
produces exactly

\[
 I_{x,y}=(1+kw)^{-1}i_0,\quad
 P_{x,y}=p_0(1+wk)^{-1},\quad
 K_{x,y}=(1+kw)^{-1}k.                                 \tag{8}
\]

For x=a,y=b_F, the first inverse is t-adically convergent and the second
is a two-term column inverse. For x=b_0,y=V, the first is a two-term column
inverse; the corrected k_(b0) preserves t-filtration, and V has positive
t-gain, so the second converges t-adically. Thus both factorizations are
legitimate and give the same (8). Each transferred target differential is
a chain differential for the common I, which is injective because it has
its SDR left inverse. Hence the target differentials also agree.

Every coefficient modulo t^a involves finitely many geometric terms; the
column inverses already have finite length. Reduction therefore commutes
with all four maps and the target differential. This proves the assertion
on complete modules before any jet test is consulted. The same proof does
not require the shift to commute with the stage maps, so it covers (1)--(2)
with nonstationary stages and bonds. No arbitrary unverified receiver is
silently included. End of proof.

## 5. Specified bond homotopy: strict cone shear, non-strict inclusion square

Fix the perturbed stage SDR (D,Q,I,P,K). Supply a continuous degree -1
operator S on the product, for example S(x)_n=s_n x_(n+1), and let another
chain bond G satisfy

\[
 G-F=DS+SD.                                             \tag{9}
\]

For the stated formal-series modules, supplied R-linear s_n automatically
preserve uniform t-filtration. There is no claim that every pair of bonds
admits such a homotopy. Write s=PSI. Then

\[
 PGI-PFI=Qs+sQ,\qquad
 L_S=\begin{pmatrix}1&0\\-S&1\end{pmatrix},\quad
 L_s=\begin{pmatrix}1&0\\-s&1\end{pmatrix}.              \tag{10}
\]

Direct multiplication gives D_G L_S=L_S D_F and Q_G L_s=L_s Q_F.
These are actual invertible cone chain maps, with inverses obtained by
reversing the lower-left sign. Moreover

\[
 \mathcal P_G L_S\mathcal I_F=L_s.                      \tag{11}
\]

Indeed the extra lower-left terms PGKI and PKFI vanish by KI=PK=0.
The inclusion square is generally **not** strict. Its explicit chain
homotopy is

\[
 L_S\mathcal I_F-\mathcal I_G L_s
    =\mathcal D_G T+T\mathcal Q_F,\qquad
 T=\begin{pmatrix}0&0\\KSI&0\end{pmatrix}.               \tag{12}
\]

The only possible nonzero block of the left side is
-(1-IP)SI+K(G-F)I=-DKSI+KSIQ, exactly the lower-left block on the right.
KSI has stage degree -2 and T total degree -1. Thus a specified bond
homotopy transports with its correction, not by pretending the stagewise
inclusions are strictly natural. No higher arbitrary diagram coherence is
asserted here: a sequential tower and this specified comparison are the
scope. Since (5) is literally identical in both routes of Section4, the
bond-homotopy comparison is the same after either route.

## 6. Exact nontrivial fixture and receiver

The receiver accepts rational constant matrices d,e,i,p,h, polynomial δ,
polynomial old/new/comparison bonds, and a supplied polynomial bond homotopy.
It checks the supplied equality between the comparison bond and the new bond
and DS+SD in full polynomial degree; a homotopy label is not accepted as proof.
It checks
all grading, normalization, square and chain identities in **Q[t] before
any t truncation**. In particular a coefficient above requested precision
cannot hide a failed universal hypothesis. It then computes in
Q[t,z]/t^A, keeping the shift z untruncated. z acts as the actual forward
shift of the stationary countable tower; it is not a finite-prefix index.
Budgets are ranks1..12, input polynomial degree0..9, precision1..6; these
are executor bounds, not theorem bounds.

Take

\[
 C^0=\langle u,a\rangle,\quad C^1=\langle v,w,b,c\rangle,
 \quad C^2=\langle z_0,e_0\rangle,
 \quad H=\langle u,v,w,z_0\rangle.
\]

The nonzero base target differential is eu=v+w, ev=z_0, ew=-z_0.
The contractible differential is d_c a=b, d_c c=e_0, and h(b)=a,
h(e_0)=c. Let d=d_c+i e p. Define N by
Nu=a, Nv=b, Nw=c, Nz_0=e_0 and zero on the other basis vectors; N²=0.
Set

\[
 A_t=1+tN,\quad E=(1+t)d_c+(1+2t)i e p,
 \quad D=A_t E(1-tN),\quad δ=D-d.
\]

D²=0 is guaranteed by conjugation, with δ positive t-order. Let L send
e_0 to 3b and v to 2u, zero elsewhere, and put

\[
 f=A_t(1+EL+LE)(1-tN),\quad f^0=f\bmod t.
\]

This is a polynomial chain bond for D, with f-f0 positive t-order and f0
a chain bond for d. Choose supplied bond homotopy S_stage=t S0 with
S0(z_0)=b and S0(v)=u. Its shifted product operator is the S of Section5.

At A=4, all four corrected maps and target differentials from the two
routes agree exactly. Both the base and transferred H differentials are
nonzero, K has nonzero t² and t³ coefficients, KFK is nonzero, PSI and KSI
are nonzero, and the inclusion-square residual in (12) is nonzero. Thus
the t-series, higher Roos correction, nonzero target differential and
specified comparison homotopy are all genuinely exercised.
In fact Q=(1+2t)e holds at every precision in this fixture: pN=0 gives
pD=(1+2t)e p, hence pδ=2t e p and pI=1 proves the claim directly from (3).

Hostile controls retain nonzero residuals for omission of -KFK and for
changing the second-column differential from -Q to +Q. Other tests reject
an incorrect base target differential, a non-chain high-order bond, a
non-square-zero high-order perturbation even at precision1, invalid
topology/coefficient/grading, non-small t returns, and a false column
nilpotence declaration. Precision2 agrees with reduction of precision4.
A separate rational Gauss--Jordan solve on the coefficient-expanded finite
module independently checks both stage resolvent inverses and the resulting
I,P,K; it does not use the geometric-series evaluator. The evidence artifact
uses lossless sparse coefficient matrices to retain the exact outputs.

Run the exact tests with:

```bash
PYTHONPATH=apoly python -m unittest discover -s tests -p 'test_theory263_transport.py' -v
```

## 7. Authority and remaining debt

The universal statements above have receiver-local algebraic proofs and a
separate uniform completeness argument. Exact jet receipts verify supplied
instances; their finite precision is never promoted to the universal proof.
The module does not assert ordinary-limit/derived-limit equivalence,
integral torsion transfer, derived solid tensor exactness, perfectoid
comparison, arbitrary native filtration, or unspecified homotopy coherence.
It neither edits the atlas nor promotes claims: `automatic_promotions=0`.

The contribution beyond Theory262 is an explicit nonzero-target contract,
strict interchange of both perturbation orders on a genuine complete
countable product, and specified non-strict bond-homotopy transport with
retained degree-minus-two correction. These are applications and explicit
verification of normalized perturbation algebra, not a claim that HPL or
its transitivity is new. A stronger native geometric receiver still needs
its own realization, exactness, product and filtration proofs.
