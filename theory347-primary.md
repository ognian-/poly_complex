# Theory347 primary receiver mathematics

Baseline `03b41f7af7ad094b7f20c257a9759e152f1850d6`. This record resolves
three bounded source-to-receiver tests after the fresh Theory347 blind packet
was frozen. The claims below have receiver-local proofs and bounded executable
certificates. Source claims, these proofs, computational checks, and formal
verification remain separate authority classes. `automatic_promotions=0`.

The executable file is [apoly/theory347_primary.py](apoly/theory347_primary.py),
the independent controls are [tests/test_theory347_primary.py](tests/test_theory347_primary.py),
and the full addressed evidence is [theory347-primary-evidence.json](theory347-primary-evidence.json).
The evidence stores actual cochains, fillings, primitives, period coordinates,
PBW polynomials, differential matrices, projector matrices and hostile
residuals. It is not a digest-only construction receipt.

All three read-only source mirrors were retrieved on 2026-10-02. The source
archive hashes, independently checked against the actual mirrored archives,
are `44f2d3a5b22eafb71e0151115b9b65409e0167b903988145ff11304b2dd6fac7`
for 2610.02987,
`9c869a2209b65fac326d205da862d32d2bd187f303b330b792d30c9dd4395673`
for 2609.37610, and
`b043dd8050094d4691dd68d9f36e52cde2e3e56128780fd638070ce33c537edc`
for 2610.01948. The mirror metadata does not provide a version suffix;
the archive and exact TeX content digests pin the actual examined versions.

## 1. Integral correction on the attached marked cubical dual

The receiver is exactly Theory345's marked, oriented cubical three-skeleton
of the period-three four-torus. Its attached chain ranks are

\[
(\operatorname{rank}C_0,\operatorname{rank}C_1,
  \operatorname{rank}C_2,\operatorname{rank}C_3)=(81,324,486,324),
\qquad C_4=0.
\]

Use the existing integral maps `projection`, `inclusion`, and `contraction`,
denoted \(p,i,H\). In degrees \(0,1,2\), their retained identity is

\[
  1-ip=\partial H+H\partial,\qquad pi=1.
  \tag{1}
\]

The coordinate minimal complex has zero differential. Its basis in degree
\(k\leq2\) is the increasing axis subsets \(I\) of size \(k\), and \(i(I)\)
is the oriented primitive coordinate torus with exactly \(3^k\) cells. The
marked norm is the cell-basis \(\ell^1\) norm on chains and its dual
\(\ell^\infty\) norm on cochains. Each actual \(\partial_k\) column has
\(2k\) distinct faces, so \(\|\partial_k\|_1=2k\).

**Exact lifting-volume theorem for this receiver.** For every subfield
\(F\subset\mathbb R\), and \(k=1,2\),

\[
                 L_k^F(C)=\frac1{2\cdot3^k}.
                 \tag{2}
\]

Proof of the upper bound. Given an \(F\)-cocycle \(z\), let
\(\beta_I=z(i(I))\). Choose \(c_I\in[-1/2,1/2)\) with
\(\beta_I-c_I=n_I\in\mathbb Z\). Define the flat cochain \(g\) by assigning
\(c_I/3^k\) to **every** addressed \(I\)-cell, regardless of its origin.
Opposite faces have equal values, hence \(\delta g=0\), and
\(g(i(I))=c_I\). The seam cochain \(p^*n\) is integral. Therefore

\[
 w=z-g-p^*n
 \quad\text{is a cocycle with }i^*w=0.
\]

Dualizing (1) gives \(w=\delta H_{k-1}^*w\). Thus \([z-g]\) has the integral
representative \(p^*n\), so \(\pi([g])=\pi([z])\), where
\(\pi:F\to F/\mathbb Z\). Every class in the image of \(\pi\) consequently
has such a lift with \(\|g\|_\infty\leq1/(2\cdot3^k)\). Only attached
\(H_0,H_1,H_2\) enter this argument.

For the lower bound, take one coordinate torus and the class with its period
equal to \(1/2\bmod\mathbb Z\), realized by the above flat rational cocycle.
Every representing lift has period \(1/2+n\) on that same primitive cycle.
Its absolute value is at least \(1/2\). Since the cycle has
\(\ell^1\)-norm \(3^k\), duality forces
\(\|g\|_\infty\geq1/(2\cdot3^k)\), proving equality. This lower bound uses
the integral period lattice, rather than a rational-rank proxy.

**Explicit correction theorem.** Supply \(f\in C^k(C;F)\), together with an
actual integral cochain \(f'\) satisfying \(\delta f'=\delta f\). Put
\(z=f-f'\), construct \(g,n,w\) as above, and put

\[
 h=-H_{k-1}^*w,\qquad
 \widetilde h=\operatorname{center}(h)\in[-1/2,1/2)^{C_{k-1}},\qquad
 \widetilde f=f-g+\delta\widetilde h.
 \tag{3}
\]

Here `center` subtracts an integer independently at each marked coordinate.
Since \(\delta h=-w\), we have
\(f-g+\delta h=f'+p^*n\), which is integral; replacing \(h\) by
\(\widetilde h\) changes it by an integral coboundary. Moreover,
\(\delta\widetilde f=\delta f\) because \(\delta g=0\) and \(\delta^2=0\).
The explicit fixed-basis estimate is

\[
 \|\widetilde f-f\|_\infty
 \leq \|g\|_\infty+\|\delta^{k-1}\|_\infty\|\widetilde h\|_\infty
 \leq k+\frac1{2\cdot3^k}.
 \tag{4}
\]

Thus the executable degree-one bound is \(7/6\), and the degree-two bound
is \(37/18\), with no epsilon loss: this particular flat representative
attains the non-strict lifting estimate. The implementation is rational
and checks the supplied witness against the actual dual differential before
constructing any correction. The proof works for every real subfield because
centering subtracts integers and the only denominators introduced are
\(3^k\).

The frozen positive inputs have nonzero coboundaries. They retain respectively
324 and 486 entered cochain coordinates and 447 and 315 nonzero coboundary
coordinates. Their exact correction errors are \(124/117\leq7/6\) and
\(21/13\leq37/18\). All 891 columns needed for (1) are checked, and the test
suite independently reconstructs the signed actual incidence matrices.

**Hostile receiver and falsifier.** Let \(C_k=C_{k+1}=\mathbb Z\) and
\(\partial_{k+1}=[2]\). The rational cochain \(f=1/2\) has integral-valued
\(\delta f=1\), but the integral coboundary image is \(2\mathbb Z\).
There is no integral filling. Candidate witnesses \(0,1,-1,100\) are rejected;
the obstruction is parity for all possible integral witnesses, not merely
this finite list. The implementation never treats integral-valuedness as
the integral-coboundary producer. Wrong native witnesses, floats, booleans,
and extension to degree three are rejected. Degree three would require its
own full top-period lattice and dual splitting; applying the minimal
four-torus contraction there would insert absent four-cell data.

The selected source is `2610.02987`, `chainext.tex:956–970,978–1029`, SHA256
`19320b5a9e407e208de3645e6a211013f408842d79842106e50854df749850d4`.
The corresponding advisory card is
`literature/october-2026-high-value/mechanisms/batch-0078-wave-priority-a-v1.jsonl:1`.
The actual source proof was read independently. Its existence statement is
now instantiated with a native integral witness checker, a finite sharp
lifting-volume producer, and an explicit quotient primitive. Equation (2)
is the receiver-local improvement, not a claimed bound on arbitrary complexes.

## 2. A field-guarded, sign-aware exterior/PBW syzygy segment

Declare a field \(K\); the executable cases are
\(\mathbb Q,\mathbb F_2,\mathbb F_3,\mathbb F_5\). No algebraic closure is
needed for this independently reconstructed finite example. Define

\[
 N=K\langle x,y\rangle/(yx+xy),\qquad
 E=N/(x^2,y^2),\qquad x<y\text{ in standard words}.
\]

The PBW standard monomial is \(x^a y^b\), and its multiplication is

\[
 (x^a y^b)(x^c y^d)=(-1)^{bc}x^{a+c}y^{b+d}.
 \tag{5}
\]

A declared degree-lex monomial order and the displayed generator order may
be used to interpret leading terms, but completeness below is proved by
coefficient equations and finite linear algebra, without invoking a generic
Schreyer-order theorem. For canonical terms the left quotient contains the
inverse of the sign in (5). In particular

\[
       \operatorname{lquot}(xy,x)=-y,\qquad (-y)x=xy.
       \tag{6}
\]

All modules are **left** modules. If a basis image has coefficient \(u\), an
input coefficient \(v\) contributes \(vu\), preserving that order. The
displayed arrays specify basis images by columns. They are not interpreted
as ordinary right-linear column-matrix application.

The following graded segment is explicit:

\[
 K\leftarrow E\xleftarrow{d_1}E(-1)^2
 \xleftarrow{d_2}E(-2)^3\xleftarrow{d_3}E(-3)^4,
\]

\[
 d_1=(x\ y),\qquad
 d_2=\begin{pmatrix}x&y&0\\0&x&y\end{pmatrix},\qquad
 d_3=\begin{pmatrix}x&y&0&0\\0&x&y&0\\0&0&x&y\end{pmatrix}.
 \tag{7}
\]

The map \(E\to K\) is augmentation. Each composition vanishes: the three
forms appearing are \(x^2\), \(y^2\), and \(yx+xy\). Keeping only
anti-commutation without the square relations would make the first and last
columns fail.

Here is a direct exactness proof, retaining all useful coefficient equations.
Write \(a=a_0+a_xx+a_yy+a_{xy}xy\), and similarly for the other coefficients.
Then

\[
 d_1(a,b)=a_0x+b_0y+(-a_y+b_x)xy.
\]

Consequently \(\ker d_1\) has dimension five and basis

\[
 xe_1,\quad ye_1+xe_2,\quad ye_2,\quad xye_1,\quad xye_2.
\]

The first three are the columns of \(d_2\). Multiplying its first column by
\(y\) gives \(-xye_1\), and multiplying its last by \(x\) gives \(xye_2\),
so \(\operatorname{im}d_2=\ker d_1\).

Next

\[
 d_2(a,b,c)=(ax+by,\ bx+cy).
\]

Its kernel conditions are
\(a_0=b_0=c_0=0\), \(b_x=a_y\), and \(c_x=b_y\). The seven-dimensional
kernel has basis

\[
 xe_1,\quad ye_1+xe_2,\quad ye_2+xe_3,\quad ye_3,
 \quad xye_1,\quad xye_2,\quad xye_3.
\]

The first four are exactly the columns of \(d_3\). Their left multiples
generate the final three: use \(y\) on the first, \(x\) on the second,
and \(x\) on the fourth. Hence \(\operatorname{im}d_3=\ker d_2\).
Also \(\operatorname{im}d_1=(x,y)=\ker(E\to K)\), of dimension three.
The finite exact segment therefore has image ranks \(3,5,7\). This proof
works in characteristic two as well, with the negative signs read in the
declared field and the square relations still retained. It does not assert
exactness at the final \(E(-3)^4\) without another differential.

**Actual augmented PBW lifts.** In \(N\), use the presentation
\((x,y,x^2,y^2)\), including the whole square-relation ideal in the target.
The three exact lifted syzygies are

\[
 (x,0,-1,0),\qquad (y,x,0,0),\qquad (0,y,0,-1).
 \tag{8}
\]

Their presentation images are zero already in \(N\). Projecting the first
two coordinates modulo \((x^2,y^2)\) gives exactly the three columns of
\(d_2\). The displayed \(d_3\) then resolves their finite exterior relation
space by the independent proof above. We do not need to claim that (8) is
the entire PBW syzygy Groebner basis.

**Falsifiers.** The reversed-sign column \((y,-x)\) has image
\(yx-xy=-2xy\) over \(\mathbb Q\), so an unsigned left quotient is detected.
In characteristic two this falsifier vanishes; the evidence explicitly
records that the sign control cannot distinguish signs there. Removing the
square coordinates from (8) leaves \(x^2\) and \(y^2\) as nonzero PBW
residuals. An integral coefficient tag, reversed variable order, right-module
tag, or missing square relation does not bind the field-guarded interface.

The source is `2609.37610`, `main.tex:121–147,339–350,449–491`, SHA256
`95aefc7311c07629f09b3612f3fd87bfe9e05bcf164ac01fb1db35f9d8450947`,
with advisory card
`literature/october-2026-high-value/mechanisms/batch-0036-wave-priority-a-v1.jsonl:1`.
Those selected definitions, quotient theorem, and local cancellation argument
were read. The source's generic algorithm correctness still imports another
proof; this record proves its own finite receiver instead. No generic
integral Schreyer theorem, full resolution algorithm, Singular implementation,
or BGG-to-geometric receiver is supplied or promoted.

## 3. Complementary G,X,Y on the existing module diagrams

First reconstruct the algebra over a unital ring \(R\), without assuming
commutativity. Matrices represent homomorphisms of free **right** \(R\)-modules.
Suppose

\[
 F|_{\ker A}:\ker A\overset\sim\longrightarrow R^k,
 \qquad R^n=\operatorname{im}A\oplus\operatorname{im}E,
 \qquad E\text{ injective}.
 \tag{9}
\]

Let \(X\) be the inverse of the first map, included in \(R^n\). Then
\(AX=0,FX=1\). Every \(v\) decomposes as
\((v-XFv)+XFv\in\ker F+\ker A\); the intersection is zero because
\(w\in\ker A\) implies \(XFw=w\). Thus \(R^n=\ker F\oplus\ker A\).

The restriction \(A_0:\ker F\to\operatorname{im}A\) is injective by that
intersection property. It is surjective because an arbitrary \(Av\) equals
\(A(v-XFv)\). For the unique decomposition \(v=a+Ec\) from (9), define
\(Gv=A_0^{-1}a\) and \(Yv=c\). These are right-linear maps. Directly,

\[
 AX=0,\quad FX=1,\quad FG=0,\quad GE=0,\quad YA=0,\quad YE=1,
 \quad AG+EY=1,\quad GA+XF=1.
 \tag{10}
\]

The first sum decomposes the codomain into image and complement; the second
decomposes the domain into \(\ker F\) and \(\ker A\). Both pairs are
orthogonal idempotents. This proof requires every condition in (9) and uses
no division, determinant, positivity, rank test or commutation of ring
entries. With \(A,E,F\) fixed the construction is determined; its inputs
can themselves depend on retained normalization choices.

**Actual representable/standard diagram.** On Theory345's existing
\(P_2([2])\), retain ordered basis `id2,c1,c2`, quotient
\(q=(1,0,0)\), and normalization section
\(j=(1,a,b)^T\) with \(a+b=-1\). Since \(qj=1\), define

\[
 P=jq,\quad Q=1-P,\qquad
 A=G=Q,\quad E=X=j,\quad F=Y=q.
 \tag{11}
\]

Then \(\ker Q=\operatorname{im}j\), \(\operatorname{im}Q=\ker q\), and
\(R^3=\ker q\oplus\operatorname{im}j\). These facts prove all of (9),
including injectivity of \(j\), and (10) follows by multiplying \(qj=1\).
At object `[1]`, \(P_2\) has basis `s`, the standard quotient is zero,
and \(A=G=1\). The actual seven category arrows act by literal
postcomposition. In particular `s` has row \((1,1,1)\), so
\(sj=1+a+b=0\), while the two injections land in the singular `c1,c2`
coordinates, which \(q\) kills. Therefore (11) is natural on the actual
representable/standard functor diagram. The certificate verifies all seven
arrow equations separately for each of the four native
\(R=\mathbb F_2[\epsilon]/(\epsilon^2)\) choices.

The universal construction (11) also works over an arbitrary unital ring:
choose any \(a\) and put \(b=-1-a\), preserving matrix order. The executable
noncommutative control takes \(R=M_2(\mathbb F_2)\), verifies a pair of
noncommuting elements, all of (10), and the reconstruction on all 4096 vectors
of \(R^3\). This is a separate coefficient control, not an undeclared
replacement of the native dual-number diagram.

**Off-diagonal summand.** On the existing two-dimensional target diagram,
take \(j=(1,1)^T\) and \(q=(b,a)\) in the native characteristic-two ring.
Again \(qj=a+b=1\), so (11) applies with \(n=2\). Its image is the retained
free summand spanned by \(i_1-i_2\). Changing the normalization changes the
coordinate projection, while the image stays fixed. The nonzero
\(\operatorname{Hom}(\Delta_2,\Delta_1)\) is preserved.

**Parallel obstruction and falsifier.** The existing presentation
\(D=(1,0)\) has sections \(S_k=(1,k)^T\). For each chosen \(k\), use (11)
with \(j=S_k,q=D\); its eight identities hold. But the actual parallel
arrows

\[
 T_h=\begin{pmatrix}1&0\\h&0\end{pmatrix},\qquad h=0,\epsilon,
\]

force \(T_hS_k=S_k\) exactly when \(k=h\). Their individual compatible
fibres are \(\{0\}\) and \(\{\epsilon\}\), with empty intersection. The
certificate stores these residual vectors for every chosen \(k\), so the
modulewise projector construction cannot silently produce a simultaneous
diagram section. Replacing the leading coordinate of \(X\) by zero also
fails the exact \(FX=1\) splitting guard. No canonical selector or
core-groupoid Hom-orthogonality follows.

The independently read source is `2610.01948`,
`2026-10-01_Invertible_sums_arXiv.tex:221–284`, SHA256
`e63437b367cca0b3342f71321775d87809c3129fe5da51c46fc5faa2e3ee0555`.
The exact corresponding advisory card is
`literature/october-2026-high-value/mechanisms/batch-0072-searchable-n-v1.jsonl:1`.
The similarly numbered priority-b file begins with another paper; this
record pins the actual `2610.01948` card and raw source.

## Executable boundary, validation and successor

The module exports `INPUT_SORT`, `OUTPUT_SORT`, `MODES`, `fixture(mode)`,
`receive_packet(packet)`, and `certificate()`. The three modes are
`integral-correction`, `exterior-syzygy`, and `chosen-projectors`. The first
accepts exact addressed rational cochains and an actual integral witness,
checking both against the frozen native dual. The other two instantiate
the named constructions and reject changed field, variance, order or square
guards. No packet can supply a theorem assertion in place of a construction.

Validation commands:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly:tests python3.14 -m unittest test_theory347_primary -v
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python3.14 apoly/theory347_primary.py --output theory347-primary-evidence.json
```

Nine tests pass. The tests independently rebuild cubical incidences and
exterior word signs, check every differential composition on every exterior
basis coefficient, verify both positive correction problems, and exercise
all three literal interfaces. The evidence checks 891 split columns, four
coefficient fields, 28 native category naturality equations, all retained
parallel choice fibres, and the noncommutative 4096-vector control. These
are bounded exact checks accompanying the written proofs; no Lean formal
verification is claimed. Recurrent halo, corpus and trajectory publication
is integrated by the campaign root; this packet makes no standing-client
promotion.

The strongest successor is a **top-degree integral-period producer for the
actual three-skeleton**, whose \(H^3\) rank is 84 rather than the full
four-torus's rank four. Its primitive basis, dual norm control, and retained
80 additional top classes must be constructed before extending (2)–(4).
Other residuals are a reviewed generic field-relative Groebner constructor
for larger exterior presentations, and a diagram compatibility solver for
chosen complements that exposes the empty parallel fibre. None is closed
by the finite constructions here. Algebraic-cycle realization, source-native
BGG geometry, arbitrary diagram normalization, and standing Floer/global/
Hodge benchmark obligations remain unchanged.
