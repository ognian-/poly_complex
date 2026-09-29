# Theory318 — an actual logarithm-cover module coboundary

This joins the period obstruction of Theory317 to an explicit chart-incidence
complex over a finite von Neumann coefficient algebra. The spatial variable
and the coefficient-measure variable are different; no derivative is falsely
declared linear over L-infinity of its own spatial base.

Let U0=C minus the nonpositive real axis, with argument in(-pi,pi), and
U1=C minus the nonnegative real axis, with argument in(0,2pi). These are
actual simply connected charts covering C*. Their intersection has two
connected components V+ (upper half-plane) and V- (lower half-plane).
The branches satisfy

    Log1-Log0=0 on V+,   Log1-Log0=2 pi i on V-.        (1)

Let(M,tau) be a finite von Neumann algebra, p a supplied nonzero projection,
E=pL²(M). For bounded local primitives use pM instead; the finite incidence
matrices below act boundedly on either realization. Use right modules and
left multiplication only by central scalar coefficients. The coefficient
algebra is constant as z varies. In the diffuse instance M=L-infinity(0,1),
p=indicator_(0,t), the coordinate u of M is independent of z in C*.

## The precise coboundary and obstruction

Changing local primitives while keeping their derivative fixed changes them
by constants a0,a1 in E. Since each Ui is connected, the normalized overlap
coboundary is

    C0=E² --delta--> C1=E²,  delta(a0,a1)=(a1-a0,a1-a0). (2)

There is no triple intersection of distinct chart labels, so the next
normalized Cech group is0. Thus this is a genuine square-zero complex, with
closed image, H0=E and H1=E. In these cochain coordinates H1 is identified by
the difference functional (r+,r-)↦r-−r+. We use normalized primitives
p Log_i/(2 pi i); all constants and defects in(2) are in these normalized
units. Their defect is(0,p), and its class is p, not zero. Equivalently,
for unnormalized p Log_i the corrections in(2) are multiplied by2 pi i.
Its trace rank
is tau(p), including irrational values when a projection realizing them is
supplied. This is cohomology of the constant-correction gluing problem,
not an assertion that arbitrary holomorphic sheaf cohomology has this matrix.

More generally a defect (r+,r-) admits correcting constants iff r+=r-.
One explicit correction for delta(a)=-r is a0=0,a1=-r+. The harmonic part
of r is ((r+−r-)/2,(r-−r+)/2); its squared Hilbert norm is
||r-−r+||²/2. For r=(0,p), that energy is tau(p)/2. The same incidence
matrix has nonzero squared singular value4, so this finite gluing problem
has a positive filling gap. This contrasts with the diffuse weighted
nonclosed-image example in the separate RDIC lane.

For a scalar residue a, local primitives a p Log_i glue iff a=0 (p!=0).
The actual period around the coordinate circle is2 pi i a p. Adding an
invariant exact Laurent primitive changes neither defect nor period.
For w=z^d, pulling back dlog w gives d dlog z, so residue and overlap class
multiply by d. A nonzero period is not killed by a finite cover in
characteristic zero. Division by d in a trace/transfer formula is a separate
coefficient operation, not permission to use rational halves integrally.

## What this develops

The complex has addressed parallel overlap occurrences: collapsing V+ and
V- to one anonymous edge destroys the obstruction. Keeping the single
scalar rank of delta would also lose which local primitive failed. This
connects actual charts, EML logarithm branches, Work2 filling, fold residuals
and von Neumann dimensions through one literal construction. It does not
turn arbitrary chart transition maps into coboundaries, establish the
general analytic de Rham comparison or manufacture a Hodge cycle.

The executable service handles rational scalar residues and supplied
rational overlap defects in multiples of p, with a rational trace parameter.
The all-real projection-module statement is the written argument above.
Automatic promotions=0.
