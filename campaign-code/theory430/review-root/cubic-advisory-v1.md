# Bounded DGR cubic-section supplement

The Hilbert identity is correct. For the source smooth abelian surface with
ample line bundle of type `(1,6)`, Riemann–Roch and higher-cohomology vanishing
give `h0(nL)=6n²` for `n>0`, while `h0(O)=1`. Therefore the section-ring series is
`1+6t(1+t)/(1-t)^3`. Subtracting the saturated coordinate-ring series gives
exactly `3t²+2t³`. The first values are respectively `1,6,24,54,96,150` and
`1,6,21,52,96,150`. This comparison retains the source geometric identification;
the earlier saturation computation by itself did not establish that identification.

I independently verified, from the separately transcribed source polynomials
and a different monomial order, on each of `(h,g)=(1,1)` and `(3,2)`:

- The 56 products of three degree-one sections have rank 52.
- Adjoining `P` raises the rank to 53; adjoining `QP` raises it to 54.
- All 144 products `phi_i * psi_j` have rank 54.

The pole argument is the ordinary section multiplication map
`H0(L) tensor H0(L²) -> H0(L³)`: poles bounded by `D` and `2D` multiply to poles
bounded by `3D`. This uses the previously stated source membership of the
repaired `psi_j`; it does not independently establish that geometric input.
The rank 54 then fills `H0(3L)` under the source dimension calculation.

Keep the grading explicit: the two missing degree-three classes are `phi0*P`
and `phi1*P`, represented on the affine chart by `P` and `QP`. The same affine
function `P` also occurs as a degree-two section. These are graded section
classes, not a claim that the displayed functions have ordinary polynomial
degree three.

Recommend scoped admission and completion of this bounded degree-three deficit
facet. Uniform parameters, source-image comparison, original marking and service
registration remain outside this supplement. No further DGR scope was opened.

Additional estimated effort: 3 minutes of independent review and verification,
0 protected new mechanism implementation. Cumulative reviewer effort is now
43 total / 7 protected estimated minutes. The earlier 30/3 and subsequent 10/4
receipts remain unchanged; only this 3/0 increment is additive.
