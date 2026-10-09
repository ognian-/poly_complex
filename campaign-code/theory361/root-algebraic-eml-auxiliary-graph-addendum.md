# Noncritical auxiliary polynomial graphs supply the closure proof

Independent review identified an insufficient sentence in the frozen initial
EML proof: a minimal polynomial relation can degenerate after a dependent
multivariate substitution. Minimality alone does not repair that argument.
Keep that draft as history. For the actual cubic primitive and operation
signature, the following stronger graph invariant gives the required proof.

Every generated analytic map is represented locally by finitely many
polynomial auxiliary equations P(x,t)=0 with square invertible auxiliary
Jacobian P_t, together with rational output expressions whose denominators
are retained as nonzero guards. All fixed constants are allowed in C.
The primitive cubic inverse has one equation

    a r^3+b r+c-y=0,  P_r=3a r^2+b>0 on its actual real branch.

The polynomial f and subtraction have no auxiliary variables. Rational
arithmetic preserves the graph representation; a division retains its
nonzero denominator, or adds q*d-n=0 with auxiliary derivative d!=0.
Finite composition concatenates the independent inner and outer auxiliary
lists. Its auxiliary Jacobian is block triangular, with the already
nonzero diagonal determinants. Substitution dependence among input
coordinates therefore does not cause a loss of this Jacobian invariant.

Derivatives are rational functions of x,t: implicit differentiation gives
dt/dx=-P_t^(-1)P_x. The inverse matrix is its adjugate divided by det(P_t),
which is a retained nonzero denominator. Differentiating rational outputs
introduces further powers of their already nonzero denominators. The same
finite auxiliary system works; no analytic integral or infinite series
operation is introduced.

For a noncritical inverse chart y=F(x), combine P(x,t)=0 with F(x,t)-y=0,
clearing only the retained nonzero rational denominators. In variables(t,x),
the Jacobian has blocks

    [ P_t  P_x ]
    [ F_t  F_x ].

Its Schur complement is F_x-F_t P_t^(-1)P_x=dF/dx. Thus, up to the
nonzero denominator factors from clearing rational equations, its
determinant is det(P_t)*det(dF/dx). The actual noncritical inverse guard
makes this nonzero. The inverse is again a nonsingular polynomial auxiliary
graph. This covers multi-coordinate inverse charts as well as unary ones.

At every retained point the implicit-function theorem makes the component
of this polynomial graph have dimension equal to the input dimension, with
a projection containing an analytic open neighborhood. That neighborhood
is Zariski dense in the base. The dominant projection has equal source and
target dimensions, hence is generically finite; its function field is a
finite algebraic extension of C(x). All auxiliary coordinates and rational
outputs are therefore algebraic analytic germs. These elementary dimension
and function-field facts are explicit algebraic-geometric premises, not a
Lean-checked theorem or a global properness/algebraization assertion.

For example two successive cubic inverse nodes have auxiliary Jacobian
[[3a r^2+b,0],[-1,3a s^2+b]], with positive determinant. Adding division
q=r/s multiplies the determinant by s and requires s!=0. In the same
language x/x=1 is admitted on x!=0 and preserves this graph invariant.
The nonsingularity guard is meaningful; zero denominators and critical
inverse charts cannot be accepted by a rank-only or determinant-erasing
adapter. This is a useful local compiler/object-law relation, not a map
to a positive metric, normalized state, or global geometric benchmark.

The initial proof's exponential polynomial-dominance argument and logarithm
inverse/monodromy argument now apply to this rigorously preserved algebraic
class. This supplies the stated nonlinear nongenerator family while keeping
unrestricted limits and additional transcendental primitives outside the
primitive signature. It proves no classification of genuine generators.
