# An actual marked-ruler deformation complex and its nonlinear obstruction

Main mathematical draft; automatic promotions = 0. This develops the actual
Theory299 stop, not a generic chain complex renamed as geometry. Let F be its
three polynomial constraints in (X,Y,s), with fixed real circle parameters.
At a genuine stop p introduce the redundant, geometrically equivalent system

    G=(F1,F2,F3,X F1+Y F2),       S=(-X,-Y,0,1).

The polynomial identity SG=0 is literal. Differentiating at G(p)=0 gives the
cochain complex

    C^0=R^3 --J=dG_p--> C^1=R^4 --S(p)--> C^2=R.

The degrees describe variations, constraints and a supplied relation. They
are not the two-dimensional Euclidean ambient space, number of variables,
elimination degree, or real module dimension. This is not asserted to be a
complete cotangent resolution: unprovided syzygies/higher relations are debt.
The redundant component is useful because it makes a genuine degree-two map
visible without pretending independent equations have a nonzero relation.

## Second-order native filling

For Jv=0 write r(v)=D²G_p(v,v)/2. Differentiating SG=0 twice shows S(p)r=0:
the other terms contain G(p) or Jv. An attempted path p+t v+t²w satisfies
G=0 modulo t³ exactly when Jw=-r. Therefore the invariant obstruction is

    [r(v)] in H^1(C)=ker S(p)/im J.

Changing w alters only an image term; rescaling v by a scales the obstruction
by a². This is a genuine formal second-order native-filler test. Its vanishing
does not prove convergence or all-order integration. A free symbol w which
does not solve the equation is not a permitted correction.

At R=1/2,rho=1,a=1/2,b=-3/2 and p=(1,0,1), the direction v=(0,1,1)
generates H^0. Exact ranks give (dim H^0,dim H^1,dim H^2)=(1,1,0).
The relation supplies no spurious class: projection to the first three
constraints identifies ker S with R³ and identifies the obstruction with the
original three-equation cokernel. The row ell=(3,1,2,0) kills J, while

    ell r(v)=4.

No second-order correction exists. In particular no twice-differentiable
solution path with this nonzero initial velocity exists. This is stronger
than observing the positive quartic energy on the uncorrected straight path.
The older exact elimination already shows the stop is isolated, so no new
claim that finite-jet obstruction decides all singular geometry is made.

The actual nonlinear elimination gives

    g(s)=(s²-1)²/(2s²)=2(s-1)²+O((s-1)³).

Its nonzero quadratic term is the eliminated version of the obstruction.
The constraint Hessian has a zero mode there, yet the nonlinear residual has
not vanished. Linear metric Schur reduction alone cannot supply that term.

## Presentation change and metric transport

Put L=[I;X,Y,0] at p, Q=(L^t L)^-1 L^t and P=LQ. Then QL=I and
P is the orthogonal image projection. The positive definite constraint metric

    W=Q^t Q+(I-P)

satisfies L^t W L=I. Consequently J^t WJ=J0^t J0 for the original Jacobian
J0=dF_p. Keeping unit weights after adding the redundant equation instead
changes the Hessian. This couples the object-per-dimension presentation to
the metric layer: equivalence of zero sets does not canonically identify
their unweighted least-squares energies.

The executable client checks circle positivity, the native stop, tangent
direction and the actual relation; it returns the complex, obstruction and
metric transport. False relations and non-tangent vectors are rejected.
The regular old stop has cohomology (0,0,0), furnishing a native positive
control. Nothing here manufactures a global motion, arbitrary poly metric,
or marked-ruler solution algorithm.
