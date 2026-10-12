# Transport of positive choices, local scales and completed extensions

These are receiver-local candidate proofs for independent review and later root
adjudication. The scripts supply exact finite instances. Original producer
obligations remain open wherever the stated maps do not meet them.

## Positive support and composition on actual gasket refinements

Let p be a nonnegative column-stochastic degree-zero projection and S a
nonnegative right inverse. For i different from j,
0=(pS)_ij=sum_k p_ik S_kj is a sum of nonnegative terms. Consequently,
S_kj>0 forces p_ik=0 for every i different from j. The column sum of p then
forces p_jk=1. Thus the jth section column is supported on pure-owner columns
of p. Conversely this support condition plus column mass1 implies pS=I in
degree zero. It says nothing about signed higher chain degrees: the full
equation dS=Sd must still be imposed. The new Lean kernel proves the necessary
pure-owner statement; it does not verify the actual gasket or optimization.

The actual Theory180 last-owner retractions form C2 -> C1 -> C0 -> point.
Choose the displayed shear metrics U^tU (parameters -2/3 on C2 and C1,4/5 on
C0), retaining all graph cycles and signed boundaries. Six exact constrained
selectors are computed: each single map, both two-step maps, and the full
composite. The homogeneous tangents have dimensions18,135,2,72,5,14. The
pure-owner condition forces12,75,0,30,0,0 zero entries respectively. Every
minimum is certified by exact rational primal feasibility, nonnegative duals
and stationarity, using the complete tangent; the numerical active-face
proposal supplies no authority. Source2609.34751's equality-constrained Schur
remainder is the linear-algebra input, and the independently derived positivity
cone/KKT argument from390 remains a necessary input to this changed problem.

A second exact calculation imposes the forced owner equations before solving.
If x parametrizes the complete homogeneous tangent, write the forced equations
Fx=-t, choose one rational solution x0 and a basis K of ker F, and minimize on
x=x0+Ky. The new Gram matrix is K^tHK and the new linear term is
K^t(Hx0+b). The six reduced tangent dimensions are12,90,2,48,5,14.
Their exact unconstrained reduced optima satisfy every remaining positivity
constraint and reconstruct all six full-cone minima without numerical search.
This remaining-positivity check is essential; a different input can need a
further cone solve after the support reduction.

Write S_a:C0->C1, S_b:C1->C2, S_c:point->C0 for these sections and use
subscripts ba,ac,bac for directly selected composite sections. Then
K_ba=S_b S_a-S_ba and K_ac=S_a S_c-S_ac have ranks5 and1. They are signed
chain maps into the corresponding projection kernels. Each composed section
is still positive in degree zero, but its energy exceeds the directly selected
minimum; all three exact positive rational gaps are recorded. Strict convexity
gives uniqueness on each fixed feasible receiver. The intermediate metrics
are explicitly declared and are not claimed to be quotient metrics of C2.

There is a retained coherence identity, with no chosen correction discarded:

    K_ba S_c + (S_ba S_c-S_bac)
      = S_b K_ac + (S_b S_ac-S_bac).

Both sides equal S_b S_a S_c-S_bac. The four actual integral-addressed rational
matrices satisfy it exactly. This is a composition-defect associator identity;
it neither makes minimization functorial nor claims integral optimizers.

## Shared-face gluing and three distinct integral scale lattices

Take two actual adjacent addressed Work2 n-cubes (1<=n<=3), meeting along their
complete normal face. Their union is the two-edge path times an (n-1)-cube,
with5*3^(n-1) cells. The normal coordinate is one specified actual axis;
wrap-around is permitted by the original three-periodic address convention,
but the third closing edge is not included. All cellular boundaries come
from the original receiver. They give H0=Z and zero higher homology.

On a local interval use a=v0+v1,d=v1-v0,e with boundary(e)=d. Let B denote
the tensor symmetric lattice on the tangential face. Embedding that face at
the left cube's right endpoint uses v1=(a+d)/2, and at the right cube's left
endpoint uses v1=(a-d)/2. Thus the actual intersection of the two local
symmetric lattices is exactly2B, not B. This follows coefficientwise because
an integral combination ua+vd supported at one endpoint has u=plus/minus v
and even endpoint coefficient. Tensoring with the free face lattice preserves
the assertion. Therefore the correct integral sequence is

    0 -> 2B -> L_left direct-sum L_right -> L_left+L_right -> 0,

with opposite signs on the two inclusions. Source2609.25574's local
Mayer-Vietoris argument supplies the warning to retain the entire relation
image; its notation for a single diagonal generator must not replace a
coordinatewise image. Here the sequence is proved directly for these actual
chain lattices, independently of that source's different symmetric product.

Full local averaging fails to descend: averaging the common endpoint on the
left produces (v0+v1)/2, whereas on the right it produces (v1+v2)/2. Their
difference is nonzero in the actual union. Each average can commute with its
own boundary without being compatible with this pushout. Rational coefficients
do not remove this face-compatibility obstruction.

A repair keeps the entire normal path complex and averages only tangential
coordinates. The tangential level is the largest coordinate occupied by d or
e; the all-a tangential word has level0. Boundary preserves this filtration,
and the two actual inclusions preserve every level. A positive-level summand
contracts using its highest e->d factor. Level0 retains the whole normal path,
so its H0 is still one-dimensional. Exact addressed matrices check both
inclusions and every differential commutator, including changed wrapped axes.

Three integral choices remain different. Put
b=5(n-1)3^(n-2) for n>=2, and b=0 for n=1. The sum of the two local symmetric
lattices has index2^(3^(n-1)+b) and H0 image2^n Z. The repaired tangential
lattice has index2^b and H0 image2^(n-1) Z. A new global normal basis
(v0+v1+v2,v1-v0,v2-v1,e0,e1) has determinant3; its product lattice has
index3^(3^(n-1))*2^b and H0 image3*2^(n-1) Z. For n=3 these H0 indices are
8,4,12. Determinants, exact module intersections and rational homology are
checked; the tensor factorization proves the displayed formulas. None is an
integral quasi-isomorphism onto the primitive original H0 when its index>1.
No full85/95 attachment, metric orthogonality or infinite-domain map follows.

## Minimal metric repair, with its norm retained

For the actual order-three translation T on degree3 cochains, T is a permutation
isometry. On real symmetric matrices with Frobenius inner product, conjugation
U(X)=T^t X T is orthogonal and U^3=1. Its Reynolds average R=(1+U+U^2)/3
is an orthogonal projector onto the invariant symmetric subspace: R^2=R and
R*=R. For G positive definite, H=R(G) is positive definite, as an average of
positive congruences. For every invariant positive matrix K,

    ||G-K||_F^2 = ||G-H||_F^2 + ||H-K||_F^2.

Hence H is the unique invariant positive Frobenius-nearest metric. This is
stronger than simply exhibiting an invariant repair. For the actual metric
G=I+t(E01+E10)+t^2 E00, its three translates have disjoint displayed support,
and the exact minimum squared correction is (4t^2+2t^4)/3. At1/7 and-2/9
the values are66/2401 and1328/19683.

Use the same actual marked inclusion R0 given by three times independent
columns of the translation projector, K0=R0^t R0. The source2609.16708
inverse-compression mechanism gives
R0^t G^-1 R0-K0(R0^t G R0)^-1 K0>=0. Its rank is2 for both changed inputs;
the unique original-metric projector has incoming/outgoing cochain defects
of rank2. For H the inclusion is invariant, the compression difference is0,
and its orthogonal projector is the original retained chain projector. Thus
the minimal repair resolves precisely that finite metric/chain conflict by
changing the metric. No original Psi realization or infinite-domain transfer
has been supplied. A weighted norm hostile shows why the declared norm matters:
for diag(1,3) under swapping coordinates, the norm4x11^2+x22^2 selects7/5 I,
not the Reynolds mean2I (errors16/5 and5).

## Integral cup, first symmetry coherence, and the Cantor multiplicative guard

The retained three-recorder product from390 is cellularly identified with the
actual addressed27-cell cube. On one interval define
Delta(v_i)=v_i tensor v_i and Delta(e)=v0 tensor e+e tensor v1. Use the tensor
product diagonal with the Koszul sign for moving right factors past later
left factors. Direct cancellation gives a chain map, and the one-dimensional
diagonal is strictly coassociative; the tensor construction preserves this.
Consequently its dual integral cubical cup is associative. All27 original
signed cell boundaries, diagonals and triple diagonals are checked exactly.

For the graded flip tau, H(e)=e tensor e and H(v_i)=0 satisfy
tau Delta-Delta=dH+Hd. In n factors use the signed telescope with tau Delta
before the changed factor, H at that factor, and Delta after it. The map H
crosses preceding source factors with their degree sign, then the output
factors receive the same Koszul shuffle as above. Terms telescope to the
global difference. The actual27-cell first homotopy is checked, including the
top cell. Strict graded commutativity is false: on the first edge the coordinate
function x has x cup dx=0 and dx cup x=1. This proves one first coherence,
not a full E-infinity structure or the missing Floer/categorical adapter.

There is a sharper obstruction on the original interval-times-Cantor receiver.
At any finite retained level its degree-zero cohomology is the pointwise
algebra Q^(2^N). A genuine averaging step sends a child idempotent x to1/2 on
its parent: E(x^2)=1/2 but E(x)^2=1/4. Thus E fails multiplicativity on
cohomology. The first component of any uncurved A-infinity algebra morphism
must induce a multiplicative map on cohomology, by its arity2 identity. No
higher homotopy can turn this particular averaging map into such a morphism.
This differs from the connected Work2 cube, whose positive scales are acyclic.

The positive operator route survives and is constructed on the same two
cylinders. With masses p,q>0 and p+q=1, the conditional expectation matrix in
indicator coordinates is e=[[p,q],[p,q]], self-adjoint for G=diag(p,q).
For diagonal multiplication M_f,

    e M_f e = (p f0+q f1)e.

The diagonal algebra together with e spans all M2(Q) for rational positive
masses: P_i e P_j is a nonzero p_j multiple of the ij matrix unit. After
complex scalar extension this is the finite basic construction. A quasi-basis
is P0/sqrt(p),P1/sqrt(q): sum u_i E(u_i* f)=f, and its central index element
is diag(1/p,1/q). It is the scalar2 only in the uniform case. Both uniform and
the retained changed3/7,4/7 masses are checked. This supplies a concrete
conditional-expectation/bimodule alternative, retaining the state and coefficient
denominators. It does not identify Hilbert trace with the original algebra
state, nor prove an infinite-factor or original-generator theorem.

Shared recorder noncommutation is supplied independently by the integral lane:
on two complete native return states let A(X,Y)=(TX,Y) and let S swap every
tape/control/head/history component. With both words admissible, SA and AS
have the same domain but different actual endpoints. Therefore their path
difference has nonzero0-boundary, and no2-chain can fill it until a connecting
1-chain is supplied. This is a changed two-recorder action, not a branching
diamond inside one deterministic machine. The full packet is an additional
input to this cup/conditional-expectation result.

## A nonsplit completed extension and an actual geometric trace square

Let M_p=c0(N,Z_p), P_p=M_p[C10], and I_p=ker(epsilon:P_p->M_p), with sigma
cyclically permuting the ten coefficients. The order2 and order5 actions are
sigma^5 and sigma^2; both are retained. There is a continuous exact sequence
0->I_p->P_p->M_p->0, split by the nonequivariant section m->m e0.
An equivariant section must send m to a constant coefficient vector, so its
augmentation would require10a=m. It exists exactly when10 is a unit in Z_p.

The connecting cocycle for m is delta(m)(sigma^k)=m(e_k-e0). Its cocycle
identity is direct. Since P_p is an induced module for the finite group,
its positive group cohomology vanishes; this can also be proved by the finite
cochain contraction. The invariant augmentation image is10M_p. Hence
H1(C10,I_p)=M_p/10M_p, and the displayed extension class has order10 before
completion and the corresponding primary order at p2/p5. With the integral
basis e_j-e0, the exact Smith factors of sigma-1 on I are eight1s and10.
Restrictions to the actual order2/5 subgroups have Smith torsion2/5. At p2
the quotient is direct-sum F2, at p5 direct-sum F5, and at p3 it is0. Fixed
finite coefficient maps preserve c0; its p-completeness and torsion-freeness
were proved in390 and are necessary inputs, not inferred from finite samples.

Source2609.22560's elementary integral group-ring pullback mechanism now applies
to this completed receiver. Over10-torsion-free R, R[C10] identifies with
R[C10]/(Sigma) times_(R/10R) R, where Sigma=sum sigma^j and the second map is
augmentation. For a representative a of the first component and a desired
augmentation b, the unique reconstruction is a+((b-epsilon(a))/10)Sigma.
Changing a by tSigma changes the correction by-t and leaves the result
unchanged. Over c0 coefficients, bounded division by the fixed nonzero scalar
on its image preserves convergence to zero, proving continuity of this
additive module pullback. We do not call c0 a unital group-ring coefficient
ring. The source's unit formula is separately checked over unital Z_p:
v+(u-v)Sigma/10 is integral only with the stated divisibility and is a unit
when u,v are units, with its displayed reciprocal formula.

Finite p-power reduction is a hostile, not a proof of that pullback: over
Z/p^r the map to the naive fibre square has kernel R[10]Sigma. For p2/p5 a
nonzero witness is(p^r/gcd(p^r,10))Sigma. The kernel has order2 or5. Exact
finite checks exhibit it; the torsion-free premise cannot be silently removed.
Source2609.35404's completed trace transitions similarly require the actual
coefficient ring/group law; no semisimple character decomposition is inserted.

There is an actual geometric coefficient map. Use the full marked CM11 NS
lattice N over F3, its order5 arithmetic action gamma, actual divisor B with
sum_(k=0)^4 gamma^k B=Theta, and actual Abel-curve functional c with c(B)=1,
c(Theta)=5. Define

    Phi: Z[C10] -> Z[C2] tensor N,
    Phi(e_k)=e_(k mod2) tensor gamma^k B.

It is equivariant for sigma acting by child swap and gamma. Its composite
with augmentation tensor c is exactly epsilon, and Phi(Sigma) is
(e0+e1) tensor Theta. The complete50x10 integral matrix is checked in the
actual25-component lattice; no numerical replacement is used. The fixed
sublattice of the target has Abel-functional image10Z, computed from its
exact saturated integer kernel. Thus the induced target connecting class
also has order10. The augmentation-extension connecting square preserves
the complete order and its2/5-primary completions. This is a genuine marked
geometric trace square for a declared coefficient receiver, not an isomorphism,
an original CM15 H1 construction, or a proof that either extension splits.

The marked coefficient embedding admits an additional integral splitting. Its
Smith factors are all ten1s, so Phi is primitive and has free cokernel of rank40.
Extend the coefficient-of-identity functional on its regular submodule to an
integral functional lambda on the target. If T is the target action, set the
kth row of R to lambda T^(-k). Then R Phi=I and RT=sigma R, by cyclic
reindexing. This constructs an integral equivariant retraction without division
by10. The actual matrices are recorded; Phi R is an equivariant rank10
idempotent. This is relative injectivity of a primitive embedded regular
lattice, proved here by its explicit coefficient functional.

A retraction obtained this way need not preserve the specified Abel functional.
For this actual receiver the additional integral equations
lambda Phi=e0^t and lambda sum_(k=0)^9 T^k=f, where f=epsilon tensor c,
have a Smith-certified integral solution. The resulting displayed R satisfies
epsilon R=f as well as R Phi=I and RT=sigma R. Thus the marked regular
submodule is an actual equivariant trace-preserving direct summand. This does
not split either augmentation extension: an invariant lift of1 still requires
division by10. It supplies a divisor-lattice coefficient retraction, not an
algebraic correspondence realizing it on H1 or an original CM15 producer.
