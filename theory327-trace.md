# Theory327 — a genuinely equivariant noncyclic logarithmic receiver

Baseline `178580730367ed6e159134840d6da87153a1aced`. New native receiver,
not a relabeling of Theory326's non-equivariant cyclic differential.
`automatic_promotions=0`; no group-rigidity or perfectoid conclusion.

## 1. The actual cover, local system and equivariant chain complex

Take the square CW torus `T²=R²/Z²`, its n-by-n cover and deck group
`G_n=(Z/n)²`. Pull back the rank-one real/complex local system whose
positive base holonomies are `rx,ry`. Each lifted oriented edge has those
transport scalars; full cover loops have holonomies `rx^n,ry^n`.
Thus these coefficients are compatible with actual cover geometry, not
arbitrary matrix twists. With marked lift and orientations, cellular
cochains identify with

```text
0 -> C[G_n] --d0--> C[G_n]^2 --d1--> C[G_n] ->0,
Ax=rx R_x-I, Ay=ry R_y-I,
d0 v=(Ax v,Ay v), d1(v,w)=Ay v-Ax w.                    (1)
```

Here R denotes right translation. The commuting two coordinate translations
give `d1 d0=0`. Left deck translation commutes with both differentials in
every degree. The deck action is explicitly the left-regular action of the
actual cover; it is not the old diagonal-character action D on the cyclic
receiver. This constructs an equivariant complex in the named receiver,
without claiming to repair the old D commutator or globalize a building map.

Use orthonormal cell lifts and the ordinary trace divided by n². Since Ax,Ay
are commuting normal operators, the degree Laplacians are

`Delta0=Ax*Ax+Ay*Ay`, `Delta1=diag(Delta0,Delta0)`,
`Delta2=Delta0`.

The character eigenvalues of Delta0 are

`lambda(k,l)=|rx exp(2pi i k/n)-1|²
                         +|ry exp(2pi i l/n)-1|²`.       (2)

G_n is noncyclic for n>1. The infinite receiver is the analogous cellular
complex on the universal Z² cover, with group-von-Neumann trace. Fourier
transform gives multiplication by

`lambda(theta,phi)=rx²+ry²+2-2rx cos(theta)-2ry cos(phi)`.

The diffuse logarithmic determinant in degree zero is its Haar log integral
I. Degrees one and two have log integrals `2I,I`. The only possible kernel
is `rx=ry=1` at a single Fourier point; its diffuse trace is zero. At finite
critical level its dimensions are `(1,2,1)`, respectively. All determinant
claims below state the ordinary versus reduced convention explicitly.

## 2. Uniformly gapped finite-to-Haar logarithmic estimate

For fixed positive rx,ry not both1 put
`delta²=(rx-1)²+(ry-1)²>0`. Equation (2) is at least delta², and

`|partial_theta log lambda|<=2rx/delta²`,
`|partial_phi log lambda|<=2ry/delta²`.

Average over centred cells of side `2pi/n` around each character point.
The maximal coordinate deviation is pi/n. The mean-value estimate proves

`|n^-2 log det Delta0-I|
              <=2pi(rx+ry)/(n delta²)
              <=44(rx+ry)/(7n delta²)`.                  (3)

The finite implementation computes the rational determinant of the full
n²-by-n² native Laplacian, then encloses its logarithm by the inherited
outward rational atanh-series checker. The Haar enclosure is that finite
interval enlarged by (3), not numerical quadrature or weak convergence
promoted to logarithmic convergence. The all-n proof is not restricted to
the backend's n<=8 matrix budget. Coefficient families whose delta closes
must retain the n-dependent right side of (3); it is not a uniform rate
unless that bound tends to zero.

## 3. The critical reduced branch has controlled logarithmic singularity

Now `rx=ry=1`. Write torus coordinates `t=(x,y)` in `[-1/2,1/2]^2`,
wrapped across its edges, and `rho=|t|`. Then

`lambda(t)=4sin²(pi x)+4sin²(pi y)`,
`16rho²<=lambda(t)<=4pi²rho²`.

The lower bound uses `sin(pi |x|)>=2|x|`. Thus the logarithm is integrable
at the single zero. Moreover
`|grad lambda|<=8pi²rho`, so `|grad log lambda|<=5/rho`
away from zero, using `pi²<10`.

Partition the torus into centred n-grid squares. Index a nonzero square by
its signed integer grid position and set `k=max(|i|,|j|)>=1`. Throughout
that square, wrapped distance is at least `k/(2n)`; its diameter from its
centre is at most1/n. The variation from its sampled value is at most
`10/k`. There are at most8k positions in each k-shell and at most
`ceil(n/2)` shells. After dividing by n² their total quadrature error is
at most `40/n+40/n²`. The generous counting also covers even-n wrap cells.

On the central square, for n>=5, lambda is at most `20/n²<1`.
Its omitted sampled value is absent from the **reduced** determinant.
Bound its negative log integral by the disk of radius1/n. The nonnegative
upper integrand is `-log(16rho²)`, and polar integration gives

`|integral_central log lambda|
       <=(pi/n²)(2log n-log16+1)
       <=(22/(7n²))(2log n+1)`.

Combining the two regions proves the genuinely two-dimensional estimate

`|n^-2 log det' Delta0-I|
       <=40/n+[40+(22/7)(2log n+1)]/n²`, `n>=5`.         (4)

This is logarithmic control at the closing-gap critical receiver, not only
an empirical spectral limit. The reduced normalization remains n², not
n²-1. At finite critical n, the ordinary determinant is zero; its logarithm
is minus infinity and does **not** satisfy (4). Degrees one and two have
respectively twice and once this log error after the declared multiplicities.

For exact computation, the connected torus graph Laplacian has kernel the
constant vector. Its adjugate is `(det' Delta0/n²) 11^T`, by orthogonal
diagonalization on constants and their complement. Therefore the reduced
determinant is n² times any principal cofactor. This supplies a rational
finite checker; n=1 has empty nonzero product1. In the n=6 pilot,

`det' Delta0=21143266346926080000`,
`normalized kernel trace=1/36`.

## 4. Exact tests, hostiles and remaining scope

The exact suite checks `d1d0=0` on every marked basis element, commutation
with nontrivial deck translations, the actual rational Laplacian, a separate
n=2 character-product determinant, critical kernel dimensions, and the
cofactor pseudodeterminant. These are finite companions of (1)–(4).
No old theorem suite is replayed as a trust ritual.

`trace_fixture()/trace_analysis(p)` in `apoly/theory327_spectral.py`
require the native left-regular deck action, both radii, cover trace and
reduced convention. They reject extra fields, the old diagonal-character
action, ordinary-kernel substitution, wrong coefficient bounds and degrees
beyond the finite matrix budget. For critical n<5, finite determinants are
returned but the (4) Haar enclosure is absent. Lack of an enclosure is not
divergence or impossibility.

Authority: local written all-degree proof plus exact rational finite
certificates. No literature theorem is needed for this receiver. It gives
an actual action-compatible cellular complex and equivariant Laplacian on
a noncyclic torus-cover family, not the standing client's missing global
lattice/building comparison, measurable boundary or arithmetic rigidity.
Neither ordinary/solid tensor exchange nor a perfectoid site is inferred.
