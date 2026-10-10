# Independent reconstruction of the finite derivative graph receiver

This fresh skeptical pass froze two existing mathematical packets and then
pinned the root's proposed constructor before choosing the executed controls.
The design was supplied by root. It is not a first-origin discovery and this
packet makes no atlas, grammar, native or source-mirror change.

## Derivatives and their actual polynomial graphs

Put f(t)=t+t^3 and D(t)=1+3t^2. Over R, f is strictly increasing, tends to
the two infinities and has derivative at least one. Thus its inverse h is
globally defined and smooth, with h'(x)=1/D(h(x)). The chain rule proves

    h^(n)(x)=P_n(h(x))/D(h(x))^(2n-1),
    P_1=1,
    P_(n+1)=D P_n'-(2n-1)D'P_n.

Indeed differentiating P_n/D^(2n-1) with respect to t gives numerator
D P_n'-(2n-1)D'P_n over D^(2n); differentiating t=h(x) adds the factor
1/D. The first four numerators are 1, -6t, -6+90t^2 and
360t-2160t^3. All finite numerator polynomials and denominator powers have
effective rational coefficients. Their real graph equations

    t+t^3=a,
    D(t)^(2n-1)y=P_n(t)

are total and functional since D(t)>0. Clearing this particular denominator
introduces no extra real points. This argument does not license arbitrary
denominator clearing where zeros occur.

As an independent check, expand h(f(t)+s)=t+sum_(k>=1) a_k s^k.
Writing delta=sum a_k s^k gives

    f(t+delta)-f(t)=D(t)delta+3t delta^2+delta^3=s.

The coefficient of s^n determines a_n uniquely from the lower coefficients.
The executed controls solve that recurrence using exact rational arithmetic
and compare n! a_n with P_n(t)/D(t)^(2n-1), through n=8 and at seven distinct
rational t. All 56 checks passed. They are finite exact checks supporting the
displayed induction, rather than a proof by sampling or a general QE run.

Adjoining derivative nodes changes the signature: h(0)=0 whereas h'(0)=1.
Consequently the earlier all-closed-terms-zero invariant applies only to its
older, narrower signature. No unrestricted EML generation theorem follows.

## Full shared DAG and dimension

Use a finite acyclic labelled DAG with d independent named real inputs.
Expand macros into polynomial equations, introduce a unique real inverse
auxiliary where needed, and retain actual shared node identities. Repeated
input edges use the same node variable. Every new output has equation with
nonzero own-output derivative: 1 for a polynomial assignment, D(t) for an
inverse, or D(t)^(2n-1) for a derivative assignment. An ordering respecting
dependencies makes the derivative matrix with respect to internal outputs
triangular with nonzero diagonal. It is invertible at every real solution.

Induction establishes exactly one compatible tuple of internal outputs for
every input. The implicit function theorem establishes smoothness. The full
real locus is therefore a smooth real algebraic submanifold whose retained
input projection is a global smooth diffeomorphism to R^d. In fact the map
and inverse are semialgebraic analytic, so this is a Nash diffeomorphism.
Here "isomorphic" must mean that smooth/Nash statement. A polynomial
algebraic isomorphism by input projection is not supplied: already for the
minimal inverse graph, that projection's inverse contains nonpolynomial h.
There is no claim about all complex points, scheme smoothness over C or a
proper CM carrier.

Equality of two output functions is equivalent to absence of a real solution
of their combined graph equations with squared output difference >0. Shared
arguments and declared rational data are retained. Effective RCF quantifier
elimination is an imported mathematical decision theorem. The present checks
execute polynomial compilation and exact identities, not a general QE engine.

At complex input zero the inverse equation already has t=0,i,-i. Its complex
critical points are t=+/- i/sqrt(3). Thus unique total real branch arguments
cannot be transferred to a global holomorphic inverse.

## The actual pinned graph metric

For the full graph immersion Psi(x)=(x,T(x)), retaining all declared internal
and auxiliary coordinates, the Euclidean pullback is

    g=I_d+J_T^T J_T.

For every nonzero real v, v^T g v=|v|^2+|J_T v|^2>0. All eigenvalues are
at least one and det(g)>=1. The input coordinates guarantee rank d even when
the output map is constant. Omitting them defeats that statement: x mapped
only to the constant zero has derivative rank zero, whereas its full graph
(x,0) has rank one.

For the minimal graph (x,h(x)), g=1+D(h(x))^-2, so 1<g<=2 and g(0)=2.
For d>=1 its whole-R^d volume is infinite because sqrt(det(g))>=1. A prior,
finite region or another explicitly integrable weight is therefore a separate
necessary ingredient for a probability normalization. The conclusion excludes
neither finite-volume restricted regions nor integrable weighted measures.

The metric depends on the pinned labelled graph and the chosen ambient
Euclidean coordinates. It is not invariant under output-function equality
or DAG duplication. A single retained h output gives g(0)=2; retaining two
equal h outputs gives g(0)=3. If a derivative macro's inverse auxiliary is
shared with an already present h node, it must be counted once. Expanding it
as a distinct equal coordinate changes the metric. The graph dimension is
unchanged, but the metric, volume density and downstream energy differ.

This creates a genuine retained-choice question: what comparison, quotient,
weight convention or observation should relate different declared graphs?
Neither arbitrary normalization nor a presentation-independent metric has
been constructed. Relevant exact existing parents are
`object-jacobian-metric-gamma-rdic`, `metric-attachment-response`,
`poly-affine-metric-distortion`, `object-variety-law-adapter` and
`retained-splitting-parallel-transfer`. The existing field-energy facet is
`t365-full-field-energy-metric-question`.

## A shared two-input exact reconstruction

Declare inputs x,y and nodes

    a=h(x), b=h(y), c=f(a)+b, d=h(c),
    e=h'(x), z=f(d)+b.

The derivative node e reuses a as its inverse auxiliary; the input edge b
is shared by c and z. At (x,y)=(2,0), the six outputs are
(1,0,2,1,1/4,2). The full graph equations have zero exact residuals and
own-output diagonal (4,1,1,4,4,1), with determinant 64.

The six-row Jacobian is

    ( 1/4,   0   )
    ( 0,     1   )
    ( 1,     1   )
    ( 1/4,   1/4 )
    (-3/32,  0   )
    ( 1,     2   ).

Independently simplifying c=x+h(y) and z=x+2h(y) gives the same rows.
Its actual graph metric is

    g=((3209/1024,49/16),(49/16,113/16)),
    det(g)=208953/16384>1.

All values, constraints and matrices are retained in the executable receipt.
No numerical branch selection is used.

## Optional entropy reconstruction: qualitative convergence only

Let the actual torus action be strongly continuous on the normal predual and
F_R its normalized positive Fejer convolution. Then omega_R=omega composed
with F_R converges to every normal omega in predual norm. For the actual
tensor torus receiver this follows from the approximate-identity property;
in the finite tracial version it is the ordinary L1 approximate-identity
argument. A normal ancillary factor does not alter the torus action.

Let E be the actual Haar conditional expectation. Since E F_R=F_R E=E,
eta=omega composed with E is fixed by F_R and is the same reference for every
omega_R. Importing Araki relative entropy data processing gives

    D(omega_R || eta)<=D(omega || eta).

Importing its norm lower semicontinuity gives

    D(omega || eta)<=liminf_R D(omega_R || eta).

Together they prove D(omega_R || eta) converges to D(omega || eta), including
the extended infinite value. Fejer approximants need not be entropy-monotone
in R, and no such monotonicity is used. For the actual Gamma Q_u, commutation
with F_R and E permits the same argument for the output normal state at each
fixed u. No density upper bound or lower bound is needed for this qualitative
statement. This uses imported DPI, lower semicontinuity and actual predual
approximate-identity continuity, not a new elementary proof of Araki theory.

There is no state-independent effective entropy modulus on all normal states.
Already classically take a Haar set A_n of mass 2^-n and

    rho_n=(1-1/n)I+(2^n/n)1_A_n.

It is a positive normalized density with ||rho_n-I||_1=2(1-2^-n)/n ->0.
Its relative entropy to I tends to log(2), rather than zero: on A_n its
mass is 1/n+O(2^-n), and its log value is n log(2)-log(n)+o(1); the
complement contribution tends to zero. Thus predual norm convergence plus
DPI/LSC can prove the given fixed-state Fejer limit, but does not give a
uniform rate for arbitrary high concentration. The root's upper-density
bound supplies useful quantitative control on a strictly specified class.
No typeIII trace formula, nonnormal approximation, original81 dispatch,
optimal entropy constant or executable certified stopping algorithm follows.

## Adjudication

The proposed derivative graph, dimension and metric claims pass with the
explicit real, finite, shared-DAG and Euclidean ambient guards. The root
proof needs the smooth/Nash interpretation and the presentation-dependent
metric qualification. Those are precision qualifications, not counterexamples
to the pinned graph's mathematical statements. No bridge to the original
poly/native object, Gamma channel, CM cycle or full field-energy receiver has
been established. These are distinct pending parent questions.
