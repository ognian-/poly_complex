# A literal degree4 inseparable extension and all graded mod3 symbols

Fresh source009's primary Steinberg description motivated this actual field
adapter, frozen in `field-proposal-v1.json`. Its algebraically closed constants
and Galois reconstruction hypotheses are NOT copied to our F2 constants.
The proof below uses only the defining multilinearity and Steinberg relations.

Put E=F2(u,v) and F=F2(s,t), with actual inclusion i:s↦u²,t↦v².
The basis1,u,v,uv over F follows from distinct monomial parity classes;
[E:F]=4 and E²=i(F). Neither field is perfect. The square map f:E→F,
u↦s,v↦t, is a field isomorphism between these named distinct abstract fields.
It is NOT inverse to the inclusion: f i is the nonsurjective Frobenius on F,
and i f is the nonsurjective Frobenius on E.

On K_d^M(−)/3, Frobenius sends a symbol to2^d times that symbol by
multilinearity. Define J_d=2^(−d) f_* using the invertible scalar2 modulo3.
Then J_d i_* =i_* J_d =id in the respective named groups. This proves
restriction is an isomorphism in every degree, not just on the chosen symbol.
The degree scalars are compatible with products, so J is a graded-ring inverse.
The defining Steinberg tensors are respected because f is a field map and
(1−a)²=1−a² in characteristic2. Thus the inverse descends through the actual
Milnor quotient; it is not a change of an observed vector's coordinates.

The literal degree2 symbol restricts as

    i_*{s,t}={u²,v²}=4{u,v}={u,v} modulo3.

Choose the iterated t-then-s residue on F, and v-then-u on E, with the
same retained convention as the predecessor. Both final residues of the
displayed mod3 symbol are1. At an individual valuation the extension has
ramification index2; the two successive tame residues give product4.
In degree1, restriction multiplies a uniformizer valuation by2, while the
degree2 iterated flag multiplies by4. The degree-dependent inverse preserves
this grading distinction. It cannot be replaced by one scalar for all grades.

Integral restriction has no such inverse using2^(−d); coefficient inversion
is essential. The characteristic2 coefficient system of the wrap2 local-system
problem is also different from its F3 coefficients: here the field has
characteristic2 but the observer coefficients aremod3. The new F3 sign
local system on Z4 and this Milnor field adapter share an invertible2 and a
finite-index/power mechanism, but have different groups, variance and products.
No canonical map between those receivers, numerical Chow parity, all-cycle
saturation, Galois reconstruction existence, or perfectoid infinite limit
is inferred. Those are explicit next comparison obligations.
