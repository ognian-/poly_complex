# Action-correspondence dimension correction

The frozen `local-moment-carrier-proof.md` action graph and isotropic pullback
are correct, but its sentence “parameterdimension6 ... productdimension12”
uses the wrong dimension count. The actual dimensions are

    dim_R T3=3, dim_R U=6, dim_R T*T3=6;
    dim_R(T3 timesU)=9;
    dim_R((T*T3)^- timesU^- timesU)=18.

The graph is an embedded isotropic9-manifold in the symplectic18-manifold,
so it is Lagrangian. The period torus itself remains a Lagrangian3-torus
inside the symplectic6-dimensional chartU. No other formula or guard
changes. This append-only correction retains the prior physical freeze.
