# Theory316 — multiplicative folds, nonlinear repair and diffuse law spectra

These are actual real-octonionic and central measured-module constructions.
Integer tensor arity, topological dimension and trace dimension remain
different. The finite tensor and its exact law spectrum are necessary proved
inputs from Theory315, not new independent discoveries.

## 1. All real linear multiplicative coisometric folds

Let O be the real normed octonions with the fixed Theory315 multiplication.
For a finite r, give O^r the componentwise product and orthogonal sum metric.
A real linear map W:O^r -> O is unital and multiplicative if and only if

    W(x_1,...,x_r) = g(x_j)

for a unique j and an octonion automorphism g. Such a map is automatically a
coisometry. Thus within this receiver a product-preserving fold cannot mix
two nonzero full fibres, even with general 8-by-8 block matrices.

Proof. Put c_j=W(0,...,1,...,0). Multiplicativity gives c_j^2=c_j,
c_i c_j=0 for i!=j, and sum c_j=1. A real division algebra has only the
idempotents0,1: c(c-1)=0. Exactly one c_j is1. For every other block,
W_j(x)=W_j(1)W_j(x)=0. The remaining block is a unital homomorphism. Its
kernel is zero, since x!=0 in that kernel would give
W_j(x^-1 x)=W_j(x^-1)W_j(x)=0. Finite dimension makes it an automorphism.
Conversely each such projection/automorphism preserves the product and unit.
Automorphisms preserve the usual norm and hence are orthogonal.

For M=L-infinity(X,C) with finite measure and E=M^8, restrict to M-linear
maps whose matrix entries preserve the real form fibrewise. The same proof
holds almost everywhere: finitely many tensor equations have one common
conull set. The selected j is measurable (read the block-unit entry), and
the selected automorphism is a measurable field g(x). Consequently every
such fold is a measurable partition followed by a field of compact G2
automorphisms. A finite partition has trace ranks8*measure(X_j), whose sum
is8*measure(X). The count of partition pieces is not a trace dimension.
The theorem is not asserted for arbitrary complex maps, non-M-linear maps,
noncentral factor corners, or unbounded products on L2 sections.

## 2. From the infinitesimal gap to a genuinely nonlinear local estimate

Write F(T)=T mu-mu(T tensor T) with the Frobenius norms on real matrices
and binary tensors. Let G=Aut(O), a compact matrix Lie group. Its Lie
algebra is Der(O)=ker L, and every derivation is skew-adjoint. These standard
structural facts are reviewed in [Baez, section4.1](https://math.ucr.edu/home/baez/octonions/node14.html).
The quantitative argument below uses our actual tensor and gap8.

For any real matrix T, let d=dist_F(T,G). A nearest g exists by compactness.
Set D=g^-1 T-I. Differentiating distance along g exp(tA), for every
A in Der(O), shows D perpendicular to ker L. Orthogonality and multiplication
preservation of g give ||D||=d and ||F(T)||=||F(I+D)||. Exactly,

    F(I+D)=L(D)-mu(D tensor D).

The gap gives ||L(D)||>=sqrt(8)d. Real norm multiplicativity gives the
stronger exact identity

    ||mu(D tensor D)||_F^2
      = sum_ij ||D e_i D e_j||^2 = ||D||_F^4.

Therefore

    ||F(T)|| >= sqrt(8)d-d^2.                         (1)

In particular, if d<=1/2, then d<=||F(T)||/2. A supplied automorphism g0
with ||T-g0||<=1/2 is a checkable sufficient neighborhood guard. Equation(1)
is a distance theorem; our finite service checks the guard and exact defect,
but does not numerically find a nearest automorphism or assert uniqueness.
Small defect without the neighborhood guard is insufficient: T=0 has
F(T)=0 but is not an automorphism. Complex infinitesimal derivations are not
the tangent space of the compact real G, so the real-form guard is essential.
No global approximate-group, superrigidity or nonlinear flow is proved.

## 3. A diffuse trace-spectral law, not merely a Betti number

On X=(0,t), 0<t<=1, take the actual weighted law operator

    L_a(D)(u)=u L(D(u)),       Q_a=L_a*L_a=u^2 Q,
    Q=L*L on64 coordinates.

It is bounded adjointable between self-dual central modules; its L2
realization is the bounded multiplication operator on a specified measure
space. The original pointwise octonion product stays fixed. We do NOT call
u*mu a uniformly unital algebra on bounded sections (its unit would involve
1/u). The spectral trace, with unnormalized matrix trace and Lebesgue base,
is exactly

    N(lambda)=14t + sum_(c,m) m min(t,sqrt(lambda/c)), lambda>=0,
    (c,m)=(8,1),(20,7),(24,35),(36,7).                 (2)

At lambda=0 the second term is0, so the kernel trace is14t. For
0<lambda<=8t^2 the nonzero spectral mass is C sqrt(lambda),
C=1/sqrt8+7/sqrt20+35/sqrt24+7/6. There is no positive spectral gap.
This is a literal spectral-density exponent1/2 for the Laplacian, with no
unannounced switch to a different Novikov–Shubin convention.

The heat trace is

    14t + sum_(c,m) m sqrt(pi)/(2 sqrt(sc)) erf(t sqrt(sc)), s>0.

The reduced logarithmic spectral moment is finite and equals

    sum_(c,m) m [t log c + 2t log t - 2t].             (3)

Thus the kernel-complement Fuglede–Kadison determinant of the positive
LAPLACIAN Q_a is exp((3)); the ordinary determinant of Q_a on the whole
module is0 because of the14t kernel. The corresponding determinant of
|L_a| is its square root, not the same logarithmic moment.
No determinant-class hypothesis is inferred just from a Betti number:
here finiteness follows explicitly from integrability of log u. This is a
bounded abelian-module determinant, not a new group/subfactor torsion theorem.
The Mellin integral of the reduced heat converges on0<Re z<1/2 and is

    Gamma(z) t^(1-2z)/(1-2z) sum_(c,m) m c^(-z).     (4)

Tonelli for real0<z<1/2, then holomorphic dominated convergence, proves(4).
The pole at z=1/2 records the small-spectrum density, not a new kernel.
This supplies a native tracial-spectrum/Mellin macrocell adjacent to Fox H;
no unrestricted Fox-H representation or contour deformation is presumed.

## 4. The missing uniform hypothesis has an exact hostile family

Fix0<a<=1/(2 sqrt8), and set T(u)=(1+a)I on(0,epsilon), I elsewhere.
Pointwise it is in the guarded repair neighborhood. The nearest orthogonal
automorphism to (1+a)I is I, so the squared integrated distance to measurable
automorphism fields is8 a^2 epsilon. But

    ||u F(T(u))||_L2^2 = 64 a^2(1+a)^2 epsilon^3/3.

Their squared ratio is3/[8(1+a)^2 epsilon^2], which diverges. Therefore no
uniform L2 nonlinear repair estimate can follow from this weighted defect.
If instead a measurable weight w satisfies w>=c0>0, integrate the pointwise
estimate to obtain ||distance(T,G)||_L2 <= ||w F(T)||_L2/(2c0), under the
same fibrewise neighborhood guard. This is the explicit bridge—and exact
failure condition—between nonlinear law repair, measured rank and spectrum.

## 5. Noncentral corner boundary

The existing O_C tensor pM correspondence is not silently given a product
over M. Central measurable real-form coefficients are what make the above
partition and tensor argument work. Supplying only rank(p), coisometry or
the same scalar spectral distribution cannot manufacture a left M-action,
balanced multiplication or a G2 transition field. A future corner pilot must
provide those data explicitly. This retained obstruction is constructive
information, not a universal impossibility statement about all correspondences.
