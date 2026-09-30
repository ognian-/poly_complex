# Theory330 — actual cycle correspondences and chamber-aware producers

## A geometric operator, not just two observed pairings

Use the unchanged smooth cubic X and embedded scroll S of
`theory329-scroll-receiver.json`; their actual ideals and the proof of
smoothness/normal self-intersection are necessary inherited inputs. Put
gamma0=h², gamma1=S. Their intersection Gram is G=((3,3),(3,7)).
In CH⁴(X×X)_Q construct the actual rational cycle

Π=(7/12)(h²×h²)−(1/4)(h²×S+S×h²)+(1/4)(S×S).

Every product is an actual closed algebraic cycle: pull the two recorded
ideals to the two projective factors; retain both ambient cubic equations.
With correspondence action from the first factor to the second,
Π_*alpha=Σij (G⁻¹)ij (∫X alpha gammai) gammaj.
The composition of gammai×gammaj and gammak×gammal is
deg(gammaj gammak) gammai×gammal. This follows from refined intersection,
proper pushforward and the degree map on the middle zero-cycle; it does
not require that zero-cycle to equal a chosen point in CH0(X).
Consequently Π∘Π=Π in **rational Chow**, since G⁻¹ G G⁻¹=G⁻¹.
The cycle is self-transpose. Its cohomological image is precisely
V=Qh²+Q[S]; it vanishes on V-perpendicular and other cohomological degrees.

This is a new operation supplied by the geometric compiler: an actual
nonlinear correspondence and a Chow idempotent, not merely an entered
numerical projector. Π_*alpha=alpha tests membership only when the full
class/action is actually supplied. Two pairings alone cannot tell whether
alpha has a nonzero V-perpendicular component. No full exact-fibre Hodge
exhaustion follows, and this is not the standing octic receiver.

## When class equality is rational Chow equality

The cubic X is smooth Fano, hence rationally connected; weak Lefschetz gives
H³(X,Q)=H³(P5,Q)=0. The projective case of Proposition2.2 in the pinned
`2609.36909v1` source therefore makes CH²(X)_Q→H⁴(X,Q) injective.
Its prerequisites use decomposition of the diagonal and the codimension2
Abel–Jacobi/algebraic-representative comparison; the source explicitly
retains the Kahn repair of Murre's gap. This implication is source-scoped,
not re-proved or kernel-checked here. Thus **two supplied algebraic cycles**
with the same full rational class are rationally equivalent. If Z is supplied
and its class is actually known to lie in V, the above coefficients produce
its Chow class. This is uniqueness/comparison, not an existence theorem for
every Hodge class, an integral comparison, or an explicit chain of rational
functions establishing the equivalence. The idempotence proof above does
not use injectivity on CH⁴(X×X).

## Actual F1 sections and multiplicities

On S write e²=−1, ef=1, f²=0, H=e+2f. For D=a e+b f with integer a,b,
there are no sections if a<0 (negative degree on a fibre), or b<0 with a≥0.
For a≥0 the projective-bundle calculation gives

π_*O(D)=⊕j=0…a O_P1(b−j),   R¹π_*O(D)=0.

This follows by twisting the tautological bundle of P(O(2)⊕O(1)); O(e)
is O_P(E)(1)⊗π*O(−2), with the quotient convention. Each summand has the
actual base monomial basis lambda^(b−j−k) mu^k for 0≤k≤b−j, with the
corresponding weighted fibre exponent j. Hence, for nonnegative a,b,

h0(D)=(a+1)(b+1)−a(a+1)/2 if a≤b;
h0(D)=(b+1)(b+2)/2 if a>b.

If a>b, every section vanishes along e to at least the mandatory multiplicity
a−b; multiplication by its canonical section identifies the section space
with that of b e+b f. This can also be proved by repeatedly restricting to
e, whose negative degree forces vanishing, until the nef boundary. The
remaining class has sections not vanishing identically on e, so the stated
fixed multiplicity is exact. Retain this multiplicity in the fold: the same
section count is not the same divisor. H has five sections, reproducing the
pinned weighted scroll embedding. The e directrix and each fibre are native
algebraic curves, not merely lattice coordinates.

For D=4e, h0=1 while Riemann–Roch chi=−5. Thus neither Euler characteristics
nor the nef-chamber polynomial may be silently extended across the wall.
The chamber mechanism is adjacent to `2609.36034v1`; the finite F1 proof
uses explicit bundle pushforward rather than importing its full MMP setup.

## All-degree PDE extension on the unchanged cubic

The homogeneous F has degree3 in six variables. Its only affine gradient
zero is the origin: projective smoothness plus Euler's identity establishes
this in characteristic zero. Thus the six partials form a homogeneous
regular sequence in Q[x0,…,x5]. Set Q0=1, Q−1=0. Inductively seek QK+1 of
degree3(K+1) with (partial_i F)(partial)QK+1=xi QK.

For the finite-dimensional Fischer pairing, failure of solvability would
give a syzygy Σi (partial_i F) hi=0 with nonzero pairing against (xi QK)i.
Koszul exactness writes hi=Σj bij partial_j F with bij=−bji.
But (partial_j F)(partial)(xi QK)=xi xj QK−1+
(partial_i partial_j F)(partial)QK, symmetric in i,j. The skew syzygy
therefore pairs to zero, contradiction. This proves existence for **every K**.
All maps are rational, so solutions can be chosen rationally by elimination.
The first step is emitted and independently differentiated in
`theory330-PDE-first-step.json`; that prefix is a check, not the all-degree proof.
The source's guarded Bernstein–Sato criterion then gives b_(F)(−6/3)=0.
This detects −2 for the actual F. It does not compute the whole b-function,
prove Hodge, or apply the generic-minor theorem to the repeated-variable,
mixed-degree scroll ideal. Authority: written induction and exact first-step
computation, with the D-module implication source-scoped to the pinned
`2609.03976` archive (version label not assumed).

`automatic_promotions=0`. Geometric Chow premises, source theorems, exact
arithmetic and the separate Lean kernel retain their distinct authority.
