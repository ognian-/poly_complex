# Actual integral-period charts and their Hamiltonian moment graphs

Use the literal smooth affine variety
V={xyz w product_v P_v(x) !=0, w=1-x-y-z} in A3_C, with the previously
supplied distinct binary-polynomial lifts and their actual complex roots.
This argument uses the new integral-period construction as a mathematical
input, rather than inferring geometry from an atlas node. The prospective
question, fresh primary-source conventions and independent goals precede it.

Choose a marked root a of P_v. Since a is nonzero and different from1 and
all other roots, there is a positive rho such that
U_a={0<|x-a|<rho, 0<|y|<rho, 0<|z|<rho}
lies in V: x avoids all other deleted values, and w=1-x-y-z remains close
to the nonzero value1-a. Retain rho, the root embedding and positive angular
orientations. In coordinates z_1=x-a,z_2=y,z_3=z, the constant form
omega_a=(i/2)sum_j dz_j wedge dbar(z_j) is a genuine Kahler form on this
actual chart (and the restriction of a constant positive form on A3).
Coordinate rotations preserve U_a, defining a Hamiltonian action of T3.
Its moment coordinates are mu_j=|z_j|^2/2. With the source convention
v#=d/dt exp(-tv).y, i_(v#)omega_a=d<mu,v>. In polar coordinates
omega_a=sum_j dmu_j wedge dtheta_j, which verifies this sign directly.

On T3 times R3 let Omega=d(sum_j eta_j dphi_j). The actual moment graph is

    L_a={(phi,mu(z),z,exp(i phi)z):phi in T3,z in U_a}

in the symplectic product with form -Omega -omega_a +omega_a. Its domain
dimension is9 and the product dimension is18. Pulling back the last two
forms gives sum_j dmu_j wedge dphi_j, which cancels the first form exactly.
The graph embedding is injective with an injective differential because its
first and third coordinates recover the parameter pair. Thus it is an actual
Lagrangian embedding. This is geometric construction, not a Floer theorem.

Composition of two such action graphs is also literal. For intermediate
point z'=exp(i phi)z, the moment remains mu(z')=mu(z). On the composable
cotangent groupoid slice the covectors are shared: eta'=eta=mu(z), and
the composed parameter is psi+phi. Hence the composition is again the
action graph. Covectors are not added. This verifies the action/unit/
composition data on the supplied chart, without an unspecified category.

For fixed positive radii smaller than rho, the product torus is Lagrangian.
On that actual compact torus the positively normalized Betti period of
dlog P_v(x) wedge dlog y wedge dlog z is1: P_v has one simple enclosed
zero, and each of y,z winds once aroundzero. All other P_u periods vanish.
The period of dlog x iszero because the disk arounda excludeszero. The
algebraic log form is Q-defined before complex normalization; division by
(2pi i)^3 belongs only to the complex Betti/deRham comparison.

For the coordinate y,z,w torus near(0,0,0), use x=1-y-z-w. The nonzero
deleted values and their distance from1 permit another punctured polydisk
U_123. Its product angular torus has xi123 period1 and all beta_v periods0.
The same argument supplies an actual local Hamiltonian action and moment
graph with the retained form omega_123=(i/2)(dy wedge dbar y+dz wedge dbar z+
dw wedge dbar w). This form is different from omega_a; the difference is a
retained choice. No common global Kahler/Floer receiver is inferred. Similar
normal-coordinate charts apply to the other independent coordinate-plane
intersections, but their compatibility requires separately retained forms.

There is an exact global-action hostile. The point y=-3/5,z=w=1/5 has
x=6/5. It lies in V: its four coordinates are nonzero and every positive
binary polynomial is positive at6/5. Rotating y bypi with z,w fixed gives
x=0, outsideV. Therefore this three-phase action on the full affine ambient
does not preserveV. The local polydisk action must not become a global action
merely because its infinitesimal or moment formulas are simple.

The source unobstructedness theorem assumes a CLOSED connected spin Hamiltonian
space. These open charts do not meet that hypothesis. Actual branes, relative
Maslov/spin data, supports, Novikov coefficients, a common potential, disk and
quilt counts, continuation/descent maps and a response-object comparison are
still missing. The new construction supplies actual local geometric inputs
and signed composition, not those categorical operands. The ordinary positive-
codimension Chow groups ofV remainzero; these local winding periods are not
positive-codimension ordinary algebraic cycles or Hodge benchmark discharges.
