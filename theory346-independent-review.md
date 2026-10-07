# Theory346 independent skeptical and orthogonal review

Advisory packet at baseline `bab8ff5cca61a4e6adb5b93c0da5b8c359c43a07`,
after the frozen blind halo and within `theory346-metric-scope.md`.
The main agent alone adjudicates claims and edits the atlas or grammar;
`automatic_promotions=0`. The review did not mutate the source mirror or
replay old unaffected theories. File digests and exact receipts are frozen
in `theory346-independent-review.json`.

The bounded review supports the finite metric, invariant compact-Lie, actual
E6 geometry and flat quotient capacity constructions at their stated scopes.
It found two concrete defects, both corrected by the main agent before this
packet was frozen. It does not independently prove the imported global flow
theorems or construct a smooth resolution metric family.

## Independently reconstructed finite metric case

The checker `apoly/theory346_independent_check.py` uses its own fraction
matrix algebra and polynomial arithmetic. Constructor validation functions
are never called. Results are derived first and only then compared with the
callable receivers.

Take the two-degree complex and noncommuting Gram pairs

\[
D=\begin{pmatrix}1&1\\0&0\end{pmatrix},\quad
H_0=\operatorname{diag}(1,2),\quad H_1=\operatorname{diag}(2,1),\quad
G_0=\begin{pmatrix}2&1\\1&2\end{pmatrix},\quad
G_1=\begin{pmatrix}2&1/2\\1/2&1\end{pmatrix}.
\]

Both `Gq Hq != Hq Gq`; exact two-by-two principal-minor checks give
`(1/2)Hq < Gq < 3Hq`. Direct inversion gives

\[
\delta=\begin{pmatrix}2/3&1/6\\2/3&1/6\end{pmatrix},\quad
L_0=\begin{pmatrix}2/3&2/3\\2/3&2/3\end{pmatrix},\quad
L_1=\begin{pmatrix}4/3&1/3\\0&0\end{pmatrix}.
\]

The harmonic projectors are

\[
P_0=\begin{pmatrix}1/2&-1/2\\-1/2&1/2\end{pmatrix},\qquad
P_1=\begin{pmatrix}0&-1/4\\0&1\end{pmatrix}.
\]

Their idempotence, annihilation by the Laplacian and metric self-adjointness
are checked independently. Each positive eigenvalue changes from3 to4/3,
and its ratio4/9 lies within the theorem's interval `[1/6,6]`. The Betti
vector remains `(1,1)`.

The universal comparison proof survives noncommutation: minimizing each
metric norm over translations by the fixed kernel preserves the same
Loewner bounds. Min–max on that quotient compares squared singular values.
Hodge decomposition then merges the adjacent positive spectra. For square
roots, `R_G(R_G-R_H)+(R_G-R_H)R_H=G-H`; its Sylvester integral solution
requires no simultaneous diagonalization. The three-term transported
operator expansion gives the written Lipschitz constant. The projector
derivative follows from `AP=PA` and `P²=P` and only uses an exterior gap.

In this example the coordinate box is `(m,M)=(1/2,3)`, the displayed
constant is `12+40sqrt(6)`, and the largest Gram difference is
`(1+sqrt(5))/2`. The independently reconstructed degree-zero symmetric
operators are `((2,sqrt(2)),(sqrt(2),1))` and the actual L0 above. Their
difference has norm `(5/3+sqrt(97/9-16sqrt(2)/3))/2<2`, comfortably inside
the conservative bound. A common infinite-dimensional operator domain does
not follow from any of these finite computations.

## Independent compact-Lie subreview

A fresh skeptical agent reconstructed the alternating CE cochain formula
from an explicit epsilon bracket table, rather than using the producer's
validation, Hodge or spectrum functions. It obtains
`da1=-a2a3`, `da2=a1a3`, `da3=-a1a2`, and the same formulas for b. The full
graded differential has ranks `(0,6,9,9,6,0)`, squares to zero, and has
Betti vector `(1,0,0,2,0,0,1)`.

At `Q=2I`, `Gp=2^(-p)I`, so `delta_p=(1/2)d_(p-1)^T`. The nine columns
`B=d(ai bj)` have mutually disjoint supports with two unit coefficients
each. Thus `B^T B=2I`, `W=B^T G3 B=I/4`, and `d2 delta3 B=B`, yielding
`A_E=I`. Direct degree spectra reconstruct the aggregate ordinary invariant
spectrum `0^(4),(1/2)^(24),1^(36)` and dimension64.

At the new nonzero-flux point `(x,y,z,r)=(1,1,0,1/3)`, independent ordered
contraction gives H² diagonal8/3 and corresponding cross entries−4/9.
Ad-invariance gives `nabla_X Y=[X,Y]/2` and Ricci matrix `I/2`. The native
field is consequently

\[
\dot P=\begin{pmatrix}1/6&-1/9\\-1/9&1/6\end{pmatrix},\quad
\dot r=-1/3,\quad S=5/6.
\]

Here `F=Ric-H²/4` has squared norm13/216 and `delta H=beta/3` has exterior
squared norm1/3. The full tensor/exterior factor6 gives
`Sdot=2|F|²+|delta H|²_ext=49/108`, matching the native field. The source
normalization `e_i=A_i/sqrt(2)` gives bracket constants epsilon/sqrt(2).
Only after these reconstructions were `differential` and
`native_local_field` used for comparisons. The invariant positive spectrum
and local analytic ODE claim do not identify the full manifold spectrum or
prove global convergence.

## E6 geometry and top projector

Independent integer polynomial expansion in all six local edge variables
gives the identity

\[
R_1R_2-N^2=-(x_{target}^2-1)\det S.
\]

Therefore strict angle margins and `x>1` in the continuous local box also
force the Lorentz determinant negative. The three-by-three principal
cofactors are negative, making the inverse diagonal positive. This closes
the potential gap between the interval angle checks and the geometric
signature guard. At the regular start `x=2`, independent inversion yields
`detS=-135`, eigenvalues `(−5,3,3,3)`, inverse diagonal1/5/off-diagonal−2/15,
and cosine2/3. The stated Klein vertex squared norms9/5 and pairwise dot
products−3/5 give the unit polar Lorentz product−2.

The top boundary's unit minor−1 and row sums zero independently identify
the image of D2 as the ordinary sum-zero hyperplane in R5. Inverse weights
of `G3=(6/5,3/5,6/5,9/5,9/5)` normalize to
`(3/16,3/8,3/16,1/8,1/8)`, recovering the moving degree-three projector.
The total finite heat trace counts eighteen actual cochain states with six zero modes.
The bounded local ODE exit estimate is sound: a speed below280 over10^−6
cannot move by the box radius1/1000, and analytic continuation is available
while the strict genuine guard holds.

Positive cell weights alone do not produce geometry: `(x0,x1)=(2,100)`
has positive cell Grams, but the native geometry checker rejects its Lorentz
signature and the port rejects its bound. The cell metric is an explicit
inner product on the collapsed-boundary complex. Its H3=Z is not H3 of the
truncated manifold. A Whitney/de Rham comparison is absent. The C=2 source
star antecedent is finite and checked; its global rigidity and convergence
dependencies remain source-scoped.

## Singular capacity and retained spectral mass

Four successive integer-square generating-polynomial convolutions recover
the scalar orbit counts `(4,12,16,12,24,48,32,12)` in shells1 through8.
Independent wedge and contraction matrices at frequency `(1,2,−1,0)`
square to zero and have anticommutator `6I16`. This respects the native
even-cosine/odd-sine parity and recovers harmonic dimensions `(1,0,6,0,1)`.
The quotient volume factor is1/2 and total ordinary zero mass is8.

The cutoff bounds reconstruct as sixteen quotient balls of radius2epsilon:
volume `64pi² epsilon⁴`, gradient energy `256pi² epsilon²`. At the default
cutoff the scalar trial space has dimension45, Gram lower bound
`65491/65536`, and ground upper bound `65536/131071`. These are consistent
with an actual scalar Dirichlet perforation family. Zero extension proves
the lower min–max comparison; cutoff recovery proves the upper limit.
Fourier truncation gives compactness with retained ordinary L2 pairings.

The full invariant Dirac/Hodge domain statement is justified for this flat
receiver: finite Fourier sums form an H1 graph core, and cutoff derivative
errors tend to zero for d and d*. The scalar perforation comparison does
not construct a full form comparison or a closed smooth resolution family.
Rational Mayer–Vietoris over sixteen RP3 links adds sixteen two-classes,
changing b2 from6 to22. Any full Hodge comparison must account for those
additional states rather than inheriting scalar convergence.

## Defects found and resolved

1. **Lie coefficient bound.** The original SymPy Rational/Integer parser
   branch bypassed the256-bit bound applied to strings and Python integers.
   SymPy `2**1000` and `1/2**1000` were accepted. The main agent added the
   same numerator/denominator check to that branch. Both direct attacks now
   reject under the SymPy-enabled launcher. This repair changes the callable
   input boundary, not the mathematics. The original constructor receipt and
   reviewed v2 receipt remain separate evidence.
2. **Singular Laplacian sign.** The initial proof reused Delta for source
   `div grad` in removal and positive `−div grad` in spectra. For the positive
   operator, `Lu>=−F` does not imply the displayed upper gradient pairing.
   The exact quotient example `u=cos(2pi x1)`, `F=−4pi²u`, `zeta=1+u`
   satisfies the hypothesis as equality but gives pi²≤−pi². The main agent
   corrected the notation to `Delta_geo=div grad`, `L_real=−Delta_geo` and
   `L_complex=−Delta_omega`; removal now assumes `Delta_geo u>=−F`,
   equivalently `L_real u<=F`. Current proof and source lines987–993 agree.
   Spectrum and capacity values stay unchanged; the rejected mixed-sign
   implication is preserved as a falsifier.

No further concrete defect remains in this bounded review. Exact guards
reject indefinite Grams, nonzero D², floats, Boolean dimensions, normalized
trace casts, unprovided resolution fields, excessive finite trial loss and
nonpositive rounded heat denominators. These are local authority guards;
they do not validate arbitrary analytic families.

## Orthogonal reopening control and successor obligations

With `D=diag(1,0)`, `G0=I`, set
`G1=((epsilon²,epsilon/2),(epsilon/2,1))`. It is SPD for every positive
epsilon since its determinant is `3epsilon²/4`. The harmonic dimensions
remain `(1,1)`, but the positive complement eigenvalue is epsilon² and the
degree-one coordinate projector is `((0,−1/(2epsilon)),(0,1))`.
Its Euclidean norm squared `1+1/(4epsilon²)` diverges, although the intrinsic
metric orthogonal projector has norm1. Four exact instances are frozen.
This challenges any transfer from pointwise positivity to a uniform gap or
from moving Hilbert norms to untransported coordinate projector bounds.
Reopening requires a uniform positive Gram lower bound or a newly specified
degenerate-domain receiver.

The strongest supplied successor is a geometric cochain-to-de Rham
comparison carrying actual metric and domain information. A second distinct
frontier is a verified smooth resolution metric sequence with density,
local convergence and heat/eigenfunction bounds, plus an explicit full-form
defect chart accounting for the sixteen exceptional classes. Neither is
produced by the existing scalar capacity theorem or the finite metric port.
This packet is independent reconstruction and written skeptical mathematics,
not a Lean proof, atlas promotion or exhaustive source audit.
