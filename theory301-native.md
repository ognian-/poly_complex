# Theory301 native packet — the prefix-localized tensor algebra

Advisory receiver-local written proof at campaign baseline
`c065ac3cb28cd67a4290a3fbb00431c21958ef73`.
`automatic_promotions=0`. The actual native field/algebra hypotheses and
independent-shift receivers are inherited from Theory300 §§3–5 and the
Theory291 one-sided representation proof. This packet proves a restricted
graded algebra, not a presentation of the whole associated graded algebra.

## 1. Exact scope and coefficient fields

Retain the actual fields F,L,T,H, augmentation A/I=H, B=Psi(b),
e=[theta,B], u=1-2theta, u² in F*, g=s+bu, and h=2s+bu.
In characteristic zero let E=F(theta), K=E(s,b), and J=E(s).
These are actual subfields of H. As proved in Theory300, s,b are
algebraically independent over E: if s were algebraic over E, its native
conjugate g would be algebraic over L, contrary to b transcendental over L.
Let tau:J -> K be the field embedding

    tau(theta)=1-theta, tau(s)=g=s+bu.

It is the restriction of the actual beta, not a freely assigned symbolic
map. In particular tau(u)=-u and tau fixes F. Native degree-one relations
give e*c=tau(c)*e for EVERY c in J, including inverses. The inverse step
uses bijectivity of right multiplication by a nonzero field element on
I/I², as in Theory299; polynomial invariance alone would not suffice.

Write M=K[e]K subset I/I² for the K-K bimodule of finite sums of a[e]d,
a,d in K. Thus M is the restricted conormal bimodule, not all I/I².
Here and throughout, coefficient fields act in degree zero of gr_I A.
They are NOT declared to lift as commutative subfields of A.

## 2. The universal degree-one presentation comes first

Define the relative tensor product of commutative fields

    R = K tensor_(J,tau,id) K.                         (1)

In (1), the left copy of K is a J-algebra through tau, and the right copy
through the usual inclusion. In particular its balancing relation is

    a*tau(c) tensor d = a tensor c*d  (c in J).

There is therefore a well-defined K-K bimodule map R -> M sending
a tensor d to a[e]d. This construction uses the actual native relation;
it does not infer tensor balancing from agreement of matrices.

Since K=J(b), give the right b the indeterminate Y. Tensoring the
polynomial presentation J[b] and then its field localization gives

    R = (tau(J)[Y] minus {0})^(-1) K[Y].              (2)

This is a universal ring presentation: for any commutative receiver,
compatible maps from the two copies of K correspond exactly to a map
from K[Y] that sends every nonzero tau(J)[Y] polynomial to a unit.
Thus (2) has both directions, not just a map into a fraction field.
As tau(J)=E(g), clearing J denominators identifies this multiplicative
system, up to already invertible K scalars, with

    phi_1(E[s,b] minus {0}),
    phi_1(theta)=1-theta, phi_1(s)=g, phi_1(b)=Y.

The actual map (2) -> M is injective: multiplying a finite putative
relation by a common right K denominator reduces it to the inherited
left-K independence of [e B^i]. It is surjective by the definition of M.
Consequently (1) and (2) present the ACTUAL bimodule M, including all its
K-balancing relations. The auxiliary commutative multiplication on R is
only a device for presenting this bimodule; it is not native multiplication
of two degree-one elements.

## 3. All tensor relations force the prefix denominators

Set S_0=s, b_0=b, u_0=u. For j>=1 put b_j=Y_j and recursively

    u_j=-u_(j-1), S_j=S_(j-1)+u_(j-1)b_(j-1).

Thus

    u_j=(-1)^j u,
    S_j=s+u(b-Y_1+Y_2-...+(-1)^(j-1)Y_(j-1)).        (3)

Define phi_j:E[s,b] -> K[Y_1,...,Y_j] by u -> u_j,
s -> S_j, b -> Y_j, with the inherited parity conjugation on E.
Each phi_j is injective. For j=1, g is transcendental over E and Y_1
is independent; for j>=2, S_j has nonzero Y_1 coefficient -u and is
independent of Y_j. This argument also treats coefficient conjugation.
Let D_n be generated multiplicatively by ALL the nonzero phi_j(q),
1<=j<=n and q in E[s,b] minus {0}, and put

    A_0=K, A_n=D_n^(-1) K[Y_1,...,Y_n].               (4)

The symbol A_n here denotes this auxiliary degree-n module; the original
native algebra remains A. Its right K action is phi_n, extended to fields
by the endpoint denominators; its left K action is the ordinary one.

There is an isomorphism of K-K bimodules

    M tensor_K ... tensor_K M  (n factors)  ~= A_n.    (5)

Here is the universal-relations proof, independently of any receiver.
Using (1), the left side is an iterated tensor of n+1 copies K_0,...,K_n.
At each adjacent gluing, c in J in copy j is identified with tau(c) in
copy j-1. The universal presentation is obtained by adjoining generators
s_j,b_j,theta_j from each copy, imposing precisely

    theta_j=1-theta_(j-1),
    s_j=s_(j-1)+(1-2theta_(j-1))*b_(j-1),              (6)

and inverting every nonzero E[s_j,b_j] element in that copy. Substituting
(6) successively eliminates s_j,theta_j without imposing any relation on
the independent variables b_j=Y_j. The field denominators of copy j
become exactly phi_j(q); copy zero already supplies K. Thus this universal
presentation is exactly (4). Conversely, the maps K_j -> A_n given by
(3) send all field denominators to units and satisfy (6), so they furnish
the inverse presentation map. There are no unlisted tensor relations.

Equivalently, one induction step is
A_n tensor_(J,phi_n o tau,id) K. It adjoins the next b and localizes the
next whole field; it cannot discard the previous prefixes. The field
tensor products are being used as commutative auxiliary rings with
their displayed coefficient embeddings, which is legitimate because
all these embeddings are central in those auxiliary rings. No centrality
of the graded tensor algebra's degree-one generators has been assumed.

## 4. Coherent multiplication and its actual native embedding

For Q in A_m, write Phi_n(Q) for applying phi_n to its K coefficients
and shifting each local Y_j to Y_(n+j). It is defined on denominators:

    Phi_n(phi_j(q))=phi_(n+j)(q).                     (7)

A denominator in a LEFT K coefficient of Q becomes a prefix-n
denominator; this is essential when n>0. For n=0 it stays a K unit.
The coefficient identity follows from (3), or by iterating (6):

    Phi_n o Phi_m=Phi_(n+m).                          (8)

The shift in (8) is understood in each local block. Equations (7)–(8)
define the product

    P star Q = P * Phi_n(Q) in A_(n+m), P in A_n.     (9)

Associativity follows by applying (8) to a third factor; the unit is
1 in A_0. By the universal presentation (5), this is precisely tensor
concatenation, not an independently guessed rational-function product.
Hence direct_sum_(n>=0) A_n with (9) is T_K(M).

Native multiplication of the actual classes defines

    mu:T_K(M) -> gr_I A.                              (10)

It remains to prove this map injective; (5) alone cannot do that.
Use Theory300's ACTUAL independent-shift receivers in dimension 2n+1.
For any tuple lambda_j in F*, these are source-automorphism representations
rho_lambda of A, kill the WHOLE I^(n+1), have all ideal steps of length
at least two, and satisfy

    rho(e)_(2j-2,2j)=lambda_j,
    b_j=b+u^(-1) sum_(k<=j) (-1)^k lambda_k,
    sigma_(2j)|K=phi_j evaluated at these b_1,...,b_j. (11)

For any degree-zero coefficient a in K, choose ANY lift in A. Every
diagonal of its rho image is sigma_i(a): this holds on the actual normal
form ell Psi(t), then additively, and I has zero diagonal. In particular
neither existence of a multiplicative lift K -> A nor an inverse lift
for a general rational coefficient is needed.

In a pure tensor a_0[e]a_1 tensor [e]a_2 tensor ... tensor [e]a_n, there
is exactly one n-step ideal path from 0 to 2n. All coefficient lifts
must use diagonal entries along it. For its rational presentation
f=a_0 product_(j=1)^n phi_j(a_j), its native product consequently has

    rho(mu_n(f))_(0,2n)
      =(product_j lambda_j) f(b_1,...,b_n).           (12)

Linearity proves (12) for all of A_n. Every permitted denominator
phi_j(q) evaluates to sigma_(2j)(q), nonzero because this is an actual
field automorphism applied to an actual nonzero q. Thus (12) is defined
for EVERY tuple in (F*)^n; no generic native specialization is discarded.

If mu_n(f)=0, write f=P/d in (4). Equation (12) and the nonzero
denominators give P(b_1,...,b_n)=0 for every such tuple. The triangular
affine map lambda -> (b_1,...,b_n) has determinant
(-1)^(n(n+1)/2)u^(-n), nonzero. The infinite-field grid (F*)^n is
Zariski dense over Omega, by induction using the univariate root bound.
Consequently P=0 and f=0. The case n=0 is the given field inclusion
K subset H=gr_0 A. This proves (10) is injective in every degree.

The result is an explicit graded subalgebra of the ACTUAL gr_I A,
isomorphic to the tensor algebra on the ACTUAL restricted bimodule M.
It is a restricted tensor-algebra theorem, not a matrix-only assertion.
The proof also permits H-left scalar extension of each A_n as a MODULE:
the same numerator/density argument injects
D_n^(-1) H[Y_1,...,Y_n] into I^n/I^(n+1). It does NOT supply products
with unrestricted middle H coefficients or a tensor algebra over H.

## 5. Exact failure of the old endpoint-only proposal

Theory300's right-K closure of the polynomial degree-n word layer used
only the endpoint denominators phi_n(q). It was explicitly not asserted
product closed. The product

    ([e] b^(-1)) * [e]

in degree two is 1/Y_1 in (4), so it belongs to the new prefix algebra.
It does NOT belong to the old endpoint-only module

    phi_2(E[s,b] minus {0})^(-1) H[Y_1,Y_2].          (13)

Indeed, phi_2(u)=u, phi_2(s)=g-uY_1 and phi_2(b)=Y_2. Setting Y_1=0
in phi_2(q) gives q(g,Y_2), which is nonzero for every nonzero q because
g is transcendental over E. No product of endpoint denominators is
divisible by Y_1. If 1/Y_1=P/d in (13), the polynomial identity d=Y_1 P
contradicts evaluation at Y_1=0. The common H-left injection established
after (12) ensures this rational separator is also a separator between
the ACTUAL native submodules, not merely between proposed descriptions.

The exact correction is therefore to remember all prefixes. Changing
only the endpoint right action or claiming that invertibility implies
an invariant submodule is inverse-stable would not repair this defect.

## 6. Validation and authority

The companion represents rational shadows with an explicit finite prefix
denominator certificate. Prefix zero records left K coefficients; product
shifts it to the middle prefix. It rejects arbitrary rational denominators,
wrong prefixes, parser strings, booleans, floats and undeclared symbols.
The symbolic u in this implementation is an indeterminate; it is NOT a
presentation of the actual E and it does not decide whether arbitrary
symbolic coefficients specialize to nonzero elements of E. The written
actual-field guards remain necessary. No parser or routine is advertised
as a native ideal-membership algorithm.

Eight exact tests check coefficient composition, independent recursive
elimination of the tensor relations through degree six, inverse-bearing
K-balancing, associativity with left and middle denominators, units,
noncentral action, and the missing-prefix hostile. A degree-three
receiver check uses the literal native word

    e b^(-1) e (b-s)^(-1) e s^(-1).

The b and s inverse lifts are legitimate because b is in T and s in L.
For (b-s)^(-1), the code instead uses S((b-s)^(-1))=rho(Psi((b-s)^(-1)))
from the native H=L+T section; it never silently assumes that B-S has a
native inverse lifting that field coefficient. The normalized extreme
entry is exactly

    1 / (Y_1 * (Y_2-S_2) * S_3).

These checks accompany the universal presentation and all-degree rational
separation proofs. They do not prove source automorphism existence, the
one-sided native laws, or whole-ideal annihilation; those necessary inputs
have their inherited written proofs. No Lean/kernel-checked proof of this
tensor-localization theorem is claimed. Independent campaign review and
main-agent adjudication remain distinct from this advisory packet.

Audited test command:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest tests.test_theory301_native -v

## 7. Non-claims and successor frontier

No whole-I/I² presentation, surjectivity onto gr_I A, full native PBW
theorem, whole-algebra faithfulness, or intersection-of-powers theorem
is proved. The tensor algebra is restricted over K in the associated
graded ring. For example, [s,B]=B e in A warns against turning the
commutative degree-zero K into a native filtered field section. Neither
an algebraic splitting nor compatible inverse lifts have been supplied.
No infinite-word completion, analytic coefficient continuity, solid or
condensed realization is inferred. The inherited integral cubical
one-factor staircase obstruction and missing coherent comparison remain
unchanged; this packet does not force an unrelated moving-cycle claim.

The strongest successor is to identify a genuinely new middle coefficient
outside K and its bimodule/tensor relations, or establish a guarded
filtered lift with its actual commutation corrections. Either requires
native input, not arbitrary H-coefficient transport through a symbolic
rational presentation. Prefix-denominator certificates now provide the
exact compositional boundary against which such a proposed extension
can be checked.
