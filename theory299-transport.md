# Constructive cell metrics, addressed inversion and compatible gauge families

## From a marked-ruler stop to a nondegenerate triangle

Use a valid oriented stop with radius R>0 and midpoint coordinate s. Identify
the two marked points isometrically with (0,0),(1,0). The tangent-circle
center then has coordinates (p,±R), p=1/2−s. After choosing the side, this
is a literal Euclidean triangle. Its Gram at the left vertex is
[[p²+R²,p],[p,1]], determinant R². Ambient dimension2, degree of the stop
polynomial6, number of pose variables and chain degree are different data.
Circular constraint arcs are not silently declared straight polyhedral faces.

Take linear nodal interpolation f on triangle (p,h),(0,0),(1,0), h>0.
Solving for its constant gradient and multiplying by area h/2 proves

 integral |grad f|² = h/2 (f_right−f_left)²
   +1/(2h)[f_apex−(1−p)f_left−p f_right]².             (1)

This defines a specified finite-element metric/energy adapter, not a unique
metric selected by incidence alone. Its matrix is positive semidefinite with
kernel exactly constants. It can be used as the degree0 stiffness of a
declared finite-element complex; it is not automatically the prior unit-Gram
cellular Hodge operator.

## A genuinely geometric fold separator

Glue a second triangle (q,−k),(0,0),(1,0), k>0, along the SAME addressed unit
edge. The two native cells have compatible edge metric. Energies add. Minimize
over the two apex values; the interface energy is exactly

                   (h+k)/2 (f_right−f_left)².          (2)

The proof is completing the two squares in (1). Thus independent staged
elimination equals joint elimination. The discarded information is explicit:
the two vertical coefficients1/(2h),1/(2k) and the interpolation vectors
(1−p,p),(1−q,q). Retaining them reconstructs the entire energy.

In particular every admissible root of the half-radius stop construction,
using the tangent center as apex, has the SAME static base response, although
its addressed squared side lengths p²+1/4 and (1−p)²+1/4 can differ. This is
a new native geometric instance of the existing Schur residual calculus,
not a claim that its general composition identity was previously absent.

For a single triangle, the full addressed energy K reconstructs
h=1/(2K00), p=−K02/K00. Its frequency response
zI−D−B^t(z−A)^−1B retains more than static Schur response: A=1/(2h),
B=−(1−p,p)/(2h). The coefficient of1/z determines B^tB, and B(1,1)^t=−A
fixes its sign, so the full rational response determines p,h. This statement
assumes the known one-apex, unit-base model and boundary addresses, not
arbitrary interior reconstruction. Two apices of equal height share a pole;
their summed residue is a different inverse problem.

On the inherited two-triangle cellular model the high-frequency constant
term of the addressed response is −D. Its first two diagonals are
−(2+w1),−(2+w2), so it recovers both positive face weights. This pays the
specified fixed-incidence inverse question, not unknown native incidence.

## A sharp full-gauge boundary

Let T(a)=(c_i a) on M_n(C) with sum c_i* c_i=1. Its orthogonal image
projection has blocks P_ij=c_i c_j*. Simultaneous conjugation by all U(n)
preserves the image iff it commutes with P. On each block this says left
multiplication by c_i c_j* commutes with every conjugation, equivalently

                       c_i c_j* is scalar for all i,j. (3)

The equivalence uses invariance under the inverse action too, hence the image
is reducing. If (3) holds, choose a nonzero c_k. Then c_k c_k*=alpha I,
alpha>0, hence c_k is invertible and every c_i is a scalar multiple of c_k.
Normalization gives c_i=lambda_i u for one unitary u, sum|lambda_i|²=1.
Conversely that form gives (3). This classifies full-gauge IMAGE invariance.
The given T is equivariant for the ORIGINAL conjugation action only when
every c_i is scalar. A common noncentral u instead transports the source
action to a↦u* g u a g*, whose moment is u aa* u*−a*a. It is not the old
conjugation receiver in disguise. Thus image invariance alone does not prove
the original full-gauge Kähler presentation equivalence.

## Families and stabilizer jumps

For c1=cos(theta)X, c2=sin(theta)Z (Pauli matrices), both mass sums are I.
On0<theta<pi/2 the complex commutant is scalar (dimension1); at the two
endpoints it has dimension2. Isometric incidence varies smoothly while the
relative gauge stabilizer changes. A single constant-rank commutant bundle
over the closed interval is impossible. Full-gauge image invariance fails
in the interior since c1 c2* is nonscalar; it holds at endpoints, but T need
not intertwine the original action there. These are distinct tests.

More generally for a differentiable isometric frame T_t, put P=T T* and
A=T* dot(T), B=(1−P)dot(T). A is skew-adjoint, dot(T)=T A+B and
dot(P)=B T*+T B*. The skew-adjoint K=[dot(P),P] satisfies dot(P)=[K,P].
In finite dimension its unitary evolution transports P; it does not force
the coefficient commutant to have constant dimension. For separately
transported differentials d_t=U_(q−1)d_0 U_q*, chain square and homology
are preserved. Keeping d fixed instead requires [d,P] compatibility; a
moving projection alone pays no chain or kernel-acyclicity debt.

All formulas above have direct algebraic proofs; rational examples are checked
by apoly/theory299_transport.py. No arbitrary group/tube trace, Ricci law,
fractional point-set dimension, or global categorical conjecture is inferred.
automatic_promotions=0.
