# Theory354 independent mathematical reconstruction

This is a fresh skeptical advisory review at baseline
`9ef0e2609e53f266b7eb6433288313f7a7193581`. Root remains the sole promotion
boundary; `automatic_promotions=0`. The full independent producer is
`campaign-code/theory354/independent-review.py`. The final JSON receipt pins
the final mathematical producers, their written proofs and evidence, the
root integration and publication specification, and this reconstruction.
This mathematical review is separate from the later changed-runtime audit.
There is no Lean/kernel claim.

The review uses a separate rational-pair implementation of Q(zeta_3),
bit-mask exterior insertion, its own signed cell incidences, a bivariate
shell-count polynomial, direct sparse conjugation, polynomial quotient
reduction, radial differentiation, and square-free cup multiplication.
It compares native outputs only after computing those reconstructions.
It does not reproduce the owner's 91,854 incidence/character census or
6,804 primitive-cycle/character census. Selected checks support the
universal arguments below, rather than being counted as independent
theorems or training families.

## Actual differential, exterior blocks and finite-spectrum homotopy

For an actual cell (v,I), the upper-minus-lower incidence is

    boundary(v,I)=sum_k (-1)^k ((v+e_i_k,I\i_k)-(v,I\i_k)).

With f(v,I)=zeta^(chi.v) a_I, evaluation on each face gives
delta_j=zeta^(chi_j)-1. The cochain block is wedge multiplication by
delta=sum_j delta_j e_j. This uses the addressed retained incidences,
not a completed-carrier spectrum. Insertion of bit j has sign equal
to (-1) raised to the number of already-present lower bits. Removing
the same bit is its adjoint for the actual unit metric. Thus exterior
insertion epsilon_j and contraction iota_k satisfy

    iota_j epsilon_k+epsilon_k iota_j=Kronecker(j,k) I.

The two off-diagonal contributions cancel in the anticommutator, and
the diagonal contributions sum to sum_j |delta_j|^2=3s, where s is the
number of nonzero character entries. Consequently the full local exterior
matrix identity is d*d+dd*=3s I. In the retained carrier, all these terms
exist in degrees0,1,2. In degree3 only d_2 d_2* exists. After a unitary
axis change sending delta/||delta|| to e_0, its image is
e_0 wedge Lambda^2(C^3), of dimension3. Its orthogonal complement in
Lambda^3(C^4) has dimension1. Therefore P=Delta_3/(3s) is an orthogonal
rank3 projection at every nonzero character. The constant character
contributes (1,4,6,4) harmonic dimensions. Since there are80 nonconstant
characters, the actual retained harmonic dimensions are (1,4,6,84).
The use of exterior degree4 in this local identity does not attach a cell.

The finite character orthogonality sum supplies an invertible Fourier
transform; scaling its unitary normalization by a common scalar does not
change block adjoints. The independent code checks336 actual
incidence/Fourier rows at four selected vertices and six selected characters
covering all weights and conjugate single-axis characters. It checks30
full exterior identities and24 retained projection/homotopy blocks.

The actual inherited positive Gamma law supplies Psi(0)=0 and
Psi(lambda)>0 for lambda>0. Let e_s=exp(-u Psi(3s)). The actual retained
operators are S=H+e_s P and K=(1-e_s)d*/(3s) on positive blocks, with
S=I,K=0 at the constant character. The scalar coefficient on the isolated
zero eigenvalue is assigned g_u(0)=0. This is finite-spectrum Borel calculus,
equivalently polynomial interpolation at the finitely many eigenvalues.
It is not a continuous extension: the inherited small-lambda asymptotic
Psi(lambda)~pi sqrt(3) sqrt(lambda)/4 gives
g_u(lambda)~u pi sqrt(3)/(4 sqrt(lambda)) for u>0. Its right limit is
infinite. Finite dimension makes the assigned operator bounded on all
cochains, without an unbounded-carrier domain conclusion.

The actual differential obeys d Delta=Delta d because d^2=0.
It follows blockwise that dS=Sd and

    dK+Kd=Delta g_u(Delta)=P(1-e_s)=I-S.

Hermitian idempotence of P gives the contraction and semigroup laws.
For closed f and any original integral cycle Z,
(f-Sf)(Z)=(dKf)(Z)=(Kf)(boundary Z)=0. The correction uses complex
coefficients; it does not become an integral cell map, and unit Hilbert
contraction does not imply the inherited infinity-norm benchmark.

## Independent integral top-lattice argument and completion hostile

Consider first one actual three-edge circle over Z, with vertices q0,q1,q2
and edges e0,e1,e2, where boundary e_i=q_(i+1)-q_i cyclically. The integral
changes of basis

    C0: q0, b1=q1-q0, b2=q2-q0,
    C1: t1=e0, t2=e0+e1, c=e0+e1+e2

are unimodular. The differential sends t1 to b1, t2 to b2 and c to zero.
Hence this complex is the direct sum of two elementary contractible
identity complexes and zero-differential generators q0 in degree0 and
c in degree1. Tensoring four such integral decompositions with the
ordinary Koszul orientation gives a contractible direct summand and the
minimal exterior complex on four degree1 generators. A tensor factor
containing an identity complex is contracted by its degree-raising
contraction; the cross terms cancel by the tensor sign. This proves
integrally that the completed four-torus has homology Z^(binom(4,p)),
with coordinate torus representatives and no torsion.

Its only top cycle is the fundamental sum of its81 four-cells. Therefore
the only relation among B_v=boundary_ambient[v,0123] is
sum_v B_v=0. In particular, omitting the inherited root79 leaves an
integral basis of the image of ambient boundary4, of rank80. The exact
sequence

    0 -> image(boundary4) -> kernel(boundary3) -> H3(completed) -> 0

splits using the four actual coordinate three-tori just constructed.
Thus the retained top cycle lattice, whose own C4 is absent, has primitive
basis consisting of80 nonroot B_v and four coordinate tori. Its rank is84.
The entered rows consist of all81 B_v plus those four tori:85 rows with
one relation. This integral argument proves primitivity, rather than
deducing an integral lattice from a complex dimension count.

The independent code checks the actual B0,B79,B80 and all four coordinate
tori, verifying42 selected cycle/character blocks. It also checks the
entered relation directly by summing the independently reconstructed81
eight-term boundaries. Every such cycle is killed by d_2*, hence fixed
by S. Conversely B0 has a nonzero component in the retained missing
harmonic line at each checked nonconstant character. In the completed
carrier, the added d_3*d_3 fills exactly that line and acts there by3s.
Consequently the same actual B0 is damped at positive u after completion.
Its primitive retained coordinate is (boundary,0)=1. The displayed
ambient filler is a comparison witness; it is never adjoined to the
retained source. Completion loses exactly80 original classes and leaves
the four coordinate torus classes. The original integral differential,
quotient and attached degrees are unchanged by this observer construction.

## Positive finite law and the new weighted five-state quotient

The unit incidence degree0 Laplacian is the sum of four three-state
triangle Laplacians. Its heat law is the product of the factors
(1+2 exp(-3t))/3 on a zero displacement coordinate and
(1-exp(-3t))/3 on either nonzero displacement coordinate. These factors
are nonnegative, have total mass1 and are strictly positive when t>0.
Integrating them against the inherited actual mass1 law mu_u proves
the actual vertex law positive and mass preserving. Positive-time
strict positivity follows from mu_u({0})=0. This integral argument is
necessary; an arbitrary real spectral multiplier would not prove
Markov positivity.

For v!=0, q(v)=integral h_t(v)k(t)dt>0. A heat walk on the actual graph
has total exit rate8. Its probability of any jump bounds h_t(v) by
min(1,8t). The inherited estimates integral_0^1 t k<=1/2 and
integral_1^infinity k<=2 give q(v)<=6. Thus the finite carrier has finite
exit rate despite infinite small-jump activity in the diffuse clock.
The identity generator coefficient is negative, and the total rate is
sum_(s>=1) N_s Psi(3s)/81. Signed projector coefficients alone do not
prove positive rates.

For a starting vertex of shell i, introduce x for the target shell and y
for displacement distance. A zero starting coordinate contributes
1+2xy. A nonzero starting coordinate contributes x+y+xy: unchanged
nonzero, target zero, or the other nonzero value. The independent count is

    B(i,j,h)=[x^j y^h](1+2xy)^(4-i)(x+y+xy)^i.

It depends only on i. This proves strong lumpability for every origin,
without independently replaying the owner's6,561 ordered-pair census.
Aggregating the actual kernel gives
Ebar_s(i,j)=sum_h B(i,j,h)K_s(h)/81. The independent code reconstructs
the character sums and this polynomial, compares125 count entries and
checks all25 rational projector products. Each Ebar_s has rank1.
The stationary weights are

    pi=(1,8,24,32,16)/81.

The double count of reversible ordered vertex pairs proves
pi_i Ebar_s(i,j)=pi_j Ebar_s(j,i). Ebar_0 has every row equal to pi.
The embedding Jf(v)=f(weight(v)) is an isometry from ell2(pi) to
ell2(G,uniform), since shell i has N_i points. Counting the actual unit
graph edges gives the quotient Laplacian with diagonal8-i, upper entry
-2(4-i), lower entry-i. The independent projector sum sum_s3s Ebar_s
reconstructs it exactly. The invariant radial subspace gives Delta J=J
Deltabar; polynomial interpolation on the finite spectra therefore gives
S_u J=J Sbar_u for the actual Gamma function as well.

Aggregating the positive full vertex law proves quotient positivity and
mass1, and the off-diagonal quotient jump rates are sums of the positive
q(v). The stationary space has dimension1. Uniform weighting of the five
states is false: L01=-8 differs from L10=-1, whereas pi-weighted detailed
balance holds. Isotropy is an essential guard: after changing the first
axis rate to2, shell-one vertices supported on axes0 and1 have downward
rates2 and1, so that shell partition is no longer strongly lumpable.

## Actual quantum algebra, fixed spaces and quadratic dissipation

The carrier is M81(C) with tau=Tr/81, not an unspecified trace. The
actual sparse translations satisfy U_v e_x=e_(x+v). The vertex-law
formula T_u X=sum_v p_u(v)U_v X U_v* gives the Kraus family
sqrt(p_u(v))U_v. Positivity and mass1 establish complete positivity
on every matrix amplification and unitality; trace invariance gives
preservation of the named normalized trace. Convolution gives the
semigroup law. Symmetry p_u(v)=p_u(-v) gives Hilbert--Schmidt
selfadjointness.

At positive u, every p_u(v) is positive. Expanding the square gives

    ||X||_2^2-Re<X,T_u X>=1/2 sum_v p_u(v)||U_v X U_v*-X||_2^2.

Thus a fixed X commutes with every U_v, and the converse holds.
Simultaneous translation of matrix positions (x,y) has81 orbits,
classified by x-y. A commuting matrix is constant on each orbit;
the81 translation matrices have disjoint orbit supports and form a
basis. The whole fixed algebra is therefore an abelian81-dimensional
algebra. Its intersection with vertex-diagonal matrices is the
one-dimensional scalar algebra. At the isolated parameter u=0,
the channel is the identity and fixes all6,561 dimensions. The
semigroup fixed algebra, even including that parameter, remains81-dimensional.

The conjugation representation restricts to a regular representation on
each displacement orbit. Fourier projections Phi_s consequently have
ranks81N_s and are mutually orthogonal. With L=sum_(s>=1)Psi(3s)Phi_s,
symmetry of the actual rates and trace invariance give

    tau(X*L X)=1/2 sum_(v!=0) q(v)tau(D_v(X)*D_v(X))
             =sum_(s>=1)Psi(3s)||Phi_s X||_2^2,
    D_v(X)=U_v X U_v*-X.

This identity holds for all matrices by the square expansion; no
commutativity or Hermitian-input assumption is needed. A separate
non-Hermitian sparse witness in the independent code has nonzero entries
(0,2)=1+2zeta, (17,61)=2, (60,60)=3/2-zeta. Its exact coefficients
of Psi(3),Psi(6),Psi(9),Psi(12) are respectively

    94/6561, 94/2187, 376/6561, 188/6561.

Direct sparse translation and tau=Tr/81 reproduce both the spectral
and square-sum coefficients independently. Positivity of the full
quadratic form comes from positive integral rates, and the spectral
gap is Psi(3). Differentiating the finite-dimensional selfadjoint
semigroup gives derivative of the squared distance to Phi_0 equal to
-2 times this form, hence the stated exponential Hilbert--Schmidt
decay. These are quadratic statements. They neither supply an entropy
inequality nor justify primitive convergence to a scalar state, which
would contradict the81-dimensional fixed algebra. A normalized diffuse
RDIC cast is also absent.

## Actual geometry, schemes and the full coefficient-scoped cycle ring

The displayed Segre map lands on x0x1+x2^2-x3^2=0. Its inverse matrix
is twice the rank-one outer product (a,b)^T(c,d), so each nonzero-entry
chart recovers the two projective factors and the charts glue.
For power pairs (m,n), graph equations A b^m-B a^m and
C d^n-D c^n, saturated by all four irrelevant ideals, determine unique
projective targets because no source power pair vanishes simultaneously.
The four affine/reciprocal target charts give Z=z^m,W=w^n, with free
Q[Z,W] basis z^i w^j, i<m,j<n. Exponent residues prove independence
and monic division proves spanning. This proves actual finite flatness
and degree mn, rather than treating the degree as a fiber certificate.

At the zero target the actual local fiber is Q[z,w]/(z^m,w^n), with
length mn and one support point; at the unit target it is
Q[z,w]/(z^m-1,w^n-1), with the same length and mn geometric support
points. In characteristic zero its Jacobian mn z^(m-1)w^(n-1) is
invertible, so the unit fiber is etale over Q, with no claim that all
points are rational. Independent monomial reduction checks104 actual
multiplication-operator columns at powers (1,1),(2,5),(5,3), including
nilpotent versus cyclic reduction and a Jacobian inverse.

The fresh review found a metadata error at the identity unit fiber:
Q[z,w]/(z-1,w-1)=Q is local, whereas the first frozen producer said
nonlocal. Root published `theory354_geometry_v2` and an append-only
correction record. The original four frozen artifacts were preserved.
The current local flag is true for every zero fiber and for the unit
fiber exactly when mn=1. For mn>1, the rational (1,1) point splits off
an etale factor and the remaining factor is nonzero, so it is nonlocal.

The embedded L1 and L2 have ideals (x1,x2+x3) and (x1,x2-x3), and
meet at P with local length1. Generic pullback ideals d^n and b^m
have respective lengths n and m. The actual restrictions to the
rulings have respective function-field degrees m and n. These schemes
give flat pullback diag(1,n,m,mn) and proper cycle pushforward
diag(mn,m,n,1) in basis (Q,L1,L2,P).

The full Chow assertion has a separate algebraic premise. The official
[Stacks projective bundle formula, Tag02TX](https://stacks.math.columbia.edu/tag/02TX)
was independently checked: it applies to a finite locally free rank-r
bundle over a scheme locally of finite type over the stated base.
Spec Q, its rank-two trivial bundle, and the rank-two trivial bundle
over P1_Q satisfy these hypotheses. Two applications give integral
Chow groups of ranks1,2,1 on P1_Q x P1_Q. Actual fiber divisors,
their rational equivalences using b/a and d/c, and their transverse
length-one intersection identify the ring as

    CH*(Q)=Z[H1,H2]/(H1^2,H2^2), H1=L2,H2=L1,H1H2=P.

This conclusion includes CH0 over Q; it is not inferred from the
complex product CW. The source check is also retained in root's
`campaign-code/theory354/chow-premise.py`.

The normalized factor form eta has radial density
1/(pi(1+t)^2); its period is1 by the antiderivative -1/(1+t).
The power pullback has density k^2 t^(k-1)/(pi(1+t^k)^2) and period k,
with antiderivative -k/(1+t^k). Positive complex orientations and the
ordered product give unit periods on L1,L2 and Omega. The product
integral CW independently gives torsion-free integral groups of
ranks1,2,1. Therefore the normalized period coordinates describe the
full integral lattice. The smooth forms have types (0,0),(1,1),(2,2);
their full-period spanning implies the corresponding Hodge decomposition.
The filtration acts after complexification. Algebraic codimension-p
de Rham cycle classes use the explicit (2pi i)^p comparison factor;
dividing by it gives the normalized analytic convention. No rational
algebraic differential is identified with eta, and no new integral
subgroup-valued filtration is claimed.

PD sends cL1+dL2 to d x+c y, whereas x evaluates to1 on L1.
For rational class alpha x+beta y, the actual integral numerator is
(D beta)L1+(D alpha)L2 with D the least common denominator.
Division occurs in CH^1(Q) tensor Q. The independent hostile uses
alpha=2/7,beta=-3/5: D=35, numerator -21L1+10L2, class10x-21y.
The original rational class has nonintegral ruling periods and hence
cannot be represented by any integral cycle, regardless of constructor.
Signed cycles are allowed; general effectivity is not asserted.

For C=uQ+cL1+dL2+eP, the actual weighted correction is
d U_m(first)+c U_n(second)+e W_(m,n). The independent code reconstructs
all four one-form coefficients, all four three-form coefficients and
their target two/four-form differences at the exact rational test point.
It differentiates the radial potential directly, verifying
Phi'_k+t Phi''_k=density_k-k density_1. Universally,
W=U_m wedge p_n^*eta2+m eta1 wedge U_n, so the Leibniz rule and
closedness of eta give dW=f^*vol-mn vol. This proves the actual
cycle-class flat-pullback square, including the weights and signs.
These are smooth primitives, without integral singular fillers.

The cohomology pullback and Gysin matrices are diag(1,m,n,mn) and
diag(mn,n,m,1). PD exchanges the middle coordinates, giving both
cycle-class naturality squares with the correct opposite variance.
Square-free multiplication independently verifies the projection
formula, and the normalized period pairing verifies pushforward
adjunction. The diagonal operators preserve each complex Hodge
filtration and their push-pull composites multiply by mn. These do
not assert a globally smooth pointwise pushforward form at a branch.

For native inputs powers8,8 composed with8,8, the exact derived powers
are64,64 and the fiber length is4096. The actual composed graph and
transport remain available, but the derived monomial basis/operators
are explicitly unallocated beyond the dimension64 budget. The review
checks this retained debt; no resource limit is turned into a theorem.

## Advisory conclusion and remaining boundaries

Final root integration and publication specification were reviewed against
these constructions. The specification selects geometry_v2 for all three
geometric components, retains both literal native sorts, and preserves
the zero-extension, fixed-algebra, coefficient, variance, metric and
derived-allocation guards. Its claims agree with the mathematical scope
above. The independently reconstructed mathematical review is PASS.

The independent reconstruction supports the actual retained cochain
clock/homotopy and integral periods, the positive finite vertex law and
weighted radial quotient, the M81 CP channel and exact quadratic form,
and the corrected fixed-Q filtered cycle/scheme comparison. The corrected
identity fiber metadata and finite-spectrum g_u convention are retained
with their history. The new receipts count as one mathematical family.

All original norm/radius bounds, general ruling five-fillers and ambient
seven-fillers, generic cochain/Floer/filtered realization debts, numerical
Gamma and sampling, unbounded diffuse domains, entropy and RDIC closure,
and all15 standing gates remain outside these bounded constructions.
Changed carriers, metrics, laws, traces, fields, orientations, variances
or actual new relative-family/entropy/allocation producers are explicit
reopening conditions. Fresh halo/corpus/policy execution and current
runtime integration are owned by root and their later separate audit.
