# All positive powers form an actual character-indexed integral chain diagram

The independent prospective goal is recorded in root-supplement-expected-goals-v1.json.
This written root proof extends the exact m=1,2,4 and 2-after-2 computations in
surprise-reader-exact-probe-receipt-v2.json. Those bounded computations remain
valid evidence, with their actual finite counts; they do not become all-power
executions. No Smith normal form, Sullivan model, native executor or broader
original-poly/group/choice completion follows.

Use the original grid3 torus three-skeleton X. An oriented cell is (v,A), where
v is in {0,1,2}^4 and A is an increasing axis subset of size at most three. A
sign character chi of the deck lattice 3Z^4 is specified by chi_i in {1,-1}.
The integral twisted chain group has the actual cell basis, and its differential
uses chi_i on a positive i-face wrapping from coordinate 2 to coordinate 0.
The ordinary boundary orientation of the jth active axis is (-1)^j.

For a positive integer m define a literal finite matrix

    F_m^chi : C_*(X;chi^m) -> C_*(X;chi)

by replacing each active axis edge by its m oriented consecutive subdivisions.
For a cell (v,A), its summands are indexed by k_i in {0,...,m-1} on active
axes, with k_i=0 on inactive axes. Set w_i=m v_i+k_i. Reduce w modulo 3 and
multiply the resulting cell by product_i chi_i^floor(w_i/3). All coefficients
are integers, and repeated resulting cells are added with their actual signs.

This matrix is a CHAIN map. One direct proof lifts to the unit cubical grid in
R^4, still retaining only dimensions at most three. Its boundary differential
has no twisted coefficients. The positive subdivision matrix is a chain map:
every interior face appears twice with opposite orientation, leaving precisely
the two subdivided exterior faces on each active axis. A deck translation 3a
of the source translates each output by 3ma. Therefore descent to the target
character chi requires source character chi^m and gives EXACTLY the displayed
floor coefficients. This proves d F_m^chi=F_m^chi d with no coefficient-field
assumption or unmentioned rationalization. It works on the original truncated
complex, since subdivision preserves each cell dimension.

For ALL positive integers m,n the strict identity is

    F_m^chi F_n^(chi^m) = F_(mn)^chi.

On the lifted grid, first subdivide by n with index k in {0,...,n-1}, then by m
with index j in {0,...,m-1}. The final lower coordinate is mn v+m k+j. The map
(k,j)->m k+j is a bijection onto {0,...,mn-1} on each active axis, and is zero
on inactive axes. Both subdivisions preserve increasing axis orientation.
Thus each universal lifted final cell occurs with exactly the same coefficient
as direct mn subdivision. Descent preserves that equality.

For a separate explicit check of the potentially delicate character carry,
write w=n v+k=3q+r with r in {0,1,2}. The first coefficient under chi^m is
chi^(m q); the second target coefficient is chi^floor((m r+j)/3). Their
product is chi to the power

    m floor(w/3)+floor((m(w mod 3)+j)/3)
      = floor((m w+j)/3).

This is exactly the direct mn coefficient. The identity holds componentwise
on every axis, including inactive axes, so arbitrary simultaneous sign
characters are covered. It also proves F_1^chi=id. No injectivity or unit
determinant is needed: cancellation and rank collapse for 3-divisible powers
remain legitimate parts of the diagram.

On COCHAINS the arrows reverse. The pullback F_m maps target chi cochains to
chi^m cochains, followed in a composite by the pullback of F_n with that changed
target character. For odd m the sign character is unchanged; for even m it
becomes trivial. A square of sign-valued cochains has trivial coefficient
character and is not an internal product in a lone sign summand. Thus this
strict typed diagram does not authorize a common-character shortcut, unital
DGCA structure on the sign summand, or the simply connected source theorem.

The new result supplies all positive chain composition laws as a written
receiver-local kernel. The existing finite probe supplies 7290 exact boundary
and 2430 exact composition equations only at its stated powers and axes. Cone,
total-complex and simple-coefficient obstruction calculations, nonunit integral
kernels/cokernels, retained splitting choices and native implementation remain
the question's successor obligations. Broader parent questions remain pending.
