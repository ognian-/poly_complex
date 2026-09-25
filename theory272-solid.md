# Theory272 — the native completion kernel and polynomial denominator boundary

Advisory receiver-local reconstruction. Baseline
`a436032b688980c514780ae6f0e5e21968ab7c75`; `automatic_promotions = 0`.
Main-campaign adjudication alone owns admission. The arguments in this packet
were discovered without corpus access. They use pinned local Theory267 and
Theory271 foundations, not new source authority. The companion JSON records
the atlas, grammar, dependency hashes, checks, and claim boundaries.

## 1. Fixed receiver and question

Throughout, tensors and limits are derived and native to

\[
B=\mathbb Z[t,(1+t)^{-1}],\quad\mathcal S=\operatorname{Mod}_{B_\bullet},
\quad K_n=\iota(B/t^n),\quad E=\operatorname{Rlim}_{n\ge1}K_n,
\]
\[
L=E\otimes-,\qquad Q_n=K_n\otimes-,\qquad
\Lambda=\operatorname{Rlim}_n Q_n,\qquad
D=\operatorname{cofib}(L\xrightarrow{\theta}\Lambda).
\]

Theory271 proves canonical L-exchange with all small solid products and every
actual countable inverse tower. Thus O=0 is inherited, not reopened. Theory267
proves E idempotent, unit-compatible K_n E=K_n, completion idempotent,
complete objects E-local, and D(M) E-local and t-invertible. The question here
is the *native object and universal property* of this surviving D, including
an exact coefficient boundary beyond growth-only necessary tests.

## 2. Actual Koszul bonds give a divisibility triangle

Define the actual multiplication tower and its limit

\[
T(M)=\operatorname{Rlim}(\cdots\xrightarrow{t}M
                                  \xrightarrow{t}M),            \tag{1}
\]

indexed by n>=0. Its evaluation is the projection to n=0. Introduce Q_0M=0.
For every n the triangle M --t^n--> M --> Q_nM has transition map from n+1
to n given by (t,1) on its first two terms. These are exactly the inherited
Koszul bonds, not identity bonds on both terms. Taking limits gives

\[
                 T(M)\xrightarrow{\epsilon_M}M
                     \xrightarrow{\eta_M}\Lambda M.            \tag{2}
\]

Adding the n=0 stage does not change the inverse limit: the tail n>=1 is
initial for inverse limits. The map to the constant second tower at stage n
is t^n; compatibility t^n x_n=x_0 identifies its limit with evaluation at
n=0. The second arrow is the actual completion unit. All assertions are
natural in M and in actual maps between such towers.

Put V=colim(B --t--> B --t--> ...) = iota(B[1/t]). Closed tensor-Hom adjunction
identifies the entire construction, including evaluation, with

\[
              T(M)=\underline{\operatorname{Hom}}(V,M),         \tag{3}
\]

since internal Hom turns the displayed colimit in its first variable into
the displayed inverse limit. This formula means **internal solid Hom**;
external Gamma(M)=RHom(B,M) is not substituted for M.

## 3. Native orthogonality, exact localization, and the defect coreflector

Let I be the full subcategory of t-invertible objects and let C be the full
subcategory of derived t-complete objects, i.e. eta_M an equivalence.

**Theorem 1.** T is the right adjoint (coreflector) to the inclusion I into S.
Lambda is the left adjoint (reflector) to C into S. Moreover

\[
\begin{split}
C&=\{M:T(M)=0\}=I^\perp,\\
\ker\Lambda&=I.                                               \tag{4}
\end{split}
\]

Here I^perp uses mapping spectra in all degrees: Map(N,M)=0 for every N in I.
This is not orthogonality detected only by ordinary global sections.

**Proof.** t acts invertibly on V, hence on internal Hom(V,M) (precomposition
by t on V agrees with the scalar t on Hom). Thus T(M) belongs to I. If N is
t-invertible, the maps in its multiplication tower are equivalences and
evaluation identifies T(N)=N. For any N in I, Map(N,Q_nM)=0: scalar t^n acts
invertibly through N and nullhomotopically through the B/t^n-module Q_nM.
Therefore Map(N,Lambda M)=0. Applying Map(N,-) to (2) gives the coreflection
property. Also T(M)=0 iff eta_M is an equivalence. Conversely, if M is right
orthogonal to I, use N=T(M) and the just proved Map(N,T(M))=Map(N,M) to kill
its identity. Finally apply Map(-,C) to (2) for C in I^perp: eta_M induces
Map(Lambda M,C)=Map(M,C), proving reflection. If Lambda M=0, (2) gives
M=T(M) in I; the reverse follows since all Q_n of a t-invertible object vanish.

Let S_E be the E-local subcategory and N=S_E intersect I. Theory267 gives
Lambda LM=Lambda M with its units. Applying (2) to LM proves

\[
\boxed{\quad D(M)=T(LM)[1]=L T(M)[1].\quad}                     \tag{5}
\]

The second equality uses precisely Theory271's canonical countable exchange
on the actual multiplication-by-t tower; its compatibility with evaluation
identifies the two triangle maps. Since limits of E-local objects are
E-local, (2) for M in S_E stays entirely inside S_E. There it is the canonical
decomposition into the N-coreflection and the C-reflection. In particular,

\[
D|_{\mathcal N}=[1],\qquad D^2=D[1],\qquad
\operatorname{EssIm}(D)=\mathcal N.                            \tag{6}
\]

For the last assertion every defect lies in N, while for arbitrary N in N
one has D(N[-1])=N. The functor D[-1] is the N-coreflector **on S_E**;
on all of S formula (5) first applies L. No unsupported adjunction for maps
from E-local objects to nonlocal objects is asserted. Restriction of Lambda
identifies C as the reflective exact localization of S_E with kernel N.
This is a native categorical statement; it is not an identification of E,
N, or C with a discrete object reconstructed from Gamma.

**Conservative family of tests.** The inherited compact generators P=B^J
give an exact native criterion:

\[
M\in C\quad\Longleftrightarrow\quad
\operatorname{Rlim}(\operatorname{Map}(P,M),t)=0
\quad\hbox{for every compact solid generator }P.                \tag{7}
\]

Representable mapping spectra preserve limits, and the family of generators
detects zero objects. It is not enough to test only P=B. Applied to LM this
tests D(M)=0. If such a mapping complex is degree-zero, both the kernel and
cokernel of its Roos map 1-tS must vanish; testing just compatible divisible
elements omits lim^1.

## 4. Positive objects and a pure lim^1 hostile

* If t^a is nullhomotopic on M for a supplied finite a, then M is complete.
  On the product of its multiplication tower (tS)^a=0; the finite sum
  1+tS+...+(tS)^(a-1) inverts 1-tS, so T(M)=0. This includes arbitrary solid
  B/t^a-modules, without a rank or cohomological-amplitude bound.
* Every derived-complete object is E-local. Every compact object C has
  D(C)=0 by Theory267, but this means LC is complete, not that C itself is.
  In particular B need not be confused with E. The equivalence criterion
  D(M)=0 asks whether LM is complete.
* N=E[1/t] is nonzero, E-local, t-invertible, and has D(N)=N[1]. Nonzeroness
  follows already from Gamma(N)=Z[[t]][1/t]. All finite t-power reductions
  of N vanish; even their complete list cannot detect this native summand.

The prime-denominator example gives more than these formal cases. Fix p
prime, A=Z[[t]], R=A[1/p], and U=iota(B[1/p]). Theory267 computes

\[
\Gamma LU=R[0],\qquad\Gamma\Lambda U=Z[1/p][[t]][0],\qquad
\Gamma D(U)=W[0],\quad W=Z[1/p][[t]]/R\ne0.                    \tag{8}
\]

Applying Gamma to (2) for LU yields

\[
\lim(R,t)=0,\qquad \lim{}^1(R,t)=W.                            \tag{9}
\]

Indeed a compatible x_0 lies in every t^nR, so x_0=0; injectivity of t makes
every x_n zero. The exact triangle and the injective map in (8) identify its
only remaining cohomology as H^1 Gamma T(LU)=W. Thus D(U)=T(LU)[1] is
nonzero although there are **no nonzero compatible infinitely divisible
ordinary sections**. This disproves a lim-only criterion within the actual
fixed receiver; it is not merely an abstract possibility.

One explicit Roos class is y_n=p^(-n) in product_{n>=0}R. The recurrence
x_n-t x_(n+1)=y_n would force, on iteration and coefficientwise t-adic limit,
x_0=sum_{n>=0}p^(-n)t^n, which is outside R. Every finite-precision truncation
does admit a solution: in R/t^a put x_n=sum_{k<a}t^k p^(-(n+k)). Thus the
same obstruction is invisible at every individual finite t-adic precision.

## 5. Arbitrary polynomial localizations: an exact success classification

Let S be **any** multiplicative subset of the nonzero integral polynomials,
containing 1, and let U_S=iota(S^(-1)B). Products of generators are included
in S; a section always uses one finite polynomial denominator s in S.
No finite-generation hypothesis on S or S^(-1)B is made.

**Theorem 2.** The canonical comparison theta_(U_S) is an equivalence iff

\[
                    s(0)\in\{1,-1\}\quad\text{for every }s\in S. \tag{10}
\]

If any s has constant term zero, t is invertible on S^(-1)B, so Lambda U_S=0,
whereas Gamma LU_S=A[S^(-1)] is nonzero. Suppose henceforth every s(0) is
nonzero and put C=Z[s(0)^(-1):s in S]. In a ring with t^n=0, invertibility
of s(t) is equivalent to invertibility of s(0), by the finite geometric
formulas of Theory267. Consequently, with the actual quotient bonds,

\[
S^{-1}B/t^n=C[t]/t^n,\qquad
\Gamma\theta_{U_S}:A[S^{-1}]\hookrightarrow C[[t]].             \tag{11}
\]

Filtered localization and compactness of B compute the left side. Flatness,
t-injectivity, and the surjective ordinary quotient tower compute the right
side with no lim^1. Each s is invertible in C[[t]], so the displayed map is
the actual injection. If every constant is a unit, all s already act
invertibly on E and K_n; the object-level identification theta:E->E proves
success in S (not by Gamma conservativity).

Otherwise pick p dividing one s_0(0). The single section
w=sum_{j>=0}p^(-j^2)t^j belongs to C[[t]] but not to A[S^(-1)]. For any
proposed denominator s put a=v_p(s(0)). The Theory267 expansion with e=1
gives p-denominator exponent at most a(1+j) for f/s, f in A. At j=a+1,
j^2>a(1+j). This argument works also for a=0, and hence excludes **every**
s in the possibly infinite set S with the same w. Allowing arbitrarily
many polynomial denominators never supplies an individual section with an
infinite polynomial denominator. This proves (10).

For these nonzero-constant S, the exact coefficientwise membership test is

\[
f=\sum_jx_jt^j\in A[S^{-1}]
\quad\Longleftrightarrow\quad
\exists s=\sum_{k=0}^d s_kt^k\in S\;
\forall j\ge0:\ \sum_{k=0}^{\min(d,j)}s_kx_{j-k}\in Z.          \tag{12}
\]

It is an all-index convolution condition, not a finite membership algorithm.
The section image (11) records only Gamma; the positive theorem remains
object-level and the negative theorem uses failure of a functorial image.

## 6. Linear denominator growth is not a sufficient classifier

For q=p-t, the inherited coefficient bound for A[1/q] is linear in degree.
Yet

\[
               f(t)=\sum_{k\ge0}p^{-k}t^{2k}
                    =\frac{p}{p-t^2}                            \tag{13}
\]

has p-denominator exponents at most j at degree j and is **not** in A[1/q].
For every e>=0 and 2k>=e its degree-2k coefficient after multiplication by
q^e is exactly

\[
p^{-k}C_e,\qquad
C_e=\sum_{\ell=0}^{\lfloor e/2\rfloor}
               {e\choose2\ell}p^{e-\ell}\in Z_{>0}.             \tag{14}
\]

Choose k=max(ceil(e/2),v_p(C_e)+1). That coefficient is not integral, so
no q^e clears f. All even contributions have positive sign, establishing
C_e nonzero without an unproved cancellation claim. Thus linear-growth
bounds are useful falsifiers but fail as an exact membership criterion;
(12), with its actual allowed denominator set, retains the missing data.

## 7. Authority, controls, and remaining debt

Sections 2–6 are all-index mathematical arguments using pinned local
foundations. The companion exact Python checks only Koszul bond commutation,
finite geometric inverses, finite Roos recurrences, and the symbolic witness
coordinates in (14). They neither implement S nor prove any infinite
orthogonality, localization, or formal-series theorem by finite sampling.

Hostile guards retained: completion versus L; coreflection restricted to
S_E; mapping spectra versus ordinary sections; lim versus lim^1; actual
(t,1) Koszul bonds; finite truncations versus all-index convolution; nonzero
polynomial denominator; constant-zero, unit-constant, and nonunit-constant
branches; no product transported through iota; no Gamma conservativity.

No changed source hypothesis or native coefficient invalidates Theory271,
so no nonzero O search is run. No new solid Tor-amplitude, E dualizability,
perfectoid realization, effective descent, or ComparisonNerve is asserted.
The native algebraic residual now has an exact coreflection and conservative
generator family; the still-missing perfectoid adapter must supply actual
objects and maps into this receiver and discharge T(LM), not infer it from
finite quotients, completeness of Gamma alone, or source similarity.

For selective formalization, the stable triangle of actual towers and the
adjunction argument are reusable kernels; a Lean proof of finite polynomial
identities alone would not verify the solid foundations or the new infinite
claims. The main agent owns independent review, literature lanes, benchmark
receipts, trajectory-family accounting, and authoritative publication.

## 8. Post-blind source audit (separate from discovery)

After the main agent's explicit blind-freeze authorization, all 163 lines of
the read-only mirrored `2403.08472v3/source/general_solid.tex` were read.
SHA256 remains
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
The native source gives the finite-type static base, colimit-preserving fully
faithful symmetric-monoidal iota, compact solid products B^J, and internal
solid Hom (lines 15–33). These support the use of compact B for filtered
localizations and the *family* of compact generators in (7). They do not make
Gamma conservative or iota product-preserving. The internal Hom right
adjunction and conversion of a colimit in its first slot into a limit are
the closed tensor universal properties, not an extra source comparison.

Theory266 Sections 2–3 were reread as necessary prerequisites, with their
actual (t,1) bonds. E compact is obtained as a finite Roos construction of
compact solid products; reduction K_a E=K_a is induced by B->E and kills the
kernel tower by its genuinely nilpotent t-bonds. The source compact-coefficient
lemma (117–125) applies to compact E and the degree-zero factors K_n, proving
E tensor E=E compatibly with multiplication. No all-object completion claim
is smuggled into that prerequisite. Theory267's unit-compatible completion
reduction then supplies Lambda LM=Lambda M. Theory271's stronger countable
exchange is used only in the second equality of (5).

The new T-coreflection, defect formulas, arbitrary-S classification, and
linear-growth hostile remain attributed to the local arguments above; they
are not advertised as statements found in this source. No corpus file was
created, redownloaded, or modified.
