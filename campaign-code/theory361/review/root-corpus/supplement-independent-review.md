# Supplement: algebraic cubic primitive and Schwartz source hostile

The supplement's questions were frozen in
`supplement-questions-before-experiments.json` before its six independent
algebraic check families. `supplement-pins-v1.json` pins the original refined
root packet. The auxiliary-graph addendum is separately pinned in
`supplement-pins-v2.json`; the insufficient initial composition sentence
remains immutable history. Neither packet was executed through a root
constructor or checker. `automatic_promotions=0`.

The nonlinear cubic family passes within the explicit finite operation
signature, using the auxiliary-graph addendum to repair the initial proof.
It supplies an operation-stable nongenerator class that includes local
rational division, fixed constants and derivatives. It does not supply a
classification of generators or an invariant for the whole atlas when
independent transcendental primitives are available.

For `a,b>0`, `f(x)=a x^3+b x+c` is strictly increasing with derivative at
least `b`, and has limits of both signs at the real endpoints. Thus it is a
global real analytic bijection. Its inverse `r` satisfies
`a r^3+b r+c-y=0` and has nonzero derivative denominator
`3a r^2+b`. This is an actual selected real branch, not an arbitrary root
label. For `S(x,y)=f(x)-r(y)`, the argument inverses are explicitly
`x=r(z+r(y))` and `y=f(f(x)-z)`. They are globally real analytic and
algebraic. The subtraction identities hold independently of the choice of
`a,b,c`; the family is genuinely nonlinear because `a>0`.

The right invariant for generated terms is a *nonsingular auxiliary polynomial
graph*. Write its equations as `P(x,t)=0` with a square auxiliary Jacobian
`P_t` invertible at the retained point, and outputs rational in `x,t` with
every denominator nonzero there. Polynomial primitives have no auxiliaries;
the inverse primitive has its displayed cubic equation. Division can be
represented by `d q-n=0` with auxiliary derivative `d!=0`.

Composition concatenates the two auxiliary lists. Its Jacobian is block
triangular, up to nonzero factors introduced by clearing the retained
denominators. It stays invertible even when inner coordinates are dependent
or constant. This is stronger than substituting into an arbitrary selected
polynomial relation. For instance the deliberately bad relation
`h*(z^2-1-x)=0` becomes the zero polynomial after `h=0`; the actual regular
graph `z^2-1-x=0` near `(x,z)=(0,1)` retains derivative two. This hostile
does not establish a counterexample to Nash closure; it establishes why a
vanished chosen relation is not a certificate of algebraicity.

Implicit differentiation gives `dt/dx=-P_t^-1 P_x`. The inverse matrix is
the adjugate divided by the retained nonzero determinant, so derivatives
are rational outputs from the same graph. Iterating differentiation keeps
only powers of these nonzero denominators. For a local inverse of an
already generated `n`-coordinate map `y=F(x)`, use the augmented equations
`P(x,t)=0` and `F(x,t)-y=0`. In unknowns `(t,x)`, its Schur complement is
the actual total derivative `dF/dx=F_x-F_t P_t^-1 P_x`. Thus its Jacobian
is nonzero precisely under the existing graph guards and the noncritical
local inverse guard, again allowing for nonzero denominator factors.
The inverse also has a nonsingular auxiliary polynomial graph.

At the retained complexified point this graph is smooth and has input
dimension. Its projection includes a local analytic open set, hence is
dominant on the selected algebraic component; equal dimensions make the
projection generically finite. Its finitely generated function-field
extension is algebraic and finite, so each auxiliary coordinate and output
is an algebraic analytic germ. These dimension, dominance and function-field
facts are declared standard algebraic-geometric premises, not computational
outputs or Lean theorems. This argument repairs the actual finite cubic
operation language without requiring a general theorem that every possible
externally supplied algebraic analytic chart has a certified graph.

The precise signature is finite rational arithmetic with fixed constants,
finite composition, derivatives, and noncritical inverses of generated maps.
An externally supplied algebraic chart can be included when it has its own
admitted nonsingular auxiliary graph. Fixed constants, including arbitrary
complex numbers, do not introduce a variable transcendental function;
`x/x=1` on `x!=0` is compatible with the class. Critical inverse charts,
zero denominators, unverified branch changes, unrestricted limits, analytic
integrals and separately supplied exp/log functions remain outside this
construction. The native pilot checks coefficients and finite jets; it
does **not** parse and certify arbitrary user expression trees or all atlas
grammar operations. Preserve that operational distinction in publication.

If the exponential germ were algebraic, clearing denominators would yield
a nonzero entire expression `sum_k p_k(x) exp(kx)` that vanishes on an open
chart. Analytic continuation makes it vanish identically. Dividing by the
highest exponential along the positive real axis makes every lower term
tend to zero. The remaining nonzero complex-coefficient polynomial cannot
tend to zero, a contradiction. A logarithm branch has nonzero derivative;
if it were in this algebraic local inverse class, its local inverse would
make an exponential germ algebraic. These proofs apply to the actual local
charts, not just asymptotic values sampled by a search.

Independent Lagrange-inversion coefficients are
`(-1)^k binom(3k,k)/(2k+1) * a^k/b^(3k+1)` at degree `2k+1`, in variable
`t=y-c`. They independently cancel the cubic composition through degree 11.
For `a=b=1`, the coefficients are
`t-t^3+3t^5-12t^7+55t^9-273t^11`. The root's frozen coefficients through
degree seven agree. Independent differentiation yields
`r'=1/D`, `r''=-6ar/D^3`, `r'''=(90a^2r^2-6ab)/D^5`, where
`D=3ar^2+b`; this checks the rational derivative mechanism. Exact composed
graph determinants and a noncritical inverse with dependent input chart
also pass. Finite coefficients establish a computational receipt, not a
global inverse theorem; the monotonicity and implicit-function argument
supplies the latter.

The Schwartz hostile is correct on the exact printed source domain. The
test `exp(-1/x^2-x^2)` for positive `x`, zero otherwise, is smooth and flat
at zero, with every weighted derivative rapidly decaying at infinity. For
`d=n=alpha=s=1`, both the printed differential terms vanish at zero, whereas
the integral operator is strictly negative. The root's lower integral bound
`exp(-7)` on the unit interval `[1,2]` is valid, as is its outward rational
negative interval. This is a source-scoped refutation of the printed
pointwise equality on Schwartz tests, not just a warning about an unjustified
Taylor exchange. It supplies no missing full Stein-chart inverse and leaves
the original Gamma law and separate expectation identities intact.

Recommendation: root may adjudicate the cubic nongenerator family with the
auxiliary graph proof and exact finite signature guard. Publish the original
insufficient argument and its repair append-only. The zero-fixing sinh class
remains a narrower separate control, while the source pointwise equality
must remain quarantined. All broader EML, object-law, law-chart, source
transport and benchmark commitments remain pending outside this review.
