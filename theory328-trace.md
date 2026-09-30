# Theory328 — a genuinely nonabelian deck trace with all-n logarithmic control

Baseline: Theory327 closure `be948d40a09af157bb23d0d8cbea1f9b420e8962`.
Conditioned construction after the combined blind freeze. Native written
arguments and exact finite matrix companions are separate authorities;
`automatic_promotions=0`. This is the specified S3-by-circle receiver, not
an arbitrary-group determinant approximation, building map or torsion theorem.

## 1. Frozen question and actual cover

The bounded question is whether the equivariant torus construction can be
extended to a genuinely nonabelian deck group while retaining actual cellular
differentials and a quantitative logarithmic limit. Success requires the
chain/action squares, full graded Laplacians, kernel convention and all-n
logarithmic estimate. Replacing the group by an abelian character label or
assuming weak spectral convergence implies logarithmic convergence fails.

Let H=S3, a=(12), b=(123). Map the two oriented loops of the rose R2 to a,b.
They generate H, so the corresponding connected regular cover Y->R2 has
vertices H and two oriented edge lifts from each g, to ga and gb. Opposite
lifts of the a-loop are distinct lifted edges, even though their endpoints
coincide in pairs. Y has6 vertices,12 edges and first Betti number7.

Take Y times the n-fold cover of the circle. Its base is R2 times S1, its
deck group is G_n=H times C_n, and its cells have dimensions (6n,18n,12n)
in degrees0,1,2. The deck group is nonabelian for every n, including n=1.
Pull back the base rank-one complex local system which is trivial on the
rose loops and has positive circle holonomy r. A full lifted circle loop
has holonomy r^n. These are actual cover coefficients, not arbitrary matrices.

Use orthonormal marked cell lifts. For vertex basis vectors use

```text
R_s e_(g,k)=e_(g s^-1,k),  R_c e_(g,k)=e_(g,k-1),
L_(h,j) e_(g,k)=e_(hg,k+j),
A=R_a-I, B=R_b-I, T=r R_c-I.
```

A cochain function therefore has edge differential f(ga)-f(g), and analogously
for b and the holonomy-weighted circle. Left deck translations commute with
all right translations. A and B themselves need not commute.

With degree-one order (a-edge,b-edge,circle-edge), reverse both oriented
product two-cell families to write the actual total differential as

```text
d0 v=(A v,B v,T v),
d1(u,v,w)=(T u-A w,T v-B w).                         (1)
```

Since T commutes with A and B, d1*d0=0. No A*B=B*A condition is used.
Every left deck action commutes with (1) in all degrees. For comparison, a
spurious two-torus differential built from the noncommuting A,B would fail.
The infinite cover has deck group S3 times Z and is Y times the circle line;
the same coefficients and cochains are defined on its square-summable cells.

## 2. The full graded Laplacian and regular spectrum

Let D=(A,B)^t on the rose cover, H0=D*D, H1=DD*, and C=T*T=TT*. Thus

```text
H0=4I-2R_a-R_b-R_(b^-1),
H1=[[AA*,AB*],[BA*,BB*]],
C=r²+1-r(R_c+R_(c^-1)).
```

Cross terms in the product Laplacian cancel because T and T* commute with
A,B and their adjoints. In the given degree-one order,

```text
Delta0=H0+C,
Delta1=diag(H1+diag(C,C), H0+C),
Delta2=H1+diag(C,C).                                  (2)
```

The nontrivial edge blocks AB*,BA* are retained; replacing H1 by two copies
of H0 would erase the rose cycle kernel and give the wrong determinant.

Here is a complete spectrum derivation. The regular representation of S3
is the sum of the trivial representation, the sign representation and two
copies of its standard two-dimensional representation. On the trivial
representation H0=0; on the sign representation H0=4. In the standard
representation a has eigenvalues +/-1 and b+b^-1=-I, so H0=5I-2a has
eigenvalues3 and7. Consequently

```text
H0 spectrum: 0(1),3(2),4(1),7(2).
H1 spectrum: 0(7),3(2),4(1),7(2).                     (3)
```

The second line follows also directly from equality of the nonzero singular
spectra of D*D and DD*, and rank D=5 because Y is connected. It is not an
assumption that a,b commute.

The circle symbol is h_c(theta)=c+r²+1-2r cos(theta). Every finite graded
spectrum is a union of its values at theta=2*pi*k/n, with multiplicities

| Degree | c=0 | c=3 | c=4 | c=7 |
|---|---:|---:|---:|---:|
|0|1|2|1|2|
|1|8|4|2|4|
|2|7|2|1|2|

Denote these weights by w_(p,c). They sum to6,18,12 as required.

## 3. Determinants, kernels and the exact infinite limit

Normalize every graded logarithm by the cover degree6n, not by the dimension
of its nonzero spectrum. The infinite S3-times-Z trace is the finite regular
trace divided by6 times circle Haar measure.

For c>=0 put a_c=c+r²+1 and

```text
alpha_c=(a_c+sqrt(a_c²-4r²))/2,
beta_c=r²/alpha_c,
I_c(r)=log(alpha_c).                                  (4)
```

When (c,r)!=(0,1), alpha_c>r, q=r/alpha_c<1 and

`h_c=alpha_c*(1-q exp(i theta))*(1-q exp(-i theta))`.

The uniformly convergent logarithmic power series of each factor has mean0.
This proves I_c is the Haar logarithmic integral. At c=0,r=1 the symbol
vanishes at a single Fourier point, but its logarithm is integrable and its
mean is0. One direct justification takes q up to1 in that series: away from
theta=0 convergence is uniform; near0, q>=1/2 gives a lower bound by a fixed
positive multiple of theta², so C+2*abs(log(abs(theta))) dominates the
absolute logarithm. Dominated convergence then yields I_0(1)=0. In particular
I_0(r)=2*log(max(r,1)) for all r>0.

Let D_(n,c) be the ordinary determinant of the n-circle shifted symbol. The
roots-of-unity product gives

```text
D_(n,c)=alpha_c^n+beta_c^n-2r^n,
s0=2, s1=a_c, s_n=a_c*s_(n-1)-r²*s_(n-2),
D_(n,c)=s_n-2r^n.                                    (5)
```

This rational recurrence is exact when r is rational. For c=0 it reduces to
(r^n-1)². At r=1,c=0 this ordinary determinant is0, whereas its reduced
pseudodeterminant is n². Indeed the derivative of z^n-1 at1 gives
product_(k=1)^(n-1)(1-exp(2*pi*i*k/n))=n; multiply by its conjugate.
For n=1 the empty reduced product is1, consistently with n².

At r!=1 no finite graded kernel occurs. At r=1 the finite kernel dimensions
are (1,8,7). Thus the reduced determinant of Delta_p is exactly

```text
product_c D_(n,c)^w_(p,c),                  r!=1,
(n²)^w_(p,0) * product_(c>0) D_(n,c)^w_(p,c), r=1.    (6)
```

At critical r all ordinary graded determinants are zero. Substitution of the
ordinary logarithm -infinity into the reduced limit is forbidden. The finite
normalized kernel traces are w_(p,0)/(6n); every infinite diffuse kernel trace
is0 because the circle zero occupies a Haar-null set.

The limiting graded normalized logarithms are

`L_p(r)=(1/6)*sum_c w_(p,c)*I_c(r)`.                (7)

This gives an explicit finite spectral reduction of a nonabelian cover.
At r=1, L2=L0 and L1=2L0; for general r, L2-L0=I0 and L1=L0+L2.
These graded equalities are not an asserted analytic or topological torsion
theorem.

## 4. All-n quantitative control, including the reduced critical branch

For a positive shifted symbol put delta_c=c+(r-1)². Its log derivative obeys

`abs(d_theta log h_c)<=2r/delta_c`.

Use centred n-grid intervals. Every point lies within pi/n of its sampled
centre, so the mean-value theorem gives

`abs(n^-1 log D_(n,c)-I_c)<=2*pi*r/(n*delta_c)`.    (8)

The strict rational majorant replaces 2*pi by44/7. This argument applies to
every n>=1 and every fixed r>0 with r!=1, including the c=0 term. Consequently
for F_(n,p)=(6n)^-1 log det' Delta_p,

`abs(F_(n,p)-L_p)<=44r/(42n)*sum_c w_(p,c)/delta_c`. (9)

At r=1, use the exact c=0 reduced contribution 2*log n/n and (8) only for
c>0. This gives for every n>=1

`abs(F_(n,p)-L_p)<=w_(p,0)*2log n/(6n)
                  +44/(42n)*sum_(c>0) w_(p,c)/c`.    (10)

Unlike a generic closing-gap argument, (10) is valid even at n=1. It proves
the actual all-n reduced logarithmic limit. The finite companion encloses
the rational determinant logarithm by the inherited outward atanh-series
checker; it enlarges that interval by (9) or (10). No numerical quadrature
or weak spectral convergence is used as logarithmic authority.

For varying noncritical r_n the rate in (9) must be retained; for bounded
positive r_n a sufficient vanishing condition is n*(r_n-1)²->infinity.
There is no uniform ordinary-log limit across arbitrary gap-closing families.
For example r_n=1+2^(-n²) is a valid positive coefficient at each level:
r_n^n-1 is between n*2^(-n²) and2n*2^(-n²) for all sufficiently large n.
Hence its c=0 normalized ordinary logarithm tends to -infinity while
I0(r_n)->0. This family changes the base local system with n and is not
a fixed-holonomy tower. It is an exact hostile to erasing the coefficient
guard, not a counterexample to (9), (10) or fixed-r convergence.

## 5. Execution, verification and remaining debt

`apoly/theory328_trace.py` exports `fixture(mode)` for gapped/critical,
`receive_packet(dict)` and `certificate()`. The finite budget n<=6 is
separate from the proof's all-n quantifier. It rejects changed group/action/
differential/trace/kernel convention, integer booleans or floats, non-string
rational holonomy, unsupported fields and nonpositive/out-of-port radii.
The numerator and denominator are capped at256 bits as an executable resource
guard; this does not restrict the written theorem for every positive real r.
The cell matrices themselves are constructed, not supplied spectral lists.

The seven tests under `tests/test_theory328_trace.py` passed. They reconstruct
the S3 regular spectrum by exact nullities, check d1*d0 and every left deck
element at n=2, verify the complete product Laplacian including edge cross
blocks, compare native determinants with (5),(6), check critical kernels and
a cofactor pseudodeterminant, and reject wrong receiver/action/kernel inputs.
These finite exact companions do not prove the analytic logarithmic theorem;
sections1–4 supply that written proof.

The construction needs no external arbitrary-group approximation theorem.
The post-blind read-only Artin/solid source challenge is recorded separately
with exact pins and mismatch conditions. Neither a lattice building, measurable
boundary, covolume/arithmeticity receiver nor perfectoid ComparisonNerve is
produced here. The S3-times-Z family is not a universal nonabelian bridge.
Reopen on a new native group/complex with its full action, small-spectrum
structure or a proved uniform logarithmic-integrability input. All standing
discrete-Lie hard gates remain receiver-specific and open.
