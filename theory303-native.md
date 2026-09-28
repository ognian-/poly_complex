# Theory303 native packet — coefficient averaging exposes curvature

Advisory receiver-local written proof at the reviewed Theory302 closure.
`automatic_promotions=0`. Native fields and algebra are those of Theory300
§§3–5 and Theory301 §§1–4. This is an actual second-order obstruction in a
specified coefficient-lift ansatz, not a no-go theorem for all coefficient
sections, full right-H actions, analytic or solid realization.

## 1. Actual centralizer averaging, with its exact residual

Let A be the inherited unital F-algebra, I its augmentation ideal, A/I=H,
and retain the ACTUAL elements

    B=Psi(b), e=[theta,B], u=1-2theta, u² in F*,
    E=F(theta), K=E(s,b), [s,B]=B e, [s,theta]=0.

Characteristic is zero, s,b are algebraically independent over E and
theta maps to 1-theta under the inherited field automorphism beta, with
beta(s)=s+bu and beta(b)=b. In particular u is invertible in A, and u² is
central. The identity [u²,B]=0 gives u e=-e u. Consequently

    [theta,e]=-u e,      B u=u B+2e.

Conjugation iota(a)=u a u^(-1) is an actual involutive algebra automorphism.
Its averaging operator (1+iota)/2 projects linearly onto the centralizer
of u, equivalently of theta. It is generally NOT multiplicative. Applied
to B it gives the actual element

    C=(B+u B u^(-1))/2=B+u^(-1)e,
    [theta,C]=0.                                      (1)

Jacobi's identity in A, with [s,theta]=0, gives

    [s,e]=[theta,[s,B]]=[theta,B e]=e²-B u e.

Using [s,u]=0 and u^(-1)B u=B+2u^(-1)e now yields

    [s,C]=B e+u^(-1)(e²-B u e)=-u^(-1)e².           (2)

These are identities in the actual algebra, not identities guessed from
one matrix observer. The existing native word theorem makes the class
of e² nonzero in I²/I³. Multiplication by the actual unit u^(-1) preserves
nonvanishing. Thus (2) has exact ideal order two. Averaging fixes the
theta commutator but creates a genuinely detectable coefficient curvature;
it does not produce a commutative lift of K.

## 2. The native second-degree receiver and its diagonal quotient

Write M=K[e]K subset I/I². Theory301 proves an actual injective tensor map
T_K(M) -> gr_I A and identifies its degree-two module with

    A2=D2^(-1) K[Y1,Y2].                              (3)

Here D2 contains all products of the prefix images phi_j(q), j=1,2,
q a NONZERO element of the ACTUAL polynomial ring E[s,b]. The maps are

    phi1(theta)=1-theta, phi1(s)=s+bu, phi1(b)=Y1;
    phi2(theta)=theta,   phi2(s)=s+u(b-Y1), phi2(b)=Y2.

Left K acts ordinarily; right K acts by phi2. The auxiliary commutative
ring A2 presents this actual graded BIMODULE. Its multiplication must not
be confused with native multiplication of two degree-two elements.
The unit polynomial 1 in A2 denotes the native class [e²].

Consider diagonal evaluation on the polynomial presentation:

    ev:K[Y1,Y2] -> K,       Y1 -> b, Y2 -> b.

For every permitted denominator, ev(phi1(q))=beta(q) and
ev(phi2(q))=q. These are NONZERO ACTUAL FIELD ELEMENTS: beta restricts to
an automorphism of K. It conjugates E, sends s to s+bu and fixes b; its
square is the identity on K. Thus every D2 element maps to a unit in K,
so ev extends to a surjective K-algebra map

    ev:A2 -> K,     ker(ev)=(Y1-b,Y2-b)A2.             (4)

The kernel assertion follows either from polynomial division followed
by localization or from localizing K[Y1,Y2]/(Y1-b,Y2-b)=K: none of the
inverted elements vanishes in that quotient. The source nonvanishing
and the actual beta matter. Substituting a generic symbolic u and merely
observing that a printed expression is nonzero would not prove (4).

## 3. An exact obstruction to restricted second-order correction

Suppose one attempts actual lifts

    S'=s+x,        C'=C+y,       x,y in I²,

with prescribed leading classes x2,y2 in the injected restricted module
A2 of (3). No commutation of the coefficient lifts in A is assumed.
In I²/I³, the bimodule actions give

    [s,y] = (s-phi2(s))y2 = u(Y1-b)y2,
    [x,B] = (phi2(b)-b)x2 = (Y2-b)x2.

Since C-B is in I, [x,C-B] lies in I³ and [x,y] lies in I⁴.
Combining with (2) gives the EXACT degree-two residual

    [[S',C']]_2=-u^(-1)+u(Y1-b)y2+(Y2-b)x2.           (5)

The image of the correction map A2² -> A2 is precisely the ideal in
(4), because u is a unit. Its cokernel is K, and the residual (5) has
nonzero class -u^(-1) there for EVERY x2,y2. Therefore

    [S',C'] notin I³.                                 (6)

In particular no such restricted correction yields commuting lifts.
All further corrections of order at least three leave (5) unchanged.
The same finite quotient obstruction applies to compatible formal lifts
in the ordinary I-adic completion: a formal commutator zero would have
zero image in A/I³. Neither separatedness of all A nor a statement about
the topology of its coefficient field is needed.

This obstruction is stronger than checking a finite list of correction
coefficients. Equation (4) handles the ENTIRE prefix-localized module,
including arbitrary actual E coefficients and all permitted denominators.
It is weaker than excluding corrections whose leading classes lie in the
rest of I²/I³. The latter is not asserted to equal A2.

## 4. First-order normalization under a fixed E lift

There is a useful carefully restricted uniqueness statement. In M=A1,
right theta equals 1-theta, hence [theta,z1]=-u z1. Because u is a unit,
this action has zero kernel. For first-order modifications

    S0=s+a, B0=B+d, a,d in I, [a],[d] in M,

requiring both [theta,S0] and [theta,B0] to vanish modulo I² forces

    [a]=0,           [d]=u^(-1)[e].                  (7)

Thus S0=s modulo I² and B0=C modulo I². If the subsequent degree-two
corrections are again in A2, (6) obstructs their mutual commutation.
There is no restriction to one chosen first-order coefficient in this
corollary: the uniqueness holds over all M. Its hypotheses nevertheless
FIX the actual E lift and restrict the first two correction layers.
Allowing a different E lift, first-order classes outside M or second-order
classes outside A2 is not decided by the theorem.

## 5. Why passing to an unrestricted fraction field gives a false repair

Inside the larger field K(Y1,Y2) the formal choice

    x2=0, y2=1/(u²(Y1-b))

makes the right side of (5) zero. But Y1-b is killed by ev. It is not a
unit in A2; (4) proves its reciprocal cannot belong to A2. This is a
native-realization obstruction to the proposed rational correction, not
a failure of algebraic cancellation. It is a concrete Work2/factorization
test: a formally adjoined inverse fills the equation, while the actual
permitted prefix denominator system does not supply that inverse.

Nor may centralizer averaging be called an algebra map. Its odd part is
o=B-C=-u^(-1)e, with o²=-u^(-2)e². Since averaging kills the odd part but
fixes its square,

    average(B²)-average(B)²=o²=-u^(-2)e² !=0.          (8)

This multiplicativity defect and curvature (2) are related by the exact
factor [s,C]=u*(average(B²)-C²). Their leading classes remain nonzero
under the native word detector. The projection is exact as a LINEAR
centralizer projection, not as the required coefficient-field homomorphism.

## 6. Literal companion, validation and boundaries

`apoly.theory303_native.construct` consumes exactly two sparse rational
correction descriptions, `x` and `y`. Each has a numerator and a finite
list of addressed prefix denominators. Numerator monomials are ordered
by `(b,s,u,Y1,Y2)` and may use bounded Laurent powers of u. Every source
denominator is a nonzero polynomial in Q[b,s] with rational coefficients;
its addressed prefix is 0,1 or2. This smaller literal family is genuinely
inside the actual module because s,b are algebraically independent over E.
The service never infers actual E nonvanishing from an arbitrary expression
in an indeterminate u. Prefix zero means a left K coefficient denominator.

It returns the residual (5), the individual denominator/diagonal witnesses
and the exact quotient residual -1/u. The result is a scoped obstruction
certificate, not an ideal-membership algorithm or a search over all possible
native sections. Unknown fields, floating coefficients, undeclared symbols,
zero source denominators, wrong prefixes, arbitrary rational parsers and
unbounded packets are rejected. Execution caps are at most24 terms per
polynomial,8 denominators per correction, absolute numerator/denominator
input coefficients at most10^6 and powers0..4 (u may use -4..4).

Independent native shift receivers in dimensions five and seven check the
noncommutative signs in (1)–(2), the Jacobi identity and B u-u B=2e. Their
0-to-4 entries in [s,C] are -lambda1*lambda2/u, so exact nonzero shifts
retain the obstruction. They accompany, rather than replace, the actual
algebra and localization proofs. Other tests check first-order uniqueness,
prefix denominator specialization, nontrivial fraction corrections, the
illicit fraction-field repair and authority/input guards.

Theorem302's positive completed free F-word subalgebra is unchanged. This
packet explains why extending it to a commutative coefficient section is
not automatic. A productive successor should investigate genuinely new
conormal directions or a corrected coefficient extension, with the exact
quotient (4) as the obstruction target. It should not keep trying different
fractions in A2: their failure is now proved uniformly. Whole-I separation,
full PBW/spanning, unrestricted right-H transport, solid realization and
the integral cubical moving comparison remain open or unchanged.
