# Theory 235: base-cycle EML response folds

Theory 235 asks whether the fold gains from Theory 234 remain useful on a
carrier that simultaneously touches EML, factorization, automata, digit
geometry, and object-per-dimension.  The answer is yes, but the decisive object
is not a digit string by itself.  It is a typed packet

\[
 (b,m;(d_j)_j; q,j,\Log_k;
   \text{tail},\text{phase},\text{carry},\text{multiplicity},\text{chart})
\]

whose integer chain rank, exponent filtration, logarithm sheet, modular phase,
and occurrence multiplicity are kept separate.

## 1. The transient--cyclic theorem

Write a modulus as

\[
 m=m_{\parallel}m_{\perp},
\]

where every prime of (m_{\parallel}) divides (b), while
(gcd(b,m_{\perp})=1).  Then the modular powers (b^j\bmod m) have a
canonical decomposition:

\[
 T=\max_{p\mid m_{\parallel}}
       \left\lceil\frac{v_p(m)}{v_p(b)}\right\rceil,
 \qquad
 r=\operatorname{ord}_{m_{\perp}}(b).
\]

After exponent (T), the (m_{\parallel})-component is zero and the
(m_{\perp})-component is periodic with period (r).  The sequence is purely
cyclic exactly when (gcd(b,m)=1).  Exhaustive independent checks cover all

\[
 2\le b\le12,qquad 2\le m\le80,
\]

giving 869 clients.  A digit expression can consequently be folded into a
finite tail and a phase-multiplicity vector without changing its residue.

This is the correct arithmetic fold.  Forcing a pure cycle when (b) and
(m) share a prime is a type error, not an approximation.

## 2. Value descent versus response descent

An integer exponent makes the branch dependence of a logarithmic EML macro
invisible at value level:

\[
 \exp\!\bigl(j(\Log_0 b+2\pi i k)\bigr)=b^j,
 \qquad j,k\in\mathbf Z.
\]

Differentiating in the exponent direction gives instead

\[
 J_r(k)=b^j(\Log_0b+2\pi i k)^r.
\]

Thus (J_0) descends but (J_r), (r>0), generally does not.  In particular,

\[
 J_1(k)-J_1(\ell)=2\pi i(k-\ell)b^j.
\]

This is a genuine deck-valued response cocycle.  It also clarifies an apparent
tension with older EML calculations: derivatives in the base variable forget
the additive logarithm branch constant, while derivatives in the exponent
direction retain it.  “The derivative sees the branch” is incomplete unless
the tangent direction is typed.

The result strengthens fold in a precise way:

\[
 \boxed{
 \text{a value may descend through a fold while its response lives on the fibre.}
 }
\]

## 3. Digit incidence and higher comparison cells

Little-endian positional evaluation, Horner evaluation, and the analytic EML
macro agree.  Carry normalization is represented by local relations

\[
 c_j+q_j=d_j+bq_{j+1},
\]

so a carry is a coherence arrow rather than a destructive rewrite.  The
address order is essential: linear-order species gives a natural
prefix/digit/suffix derivative, whereas erasing order changes values such as
(12\bmod7) and (21\bmod7).

Comparing four base charts produces a complete graph with apparent
(H_1\)-rank three.  Its four comparison triangles kill that (H_1), and the
comparison tetrahedron kills the remaining (H_2).  Hence graph-level cycles
are presentation artefacts unless the native higher coherences are absent.
This is a small but exact instance of the global relation complex doing more
than an ordinary relation graph.

The decimal-mod-seven append automaton supplies another guard.  Its counting
measure is stationary and every state is reachable, but its directed
transition matrix is not symmetric.  The correct spectral client is a
directed transfer operator.  The path series has radius (1/10) and spectral
radius ten; none of this makes the chain reversible.

## 4. Factorization and primality boundary

The cyclic polynomial observer

\[
 (x+1)^n=x^n+1\pmod{(n,x^2-1)}
\]

is a useful fold but not a primality test.  The composites

\[
 341,quad561,quad645
\]

pass in the checked range.  A real AKS receiver must retain the order,
coprimality, perfect-power, and range guards rather than treating one quotient
identity as decisive.

The literature survey sharpened a second boundary.  Power-map functional
graphs of unit groups naturally have cycles with incoming trees, but the CRT
idempotents used to reconstruct factors live in the full multiplicative
monoid with zero.  For example, (mathbf Z/15mathbf Z) has nontrivial
idempotents (6) and (10), while the unit-group square map has only the
fixed idempotent (1).  Combining the two theorems across that boundary is
invalid.  A reopening would require a power-map theory that retains nonunits;
even then, finding a nontrivial idempotent already exposes a factor by a gcd.

## 5. Independent response carriers

The blind lane supplied a third carrier.  For

\[
 q:\mathbf F_2^3\to\mathbf F_2^2,
 \qquad q(x_1,x_2,x_3)=(x_1+x_3,x_2+x_3),
\]

the fibre Hamming enumerators are

\[
 1+t^3,qquad t+t^2,qquad t+t^2,qquad t+t^2.
\]

A second fold gives (1+t+t^2+t^3) and (2t+2t^2).  Boolean support erases
the coefficient two.

The corpus lane then made the static/dynamic distinction exact.  A lazy walk
with increments (0,e_1,e_2,e_3) is strongly lumpable through (q).  Every
coarse path has two fine lifts, yet both entropy rates are two bits per step:
static multiplicity does not force information-rate loss.  Adding the hidden
kernel increment (111) preserves strong lumpability, but a path with (z)
zero coarse steps has (2\cdot2^z) lifts and the exact entropy-rate loss is

\[
 \frac25\text{ bit per step}.
\]

This requires two response fields: a static fibre enumerator and a pathwise
split--merge growth cocycle.

Together with the (A_1) collision below, these carriers support a guarded
response-complete fold schema.  They do not support one universal coefficient
law: deck jets are complex-additive, weight enumerators lie in
(mathbf N[t]), entropy uses path probabilities, and vanishing response has
monodromy.

## 6. Seven successor receivers

The campaign also resolves or sharply bounds each named Theory 234 successor.

### Bellman--spectral local dual

For

\[
 F(p)=p\log p+(1-p)\log(1-p),
 \qquad F^*(\theta)=\log(1+e^\theta),
\]

and (	heta=log(q/(1-q))),

\[
 F(p)+F^*(\theta)-p\theta
 =D_{\mathrm{KL}}(\operatorname{Ber}(p)\Vert\operatorname{Ber}(q)).
\]

This is the canonical local convex-dual residual suggested at Theory 234.
It does not yet identify that residual with the interior ledgers of the two
all-dimensional Courtade--Kumar proofs.

### First congruence action

The 81-element positive unipotent (U(mathbf F_3)\subset Sp_4(mathbf F_3))
is generated by the two simple-root subgroups.  Its four-regular Cayley graph
is connected, has 324 directed edges and diameter six.  Root coordinates give
an exact lift

\[
 U(\mathbf Z/9)\longrightarrow U(\mathbf F_3)
\]

of order (6561\to81), with every fibre of size 81; all matrices satisfy the
symplectic equation.  This is the first congruence stage, not the entire
pro-(3) parahoric tower or an equivariant sheaf chain map.

### (A_1) collision response

In the family (u^2=t), the deck involution (u\mapsto-u) splits the two
smooth points into invariant and anti-invariant lines.  The anti-invariant
line has monodromy (-1), and

\[
 P\longmapsto
 \left(\frac{P(u)+P(-u)}2,
       \frac{P(u)-P(-u)}{2u}\right)
\]

is the value/vanishing response.  It explains the former Hermite repair and
lifts the local rank profile to

\[
 343\longrightarrow342\longrightarrow343.
\]

It remains local; no rational cycle-class map or global family has been
constructed.

### Convention-fixed plane factorization

For the split-octic difference

\[
 W=\sum_{i=1}^3(u_i^8-v_i^8)=\sum_i\ell_i h_i,
\]

the exterior module with generator degree three and

\[
 \delta=\sum_i(\ell_i\wedge_i+h_i\iota_i)
\]

has degree four and satisfies (delta^2=W).  The even generator degrees are
((0,6,6,6)), the odd degrees are ((3,3,3,9)), and in the chosen window
([0,7]) the degree-nine generator is represented in degree one with shift
([2]) via ((8)=[2]).  This fixes one formerly ambiguous object; it does not
give the global Orlov spanning family.

### Periodic, regulator, and condensed ports

The formal orbit category

\[
 \mathcal C/\langle T^{24}\rangle,
 \qquad
 \operatorname{Hom}(X,Y)=\bigoplus_n
 \operatorname{Hom}_{\mathcal C}(X,T^{24n}Y),
\]

has the previous mod-24 transvection as a numerical shadow.  A native
categorical Kähler receiver must still pass the spherical matrix-monad,
cut, and grading tests.

On the elliptic torus, the path from (P=(0,0)) to (Q=(1/2,0)) has
(partial\gamma=Q-P) and (int_\gamma dx=1/2), giving the order-two
Deligne--Beilinson character at chain level.  The mixed-Hodge regulator from
the target blowup remains missing.

Finally, over a ring (A) with non-zero-divisor (pi),

\[
 K(\pi)=[A\xrightarrow{\pi}A]
\]

has special fibre ([k\xrightarrow0k]), so
(H_1\cong\operatorname{Tor}_1^A(k,k)\cong k).  This is a universal
finite-free algebraic port.  The actual completed almost-solid comparison
square remains a named native input.

## 7. Search, corpus, and assurance

The recursive grammar grew from 407 to 479 rules.  It retained 63 typed
candidates, reconstructed all nine masked routes, and rejected fifteen hostile
erasures.  Manual adjudication covered all 63 search candidates and all 13
corpus candidates; 28 tempting identifications were explicitly rejected.
There were no automatic promotions.

Fresh corpus readers produced source-scoped interfaces and the exact local
pilots above.  Other useful additions include primitive Hermite--Lucas phase
words, a directed path-series spectral receiver, a one-prime firewall for
multiplicative automatic sequences, and an integral-translate/monodromy
separator from Bernstein--Sato theory.

Lean exports 58 theorems covering stable digit gluing, carry identities,
monoid periodicity, deck-jet algebra, (A_1) parity, syndrome multiplicities,
and finite coordinate counts.  An independent implementation reconstructs all
869 modular orbits, the cross-base boundary ranks, the three pseudoprimes, the
syndrome profiles, the full (U(\mathbf Z/9)\) lift, and the exterior Clifford
relations.  Analytic exponentials, source theorems, and global geometric
receivers retain their separate authority.

No standing benchmark is discharged.  Ten of fifteen obligations gain a
sharper local object, native test, or obstruction.  The campaign closes its
finite and formal scope while leaving the ontology open.

> **Freeze evidence, not ontology.**
