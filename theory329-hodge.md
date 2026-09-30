# Theory329 — native homotopy comparison and a cut-pole Picard–Fuchs boundary

Baseline `57bdceed7c490a302806eb0b39db406251657984`; conditioned work starts
only after the combined blind-freeze commit `29290e6a6`. The frozen paired
packet is `theory329-blind-hodge-kahler.json`. This is advisory receiver-local
mathematics. Main-agent adjudication alone publishes atlas/grammar authority;
`automatic_promotions=0`. No inherited proof, source mirror or frozen plan
is changed. The chosen operations answer the actual native residuals rather
than changing their receivers.

## 1. Exact Legendre reduction for the actual product form

Keep the actual family `E_a: w²=F_a(x)=x(x-1)(x-a)`, `a!=0,1`, and its
unnormalized form `eta=dx/w`. Parameter differentiation here is at fixed x
on the complement of the branch/polar divisor; it is not differentiation of
a moving membrane without boundary terms. Put

`r=a(1-a)`, `u=1/(4r)`, `v=(2a-1)/r`,
`f=x(x-1)/(2(x-a))`, `A=f/(r w)`, `xi=partial_a eta`.

Then

`partial_a eta=eta/(2(x-a))`,
`partial_a² eta=3 eta/(4(x-a)²)`,
`L2 eta=d_x(f/w)`,
`L2=r partial_a²+(1-2a)partial_a-1/4`,
`partial_a xi=u eta+v xi+d_x A`.                     (1)

This is an exact rational-form identity, not an invoked period formula.
Indeed `d_x(f/w)=[f'-f F'/2F] eta`, and both sides of the third equation
have coefficient
`[-x²+(2-2a)x+a]/[4(x-a)²]`. A locally flat closed elliptic cycle can be
represented away from the poles, so its actual period satisfies L2 by (1).
The primitive has no residue: it is the differential of a single-valued
meromorphic function on E_a. Deforming a closed cycle away from its finite
poles therefore does not alter the period argument. In particular the
actual marked nonzero elliptic period lambda2(a) of Theory328 satisfies L2
on each of its local simply connected parameter charts. No numerical value
or global single-valued marking is entered.

This agrees with the hypergeometric equation at parameters(1/2,1/2;1), but
the receiver-local reduction above supplies the proof for this actual
unnormalized differential. [NIST DLMF, equation15.10.1](https://dlmf.nist.gov/15.10.E1)
is a coefficient cross-check, not a membrane-forcing theorem.

## 2. A descended meromorphic Kummer primitive and actual period transport

On the actual product, index eta,xi,A by1,2 and set

`Omega=eta1 wedge eta2`, `Xi=xi1 wedge xi2`,
`Theta=A1 eta2-A2 eta1`.

The graded exterior signs give directly

`Omega''=2u Omega+v Omega'+2Xi+d Theta`,
`Omega'''=(2u'-4uv)Omega+(4u+v'-2v²)Omega'
           +3v Omega''+d B`,
`B=Theta'-2v Theta+2(A1 xi2-A2 xi1)`.                (2)

For example `d(-A2 eta1)=eta1 wedge dA2`, fixing the sign in Theta.
Since `A_i'=A_i[v+3/(2(x_i-a))]`, the primitive has the useful explicit
factorization

`B=[-v+(3/2)((x1-a)^-1+(x2-a)^-1)] Theta`.          (3)

Consequently the polynomial symmetric-square operator is

`L3=r² partial_a³+3r(1-2a)partial_a²
       +(1-7a+7a²)partial_a+(a-1/2)`,

and the actual form identity is

`L3 Omega=d(r² B)`.                                (4)

Equations(1)–(3) prove(4), including its coefficients; independent generic
symbolic reduction is an exact companion, not the reason the identity holds.
Under simultaneous elliptic involution each eta_i and A_i changes sign.
Hence Omega,Theta,B are invariant and descend to the regular Kummer quotient.
Their meromorphic pullbacks extend as rational forms on its smooth resolution,
possibly with polar divisors. This is a **meromorphic** primitive on the
named native algebraic receiver, not a globally smooth de Rham primitive.

The inherited quotient coordinates are x=x1, t=x1*x2, y=x1*w1*w2, and
`dx wedge dt/y=eta1 wedge eta2`. There is no quotient-degree division in
this form identity. Every closed product period satisfies L3: by Künneth,
`H2(E×E,Q)=H2(E) tensor H0(E) + H1(E) tensor H1(E)
                 + H0(E) tensor H2(E)`.
Omega annihilates the first and last summands; the middle summand is generated
by products of elliptic one-cycles, each chosen away from its finite polar
points. Their periods are literal products of L2 periods and obey(2)–(4).
This does not require every two-cycle to avoid an entire divisor. Closed
Kummer periods also do: rationally, transfer lifts the nonexceptional part
of a Kummer two-cycle to the product, while exceptional/branch algebraic
cycles annihilate the holomorphic two-form. Possible transfer denominators
are constant and do not affect L3. This gives genuine period transport for
the raw membrane's closed-cycle ambiguity, not an assertion that the open
membrane functional I(a) satisfies the homogeneous equation.

In particular any two locally chosen flat closed-cycle gauges differ by an
actual period annihilated by L3. Thus applying L3 to *validly differentiated*
raw representatives is insensitive to such flat period changes. It remains
necessary to differentiate the moving boundary and justify the pole treatment.
This does not construct the Asakura F2-adjusted lift or eliminate nonflat
arbitrary gauge functions. The source's symmetric-square comparison in
e-km4 is consistent with this native calculation, not substituted for it.

## 3. Exact obstruction to the concrete naive boundary-Stokes producer

Use exactly the actual Theory328 D cut, branches and orientation:

`x(s)=(a s²+1)/(s²+a)`, `x2=1/x`,
`z(s)=-i s(a²-1)/(s²+a)`, `y=(x-1)z`, `-1<=s<=1`.

Keep `0<|a+1|<1/8, Im(a)>0`, the fixed negative-axis function branch,
actual product square roots, Eold attachments and resolution. The raw membrane
functional remains `I(a)=integral u1 dx2/w2` and its branch-fixed KLM
holomorphic functional remains `-m I(a)` modulo periods. No forcing scalar
is supplied by these names.

On the punctured cut, substitution of the **actual product relation**
`w1*w2=y/x` gives

`Theta=-(1+a)(x-1) dx/(2r z³)`,
`D^*Theta=i(1-s²)/[a(a-1)²(a+1)s²] ds`,
`D^*B=[-v+3(s²+2a+s^-2)/(2(1-a²))]D^*Theta`.        (5)

The equality uses the prescribed `z=-i s(a²-1)/(s²+a)`; a free independent
square-root sign would change the receiver. Thus the polynomial-operator
primitive has Laurent leading term

`D^*(r²B)=[-3 i a/(2(a-1)(a+1)²)] s^-4 ds
                    +O(s^-2) ds`.                  (6)

Its coefficient is nonzero throughout the stated sector. At the actual
point `a=-1+i/16`, its coefficient divided by i is exactly
`196992/1025-(6144/1025)i`; this rational-complex evaluation checks the pole
coefficient, not the regulator or a bound for its regular part.

The proposed producer “take this explicit meromorphic primitive and use the
ordinary boundary integral integral_gamma r²B as regulator forcing” fails:
the actual D boundary passes through s=0, and the one-sided integrals of
its nonzero s^-4 term diverge. This is a smooth point of E_a: the apparent
zero-over-zero in dx2/w2 is removable there, whereas the new primitive,
having an x2=a pole, is not. An Eold endpoint cap cannot
remove a divergence at this distinct interior cut point. Even a symmetric
Cauchy principal value fails for the even s^-4 leading term.

This is an exact obstruction to **this producer**. It does not forbid a
smooth patched Gauss–Manin primitive, a changed meromorphic primitive with
explicit exact pole cancellation, a correctly justified regularized current,
or an inhomogeneous Picard–Fuchs calculation retaining all moving-boundary
terms. Such choices would need actual local corrections and overlap/gauge
checks; no finite-part prescription is silently chosen here. In particular
there is no claim `L3 I=integral_gamma r²B`: differentiation of a moving
membrane has additional boundary terms before even considering this pole.

The period operator is regular at a=-1, whereas the cut primitive coefficient
in(6) is not. These are different mathematical facts. Closed-period transport
does not supply center-uniform estimates, raw-to-Asakura Tate/sign/gauge
normalization, an F2 correction, a regular jet, or named-parameter regulator
nonvanishing. [Asakura1402.0074v2](https://arxiv.org/abs/1402.0074v2), km12–14,
allows an F2-adjusted holomorphic remainder; it does not evaluate these
receiver-local corrections. [KLM math/0409116v1](https://arxiv.org/abs/math/0409116v1)
retains the real-cut/current admissibility and branch/Tate conditions.

## 4. Native all-arity homotopy of the J-anchor defect

Keep the actual infinite Laurent Čech relative cone C, its ordered AW/right-
cone product and suspended degree `|sa|=|a|-1`. Let b be its native bar
differential. The inherited, finite-on-each-word coalgebra SDR supplies

`J=Ibar Pbar_q`, `H=Hbar_q`, `bH+Hb=id-J`,
`Delta H=(H tensor id+J tensor H)Delta`.

Keep `R=Rhat_q=Ibar R_finite Pbar_q` from Theory328. It has degree1,
`bR+Rb=0`, `R²=0` and `Delta R=(J tensor R)Delta`. Every assertion here
is on the full native C, not the finite shadow. Gauge q remains declared.

Define maps to native tensor powers by

`T=-(H tensor R)Delta`,       `|T|=0`,
`S=(H tensor H tensor R)Delta^3`, `|S|=-1`.         (7)

For graded tensor products, `(f tensor g)(x tensor y)` has sign
`(-1)^(|g||x|)`. On a word, T therefore sums over every nonempty split
with coefficient `-(-1)^|left| H(left) tensor R(right)`. S sums over
all three nonempty consecutive blocks with sign `(-1)^|middle|`.
Every sum and inherited perturbation series is finite for any finite word;
Laurent exponents are never truncated.

Let D2,D3 be the genuine graded tensor differentials. The complete native
identities are

`D2 T-Tb=Delta R-(id tensor R)Delta`,                (8)
`D3 S+Sb=(Delta tensor id)T-(id tensor Delta)T
                         -(id tensor T)Delta`.      (9)

Proof of(8): the Hom-complex differential of `H tensor R` is
`(id-J) tensor R`, since the degree-1 H changes the sign of the vanishing
second factor `bR+Rb`. Multiplying by minus and using the chain coproduct
gives precisely `(J-id) tensor R Delta`, the stated defect.

For(9), apply the inherited formulas for Delta H and Delta R to the right
side and use coassociativity. It becomes
`[(id-J) tensor H tensor R-H tensor (id-J) tensor R]Delta^3`.
This is exactly the differential of S, by the graded Leibniz rule. This
proof uses the full coalgebra homotopy identity, not merely a unary SDR.

These are an actual **homotopy-prefix comparison and next ternary coherence**.
They do not change R into a strict identity-prefix comodule operation.
The inherited two-letter hostile `(sf0[1],sc0)` still has zero actual
coproduct but nonzero identity-prefix tensor; its defect is now the literal
boundary(8). Both T and S are nonzero on native words. Dropping T or S
leaves their explicit respective nonzero defects, rather than a harmless
renaming of the anchor.

F/gauge/Koszul conventions are retained. H preserves the parent filtrations,
but R's inherited-W obstruction and unbounded all-arity W amplitude are not
removed. No new W-filtered equivalence is claimed. Finite Tate comparison
still scales both v and log input ell by `(2*pi*i)^-1`; the homotopies on
native C do not construct a full singular Tate map. Native C, compact-support
K and finite B continue to have different products and boundaries.

## 5. A genuine first singular integration homotopy on a pointed receiver

Let M be a **fixed pointed star-shaped smooth domain** with basepoint0 and
radial contraction. Let I integrate actual smooth differential forms over
all smooth singular simplices in M, using the standard ordered AW cup.
Stokes gives `delta I=I d`; no multiplicativity is assumed. Let h be the
native radial de Rham homotopy, of degree-1, satisfying

`dh+hd=id-epsilon`,

where epsilon evaluates degree-zero forms at0 and is zero on positive degree.
On a monomial `x^m dx_(i1) wedge ... wedge dx_(ip)`, the literal formula is

`h=sum_(j=1)^p (-1)^(j-1) x^m x_(ij)/(sum m+p)
                      dx_(I without ij)`.           (10)

It comes from integrating the actual radial contraction, not an imposed
cochain value. Define the degree-zero product defect and degree-1 homotopy

`E(alpha,beta)=I(alpha wedge beta)-Ialpha cup Ibeta`,
`K(alpha,beta)=E(h alpha,beta)`.                     (11)

This yields the **complete chain identity**, for homogeneous `|alpha|=p`,

`E(alpha,beta)=delta K(alpha,beta)+K(dalpha,beta)
                            +(-1)^p K(alpha,dbeta)`. (12)

Proof: I and cup obey their ordinary chain identities, so
`delta E(a,b)=E(da,b)+(-1)^|a|E(a,db)`. Substitute `a=h alpha`; its
degree is p-1. The two beta-differential terms in the right side of(12)
cancel, leaving `E((dh+hd)alpha,beta)`. Finally
`E(epsilon alpha,beta)=0`, because the first input is a constant function,
and constant functions multiply strictly in both wedge and ordered AW.
This proves(12) on every actual smooth singular simplex and in every
degree, not just the interval control or a finite cohomological model.

On `[0,1]`, K vanishes in degrees(0,0),(0,1),(1,0), while for one-forms
`alpha=A(t)dt`, `beta=B(t)dt` it is the genuine ordered double integral

`K(alpha,beta)([0,1])=integral_(0<=u<=t<=1) A(u)B(t) du dt`. (13)

Therefore(12) in degrees(0,1) is the fundamental theorem expression
`integral(f-f(0)) beta=K(df,beta)`; in degrees(1,0) it is
`integral alpha*g-(integral alpha)g(1)=-K(alpha,dg)`. For(0,0) pointwise
multiplication agrees; for(1,1) the remaining identity is zero on this
one-dimensional receiver. This checks all interval degree combinations,
not only `K(dt,dt)=1/2`.

The triangle uses the same ambient radial basepoint, even on its edge12.
Its corrections contain actual radial/ordered iterated integrals. With
standard orientation dx wedge dy and vertices(0,0),(1,0),(0,1):

`K(x dy,dx)(edge12)=-(1/2)integral_0^1 t(1-t)dt=-1/12`,
`K(dx,dx wedge dy)(triangle)=integral_triangle x dxdy=1/6`,
`K(dx wedge dy,dx)(triangle)=-(1/2)integral_triangle x dxdy=-1/12`.

The ordered AW correction term is zero in these three examples. For general
polynomials it is retained explicitly. All triangle degree combinations(0..2)^2
obey(12); d(x dy) is nonzero and is included, so these are not closed-form-only
tests. Exact affine-simplex pullbacks and factorial monomial integrals supply
the computational companion.

The receiver matters. This construction is not face-local radial contraction
to *each* simplex's initial vertex. The ambient basepoint is fixed, making
Stokes and the complete chain identity coherent on all its faces. Changing
that basepoint independently on edge12 would define a different K. Naturality
is available for maps commuting with the declared contraction, not all smooth
maps. Radial h does not preserve arbitrary compact support; it is not silently
an operation on the compact-support K of section4. No global gluing, all-arity
A-infinity morphism, W-compatible relative realization or same-carrier
categorical comparison has been constructed.

The primary source [Arias Abad–Schätz1011.4693v2, Definition3.23 and
Theorem3.25](https://arxiv.org/html/1011.4693v2) constructs a globally natural
all-arity de Rham comparison through Chen/Igusa data. That theorem explains
why the old strict separator is not a universal obstruction. The present
contraction-based first homotopy is independently derived with narrower,
explicit native scope; it is not substituted for their full construction.

## 6. Checks, source flags and remaining debt

The public stdlib API in `apoly/theory329_hodge.py` is
`fixture('regulator'|'relative'|'integration')`, `analysis(dict)` (raises on
guard mismatch), `receive_packet(dict)` (accepted/rejected wrapper), and
`certificate()`. The regulator mode rejects evaluated forcing/regular-jet
claims; relative rejects strictification/W/Tate substitutions; integration
rejects changed basepoint, AW order and global enhancement claims.

The focused suite tests full native T/S equations, genuinely nonzero higher
witnesses, changed rational gauges, large Laurent exponents, all interval
degree combinations, all triangle degree combinations and nonclosed forms,
literal ordered/radial double integrals, the complete rational PF reduction,
pole coefficient, schema/authority/period/normalization hostiles and non-aliasing.
Independent Sage reconstruction imports no campaign implementation and checks
generic L2,L3,rational cut pullback and leading pole identities.

Source intake and exact pins are in `theory329-hodge-corpus.json`; final
evidence and bounds are in `theory329-hodge-data.json`. Asakura and KLM were
read in the existing read-only mirror; official pinned-version pages verify
identity but their deeper admissibility/regulator comparisons remain
source-scoped. The external Gugenheim exposition has a verified arXiv version
but no local byte digest or mirrored-intake claim. No source theorem promotes
the native outputs automatically.

Scoped outputs: actual closed-period Picard–Fuchs transport and descended
meromorphic primitive; exact nonintegrable-cut obstruction to the concrete
naive forcing producer; all-native-word anchor homotopy plus ternary
coherence; complete first singular product homotopy on a fixed pointed
star-shaped receiver. Remaining: smooth/regularized moving-boundary primitive,
actual raw-to-Asakura normalization and effective bounds; strictification
or further coherent action stages; globally patched, support/filtration/Tate-
correct singular comparison; native categorical arrow and nonlinear moment.
All seven assigned broad hard gates remain unchanged-open.
