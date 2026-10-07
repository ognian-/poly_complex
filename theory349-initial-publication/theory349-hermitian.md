# Theory349 — actual Hermitian cubic generators and geometric relations

This receiver is the smooth cubic surface
\(X:\sum_{i=0}^3 x_i^3=0\) over \(k=\mathbf F_4\). Write
\(k=\mathbf F_2[w]/(w^2+w+1)\), with elements encoded as
\(0,1,w,w+1=0,1,2,3\). The [constructor](apoly/theory349_hermitian.py)
uses only standard-library finite-field and integer arithmetic. The
[evidence](theory349-hermitian-evidence.json) contains actual linear ideals,
all intersection points, the full Gram matrix, all45 plane factorizations,
and literal rational functions for a primitive integral relation basis.
Automatic promotions are zero. Root adjudication is the publication boundary.

The new executable output is stronger than a Gram-rank receipt: every integer
relation between the27 line classes can be compiled into an actual rational
function on this surface, or rejected by its full seven coordinates. The
arithmetic receiver stays in characteristic2. No complex Fermat, singular
bounding-chain, integral etale torsion, or higher-dimensional claim is made.

## Actual producers and intersections

The partial derivatives of the cubic are \(x_i^2\), so they have no common
projective zero, including over the algebraic closure. Thus \(X\) is smooth.
It is geometrically integral: distinct hypersurface components in projective
three-space would intersect and make the defining hypersurface singular.

For each of the three pair partitions \((ij)(kl)\) and each
\(a,b\in k^\times\), the equations
\(x_i=a x_j,\ x_k=b x_l\) define an actual line on \(X\):
\(a^3=b^3=1\). These are27 distinct line ideals. Independently, the code
enumerates all357 reduced-row-echelon two-dimensional subspaces of \(k^4\),
and checks that all four coefficients of \(F(su+tv)\) vanish. Precisely the
same27 subspaces survive. The coefficient check proves geometric containment;
checking only the five rational points of a line would be insufficient.

Distinct lines are disjoint or meet at one actual \(k\)-point. In the latter
case their distinct tangent directions inside the smooth surface are
transverse, giving intersection multiplicity1. The evidence lists all135
intersecting pairs and their projective points. Each line's normal exact
sequence is
\[
0\longrightarrow N_{L/X}\longrightarrow
\mathcal O_{\mathbf P^1}(1)^{\oplus2}
\longrightarrow\mathcal O_{\mathbf P^1}(3)\longrightarrow0.
\]
The last map is surjective because \(X\) is smooth, so
\(\deg N_{L/X}=2-3=-1\). Thus the geometric Gram diagonal is \(-1\),
not the five-point rational census and not \(+1\).

## Full target comparison and integral saturation

An independent reconstruction of the full target dimension uses standard
geometric imports, whose role must remain explicit: weak Lefschetz, Poincare
duality, the l-adic Gauss–Bonnet formula, and cycle classes compatible with
intersection products, with \(\ell\ne2\). They are not machine-verified here.
The imported weak-Lefschetz/duality/cycle compatibility statements also occur
in the pinned primary source at lines459–485; its external hypersurface Betti
formula occurs at lines497–507. We do not assume its Hermitian span theorem.

The tangent/normal sequences give
\[
c(TX)=\frac{(1+h)^4}{1+3h}=1+h+3h^2,
\qquad \int_X h^2=3,
\qquad \chi_{\ell}(X)=\int_X c_2(TX)=9.
\]
Weak Lefschetz gives \(b_1=0\), duality gives \(b_3=0\), and
\(b_0=b_4=1\). Hence \(b_2=9-2=7\). This is an independently derived
dimension bound rather than an inference from the line Gram rank.

The lexicographically marked six skew lines have IDs \(0,4,8,19,21,26\).
The seventh, ID1, meets the first two and no others. In the ordered basis
\(E_1,\ldots,E_6,L\), the actual Gram is
\[
G=\begin{pmatrix}-I_6&v\\v^{\mathsf T}&-1\end{pmatrix},
\qquad v=(1,1,0,0,0,0)^{\mathsf T},
\qquad \det G=1.
\]
These are concrete line ideals, not a desired abstract blowup Gram:

| ID | Two ideal generators |
|---|---|
| 0 | \(x_1+x_2,\ x_0+x_3\) |
| 4 | \(w x_1+x_2,\ w x_0+x_3\) |
| 8 | \((w+1)x_1+x_2,\ (w+1)x_0+x_3\) |
| 19 | \(x_0+x_1,\ w x_2+x_3\) |
| 21 | \(w x_0+x_1,\ x_2+x_3\) |
| 26 | \((w+1)x_0+x_1,\ (w+1)x_2+x_3\) |
| 1 | \(w x_1+x_2,\ x_0+x_3\) |

The intersection-compatible cycle map sends these seven to independent
classes, because \(G\) is invertible. The full target
\(H^2_{\mathrm{et}}(X_{\bar k},\mathbf Q_\ell(1))\) has dimension7, so
they form a basis of that entire target. A rank calculation without the
independent target dimension and actual cycle-map compatibility would not
prove this comparison.

Now let \(D\) be any integral divisor cycle on \(X_{\bar k}\), and let
\(p_j=D\cdot B_j\in\mathbf Z\) be its pairings with the actual seven
basis lines. Its cohomology coordinates are \(c=pG^{-1}\). The inverse
\(G^{-1}\) is integral. Therefore \(D-\sum c_iB_i\) has zero cohomology
class, and its intersections with every divisor vanish by cycle-map
compatibility. It is numerically zero. Conversely, any numerically zero
combination of the seven has zero pairings with them and therefore zero
coefficients. Thus the full numerical divisor lattice is exactly
\(\mathbf Z^7\) on these actual seven producers, with unimodular form \(G\).
This proves integral numerical saturation in the entire group of divisor
cycles modulo numerical equivalence. That numerical group is torsion-free
by definition: if \(nD\) has all integer intersection numbers zero, so does
\(D\). This is not an unspecified integral cohomology statement.

All27 coordinate rows \(C\) are emitted and satisfy
\(M=CGC^{\mathsf T}\), with identity rows at the seven marked IDs.
The induced kernel basis has one unit at each unmarked line. Consequently
the nonzero Smith factors of the full redundant27-by27 Gram are seven ones;
the remaining20 are zero. No source p-adic bound is used for this conclusion.

The source prediction for the spectrum is also checked independently:
\(M(M-9I)(M+6I)=0\), all row sums are9, rank is7, and trace is \(-27\).
The three distinct roots make the matrix diagonalizable. If \(a,b\) are the
nonzero multiplicities, \(a+b=7\) and \(9a-6b=-27\), giving
\(9^1,(-6)^6,0^{20}\). The product of nonzero eigenvalues of a redundant
presentation is not the discriminant of the actual seven-generator lattice.

## Primitive lattice and the integral splitting guard

Set \(H=L+E_1+E_2\), an actual effective divisor sum. This is a numerical
divisor class, and no blowdown morphism is supplied. Its self-intersection is1
and it is perpendicular to all six \(E_i\). The integral basis
\((H,E_1,\ldots,E_6)\) has form \(\operatorname{diag}(1,-1,\ldots,-1)\).
The hyperplane class is
\(h=3H-\sum E_i\): both sides pair to1 with all seven marked lines.

The exact integral kernel of pairing with \(h\) has roots
\[
E_1-E_2,\ E_2-E_3,\ E_3-E_4,\ E_4-E_5,\ E_5-E_6,
\ H-E_1-E_2-E_3.
\]
Their Gram is negative \(E_6\), determinant3, and negative definite by its
six signed principal minors. To check integral fullness, write any kernel
vector as \(aH+\sum b_i E_i\), where \(3a+\sum b_i=0\). Subtract
\(a(H-E_1-E_2-E_3)\); the remaining six \(E_i\)-coefficients sum to zero,
and their cumulative sums give integer coefficients of the five differences.
Thus this is the entire primitive lattice, not only an index-unchecked
root sublattice.

The ambient lattice is unimodular, but the orthogonal sum
\(\mathbf Zh\oplus h^\perp\) has index3. Its determinant is
\(3\cdot3=9\). A rational orthogonal decomposition does not give an
integral splitting, particularly at \(\ell=3\). The primitive discriminant3
does not contradict the full generator lattice discriminant1 or the source's
2-adic claim. This is a useful hostile control for integral-period transport.

## Actual plane relations and full rational-function compiler

There are45 rational points on this cubic, independently enumerated. The
tangent plane at \([p]\) has literal form \(\sum p_i^2 x_i\). Each contains
three actual generator lines. For every one of the45 planes, the constructor
parametrizes the plane, restricts the cubic polynomial, restricts the actual
line ideals, and verifies the exact polynomial identity
\[
F|_{\mathbf P^2}=u\,l_1l_2l_3,\qquad u\in k^\times,
\]
with three distinct linear factors. The scheme divisor is therefore the sum
of the three reduced lines with multiplicity1. This proves the Chow relation
\(h=L_1+L_2+L_3\), without turning an observed class equality into an assumed
geometric relation.

For instance, tangent plane0 is \(x_2+x_3=0\), on which
\(F=x_0^3+x_1^3=(x_0+x_1)(x_0+w x_1)(x_0+(w+1)x_1)\).
The corresponding line IDs are18,21,24. For any other tangent plane form
\(t_i\), the rational function \(t_i/t_0\) has divisor equal to the
difference of the two actual triples. These44 literal principal divisors
provide a matrix of integer relations in \(\mathbf Z^{27}\).

Restrict this matrix to the20 unmarked coordinates. Exact integer row
operations produce the20-by20 identity and24 zero rows. Every pivot is1;
the evidence retains the integer recipes in the44 plane ratios, with largest
absolute coefficient3. Thus these actual principal divisors generate the
ENTIRE integral kernel of the full class comparison. The full relation basis
is \(L_j-\sum_i C_{ji}B_i\) for each unmarked \(j\). It is primitive
because its unmarked block is the identity.

Given any literal vector \(r\in\mathbf Z^{27}\), the compiler first computes
all seven class coordinates \(rC\). A nonzero coordinate is a genuine
obstruction to a principal divisor on this receiver. If \(rC=0\), its
unmarked coefficients select an integer combination of the20 retained
recipes. The result is an explicit homogeneous degree-zero rational function
\[
f=\prod_{i=1}^{44}(t_i/t_0)^{n_i}
\]
with literal numerator/denominator forms and exponents, and the code checks
\(\operatorname{div}(f)=\sum_j r_jL_j\) exactly. The zero relation returns
the constant function. No characteristic-zero cycle producer is needed.

The line-generated subgroup of \(\mathrm{CH}^1(X)\) is consequently
\(\mathbf Z^7\), with exactly these20 primitive relations and no hidden
line-supported torsion: a Chow relation has zero cycle coordinates, and every
such coordinate relation has just been emitted as a principal divisor.
Full numerical saturation proved above does not silently identify the entire
Picard group with this subgroup. Nor does a principal divisor over \(\mathbf
F_4\) supply an oriented real singular chain in a complex fibre.

## Source adjudication and remaining debt

The primary source is *An explicit form of the standard conjecture of Hodge
type for Hermitian varieties, with p-adic applications*, mirrored as
`../poly-assist/sources/arxiv/2610.01731/source/HodgeStd-padic.tex`, SHA256
`d702e389ce394a0dad7433f2e88480957a4f9e917203e5ab9bbb9fceb96ddb8d`.
The mirror lacks an arXiv version suffix; no version number is inferred.
Its exact intersection derivation, lines905–1034, agrees with the native
surface normal-bundle calculation. Its spectrum/span argument,
lines1447–1548, agrees with the independent small receiver reconstruction.

The general p-adic section, lines1832–1940, has distinct dependencies:

- Tame Fermat character multiplicities over characteristic \(p\nmid q+1\)
  are imported through an asserted extension of complex eigensheaf results;
  this needs its own proof review before a general native adapter.
- Diagonal-torus characters split over Witt vectors because the torus order
  and stabilizer orders are prime to \(p\). The trace identity bounds a
  character pairing valuation by \(\nu m\), for \(q=p^\nu\).
- The global integral inclusion \(q^m\mathrm N^m(X)\subset\Lambda\) also
  uses Shimada's imported fact that \(\mathrm N/\Lambda\) is a finite
  \(p\)-group. The p-part trace bound alone does not prove that inclusion
  at every prime or give an exact index.

On our \(q=2,m=1\) receiver the general bound allows a factor2, but the
actual seven-line lattice is already unimodular and saturated. Hence the
bound is strict here. We reconstruct this case directly rather than promoting
the general source theorem. Finite-cover descent remains guarded by an
actual finite morphism, its degree, pull/push compatibility and coefficient
localization; no such new cover is constructed in this lane.

The strongest follow-ups are an actual marked geometric map relating this
line/principal-divisor presentation to another receiver, and a genuinely new
higher-dimensional Hermitian lattice where p-adic elementary divisors can be
nontrivial. Returning to this cubic's rational span alone is exhausted.

## Validation and callable boundary

`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python -m unittest discover -s tests -p test_theory349_hermitian.py -v`
passes seven tests. They reconstruct point/intersection incidence independently,
check the seven-generator saturation and six-generator rank trap, all45
reduced factorizations, each20 rational-function divisor, an arbitrary large
signed relation, the primitive integral root expansion, and receiver/field/
Tate/sign/authority guard rejection. The evidence generator rechecks the exact
primary source hash. Sage was unnecessary; its sandboxed wrapper failed a
mount before execution, so all successful validation is standard-library-only.

Four packet modes are callable: `line-lattice`, `plane-divisor-relation`,
`primitive-lattice`, and `line-relation-compiler`. Their packet fields retain
the actual \(\mathbf F_4\) equation, etale \(\mathbf Q_3(1)\) comparison,
integral numerical lattice, intersection sign, and promotion guard. This is
a portable native construction; root-owned search publication must bind it
before it becomes an active current-search route.
