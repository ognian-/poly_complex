# Theory266 — a growing coherent tower and compact integral completion

Construction-lane baseline: `7f8af1f48d5d5d54c1e6497b3935e9834229eb29`.
This is an advisory receiver-local proof packet. The main campaign performs
independent adjudication and owns authoritative atlas/grammar changes.
`automatic_promotions = 0`. No predecessor evidence is rewritten.

## 1. Source, receiver and scope

The entire pinned source file
`../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex`
was read, read-only. Its SHA256 is
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
The source is Brav–Konovalov, *Beilinson–Parshin adeles via solid algebraic
geometry*, arXiv:2403.08472v3. Imported foundations are its finite-type
static base convention, fully faithful colimit-preserving symmetric
monoidal discrete embedding, compact solid products of the unit and their
tensor formula (lines 15–34), compact-coefficient/right-bounded-product
lemma (117–125), and exact products/filtered colimits (137–138).
No general product preservation by the discrete embedding is imported.

Keep the predecessor's common coefficient ring

\[
B=\mathbb Z[t,(1+t)^{-1}],\quad
\mathcal S=\operatorname{Mod}_{B_\bullet},\quad
P=\prod_{a\ge1}^{\mathcal S}B,\quad
E=\lim_{n\ge1}^{\mathcal S}\iota(B/t^n).
\]

All tensors are derived solid tensors, limits/products are in the indicated
receiver, complexes are cohomological, and
\(\Gamma=\operatorname{RHom}_{\mathcal S}(B,-)\) is external derived Hom
with its B-action. Source compactness of B implies that Gamma preserves
filtered colimits; representability implies that it preserves limits.
It is not assumed conservative. Finite free B-complexes and their exact
maps enter S through iota. Completion is an object in S, not implicitly
the discrete image of a formal power series module.

The new scope is one explicit **growing-rank, growing-torsion** tower with
nonzero transfer composition defects; an intrinsic compact/idempotent
integral completion; and the exact obstruction to localizing its actual
limit. Arbitrary nonstationary algebraization, full higher coherent
enhancement, and arbitrary scalar-extension/product exchange are non-claims.

## 2. Compactness theorem for uniformly bounded finite-free towers

**Local theorem.** Let \(V_m\) be a strict countable tower of finite-free
B-complexes, all supported in one fixed finite interval \([u,v]\), with
arbitrary finite ranks and B-linear chain bonding maps. Then

\[
\lim_m^{\mathcal S}\iota(V_m)
\quad\text{is compact in }\mathcal S.                 \tag{1}
\]

Proof: exact products represent \(\prod_m\iota(V_m)\) by the bounded
degreewise product complex. Every degree is a solid product of copies of
B, hence compact by the pinned source, irrespective of the unbounded
ranks. A bounded complex of compact objects is compact by finite exact
constructions. The sequential derived limit is the fiber of
\(1-\mathrm{shift}\) on this bounded product complex, hence is compact.
This argument does not commute iota with products. The amplitude is
uniform; arbitrary degreewise or unbounded towers are not covered.

Apply (1) first to
\(V_m=[B\xrightarrow{t^m}B]\) in degrees \(-1,0\), with bonding maps
\((t,1)\). Since t is a nonzerodivisor in B, the augmentation gives a
compatible quasi-isomorphism \(V_m\simeq B/t^m\). Therefore:

\[
                         E\text{ is compact.}         \tag{2}
\]

This is an object-level assertion, not a conclusion from compactness of
the ordinary B-module \(\Gamma(E)\) (which is not being asserted).
The explicit Roos model uses three cochain degrees and solid products of
B. Compact here does not mean finite rank or dualizable.

## 3. Intrinsic reduction and idempotence of E

For each fixed \(a\ge1\) there is a canonical object equivalence

\[
 E\otimes\iota(B/t^a)
 =\operatorname{cofib}(t^a:E\to E)
 \simeq\iota(B/t^a).                                 \tag{3}
\]

Here is an all-index proof including the derived kernel. Finite exact
constructions commute with limits in a stable category, so the middle
object is the limit of \(\operatorname{cofib}(t^a:B/t^n\to B/t^n)\).
Discard finitely many indices to assume \(n\ge a\). The cokernel tower
is constant \(B/t^a\), with identity bonds. The kernel tower is
\(t^{n-a}B/t^n\cong B/t^a\), and its bonds are multiplication by t:
reduction takes \(t^{n+1-a}x\) to \(t^{n-a}(tx)\).
On the solid product of this kernel tower the shift S satisfies
\(S^a=0\). Thus

\[
(1-S)^{-1}=1+S+\cdots+S^{a-1}                         \tag{4}
\]

is an actual finite inverse. The kernel tower has zero derived limit,
not just zero ordinary limit. Taking the canonical truncation fiber
sequence of the cofiber complexes proves (3). Naturality identifies the
equivalence with the map induced by \(B\to E\), rather than merely with
some isomorphism of the objects' cohomology.

Since E is compact and \(\iota(B/t^n)\) are uniformly bounded above,
the source lemma applies to their sequential limit (write it as a fiber
on a product). Consequently

\[
 E\otimes E\simeq\lim_n(E\otimes\iota(B/t^n))
 \simeq\lim_n\iota(B/t^n)=E.                          \tag{5}
\]

The map is the canonical multiplication of the limit B-algebra E; it is
compatible with the reduction multiplications in (3). Thus E is an
idempotent algebra object. This does **not** say that \(E\otimes M\)
is ordinary derived t-completion for every solid M. Section 7 explicitly
refutes that extrapolation, already for a localization of the unit.

## 4. Genuinely nonstationary tower with explicit coherence

For \(m\ge1\) let

\[
 H_m=[B^m\xrightarrow{t^m I_m}B^m],\qquad
 g_m^{-1}=t r_m,\quad g_m^0=r_m,                     \tag{6}
\]

where \(r_m:B^{m+1}\to B^m\) drops the last coordinate. This is not a
fixed finite matrix with more jets: \(H^0(H_m)=(B/t^m)^m\), with both
minimal rank and annihilator exponent growing. Reducing modulo t gives
rank m, so distinct stages are not quasi-isomorphic; the annihilator is
exactly \((t^m)\). Nevertheless the tower has a single finite-type B-model.

For a nontrivial chain-level coherence witness, add m contractible pairs.
In unsheared coordinates put

\[
 C_m^-=B^m\oplus B^m=C_m^0,\qquad
 d_m=\begin{pmatrix}t^m I_m&0\\0&I_m\end{pmatrix},
\]

and use the normalized contraction I (first inclusion), P (first
projection), and
\(K_m:C_m^0\to C_m^-,\ K_m=\left(\begin{smallmatrix}0&0\\0&I_m\end{smallmatrix}\right)\).
Thus \(PI=1\), \(1-IP=dK+Kd\), and \(KI=PK=K^2=0\).
Let \(G_m\) be the direct-sum chain bond with components
\(\operatorname{diag}(t r_m,r_m)\) in degree -1 and
\(\operatorname{diag}(r_m,r_m)\) in degree 0. Supply

\[
 T_m=\begin{pmatrix}0&r_m\\r_m&0\end{pmatrix}:
 C_{m+1}^0\to C_m^-,\qquad F_m=G_m+\partial T_m,
 \quad \partial T_m=d_mT_m+T_md_{m+1}.                \tag{7}
\]

Explicitly,

\[
 F_m^- =\begin{pmatrix}t r_m&r_m\\t^{m+1}r_m&r_m\end{pmatrix},
 \qquad F_m^0=\begin{pmatrix}r_m&t^m r_m\\r_m&r_m\end{pmatrix}.\tag{8}
\]

Their chain equation follows either by direct multiplication or by
\(\partial^2=0\). Every long bond is the literal product of successive
F's; hence this is a strict tower, not a list of incompatible jets.

To make stage dependence of the contraction visible, set \(s_m=mt\)
and \(U_m=\left(\begin{smallmatrix}I_m&s_mI_m\\0&I_m\end{smallmatrix}\right)\)
in degree 0, identity in degree -1. Conjugate all displayed data, giving

\[
 D_m=\begin{pmatrix}t^m I_m&s_m I_m\\0&I_m\end{pmatrix},
 \quad P_m^0=(I_m,-s_mI_m),\quad P_m^-=(I_m,0),
\]

\[
 F_m^0=U_m F_{m,\mathrm{unsheared}}^0 U_{m+1}^{-1},
 \quad T_m=T_{m,\mathrm{unsheared}}U_{m+1}^{-1}.        \tag{9}
\]

I and K retain their simple matrices. These shears are integral polynomial
isomorphisms, but the nonstationarity already exists in the minimal
H_m, so it is not manufactured by the added contractible pairs or shears.

The transferred one-step bond is exactly \(P_mF_mI_{m+1}=g_m\), while
naturality has nonzero supplied homotopies:

\[
 F_mI_{m+1}-I_mg_m=\partial(T_mI_{m+1}),\qquad
 P_mF_m-g_mP_{m+1}=\partial(P_mT_m).                  \tag{10}
\]

Composition really has a nonzero defect. Set

\[
 \alpha_m=P_mF_mK_{m+1}F_{m+1}I_{m+2}.
\]

It maps \(H_{m+2}^0\to H_m^-\) by \(r_mr_{m+1}\), with coefficient
**one at every stage**. Direct multiplication gives

\[
 P_mF_mF_{m+1}I_{m+2}-g_mg_{m+1}=\partial\alpha_m,
\]

whose degree -1 component is \(t^{m+2}r_mr_{m+1}\) and degree 0
component is \(t^m r_mr_{m+1}\). No finite t-precision can erase these
terms as an all-index identity. The usual triple defect is zero here:
\(\beta=P F K F K F I\) has degree -2 between two-term H complexes,
hence vanishes, and the two alpha-pastings agree exactly. This verifies
the named binary and triple compatibility, not an arbitrary-diagram or
full A-infinity enhancement.

There is also an explicit object-level comparison of the entire F- and
G-towers. On their products assemble the degree -1 shifted T operator.
Then \(F-G=DT+TD\), and the Roos differentials
\(\left(\begin{smallmatrix}D&0\\1-F&-D\end{smallmatrix}\right)\)
are conjugate by the finite shear \(1-b(T)\) from the G-model to the
F-model, with inverse \(1+b(T)\). Its square term is zero by its
lower-left block shape, not by a convergence assertion. The G-tower
splits strictly into H and a tower of contractible pairs with compatible
contracting homotopies. Therefore the F-limit is equivalent to the
H-limit, retaining the supplied homotopies. All products here are solid.

## 5. Actual limit, derived tails and integral object comparison

Let \(Q_m=(B/t^m)^m\), with bonding maps reduction followed by deletion
of the last coordinate. The augmentation \(H_m\to Q_m\) is a natural
quasi-isomorphism. Writing the mth term as the finite product of coordinates
\(a\le m\), and placing zero in the finitely many earlier stages of
coordinate a, limits commute to give

\[
 R:=\lim_m^{\mathcal S}\iota(Q_m)
 \simeq\prod_{a\ge1}^{\mathcal S}E
 \simeq P\otimes E.                                \tag{11}
\]

The first equivalence uses the cofinal tail \(m\ge a\) in each
coordinate. The last equivalence follows from compactness of P and the
uniformly degree-zero quotient tower; at finite precision the quotient
is the cofiber of multiplication by \(t^n\) on P. By (1), R is compact
as well, despite growing ranks and completed coefficients.

Now genuinely complete the entire chain-level tower of Section 4 by
replacing B by E, retaining the **same integral coefficient matrices**.
By (3), \(E\otimes H_m\simeq\iota(Q_m)\), compatibly with g_m.
The Roos shear of Section 4 still applies. Thus its actual solid derived
limit is R, not just an unspecified object with these global sections.

For completeness, the potentially dangerous degree -1 tail can be killed
directly in S. The tower \(E^m\) in that degree has bonds \(t r_m\).
Write E as the limit of \(B/t^a\), interchange these two limits, and fix
a. On the solid product over m the shifted operator \(t r_m\) has ath
power zero, even though ranks grow. Formula (4) makes its Roos map
invertible. Thus this degree -1 tower has **zero derived limit**, including
its possible lim1 contribution. The degree 0 tower with projection bonds
has limit \(\prod_a E\); coordinatewise it is eventually the constant
identity tower. This independently recovers (11) from the completed
complex tower and rules out a hidden derived-tail assumption.

Applying Gamma, the integral quotient tower is surjective (lift a finite
polynomial vector and append zero), so its ordinary Roos map is
surjective by recursive lifting. Therefore

\[
 \Gamma(R)\simeq\prod_{a\ge1}\mathbb Z[[t]][0].       \tag{12}
\]

The receiver may explicitly be equipped with the uniform t-adic filtration
\(F^b=t^b\prod_a\mathbb Z[[t]]\). The diagonal finite-rank tower
topology is a different, coarser filtration: it simultaneously observes
only the first m rows and m coefficients. Equations (11)–(12) identify
objects/modules, not those two filtrations. Neither identifies R with
the discrete image of its global sections.

## 6. Exact denominator obstruction on this nonstationary tower

Let \(L=\iota(B[1/p])\), p a prime, and
\(E_p=\lim_n\iota(B[1/p]/t^n)\). The canonical comparison for the
actual growing tower is

\[
 L\otimes\lim_m\iota(Q_m)\longrightarrow
 \lim_m\bigl(L\otimes\iota(Q_m)\bigr)
 \simeq\prod_a^{\mathcal S}E_p.                     \tag{13}
\]

The map is injective on Gamma, with exact image the arrays
\(x_{a,j}\in\mathbb Z[1/p]\) for which **one exponent e clears all
rows a and all t-degrees j**. Proof: the source is a filtered colimit of
multiplication by p on R; compactness of B permits Gamma to commute with
it, giving \((\prod_a\mathbb Z[[t]])[1/p]\). The target has arbitrary
arrays: every finite-stage Q_m[1/p] sees a finite rectangle, and its
surjective transition maps have ordinary derived limit. Coordinate
limits give \(\prod_a\mathbb Z[1/p][[t]]\).

The all-index witnesses \(x_{a,j}=p^{-j}\) and
\(y_{a,j}=p^{-(a-1)}\) both lie in the target, not the image. At every
finite m all coefficients seen by Q_m have a common denominator;
nevertheless e is refuted respectively at \((a,j)=(1,e+1)\) or
\((e+2,0)\). Hence arbitrarily accurate finite truncations do not certify
the false localization/limit exchange. This is a comparison of the
**new nonstationary tower**, not only of a stationary array fixture.

The intermediate receiver

\[
 X=L\otimes R\longrightarrow Y=P\otimes E_p
 \longrightarrow Z=\prod_a E_p                     \tag{14}
\]

has exact Gamma-image bounds: X has one global denominator; Y has a
denominator uniform over a at each fixed j; Z has none. To prove the
middle row, compactness of P interchanges it with the bounded-above
quotient limit; at precision n, Gamma is
\((\prod_a B/t^n)[1/p]\). The transition is surjective by zero-coefficient
lifting with the existing denominator. Its limit gives a common bound
at each finite precision, equivalent to bounds depending on j. Thus
x is in Y not X, and y is in Z not Y. Source compactness hypotheses are
used only with P, E or B, never with L.

For rational coefficients the same proof replaces p-powers with arbitrary
positive common integer denominators. The two p-power arrays still
separate the three rational receivers. No rational denominator is hidden
in the tower's original integral matrices.

## 7. Sharp guards, authority, and successor

L is not compact in S: if it were, the pinned compact/right-bounded
lemma applied to copies of B would force
\(L\otimes P\simeq\prod_a L\); Gamma separates these by
\((p^{-(a-1)})_a\). This refutes using the finite-type property of
B[1/p] as a substitute for compactness **over B**. It is not a theorem
that every noncompact object fails every exchange.

Even the compact idempotent E does not make arbitrary completion smashing:
\(E\otimes L\to E_p\) has Gamma-image
\(\mathbb Z[[t]][1/p]\subsetneq\mathbb Z[1/p][[t]]\).
Thus (5) and (13) coexist without contradiction. Uniform amplitude in
(1) and right-boundedness in the source product theorem remain explicit
sufficient guards; necessity of those guards in every possible receiver
is not asserted.

The new all-index claims are local mathematical proofs importing pinned
solid foundations. The native checker independently checks polynomial
stage/bond/contraction identities, nonzero naturality and composition
defects, triple pasting, nilpotent inverses, finite quotient compatibility,
and exact rational denominator falsifiers. It does not implement the
solid category or prove the infinite claims by a finite prefix. No Lean
kernel claim is made. No general intrinsic classification of all solid
completions, universal nonstationary algebraization, arbitrary amplitude,
or automatic promotion is claimed.

The remaining useful frontier is coefficient-controlled nonstationary
families not reducible to uniformly bounded finite-free models, together
with an intrinsic description of the E-local subcategory and its relation
to classical derived completion **under stated coefficient guards**.
The compact integral/idempotent receiver and the explicit failure for L
are retained as simultaneous constraints on that frontier.
