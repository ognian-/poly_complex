# Theory310 successor note — an elliptic refinement of the fixed genus-three source

This optional mechanism was checked after the336-dimensional construction
was frozen. It changes neither that theorem nor the rank4200 residual and
does **not** promote the128 type-only directions.
Authority: advisory successor mechanism, not an additional main-adjudicated
Theory310 cycle theorem or executable atlas binding.

Scale `U=zeta16*X` in `H:V^2=1-U^8` and write Y=V. Then
`Hplus:Y^2=1+X^8`. There are three actual degree-two quotient maps:

    pi+: (v,w)=(X+X^-1,Y/X^2),   E+:w^2=v^4-4v^2+2,
    pi-: (v,w)=(X-X^-1,Y/X^2),   E-:w^2=v^4+4v^2+2,
    rho: (u,w)=(X^2,Y),          Ei:w^2=1+u^4.

Substitution proves the equations. Each generic target determines two X
values, then Y, so each map has degree2. The rational formulas extend
uniquely between the smooth projective curves. The quartics on the right
have distinct roots, so their smooth projective models have genus1.

In the basis `omega1=dX/Y, omega2=X*dX/Y, omega3=X^2*dX/Y`, the pullbacks
of their holomorphic differentials are

    pi+^*(dv/w)=omega3-omega1,
    pi-^*(dv/w)=omega3+omega1,
    rho^*(du/w)=2*omega2.

The coefficient determinant is4. Hence the induced map on Jacobians is
an isogeny `J(H) ~ E+ x E- x Ei`, not a decomposition inferred from CM
type alone. The involutions `(X,Y)->(1/X,Y/X^4)` and
`(X,Y)->(-1/X,Y/X^4)` explain the two different odd differential lines.
The two quartics E+,E- are explicitly isomorphic by `(v,w)->(i*v,w)`.

The actual birational adapter

    xi=2*(w+v^2)-4, eta=2*v*xi

identifies E+ with `eta^2=xi*(xi^2+8xi+8)`. This is the normalized
`j=8000` cubic already used in Theory296's explicit degree-two CM
endomorphism; the adapter, not the j-invariant alone, identifies it.
Consequently the existing rank16 constant H1 receiver may be described
using four copies each of the fixed j1728 and j8000 elliptic H1 factors.
This is the **same** receiver, not sixteen additional dimensions.

An audited-Python SymPy check independently verified both quotient
identities, both differential identities, determinant4, and zero polynomial
remainder for the cubic adapter. These checks establish the displayed
maps; they do not supply a correspondence to every surface character.

The sharp next case remains surface orbit `(1,2,1,4)`. In a Fermat
curve-product surface resolution it asks for the `(1,1,6)` factor alongside
an even elliptic factor. The explicit refinement above suggests comparing
that factor with the old native j8000 quotients, retaining **both actual
deck actions** and nonzero graph coefficients. Until that comparison and
the corresponding cycle-span calculation are supplied, all sixteen
type-only surface characters and their128 native directions remain open.
