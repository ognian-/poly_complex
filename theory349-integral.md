# Theory349 retained top-period lifting geometry

This primary constructor advances the exact retained Work2 receiver pinned at
`b29f3e8cd3b76cec97c11a823cc0c08033216fc2`. Its chain ranks remain
81,324,486,324, its primitive top homology has rank84, and **its C4 remains
zero**. Theory348's separate completed torus supplies only the already known
names for the80 attachment cycles and four coordinate tori. No new cell,
period rescaling, coefficient correction or completed-receiver norm is
substituted into the retained receiver.

For every real subfield F, the retained top-period lifting volume now satisfies

\[
 \boxed{\frac{10}{81}\ \leq L_3^F(C_{\mathrm{ret}})
                    \ \leq\ \frac{55}{162}}.                 \tag{1}
\]

The old bounds were1/16 and1/2. The lower bound in(1) is the exact distance
of one explicitly constructed class. The upper bound is constructive for
**every** retained top cochain; a simpler alternate construction gives19/54.
The unrestricted sharp value remains open. A separate sharpness result for
the restricted coordinate-circle algorithm does not close that gap.

The code is[apoly/theory349_integral.py](apoly/theory349_integral.py), its eight
independent tests are[tests/test_theory349_integral.py](tests/test_theory349_integral.py),
and its full addressed witnesses are[theory349-integral-evidence.json](theory349-integral-evidence.json).
The proofs below are receiver-local mathematical arguments with exact rational
computational certificates. They are not Lean/kernel-verified theorems.
`automatic_promotions=0`. Dependency file digests are in the evidence.
No new source mirror was read to obtain these results. The dual-graph/radial
proposal and its strict lower improvement originated autonomously in this
constructor; the root asked for a global upper continuation only after that
discovery was reported. The fresh blind packet was frozen before any
conditioned literature work. Neither a root hypothesis nor an imported paper
is retrospectively credited with this particular construction.

## The precise invariant and all primitive periods

Use the actual cell-basis l1 norm and its dual infinity norm. Every retained
three-cochain is a cocycle because no four-cell is attached. Write
\(B_v=\partial_4 e_v\) only as the known **cycle** in the retained receiver,
and write \(T_I\) for its four primitive27-cell coordinate three-tori.
There are81 cycles B_v with their one relation \(\sum_v B_v=0\).
For any omitted root r, the80 remaining B_v together with the four T_I are
the primitive integral top basis proved in Theory348.

The lifting problem is to represent the same class after reducing periods
modulo Z, rather than to round the coefficients of an actual cochain. Thus
g is a lift of f precisely when

\[
 (g-f)(B_v)\in\mathbb Z,\qquad
 (g-f)(T_I)\in\mathbb Z.                                 \tag{2}
\]

The primitive basis and its integral dual imply that(2) is equivalent to
\(g-f=J+\delta h\), with J an actual integral retained cochain and h an
F-valued retained two-cochain. This is not inferred from rational ranks:
the executable construction produces J and h and checks this literal equality
on all324 three-cells. The redundant85 periods (81+4) are all checked,
so omitting the root cannot hide a lost attachment period. The definition is
the same periods-modulo-Z invariant used by the Theory347 degree1/2 proofs
and the Theory348 retained top bounds. It is distinct from the separately
sharp coefficient-rounding error1/2 and the completed degree3 volume1/54.

## An actual signed dual graph and a new sharp class

Readdress a three-cell with missing axis j and origin v as the dual edge
\(v-e_j\to v\). Its signed edge value is
\(F_j(v)=(-1)^j f(v,\{0,1,2,3\}\setminus\{j\})\).
Directly from the inherited oriented incidence,

\[
 f(B_v)=\sum_{j=0}^3(F_j(v+e_j)-F_j(v)).                   \tag{3}
\]

This is the outgoing-minus-incoming divergence of the edge values. The graph
is H(4,3):81 vertices,324 edges, degree8 at each vertex. Its use changes no
cell addresses or differential in the retained complex.

Fix a root o. In Hamming-distance layers around it, the vertex counts and
inward cut-edge counts are

\[
 (N_0,N_1,N_2,N_3,N_4)=(1,8,24,32,16),\qquad
 (E_1,E_2,E_3,E_4)=(8,48,96,64).
\]

Send flow inward along each edge between layers r and r-1, with magnitude

\[
 c_1=10/81,\quad c_2=1/54,\quad c_3=1/162,\quad c_4=1/324,
                                                               \tag{4}
\]

and send zero along edges within a layer. The magnitude c_r is the total
source mass outside the preceding ball, divided by its E_r inward edges.
For each nonroot vertex at distance r, its divergence is

\[
 r c_r-2(4-r)c_{r+1}=1/81
\]

(with the second term absent for r=4). The root divergence is
\(-8c_1=-80/81\). The signed cell cochain f_o therefore satisfies

\[
 f_o(B_v)=1/81-\mathbf1_{v=o},\qquad
 \|f_o\|_\infty=10/81.                                  \tag{5}
\]

Its four torus periods are entered too; they are not silently dropped. At
o=(0,0,0,0), the period on the torus missing axis j is \((-1)^j/3\).
Indeed the plane's inward flow sum is
\(c_1+6c_2+12c_3+8c_4=1/3\). The evidence records all those periods and
four further translated witnesses. Tests independently reconstruct all85
periods for **all81 root translates**.

Every lift g of the class of f_o has attachment periods
\(g(B_v)=1/81+m_v\) with m_v integers. Their sum is zero by the literal
relation among the B_v, so \(\sum m_v=-1\). Some m_v is at most-1, and
the corresponding period is at most-80/81. Since every B_v has l1 norm8,

\[
 \|g\|_\infty\geq\frac{|g(B_v)|}{8}\geq\frac{10}{81}.
\]

Equation(5) attains that bound. This proves the exact lift distance10/81
of this class and the global lower bound in(1). It uses a simultaneous
integer-period obstruction, stronger than the earlier one-cycle half-period
obstruction. Its nonzero completed outgoing coboundary is retained in the
evidence; f_o is not cast as a completed cocycle.

## A simple alternate global upper construction

For each missing axis j, partition its81 dual edges into27 directed
coordinate circles, each containing three actual edges. There are108 circles
altogether. Adding a common value c to one circle's three signed edge values
has zero divergence in(3). Its period contribution on the torus missing j
is exactly (-1)^j c in the increasing-oriented T_I coordinate (and c in
the signed torus coordinate); it contributes to none of the other three
torus periods. This orientation sign does not change integrality of the sum.

On any circle, reduce its three signed values modulo1. Their three circular
gaps sum1, so one gap has length at least1/3. The complementary arc has
length at most2/3. Subtract its midpoint and independently subtract suitable
integers from the three edge values. All three resulting magnitudes are
at most1/3. Do this on all27 circles of axis j, with common shifts c_T.
Their sum need not yet be integral. Add to every circle the common repair

\[
 d_j=\frac{\operatorname{center}(-\sum_T c_T)}{27},
 \qquad |d_j|\leq1/54.
\]

Now the total circle shift is integral, so all four torus periods and all
attachment periods change integrally. Every cell coefficient is at most
\(1/3+1/54=19/54\). `simple_lift` implements this proof with exact arc
centers, all four flux repairs and the full period-difference check. This
alternate proof route is retained because its argument and producer are
simpler than the stronger next bound.

## A stronger exact interval producer

At radius r, for a circle with three signed coefficients a_0,a_1,a_2, its
allowable common shifts form the closed subset

\[
 A_T(r)=\{c\in\mathbb R/\mathbb Z:
       |\operatorname{center}(a_i+c)|\leq r\ (i=0,1,2)\}.
                                                               \tag{6}
\]

Each coefficient excludes an open arc of length1-2r. The union bound gives

\[
 \mu(A_T(r))\geq1-3(1-2r)=6r-2.                         \tag{7}
\]

For r=55/162, the last quantity is1/27. The circle sumset lemma below says
that the sum of27 such closed finite interval unions is the entire circle.
Thus actual shifts c_T in their allowed sets can be chosen with
\(\sum_T c_T=0\pmod1\). No post-hoc repair enlarges the radius. Independent
integer centering of each edge then yields a cochain g of norm at most55/162
which satisfies(2).

`feasible_shifts` constructs the exact rational interval sets in(6).
`minkowski` and `choose_zero_sum` compute their successive circle sumsets and
backtrack an actual shift in every entered circle. The evidence stores the
three actual addresses, input values, complete allowable intervals, selected
shift, three integer corrections and every intermediate sumset. The final
sumset is literally[0,1] for all four axes. All native period differences
are then checked against the original signed receiver. The producer does not
infer correctness from a digest or just from the interval theorem.

To construct the cohomological equivalence in(2), use the chosen omitted-root
integral dual \(\lambda_v,\mu_I\) from Theory348 and the actual integral
period differences n_v,n_I to form

\[
 J=\sum_{v\ne r}n_v\lambda_v+\sum_I n_I\mu_I.
\]

The cochain w=g-f-J annihilates the full primitive top basis. The retained
splitting gives \(w=\delta H_2^*w\). The code sets h=H_2^*w and checks
\(\delta h=w\) on all324 addresses. Only the actually retained H2 is
used; no retained H3 or C4 filler is inserted.

All interval endpoints lie in F when the input does. Addition, integer
centering, division by rational integers, and selection by finite max/min
keep them in F. Consequently the proof supplies lifts over every real
subfield, while the public executable adapter accepts exact rational
coefficients with the inherited256-bit bound **at ingress**. Derived exact
coefficients may have larger numerators and denominators. Address/type checks,
period evaluation, dual contraction and coboundary evaluation use local
arithmetic guards without imposing the ingress bound again. The original
Theory348 dependency is unchanged. No floating optimizer
or approximate primal/dual comparison is used.

## Circle sumset lemma, with its proof authority exposed

For **nonempty** closed finite interval unions A,B in R/Z,

\[
 \mu(A+B)\geq\min(1,\mu(A)+\mu(B)).                      \tag{8}
\]

Here is a proof rather than a source-scoped invocation. If mu(A)=0, choose
a point of A: its translate of B is contained in A+B and has measure mu(B),
which proves(8). The case mu(B)=0 is symmetric. This separately handles
nonempty irrational singleton sets which can miss every prime grid. In the
remaining case both measures are positive. For arbitrarily large primes p,
sample A and B on the grid Z/pZ; both samples are nonempty for sufficiently
large p. Their cardinalities divided
by p converge to their interval lengths. The finite sumsets lie in A+B,
which is itself a closed finite interval union. Cauchy–Davenport gives
\(|A_p+B_p|\geq\min(p,|A_p|+|B_p|-1)\), so division by p and passage to
the limit prove(8).

For completeness, the finite inequality has this algebraic proof. Write
\(|A_p|=a+1, |B_p|=b+1\) and first suppose a+b<=p-1. If their sumset had
size at most a+b, choose a set C of exactly a+b field elements containing
it. The polynomial \(P(X,Y)=\prod_{c\in C}(X+Y-c)\) vanishes on
\(A_p\times B_p\), but its coefficient of \(X^aY^b\) is
\(\binom{a+b}{a}\ne0\) in F_p. The degree-at-most-a+b interpolation
identity says this coefficient equals

\[
 \sum_{x\in A_p,y\in B_p}
 \frac{P(x,y)}{
  \prod_{x'\in A_p\setminus\{x\}}(x-x')
  \prod_{y'\in B_p\setminus\{y\}}(y-y')},
\]

which is zero, a contradiction. This identity follows by separately reducing
P modulo the two monic interpolation polynomials and applying Lagrange
interpolation; total degree ensures the coefficient of X^aY^b is unchanged.
If a+b>=p-1, take subsets whose cardinalities sum p+1 and apply that same
case to obtain a full p-element sumset. This proves the finite inequality.

Iterating(8) over the27 sets in(7) gives measure1. Their sum is closed, so
a nonempty complement would be open and have positive measure. The sum
therefore equals the full circle, including the required zero. This lemma
is a written mathematical proof used by the global theorem; exact finite
interval tests support its implementation but are not represented as a
formal proof of the general lemma.

## The restricted algorithm has a sharp bound of its own

The circle algorithm uses a104-dimensional space: for each axis, its27
parallel circle circulations have26 independent differences. The full
retained coboundary space has rank240. This algorithm therefore uses a
strictly restricted subset of allowable changes.

For axis0, set the three signed values on **each** of its27 circles to
\(i/3+1/162\), i=0,1,2, and set all other axes to zero. At radius1/3,
the circle's allowable centers are exactly
\(-1/162+k/3\pmod1\). The sum of27 centers is
\(-1/6+k/3\pmod1\), which cannot be integral. At radius1/3+epsilon,
each center can deviate by at most epsilon from those three points until
the arcs overlap. The sum needs to move at least1/6, hence
\(27\epsilon\geq1/6\) and epsilon>=1/162. Radius55/162 is attained
and is sharp for integer cell changes plus differences of parallel-circle
circulations. The evidence and tests reject zero-sum centers at both1/3 and
55/162-1/1,000,000. They accept actual centers at55/162.

This restricted sharpness is **not** the unrestricted retained lifting
volume. General plaquette/curl flows can use the other136 dimensions and
may lower this class substantially. The direct radial obstruction10/81
and the global bound55/162 have their own separate proofs above.

## Polynomial tests, choice guards and remaining frontier

The construction was run on rational multiples of the actual Theory348
polynomial witnesses, with all85 periods checked rather than only the four
minimal torus periods:

- Half of the polynomial \(\prod_{i=1,2,3}v_i(v_i-1)/2\) on123-cells
  retains its1/2 period on T123 and zero attachment period phases. Its class
  admits extension to the completed receiver.
- One fifth of v0 on123-cells retains its nonzero attachment-defect phases.
  The literal completed coboundary has81 entries with values1/5 or-2/5.
  Its class still fails the completion-extension condition.

The low-norm representative g may change a literal completed coboundary by
integral periods. This is allowed by the retained periods-modulo-Z problem.
The actual integral correction J is preserved, and g-J=f+delta h has
**exactly** the original completed coboundary because the inherited signed
incidence has delta-squared zero. Evidence records that literal repair, so
neither a zero period phase nor an integral defect is silently called a
completed cocycle.

Arc ordering, interval backtracking and omitted-root duals are retained
choices. The construction is a noncanonical section of the period quotient;
no natural, parallel-compatible or choice-free section is claimed. The
previous dual-number parallel-choice obstruction is unchanged. The native
adapter rejects an entered completed receiver, floats, booleans, illegal
addresses, invalid roots and a purported radial witness whose actual signed
coefficients do not match the supplied root.

The initial exact Python fixture and bare construction did not satisfy the
shared native service transport contract; the policy/root integration probe
identified that failure before publication. Public `fixture()` now supplies
JSON rows `[address,"numerator/denominator"]`; `exact_fixture()` preserves
the internal exact-mathematics fixture. The native decoder admits at most324
distinct addresses and enforces the existing256-bit rational bound at ingress.
Zero coefficients, duplicate addresses, decimals, floats, bools, invalid
roots, completed receivers and mismatched actual radial data are rejected.
`receive_packet()` applies the shared literal envelope and returns
`accepted=true`, the actual JSON input, and an encoded result with its declared
output sort, mode and construction. Generated fractions are serialized
directly; they do not pass through the bounded input decoder again. Evidence
contains actual JSON roundtrip receipts for both modes. These are companion
transport receipts for the same mathematical families, not independent
policy training samples or generic live-service activation receipts.

The eight tests passed with host stdlib Python. They independently
reconstruct signed incidence, all81 radial translations, the actual retained
coboundary primitive, full integral period equivalence, both upper routes,
the restricted sharp hostile, both polynomial witnesses, and the fresh
skeptic's admitted-input arithmetic regression. That regression entered324
independent31-bit prime denominators, all admitted by the unchanged native
guard, and initially failed because the256-bit guard was reapplied to
generated coefficients. The preserved input is
[theory349-integral-admitted-input.json](theory349-integral-admitted-input.json).
After separating ingress from arithmetic, all85 exact period certificates
and the actual324-cell coboundary primitive pass. The evidence stores those
full regression witnesses. All four original skeptic seeds also pass; the
largest derived lift coefficient sizes are486,277,337 and548 bits. The
preserved admitted-input regression also passes through the actual JSON-native
decoder and returns the same exact lift and324-cell primitive. Both native
modes pass shared literal ingress and input/output JSON roundtrips; a256-bit
boundary coefficient is accepted, while a257-bit coefficient is rejected.
Exact rational witness serialization uses local decimal chunking when
derived integers exceed Python's default digit-conversion limit, without
changing that global limit. A5001-digit denominator regression passes.
The Sage wrapper
could not bind-mount under the current sandbox; this constructor requires
neither Sage nor that wrapper, and no dependency was patched to bypass it.

The strongest local successor is the exact covering geometry of the full
84-period zonotope, using coupled non-circle curl flows and exact rational
primal/dual or cut certificates. The(1) gap remains open. Changing the
receiver, adjoining four-cells, rounding coefficients, or replacing primitive
periods by rational ranks would solve a different problem and does not reopen
or close this one.
