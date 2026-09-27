# Theory286 — an explicit nonzero square in the supplied native ideal

Advisory receiver-local proof at baseline
`602b9d73479d75ce232e52a66a7928abd61b2dc7`; the pre-execution scope is
`theory286-solid-design.json`. The receiver remains the actual Theory284/285
native algebra. Main alone adjudicates; `automatic_promotions=0`.

## 1. Result and retained native guards

Retain the supplied root omega, pi=1-omega, F=k1=k(omega), and

    L=Frac(Z2[[t]][1/t]), H=Q2((t)),
    T1=T_pi=Frac(Z[omega][1/pi][[t]][1/t]),
    E1=Cent_E(omega), I1=ker(chi:E1->H).

Theory285 provides the ACTUAL field embedding Psi:T1->E1, its specified
F-linear extension to H, and the vector-space isomorphism

    L tensor_F T1 -> E1, ell tensor u |-> ell Psi(u).

The multiplication is the admitted native normal-order product, not the
commutative tensor product. In particular

    Psi(x) ell=Psi(x ell), Psi(u)Psi(y)=Psi(uy)
        (x,y in H, ell in L, u in T1),
    H=L+T1, L intersect T1=F, Psi|L=id, chi Psi=id.

The strict native duality, counit/bar comparison, compactness and conjugate
integral-branch guard are inherited unchanged. No new native realization,
cochain primitive, or averaged field embedding is asserted below.

We construct specified h,n in the EXISTING G_pi and s in L such that

    c=[Psi(h),s] is in I1, and c^2 != 0.

Thus I1 is not square-zero, by a product of two supplied-linear maps.
This is stronger than Theory285's I^2 witness, whose factors were not
supplied-linear. We also refine that old witness to an explicit square.
Neither result proves that I or I1 is nonnilpotent; powers >=3 remain open.

## 2. A coefficient extension used only to produce existing-field inputs

Choose the unique 2-adic unit root theta of

    theta^2-theta+pi=0,       rho=1-theta.

Existence and uniqueness follow directly by lifting the simple root 1
modulo 2: at each binary step the derivative 2theta-1 is odd, so exactly
one of the two lifts solves the next congruence. Consequently

    theta*rho=pi, v2(theta)=0, v2(rho)=2.

This quadratic is irreducible over F. Its discriminant is 1-4pi=4omega-3,
whose norm from Q(omega) to Q is 61. A square in Q(omega) has square
rational norm; 61 is not a rational square. Further, a constant square
root in k1 would have its constant Laurent coefficient in Q(omega),
because k1=Frac(Z[omega][[t]][1/t]) embeds in Q(omega)((t)). Its leading
coefficient would square to 4omega-3. This is impossible. Thus theta is
in L but not F, hence not T1 by L intersect T1=F. The same polynomial
is irreducible over T1, and the involution sigma of T1(theta)/T1 exchanges
theta and rho.

Define the actual scalar series

    g=sum_(j>=0) rho^(-j^2)t^j,
    s=sum_(j>=0) theta^(-j^2)t^j,
    h=g+s,                   n=g*s.                         (1)

Since rho^-1=theta/pi, each coefficient of g has a unique expression
a_j+theta*b_j with a_j,b_j in Z[omega][1/pi]. The same holds for s.
Taking the coefficientwise trace and the coefficientwise finite convolution
norm proves

    g,s in T1(theta), sigma(g)=s,
    h,n in Z[omega][1/pi][[t]] subset G_pi.                  (2)

One common lower t-bound is retained. The pi denominators may grow with
the coefficient index. No uniform denominator or convergence hypothesis
is inserted. The field T1(theta) is only an ordinary coefficient field;
we do NOT embed it in E1.

The coefficients of g have valuations -2j^2. Theory285's independently
reviewed algebraic-root affine-bound lemma therefore makes g
transcendental over L. The coefficients of s are integral, so s lies in L.
If s were algebraic over F, applying sigma (which fixes F) would make g
algebraic over F subset L, contradiction. Thus s is transcendental over F.
In fact g,s are algebraically independent over F: a polynomial relation
would make g algebraic over F(s) subset L, after using s's transcendence
to retain a nonzero coefficient. Therefore h,n are algebraically
independent over F, since g,s are roots of z^2-hz+n and adjoining them
is algebraic over F(h,n). In particular 1,h,n are F-linearly independent.

These infinite conclusions are written proofs, not consequences of
truncating the series. Every finite truncation has algebraic coefficients
and does not supply the native transcendence separator.

## 3. Exact native square and tensor separator

Set X=Psi(h), N=Psi(n). They are commuting actual native units, since
h,n are nonzero members of the actual field T1. The scalar identity
hs=s^2+n and the admitted right-linearity give the exact native relation

    Xs=s^2+N.                                                (3)

Hence

    c=[X,s]=s^2+N-sX in I1.                                 (4)

Expanding (4) without commuting any unlicensed factors, and using only
XN=NX and (3), gives

    c^2=s^2 N+N s^2+N^2-(N s)X-s(N s).                     (5)

Choose any decomposition ns=b+a with b in L, a in T1; it exists by the
admitted additive decomposition. Right-linearity gives Ns=Psi(ns), and
multiplicativity on T1 gives

    c^2=Psi(ns^2+n^2-ah)+s^2 Psi(n)-b Psi(h)-sb-s Psi(a).    (6)

All terms are specified by actual native composition. The choice of b,a
does not affect (5) or c^2. Modulo the vector subspace L+Psi(T1), the
normal form identifies (6) with

    s^2 tensor n - b tensor h - s tensor a
       in (L/F) tensor_F (T1/F).                            (7)

Choose an F-linear functional lambda:T1->F satisfying
lambda(1)=lambda(h)=0 and lambda(n)=1. It exists because 1,h,n are
linearly independent. Applying id tensor lambda to (7) gives

    s^2 - lambda(a)*s modulo F,                              (8)

which is nonzero because s is transcendental over F. Therefore

    boxed: c^2 != 0 in the actual E1, and c^2 in I1^2.        (9)

The functional is a proof separator, not a selected finite algorithm for
splitting arbitrary Laurent series. Its unspecified value on a is harmless:
no scalar value can make (8) vanish. This proves nonvanishing without
computing the unknown decomposition of ns or sampling a transcendental
2-adic. It also independently proves c != 0, without using a centralizer
theorem for the new scalar s.

An alternate separator preserves the same information: if (7) vanished,
first quotient its left factor by span(1,s,s^2). Since h is not in F this
forces b into that span. Then compare the s^2 coefficient to force n
into span(1,h), contradicting their independence. This is a second
algebraic reconstruction of the decisive nonzero test.

## 4. Exact square refinement of the inherited underlying witness

This section uses the Theory285 names g0,s0,a0,b0,U,V,d, not the newly
constructed g,s,h,n. There g0=a0+omega*b0 and s0=a0+pi*b0 lies in L,
with a0,b0 in the old field T, U=(1-e)Phi(a0), V=(1-e)Phi(b0).
Actual right-linearity gives

    Phi(s0)=Phi(a0)+Phi(b0)pi=s0.

The diagonal/off-diagonal projection commutes with right multiplication
by pi, so its off-diagonal part is U+Vpi=0. Since pi V=Vomega,

    [U,V]=(-Vpi)V-V(-Vpi)
          =V^2(pi-omega)=-d V^2.

The Theory285 native identity was w=d[U,V]!=0. Therefore

    boxed: w=-d^2 V^2=15 V^2 != 0.                         (10)

This selects the actual factor-square V^2, strengthening the old statement
that at least one of UV,VU is nonzero. The factors V are still underlying,
off-diagonal maps. Equation (10) does not substitute for the supplied-linear
square (9), and does not show V has nonzero powers of every order.

## 5. Validation, provenance, and remaining boundary

`apoly/theory286_solid.py` checks finite quartic-coefficient conjugation,
trace/norm coefficients, selected 2-adic root residues, the exact symbolic
noncommutative square reduction, and finite tensor-separator controls.
These are one mathematical family. No finite matrix algebra is asserted
to be the native E or E1; no native category or infinite series is executed.
The full nonvanishing argument is Sections 2-3.

Frozen inherited proof SHA256 values:

    theory285-solid.md
      895c74702d9be63a2bda6f0367b5a15cf59cee1fe7ba5933dd5ec39897995eb8
    theory285-solid-review.md
      2c2d940ed30b7f77428f07189f9c201a7a22ee9f5f6fa91439c6d2360bf54260
    theory284-solid.md
      85b1d5d332e4ef373dd5eb5e6ed80788206b425c3b667186cded81838d74c5db
    theory284-solid-native-addendum.md
      191444d1529c2484119850209dc3ab90d03ed5f731f3da481943b3166d2f4c9f

The blind halo was released before any possible mirror intake; this proof
uses no new source theorem or mirror read. Root owns the recurrent halo,
corpus and trajectory receipts, independent admission and publication.
Untouched clients receive no new claim from this packet.

Remaining debt is explicit: c^3, all higher I1/I powers, nonnilpotence,
idempotence, the full unit classification, and geometric realization.
An abstract square-zero shadow is now excluded in the supplied receiver,
but a higher bounded nilpotence hypothesis is not excluded. Reopen upon
a changed native product/normal form, changed coefficient receiver, or
failure of the inherited algebraic-root valuation bound. A promising
successor is an all-power tensor-separation invariant; the present square
separator alone does not supply one.
