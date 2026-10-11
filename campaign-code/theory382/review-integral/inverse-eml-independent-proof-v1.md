# Independent review of the full inverse EML residue argument

The new argument works for the signature consisting of the constant 1, addition,
negation, f(t)=t³+t+1, and the unique real inverse of this particular f. It proves
that no term agrees with xy even at the four pairs (0,0), (1,0), (0,1), (1,1).
It consequently applies to every expression built from S(x,y)=f(x)-f⁻¹(y)
and its distinguished constant, since that language is a sublanguage.

For each b in Z₃, the equation t³+t+1=b has exactly one root in Z₃. Modulo 3,
the left hand side is 2t+1, a permutation, and the derivative is 1 modulo 3.
At every lifting step exactly one of the three lifts solves the equation.
Completeness gives existence and uniqueness in Z₃. Both f and this inverse
reduce to the same affine function t↦2t+1.

The essential point is a simultaneous embedding, not four independently chosen
embeddings. Evaluate the finite term at the four rational pairs. Adjoin every
intermediate real algebraic number to a common field K⊂R, in an order respecting
the expression DAG, and maintain one embedding ι:K→Q₃. Maintain integrality
of the images of the finitely many intermediate values; it is unnecessary and
false to require all of ι(K) to be integral.

The arithmetic and f steps already lie in K and preserve that integrality. At
an inverse step let r be the unique real root of t³+t+1-b, where b∈K has integral
image. Its minimal polynomial over K has degree 1 or 3. A degree-2 factor with
one real root over the real field K would have another distinct real root,
contradicting strict monotonicity of t³+t+1 on R. Separability is automatic in
characteristic zero.

If the degree is 3, the entire cubic is irreducible over K. The unique integral
root of its coefficient image defines an embedding K(r)→Q₃ extending ι. This
extension cannot change any values already embedded, including values coming
from other corners or shared subexpressions. If the degree is 1, r already lies
in K. Its image solves a monic equation with integral coefficients. A negative
valuation would make the cubic term uniquely smallest in valuation, impossible
in a zero sum. Its image is therefore integral and equals the unique integral
root. Thus this step is consistent with the same p-adic inverse operation.

This inductively supplies a single embedding of all intermediate values. Their
residues coincide with evaluation of the same syntax using affine operations
over F₃. Every resulting two-variable function is affine, so its mixed corner
difference is zero. The four prescribed xy values have mixed difference 1.
Because ι fixes rational values, this is a contradiction.

The finite Hensel checks through 3⁷ corroborate the local arithmetic and expose
the branch invariant; they are not a replacement for the embedding proof. The
earlier F₂ proof remains correct as a historical polynomial-subclone result,
but its inability to treat f⁻¹ no longer represents the current obstruction
boundary. Arbitrary constants, inverses of other constructed functions,
additional primitives and other EML generators remain distinct questions.
The proof does not exclude 3xy, or any other expression with zero mixed residue.

The root's further domain and constant conclusions also follow. Every subterm
at integer inputs is an algebraic integer: the inverse step is monic over the
ring of algebraic integers and integrality is transitive. A rational generated
constant must therefore be an integer. For the reciprocal, all term functions
are real analytic globally, by the real analytic inverse-function theorem and
f'(t)>0. If T(t)=1/t on any nonempty open interval, the globally analytic
function tT(t)-1 vanishes on that interval and hence on R; its value at zero is
-1, a contradiction. The same identity theorem extends hypothetical agreement
with xy on an open subset of R² to all of the connected space R², where the
four-corner obstruction applies. These statements retain the exact total
signature and do not infer impossibility for changed partial primitives or
selected discrete-state evaluations.
