# Positive retained sections, marked scales and completed traces

These are candidate mathematical derivations for later root adjudication and
independent review. Exact scripts test their finite instances. All original
receiver and coefficient guards stated below are operative.

For a fixed feasible graded section T, let Z_a be the complete homogeneous
chain tangent from Theory389, H_ab=<Z_a,Z_b> and b_a=<Z_a,T>, where
<U,V>=Tr(Q^-1 U^t G V). Every section is T+sum x_a Z_a. Its energy is
E(T)+2b^t x+x^t Hx. Degree-zero positivity is exactly t+Ax>=0, with rows
indexed by the degree-zero entries. Assume the degree-zero projection p is
column-stochastic and nonnegative. Then pS=I and S0>=0 imply each column of
S0 has sum1, so this is a genuine law section in degree zero. Higher degrees
remain signed chain maps.

The exact KKT certificate is Hx+b=A_I^t lambda, lambda>=0, and all selected
slacks zero, with every other slack nonnegative. For any feasible x+v,

    E(x+v)-E(x)=v^t Hv+2lambda^t A_I v >= 0.

The final inequality uses A_I(x+v)+t_I>=0 and A_I x+t_I=0. Strict positive
H gives uniqueness. Numerical SLSQP only proposes the active face; rational
linear algebra reconstructs x and an exact rational conic dual. Failure to
obtain the certificate is inconclusive. Redundant active rows may be removed
for the primal solve but must remain available for the nonnegative dual.

The actual gasket0 and gasket1 refinements retain all new graph cycles and
their integral nearest-owner projections. Changed positive metrics U^tU give
strictly positive energy penalties for positivity. The gasket1 example has
135 homogeneous tangent directions and75 zero slacks. The actual changed
27→21 cube metric has a positive unconstrained optimum, hence zero penalty.
This distinction is computed rather than inferred from positive definiteness.

## Compression of a metric and its inverse

The source2609.16708v1 proof at232–268 states a non-strict matrix inequality;
its introductory strict wording has equality counterexamples. Let G>0 and
R be a full-column-rank marked embedding, K=R^tR, A=R^tGR and B=R^tG^-1R.
After orthonormalizing R, write G in blocks X,Y,Z. The inverse corner is
(X-Y Z^-1 Y^t)^-1. Since Y Z^-1 Y^t>=0, inversion reverses the order and
the inverse corner is at least X^-1. Returning to the marked basis gives

    F=B-K A^-1 K >=0.

The Schur identity also gives rank F=rank((I-P)GR), P=R K^-1 R^t. Thus F=0
exactly when the marked subspace reduces G. The product K^-1 A K^-1 B has
real spectrum at least1 by positive similarity, without being self-adjoint in
ordinary Euclidean coordinates. No numerical-range bound follows. The new
checker implements this mechanism on the actual gasket refinement embedding;
singular G or rank-deficient R are rejected. An invariant block is an equality
hostile against strictness.

## Actual torus metric: a fixed-image obstruction and a changed-metric repair

Theory348's G is a cochain metric. For the actual C3 translation-coarse image
im R, the unique G-orthogonal projector is R(R^tGR)^-1R^tG. At t=1/5 and
t=-1/6, both its incoming and outgoing cochain defects have rank2, and it
contains negative entries. Hence no other orthogonal projector onto that same
image can repair those two identities while retaining this G.

Let T be the actual order-three translation on degree3 cells. The explicitly
changed metric H=(G+T^tGT+(T²)^tGT²)/3 is positive definite and invariant.
The original translation average E is now H-self-adjoint. Signed boundaries
are translation-equivariant, so both metric adjoints preserve the retained
subcomplex and the Hodge operator commutes with E. Exact addressed matrices
verify both defects and the Hodge commutator vanish. This repairs a changed
metric receiver; it supplies no map from the original Psi generator.

## Scale coordinates through the actual original cube attachments

Use the actual addressed27-cell Work2 coordinate cube and all its signed
faces, and a changed cube using axes1,2,3. On each interval factor take
a=v0+v1, d=v1-v0 and e the oriented edge. Then boundary(e)=d. Tensor products
of a,d,e, with the actual boundary signs, are the local average/detail basis.
The associated vertex transform is Walsh, not the hierarchical Haar lattice.
Define the level of a word as the largest coordinate carrying d or e; a^N
has level0. The boundary preserves level. Every positive-level summand is
contractible over Q, because its highest non-a factor is the pair e→d.
The sole degree-zero homology lies at level0.

This is different from the interval–Cantor complex, whose retained detail has
genuine H0. Moreover the integral symmetric cube subcomplex has H0 generator
a^N mapping to2^N times the primitive original H0 generator. Its inclusion is
therefore not an integral quasi-isomorphism. In degree j, each of binom(N,j)
blocks has Smith entries2^r with multiplicity binom(N-j,r). The total lattice
index is2^(N*3^(N-1)); for N=3 it is2^27 and the H0 image index is8. The actual
historical cube metric is constant on vertices of every fixed direction set,
so these tensor coordinates are orthogonal for that pinned metric. Other
metrics require new adjoint tests. Original full85/95 attachments remain open.

## Completion preserves the nonunit trace, not symmetric normalization

The actual Theory180 completed direct sum is M_p=c0(N,Z_p). Modulo p^r it is
the algebraic direct sum of Z/p^r, since all but finitely many coordinates are
divisible by p^r. Conversely a compatible family of these finite-support
residues gives a sequence tending p-adically to zero. Thus M_p=lim M_p/p^r;
the transition maps are surjective. M_p is torsion-free over Z_p, hence flat,
so this also computes its derived p-completion with no higher inverse-limit
term. This is a proof for this receiver, not a generic tensor/limit exchange.

The continuous maps R(x)=(x0,x0,x1,x1,...) and S(y)_j=y_(2j)+y_(2j+1)
preserve c0 and satisfy SR=2I both before and after completion. The chosen
child U(x)=(x0,0,x1,0,...) satisfies SU=I, but is not child-swap invariant.
A symmetric section of the first augmentation would require2a=1, impossible
over Z2. The complex M_p² --diag(2,5)--> M_p² has H1=0 and H0 equal to
direct-sum F2 at p2, direct-sum F5 at p5, and0 at p3. Completion removes
neither independent nonunit obstruction at its own prime.

There is also an actual geometric coefficient comparison. On
Z[C2] tensor NS(J(C11/F3)), let gamma act through the actual order-five
arithmetic action on NS. Theory389 proved N_gamma B=theta using an actual
divisor. A functional invariant under child swap and gamma satisfies

    f((e0+e1) tensor theta)=10 f(e0 tensor B).

The image is exactly10Z: augmentation tensor the actual rational-point Abel
curve functional is invariant and evaluates to10. After coefficient completion
and continuous coordinate evaluation the image is10Z_p. This is a declared
product of actual receivers; it is not an original cycle/H1 comparison map.

Source2609.30851v1's trace lemma uses Ti=nI and torsion-freeness of H1 to
deduce injectivity. It does not give an integral normalized trace splitting.
Source2609.34312 uses a coefficient field in its normalized finite trace;
source2609.35404 uses completed group-ring transitions in the trace direction.
Those elementary mechanisms apply here with the stated coefficient/topology
guards. Their global Henselian, holonomic and perverse conclusions are not
transferred. Finite quotient checks verify the square and prime guards, while
the preceding argument supplies the infinite conclusion.

## Actual retained recorder cube and transported nonlinear entropy

The integral lane supplies a specified tag machine with15 states and3 symbols
and its literal source376 recorder implementation at radix529. Root executes
three changed inputs00101,101100,010110, obtaining536,500,656 native steps and
outputs101101001,11000111,0110101001. Each update retains its complete tape,
history and control. On the product of three such state spaces, the three
macro operations act on disjoint components, so they commute as full functions.
This proves all six orders agree, with total1692 native steps; a written
disjoint-product argument, not six independent trials, supplies that claim.

The resulting cubical source has vertices indexed by the before/after status
of each component. Its oriented boundary is independently generated by the
usual signed endpoint rule. The explicit signed cellular isomorphism sends
it to the actual addressed27-cell Work2 cube; the matrix equation DF=Fd is
checked. This is a new asynchronous product receiver, not a transition diamond
inside one deterministic recorder, and not a physical ODE realization.

Let the three status bits be x,y,z. On its actual eight configurations declare
the strictly positive density

    f=1+a(-1)^x+b 1_(x=0)(-1)^y+c 1_(x=y=0)(-1)^z,
    (a,b,c)=(2/5,1/3,1/7).

The mean under the uniform reference state is1. Transport by the actual vertex
bijection conjugates every prefix conditional expectation and transports the
degree-zero pointwise cup product. In Walsh coordinates that product is XOR;
the full64 multiplication pairs are checked. The hierarchical Haar and Walsh
indices are128 and4096, with relative index32, so integral equivalence is not
inferred from their common rational operator decomposition.

Writing F(u)=((1+u)log(1+u)+(1-u)log(1-u))/2 gives the exact identity

    Ent(f)=F(a)+(1+a)/2 F(b/(1+a))
                 +(1+a+b)/4 F(c/(1+a+b)).

The three terms are conditional KL increments. The third-detail Hessian at
c=0 is1/[4(1+a+b)]=15/104, so the coarse parameters remain coupled to its
nonlinear response. Interval arithmetic checks this identity on the actual
transported density; the conditional-expectation identity proves it. Higher
cup/A-infinity compatibility, one original recorder, physical state and forcing
maps remain separate obligations. This supplies a concrete map from retained
computation into the original addressed complex without asserting those maps.

The Lean file Theory390PositiveTrace verifies only reusable algebraic kernels:
a trace composite with a nonzero scalar is injective on a torsion-free module;
nonnegative cone dual pairings imply energy minimality; and independent2/5
norm identities imply divisibility by10. Concrete KKT matrices, infinite c0
limits, source analytic hypotheses and geometric cycle realizations are not
formalized by that file.
