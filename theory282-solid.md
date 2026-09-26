# Theory282 — the actual native centralizer, and nonscalar maps beyond it

ADVISORY receiver-local proof at campaign baseline
`da1eb8ff9b0bdb38f0e3dd9560a8582b238d0802`; blind-freeze head
`64d383c303860114f6812df8628bd2ab90ab7803`.
`automatic_promotions=0`. Main adjudication alone admits these claims.
No native object is replaced by an ordinary vector-space model.

## 1. Receiver, notation, and conclusions

Retain the actual objects and functors of Theory273–281:

\[
B=\mathbb Z[t,(1+t)^{-1}],\quad E=\operatorname{Rlim}_m\iota(B/t^m),
\quad R=E[1/t],\quad U=\operatorname{Rlim}_n E/2^n,
\quad V=U[1/t],\quad W=\mathsf QV\ne0.
\]

Write \(\mathcal N\) for the E-local, t-invertible native category,
\(\mathcal K=\ker\Gamma_C\), and retain the actual cellular adjunction
\(F:D(C)\rightleftarrows\mathcal N:\Gamma_C\), with
\(\mathsf QX=\operatorname{cofib}(F\Gamma_CX\to X)\). Set

\[
C=\mathbb Z[[t]][1/t],\quad K_0=\operatorname{Frac}(C),\quad
D_0=\mathbb Z_2[[t]][1/t],\quad
\mathscr L=\operatorname{Frac}(D_0),\quad H=\mathbb Q_2((t)).
\tag{1}
\]

Theory281 supplies the faithful coherent L-action on W, not an action of H.
The new result computes the centralizer using actual native mapping objects:

\[
\boxed{\operatorname{Cent}_{\operatorname{End}_{\mathcal K}(W)}
 (\mathscr L)=\mathscr L.}\tag{2}
\]

In fact any \(\tau\in\mathbb Z_2\) transcendental over Q has centralizer
exactly L. There nevertheless are genuinely nonscalar native maps, and L
is not central. The full underlying mapping complex is concentrated in
degree zero, and its degree-zero algebra \(\mathcal E\) has a canonical
exact sequence of L-bimodules

\[
\boxed{0\longrightarrow\mathscr L\longrightarrow\mathcal E
\xrightarrow{\partial}(H/\mathscr L)\otimes_{K_0}\mathscr L
\longrightarrow0.}\tag{3}
\]

The first factor on the right records source precomposition and the second
records target postcomposition. Equation (3) is not asserted split and is
not by itself the full composition law of E.

For the supplied quadratic field \(\mathbb F=\mathbb Q(\beta)\), put
\(\omega=2\beta\), so \(\omega^2-\omega+4=0\), and
\(K_1=K_0(\omega)\subset\mathscr L\). The actual algebra from Theory279
is \(\mathcal A=\operatorname{RHom}_{\mathcal K_{\mathbb F}}(W,W)\).
It also is concentrated in degree zero and has the exact sequence

\[
\boxed{0\to\mathscr L\to H^0\mathcal A
\to(H/\mathscr L)\otimes_{K_1}\mathscr L\to0.}\tag{4}
\]

The centralizer conclusion holds in this F-linear algebra too. Thus this
addresses the inherited actual A, not merely arbitrary underlying maps.
In fact their centers are exactly K0 and K1, respectively.

## 2. Required source interface and native dual models

After root released the frozen blind packet, the complete already-cited
source file
`../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex` was
read, read-only. SHA256:
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
Its synthetic-description lemma states that native dualization

\[
\mathbb D_B(P)=\underline{\operatorname{RHom}}_{\mathcal S}(\iota P,B)
\]

is fully faithful, contravariant, on ordinary bounded complexes of
projective B-modules of unrestricted rank, with compact native image.
Only this exact source interface is newly used. Compactness here is not
dualizability; no duality on all ordinary or all native objects is claimed.

Let

\[
T_t=B[1/t]/B=\bigoplus_{j\ge1}\mathbb Zt^{-j},\qquad
T_2=\mathbb Q_2/\mathbb Z_2=\mathbb Z[1/2]/\mathbb Z,
\quad M=T_2\otimes_{\mathbb Z}T_t.\tag{5}
\]

The displayed abelian description of Tt follows either by partial fractions
or from its actual colimit \(\operatorname{colim}_m B/t^m\), with bonds
multiplication by t. The factor \((1+t)^{-1}\) acts by a finite geometric
series on every t-power-torsion element.

All coefficient objects in (5) satisfy the source guard. For Tt take free
generators \(e_j=t^{-j-1}\), j>=0, with relations
\(te_0=0\), \(te_j-e_{j-1}=0\) for j>=1. The map from the free module
on relations to the free module on generators is injective: the highest
nonzero coordinate in a finite relation has nonzero coefficient multiplied
by t, and t is a nonzerodivisor in B. This is a two-term free resolution.
The analogous resolution with 2 gives \(T_2\otimes B\). Tensoring these
two resolutions gives a bounded free resolution of M: Tt is Z-free, so
the ordinary tensor has no additional derived homology. This explicitly
justifies applying the source duality to Tt and M.

Dualizing the actual coefficient colimits, including their bonding maps,
gives

\[
\boxed{E=\mathbb D_B(T_t)[1],\qquad
U=\mathbb D_B(M)[2].}\tag{6}
\]

For example the lift of \(B/t^m\to B/t^{m+1}\) is identity in degree -1
and multiplication by t in degree zero. Dualizing and shifting produces
the genuine quotient reduction, not the opposite transition. The 2-adic
identity is the same checked transition from Theory280. Tensor-Hom
adjunction then gives the second equality of (6). In particular U is
compact in the original S, not merely in N.

## 3. All prequotient self-maps are scalar

For any native object X the actual quotient-reduction tower gives

\[
T_2X\longrightarrow X\longrightarrow\Lambda_2X,\qquad
T_2X=\operatorname{Rlim}(X\xleftarrow2X\xleftarrow2\cdots).
\tag{7}
\]

The first object is 2-invertible, by shifting the inverse tower. A target
Y with T2Y=0 receives no maps, in any degree, from a 2-invertible object:
cotensor adjunction identifies such maps with maps into T2Y. Thus (7)
exhibits the usual reflection to derived-2-complete objects. In particular
U is complete: it is the limit of E/2^n, each annihilated by a power of 2,
and the nilpotent-tower argument of Theory281 commutes with this limit.
Consequently restriction along the actual unit E->U gives

\[
\operatorname{RHom}(U,U)\simeq\operatorname{RHom}(E,U)
=\Gamma U=\mathbb Z_2[[t]][0].\tag{8}
\]

The middle equality uses the E-local category and its unit E; U is E-local
by construction. The last equality is the compatible surjective quotient
tower, not conservativity of sections. Multiplication by each actual
section is inverse to the restriction in (8), so the identification is
an algebra identification with the original multiplication action.

Since U is compact, mapping from U commutes with subsequent t-localization.
The localization adjunction therefore gives

\[
\boxed{\operatorname{RHom}_{\mathcal N}(V,V)=D_0[0].}\tag{9}
\]

This is an obstruction to finding nonscalars before Q: every actual map
V->V is multiplication by an element of D0, with no higher maps. The new
nonscalar maps below necessarily use the invisible quotient.

## 4. The relative native dual is computable

Fully faithful duality at the guarded coefficient objects in (6) gives

\[
\operatorname{RHom}_{\mathcal S}(U,E)
=\operatorname{RHom}_B(T_t,M)[-1].\tag{10}
\]

To calculate the right side, use the actual colimit presentation of Tt.
The complex \(\operatorname{RHom}_B(B/t^m,M)\) is \([M\xrightarrow{t^m}M]\)
in degrees 0,1. Multiplication by t is surjective on M, so its cohomology
is exactly M[t^m] in degree zero. Identify that kernel with
\(T_2[t]/t^m\) by \(f\mapsto t^{-m}f\). The induced transition is
ordinary reduction: contravariance gives multiplication by t on kernels.
The resulting tower is surjective, hence has no derived lim-one. Thus

\[
\operatorname{RHom}_B(T_t,M)=T_2[[t]][0].\tag{11}
\]

Applying compactness of U to the target E[1/t] now proves

\[
\boxed{\operatorname{RHom}_{\mathcal N}(V,R)
=N_0[-1],\qquad N_0=T_2[[t]][1/t].}\tag{12}
\]

In our cohomological convention N0[-1] has its sole cohomology in degree
1. This sign matters for the resulting endomorphisms.

The right D0 action in (12), by source precomposition, is coefficient
multiplication on N0. Indeed the native action in (8), before t-inversion,
duals to multiplication by Z2[[t]] on M. This action is well-defined on M
because each element is killed by powers of both 2 and t. Its effect on
the compatible kernels in (11) is ordinary coefficient convolution.
After localization the same statement holds for Laurent series. Thus
(12) includes the required bimodule/variance information, not just groups.

Reducing coefficients gives the exact sequence of D0-modules

\[
0\to D_0\to H\to N_0\to0.\tag{13}
\]

Surjectivity means choosing a Q2 lift of each coefficient of a series in
T2 with a common finite lower t-bound. No uniform 2-denominator is imposed
on those lifts. Its kernel is precisely D0. H here is an ordinary
coefficient module used to compute a relative dual, not an action on W.

## 5. Apply the actual cellular counit, then localize the scalar ring

Map V into the actual triangle

\[
F(D_0)\longrightarrow V\longrightarrow W.
\tag{14}
\]

Q adjunction identifies the third mapping complex with REnd_K(W).
Compactness of V in N makes RHom(V,-) preserve colimits, so the first is

\[
\operatorname{RHom}_{\mathcal N}(V,F(D_0))
=\operatorname{RHom}_{\mathcal N}(V,R)\otimes_C^{\mathbf L}D_0.
\tag{15}
\]

This follows first on free C-complexes and then on their actual derived
copowers; F is not the discrete embedding. The ring D0 is flat over C:
Z[[t]] is noetherian, its 2-adic completion is Z2[[t]], noetherian ideal
completion is flat, and subsequent t-localization preserves flatness.
Thus (9), (12), and (15) give a triangle with terms

\[
(N_0\otimes_C D_0)[-1]\longrightarrow D_0[0]
\longrightarrow\operatorname{REnd}_{\mathcal K}(W).
\tag{16}
\]

Its long exact sequence proves concentration in degree zero and

\[
0\to D_0\to\mathcal E\to N_0\otimes_C D_0\to0.\tag{17}
\]

The injection is the already specified scalar action. The counit is
natural for this action, so (17) is a D0-bimodule sequence: source action
on N0 and target action on the second factor. No nullhomotopy of the
first map in (16), no splitting of (17), and no multiplication law beyond
this structure has been presumed.

Every native map commutes with C, since C is the endomorphism ring of
the monoidal unit R in N. Theory281 makes every nonzero element of C
invertible on W. Therefore C acts centrally through K0 on E. In contrast,
the larger L action is not assumed central.

The integral-associate lemma of Theory281 also proves

\[
K_0\otimes_C D_0=\mathscr L.\tag{18}
\]

Explicitly, a nonzero element of Z2[[t]], after removing its t-order, is
a unit times an integral series c(t) with c(0)=2^v. Such c lies in C and
becomes invertible after passing to K0. Hence localizing D0 at the nonzero
elements of C inverts every nonzero element of D0, proving (18).
Localizing (13) at the same set gives K0 tensor_C N0 = H/L.
Finally localize (17); E is unchanged, its left term becomes L, and its
right term becomes (H/L) tensor_K0 L. This proves (3), including its
actual boundary map and bimodule actions.

There is an alternate route that avoids even the completion-flatness
input for the main results. Retain the derived tensor in (15), localize
its mapping triangle at C minus zero, and use (13), (18). Both derived
tensors then take place over the field K0. The resulting triangle is
\((H/L)\otimes_{K_0}L[-1]\to L\to\operatorname{REnd}(W)\).
The last complex is unchanged because every c acts by a native
equivalence on W in every mapping degree. Its long exact sequence proves
both discreteness and (3) directly. Flat completion is needed only for
the extra unlocalized description (17), not for (2)–(4).

## 6. A transcendental coefficient computes the full centralizer

Choose tau in Z2 transcendental over Q. It is also transcendental over
K0. Indeed K0 embeds in Q((t)); clearing finitely many rational Laurent
denominators in an alleged polynomial relation gives a relation with
coefficients in Q[[t]]. Taking any nonzero coefficient row would give a
nonzero rational polynomial annihilating tau. This is impossible.

Here is the precise ordinary bimodule lemma. If L/k is a field extension,
tau in L is transcendental over k, and P is any L-vector space, then

\[
\tau\otimes1-1\otimes\tau:P\otimes_k L\to P\otimes_k L
\quad\text{is injective}.\tag{19}
\]

For P=L, start with L tensor_k k(tau), a localization of L[x]. The element
tau-x is nonzero there: no nonzero polynomial over k vanishes at tau,
so none of the inverted polynomials cancels it to zero. Multiplication
by tau-x is injective in this domain. Base extension from k(tau) to L
is flat, proving (19) for L tensor_k L. Choosing a basis of the ordinary
L-module P makes the general case a direct sum of this calculation.
This auxiliary module argument does not model the native object W by a
vector space.

Apply (19) with k=K0 and P=H/L. If a native map a commutes with tau,
its boundary in (3) is killed by the operator in (19), so the boundary
vanishes and a belongs to L. Conversely every element of L commutes
with tau. Hence

\[
\operatorname{Cent}_{\mathcal E}(\tau)=\mathscr L,
\qquad \operatorname{Cent}_{\mathcal E}(\mathscr L)=\mathscr L.
\tag{20}
\]

The transcendence guard is essential. For algebraic elements the analogous
operator can have a diagonal-idempotent kernel; the next section uses
exactly that phenomenon.

## 7. Actual F-linear nonscalars survive the finite separability projection

The field K0(omega) is quadratic over K0. The same coefficient-row
argument proves that Q is algebraically closed in K0 for these constant
relations, and omega is irrational over Q. Let left/right denote the
two commuting scalar operations on E, or on the quotient in (3). The
explicit separability projection is

\[
e=\frac{\omega_{\rm left}+\omega_{\rm right}-1}
 {2\omega_{\rm right}-1}.\tag{21}
\]

The denominator is a nonzero element of L. The identities
\(\omega^2-\omega=-4\) in both positions give
\(e^2=e\) and \((\omega_{\rm left}-\omega_{\rm right})e=0\).
On an omega-commuting vector e is identity. Thus its image is exactly
the F-centralizer. The inherited finite separability construction
identifies coherent F-linear maps with this retract of the underlying
mapping complex; since that complex is discrete, A is discrete too.

Apply e to (3). It fixes the scalar subfield L. On the quotient its image
is canonically

\[
e\bigl((H/L)\otimes_{K_0}L\bigr)
\simeq(H/L)\otimes_{K_1}L.\tag{22}
\]

For completeness, the ordinary tensor quotient balancing omega is one
projection from the decomposition by e and 1-e. On e, the two actions of
omega agree; on 1-e their difference is invertible, since the two roots
omega and 1-omega have nonzero difference 2omega-1. This proves (22),
including its inverse via the separability idempotent. Exactness of an
idempotent retract proves (4).

The quotient H/L is nonzero: the inherited exact valuation argument gives

\[
h(t)=\sum_{n\ge0}2^{-n^2}t^n\notin\mathscr L.\tag{23}
\]

Each fraction of integral 2-adic series has an affine lower bound on
coefficient valuations, while (23) has no such bound. Therefore
\(\bar h\otimes1\ne0\) over the field K1. Any preimage under the actual
surjection (4) is an actual coherent F-linear native endomorphism outside
L. This constructs a nonempty specified fiber of nonscalar maps, not a
preferred canonical representative or an arbitrary vector-space map.
Equation (20) proves that every such preimage fails to commute with tau.
Consequently L is a maximal commutative subfield of H0(A), but not a
central subfield. Tau remains transcendental over the finite extension
K1, so one can alternatively apply (19) directly to (4).

The centers can also be read off, without a multiplication presentation:
\[
Z(\mathcal E)=K_0,\qquad Z(H^0\mathcal A)=K_1.\tag{24}
\]
Central elements first belong to L by (20). For any field extension L/k,
the tensor \(a\otimes1-1\otimes a\) vanishes exactly when a belongs to k:
if 1,a are k-independent, apply a k-linear functional taking 1 to zero
and a to one. For nonzero p in H/L, the injection Lp into H/L remains
injective after tensoring over k with L. Thus every a outside k has a
nonzero commutator on the quotient in (3) or (4). Surjectivity of the
actual boundary supplies a native map witnessing that commutator.
Conversely k is central by C-linearity, and in the second case F-linearity.

## 8. Hostiles, verification, and bounded residuals

It would be false to identify W with a scalar localization of V before Q.
Gamma commutes with these colimits and that localization retains nonzero
sections L, whereas Gamma W=0. The scalar localization in Section 5 is
of the already computed *ordinary mapping sequence*, after applying the
actual counit, not of the native receiver V.

It would also be false to commute t-localization through the 2-completion
or to use an unrestricted duality. The actual compact source U is what
permits passage through subsequent localization of mapping targets. Both
coefficient inputs of synthetic duality have bounded free resolutions.
Omitting the cohomological [-1] in (12) destroys (17). Replacing finite
separability by arbitrary Q2-linearity would impose an unproved guard.
The transcendence argument is not a finite test of a numerical 2-adic
constant, and no H scalar action on W is supplied.

The companion script and frozen tests check finite reduction variance,
the two free-relation orientations, exact polynomial nonzerodivisor
companions to (19), the quadratic idempotent, growth inequalities, and
the algebraic hostile to (19). Their authority is computational only;
they do not instantiate a native category or sample infinite theorems.
All fixtures are one mathematical family. No inherited experiment is
replayed and no source mirror is mutated.

The full algebra multiplication in (3)/(4), the canonical status of any
chosen nonscalar lift, the structure of its units, and a geometric
perfectoid realization remain open. The native coefficient dg algebra
has no higher cohomology by this argument, but the polynomial-equivariant
jet algebras retain their own relative derived contributions. Fixed-E
outer exchange and every standing geometric benchmark remain unchanged.
Main owns independent reconstruction, halo/corpus/trajectory integration,
authoritative records, and admission.
