# Constructing a missing coinput from a mathematical specification

Theory264 could locate a stored statistic with matching carrier and ordered
support, or retain ambiguity. It could not manufacture a meaningful statistic
without a requested property. Here that property is supplied explicitly:
preserve all information in a finite positive exponential family along the
parameter map θ=Lη.

Given positive masses m_x and feature vectors T_x, define

    x~y  iff  LᵀT_x=LᵀT_y.

The equivalence-class map is an actual finite statistic produced from exact
rational data. Its conditional probabilities are m_x divided by their fibre
sum, independent of η, because the exponential factor is constant on each
class. It is therefore sufficient on the entire tangent-parameter family,
not only at one parameter value.

It is coarsest among deterministic sufficient statistics, up to renaming:
if a statistic identifies x,y, the conditional likelihood ratio is

    (m_x/m_y) exp(ηᵀLᵀ(T_x−T_y)).

Constancy for every η in an open parameter set forces Lᵀ(T_x−T_y)=0.
Conversely that equality supplies constancy. The exact conditional-Fisher
loss from Theory264 gives the same test: strict positivity makes LᵀRL zero
exactly when each within-fibre projected difference is zero.

This is a genuine missing-input producer with a minimality theorem. It is
not a solver for arbitrary coinputs, an unsupplied parameter choice, or an
automatic mathematical interpretation of a source-search card. A rank-deficient
L is legitimate and may permit a coarser statistic; the original ambient
Fisher information need not be preserved. Reference masses and conditional
laws remain necessary for reconstruction.

The native search expression composes the producer and the restricted-fold
checker, retaining both nodes and their arguments. A wrong support order,
nonpositive mass, inexact coefficient, or foreign parameter chart is rejected.
An explicitly proposed coarser statistic may return nonzero information loss;
this is a useful partial result, not an ill-typed request.

## A second missing-input producer: complete linear detectors

For an actual rational matrix N and vector v, row reduction of Nᵀ produces
a basis of its kernel, hence every linear functional annihilating Im N.
Stack these rows to form P. Exact rank-nullity gives Ker P=Im N, so Pv≠0
if and only if [v]≠0 in Coker N. For a surjective matrix the zero-row
detector represents the zero-dimensional quotient. The chosen basis is not
canonical under basis change, but the detected property is.

This supplies a principled feedback step when one supplied detector returns
zero inconclusively: ask for the complete annihilator, then recheck it. The
native expression retains both construction and verification. It is generic
rational linear algebra, not a producer of a monodromy realization, a mixed
Hodge structure or a regulator origin. Those geometric hypotheses remain
separate from a correct matrix computation.
