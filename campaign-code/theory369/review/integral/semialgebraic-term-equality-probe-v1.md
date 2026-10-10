# A scoped decidable real algebraic term language

This is a new receiver-local probe for
`t367-supplied-smooth-effective-operations-undecidable-equality`, supplied
after the skeletal coverage review. It is not a claim of unrestricted smooth
equality, full EML generation or a registered native argument-DAG adapter.

Declare a finite term-DAG signature on R with variable x, constant c=0,
f(x)=x+x^3, its globally unique real inverse h, and the binary polynomial
macro Mplus(x,y)=f(x)+y. Mplus is distinct from the subtraction M used in
the integral reader's M-law example: Mplus(x,0)=f(x), so it does not satisfy
the source neutral-element M-law. The previous binary primitive
Sminus(x,y)=f(x)-h(y) is also admissible in the present graph construction.
These are declared algebraic primitives/macros, not implicit additions to
every original EML or HSI language.

For each DAG node introduce one real output variable. The graph of f at input
a and output b is b=a+a^3. The graph of h is b+b^3=a. The graph of Mplus
at inputs a,d and output b is b=a+a^3+d. A node Sminus introduces an
auxiliary real v with v+v^3=d and b=a+a^3-v. Constant and variable nodes
are b=0 and b=x. Repeated input edges refer to the SAME variable; distinct
arguments are not silently collapsed into independent formal atoms.

The inverse graph is functional and total over R. Its defining polynomial
t+t^3 has derivative 1+3t^2>0 and limits -infinity,+infinity. Therefore every
input has exactly one real inverse output. Induction over the finite DAG
proves that the conjunction of these polynomial equations has exactly one
compatible tuple of outputs and auxiliaries for each x. Its projection is
the actual term graph, rather than a larger relation created by complex
cubic branches. The number of graph constraints grows linearly in the DAG
size; sharing is retained.

For two terms T,U compile separate graph constraints with the same x and
disjoint internal variables, retaining any explicitly shared inputs. They
are unequal as functions precisely when the following first-order sentence
over the real closed field R is true:

    exists x, z_T, z_U : Graph_T(x,z_T) and Graph_U(x,z_U)
                        and (output_T-output_U)^2>0.

All coefficients are rational. Effective quantifier elimination for real
closed fields is the explicitly imported foundation that makes this a
decision procedure for equality in the declared finite language. No proof of
that foundation or installed general quantifier-elimination solver is supplied
here. The code artifact compiles actual formulas and proves the examples
below with exact algebra; it does not claim arbitrary solver execution.

Two actual equalities illustrate the complete argument:

* T=f(h(x)) and U=x: introduce a+a^3=x for a=h(x). The output of T is
  a+a^3=x, so the inequivalence sentence has no solution.
* T=h(Mplus(x,0)) and U=x: its output b obeys b+b^3=x+x^3. Factoring gives
  (b-x)(1+b^2+bx+x^2)=0. The second factor is
  1+(b+x/2)^2+3x^2/4>0 over R; hence b=x. Complex branches would violate
  this argument and are deliberately excluded.

An actual inequivalence is T=Mplus(x,0), U=x. The difference is x^3;
the existential sentence has the rational witness x=1 with outputs 2 and 1.
The exact receipt retains the node graphs, output references and full
quantified formula for all three comparisons.

This probe supplies an exact decidable sublanguage and preserves the prior
flat-germ obstruction. It does not decide equality for all supplied smooth
operations, supply arbitrary real constants as effective data, include exp,
principal Log, Lambert W or inverse x^x, handle complex branches, or identify
the full original operation kernel with this algebraic graph language. All
those guards and the broad generating-classification parent remain pending.
