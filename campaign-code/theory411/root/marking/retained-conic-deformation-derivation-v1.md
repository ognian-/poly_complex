# The two actual retained conics: a joint local algebraic family

The target0 and target1 ideals are the literal Theory410 outputs over the
same K192 complex place. Their quadrics have all six monomials, including
t·u and u·z. The binary norm shortcut therefore does not apply. Write each
ideal(q,V−B), normalize the t² coefficient of q to1, and reduce B modulo q
so that its t degree is at most1. Exact division gives

    P(t,z)−u⁶−B²=qH.

There are five free quadratic coefficients and seven reduced cubic
coefficients. Reduction modulo q in degree6 has thirteen standard monomials.
For a variation p of P, first-order lifting is exactly

    [H q₁+2B B₁] = [p] in K[t,u,z]/(q), degree6.

The actual13×12 matrix has rank12 for each retained conic. Its one-dimensional
left kernel gives an exact obstruction functional. Evaluating it on the seven
binary monomials tʲz⁶⁻ʲ gives a2×7 matrix for the joint problem; its rank is2.
All computations use exact field arithmetic. No approximate period equality
or unrelated tangent model is substituted.

For the actual a parameter, P_a=tz(t²−z²)(t²−a²z²), at a=2, the coefficients
of ε and ε² are −4tz³(t²−z²) and −tz³(t²−z²). Both first-order obstructions
vanish and both unique solutions(q₁,B₁) are retained. From the first-order
identity recover H₁ by exact polynomial division. The second-order right side
is p₂−B₁²−q₁H₁. Its obstruction also vanishes for both targets. The resulting
(q₂,B₂) satisfy the full containment equation modulo ε³. This tests the
specific original a-family rather than merely counting tangent dimensions.

There is also an all-order local statement on a precisely declared family.
Introduce seven independent P coefficients, five q coefficients and seven B
coefficients for each of the two conics:31 variables. The thirteen remainder
coefficients of P−u⁶−B_i² modulo q_i, for each i, are26 polynomial equations.
They are emitted literally in joint-conic-family-output-v1.json.

The derivative in the24 conic variables has rank24. On its two-dimensional
cokernel the seven P directions give the exact rank2 obstruction matrix above.
Choose its two pivot columns. The augmented26×26 derivative in the conic
variables and these two P coefficients is invertible. Thus the explicitly
defined coefficient scheme is étale over the other five P coefficients at
our retained point. The invertible-Jacobian criterion supplies unique formal
lifts and an actual algebraic étale neighborhood; the proof is not an
inference from the two finite jets alone.

Restrict further to squarefree P and nondegenerate q_i. The surfaces are
smooth double sextics, and the two graph curves project isomorphically to
smooth plane conics. These are flat multiplicity-one algebraic cycle families.
On a sufficiently small simply connected complex neighborhood their integral
classes are locally constant in Gauss–Manin marking and agree with the two
original marked classes at the base point. This gives a local family carrying
the same specified objects, not new classes chosen merely by dimension.

The five parameters are raw coefficients and include coordinate changes;
we make no claim of a five-dimensional moduli family. The standard original
a-family is verified through order2, but its exact all-order inclusion in this
particular branch still needs proof. Global braid/monodromy matrices, field
descent, and the old relative18/special84/integral134 comparison remain open.
These conic normal spaces are not the Ext groups of the separate nonzero
kernel W. The latter's six-stalk/global obstruction problem is untouched.

Source mechanism: the Stacks Project invertible-Jacobian and unique étale
lifting criteria, tags03PA and06NE, as pinned in exact-source-reads-v1.json.
The new mathematical application is the actual26-equation coefficient family
and its exact receiver-local Jacobian computation.
