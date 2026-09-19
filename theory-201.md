# Theory 201 -- The equivariant trace--Hecke--Frobenius complex

Theory 201 comprises Works 18401--18880.  It constructs an exact rank-one
meeting of equivariant cellular spectra, spherical Hecke theory, finite
Frobenius cohomology, and finite planar/bar computations.  Affine-Hecke and
local-packet structures enter as guarded interfaces rather than completed
correspondences.

The organizing object is a typed fibration

\[
  (\text{action/incidence carrier},\text{operator},\text{trace},
   \text{grading},\text{coefficient},\text{authority})
  \longrightarrow \text{semantic observers}.
\]

Changing a chart is valid only when the operator, normalization, grading,
coefficient wall, and first information loss are transported explicitly.

## 1. Bass--Serre cellular spectrum

Let \(\Gamma=C_m*C_n\), with \(m,n\geq2\), act on its Bass--Serre
\((m,n)\)-biregular tree.  For the equivariant cellular differential

\[
 d:C_1^{(2)}\longrightarrow C_0^{(2)},
\]

the von Neumann dimensions are

\[
 \dim_\Gamma C_1^{(2)}=1,
 \qquad
 \dim_\Gamma C_0^{(2)}=\frac1m+\frac1n.
\]

The group is infinite, so \(b_0^{(2)}=0\).  Euler--Poincare gives

\[
 b_1^{(2)}=1-\frac1m-\frac1n.
\]

Polar decomposition identifies the positive spectral projections of
\(d^*d\) and \(dd^*\), including their von Neumann traces.  Consequently

\[
 \boxed{
 \mu_{d^*d}
 =\left(1-\frac1m-\frac1n\right)\delta_0
  +\mu_{dd^*}\big|_{(0,\infty)} .}
\]

If \(\mu_m,\mu_n\) are the two rooted vertex-Laplacian measures, then

\[
 \mu_{dd^*}=\frac1m\mu_m+\frac1n\mu_n.
\]

Thus the earlier \(1/6\) result for
\(\operatorname{PSL}_2(\mathbb Z)\cong C_2*C_3\) is now the zero-frequency
part of a complete spectral law.

For the resolvent convention \((z-L)^{-1}\), the two cavity functions obey

\[
 h_m=\frac1{z-m-(m-1)h_n},
 \qquad
 h_n=\frac1{z-n-(n-1)h_m},
\]

and

\[
 G_m=\frac1{z-m-mh_n},
 \qquad
 G_n=\frac1{z-n-nh_m}.
\]

The vertex and edge Stieltjes transforms are therefore

\[
 S_0=\frac{G_m}{m}+\frac{G_n}{n},
 \qquad
 S_1=\frac{1-1/m-1/n}{z}+S_0.
\]

Writing

\[
 s_{\max}=(\sqrt{m-1}+\sqrt{n-1})^2,
\]

the bottom of the positive Laplacian spectrum is

\[
 \lambda_-=
 \frac{m+n-\sqrt{(m-n)^2+4s_{\max}}}{2}.
\]

It vanishes precisely for \((m,n)=(2,2)\).  Thus the infinite-dihedral
line has Novikov--Shubin exponent one under the campaign convention, while
all other clients have an isolated zero atom and a positive gap.

## 2. Bruhat--Tits and spherical Hecke spectrum

The building of \(PGL_2(\mathbb Q_p)\) is the \((p+1)\)-regular tree.  With
\(K=PGL_2(\mathbb Z_p)\), \(\operatorname{vol}(K)=1\), and adjacency
operator \(A\), the normalized spherical generator is

\[
 T=\frac{A}{\sqrt p}.
\]

Its spectral measure is supported on \([-2,2]\) and has density

\[
 \boxed{
 d\mu_p(t)=
 \frac{(p+1)p\sqrt{4-t^2}}
 {2\pi((p+1)^2-pt^2)}\,dt.}
\]

The radial Hecke recurrence is

\[
 T_1^2=T_2+(p+1)T_0,
 \qquad
 T_1T_r=T_{r+1}+pT_{r-1}\quad(r\geq2).
\]

This gives an exact adapter from the rooted orbit trace to the spherical
Plancherel functional.  It does not construct a local Langlands parameter.

For the tree Laplacian \(L=(p+1)I-A\), the positive spectral gap is

\[
 p+1-2\sqrt p>0.
\]

Integrating \(\log(p+1-x)\) against the Kesten measure, equivalently
integrating the algebraic cavity transform and fixing the large spectral
parameter constant, gives the regular-tree entropy identity

\[
 \log\det_\Gamma L
 =p\log p-\frac{p-1}{2}\log(p^2-1).
\]

Hence

\[
 \boxed{
 \det_\Gamma L=
 \frac{p^p}{(p^2-1)^{(p-1)/2}}.}
\]

Independent quadrature checks this formula for \(p=2,3,5\).  This is an
operator determinant, not yet an \(L^2\)-torsion theorem: no acyclic chain
complex and alternating determinant combination has been supplied.

Size-\(N\) radial Jacobi truncations agree with the infinite rooted measure
through moment \(2N-1\).  They are Gaussian-quadrature models, not finite
regular covers.  Finite-cover determinant approximation still requires a
deck-group tower and uniform control of the small spectrum.

## 3. Finite planar bars, Jones closure, and the Catalan relation residual

The campaign constructs normalized augmentation-bar complexes for
\(TL_2(\delta)\) and \(TL_3(\delta)\).  The boundary multiplies adjacent
augmentation-ideal diagrams with alternating signs.  Associativity gives
\(d^2=0\), checked on every constructed basis word.

At \(\delta=2\), the tested positive bar homology vanishes through degree
four for \(TL_2\) and degree three for \(TL_3\).  At \(\delta=0\), the
one-dimensional \(TL_2\) augmentation ideal has one class in every tested
positive degree.  For \(TL_3\), the tested Betti dimensions remain zero but
the counting-Laplacian moments change.  Thus the spectral observer detects a
wall invisible to these low Betti dimensions.

These are finite augmented-algebra shadows.  A native subfactor client still
needs the tube algebra, its canonical trace, a Hilbert-module completion, and
a closed adjointable bar boundary.

The Kauffman-bracket representation

\[
 \sigma_i\longmapsto A1+A^{-1}e_i,
 \qquad
 \sigma_i^{-1}\longmapsto A^{-1}1+Ae_i
\]

with \(\delta=-A^2-A^{-2}\), closure, and writhe normalization computes
explicit unknot, Hopf, and trefoil Laurent polynomials.  Positive Markov
stabilization and both unknot stabilizations pass exactly.  The polynomial
remains a lossy observer of the planar standard invariant.

Most importantly, Theory201 compares relations rather than cardinalities in
the Catalan bijection

\[
 \{K_7\text{ vertices}\}
 \longleftrightarrow
 \{TL_6\text{ noncrossing basis diagrams}\}.
\]

The two relation graphs have:

\[
\begin{array}{c|c}
\text{relation sector}&\text{edges}\\ \hline
K_7\text{ rotations}&330\\
TL_6\text{ single-generator relations}&476\\
\text{intersection}&210\\
\text{rotation only}&120\\
TL\text{ only}&266.
\end{array}
\]

The 210 common edges form a connected spanning graph on all 132 vertices.
Therefore the adapter transports global navigability, but neither local
relation system.  This is stronger than a set bijection and weaker than an
incidence or chain equivalence.  It advances the Theory193 support-complex
port to vertices and common edges; a facet-to-bar chain map remains open.

## 4. Finite Deligne--Lusztig and Frobenius towers

For rank one the campaign uses the curve

\[
 X=\mathbf P^1\setminus\mathbf P^1(\mathbb F_q).
\]

For every \(r\geq1\),

\[
 \#X(\mathbb F_{q^r})=q^r-q,
 \qquad
 Z(X,t)=\frac{(1-t)^q}{1-qt}.
\]

The compact-support sequence for the punctured projective line gives

\[
 H_c^0=0,
 \qquad
 H_c^1\cong
 \operatorname{Fun}(\mathbf P^1(\mathbb F_q))/\mathbf1,
 \qquad
 H_c^2\cong\mathbb Q_\ell(-1).
\]

Thus \(H_c^1\) is the \(q\)-dimensional Steinberg representation.  Under the
point-count Frobenius convention used here, its eigenvalues are \(q\) copies
of one and \(H_c^2\) has eigenvalue \(q\).  The trace formula becomes

\[
 -\operatorname{Tr}(F^r|H_c^1)
 +\operatorname{Tr}(F^r|H_c^2)=q^r-q.
\]

The complete projective-line adjacency operator separately realizes

\[
 (T-q)(T+1)=0,
\]

the \(A_1\) Hecke relation.  Exhaustive \(GL_2(\mathbb F_q)\) enumeration for
\(q=2,3,5\) verifies the Steinberg character norm.

This corrects two proposed identifications.  \(GL_2\) has Weyl group
\(S_2\), not \(S_3\), so it cannot reproduce Theory160's \(A_2\) braid
client.  Finite Lusztig series are not local \(L\)-packets.

The correct \(A_2\) control is the complete flag variety \(Fl_3\).  It has

\[
 \#Fl_3(\mathbb F_{q^r})
 =(q^{2r}+q^r+1)(q^r+1)
 =1+2q^r+2q^{2r}+q^{3r}.
\]

Its even cohomological multiplicities are

\[
 (1,2,2,1),
\]

the Weyl-length distribution of \(S_3\).  At \(q=2,r=1\), the count is 21,
so Theory160's Fano flags are precisely the first rational fibre of this
Frobenius tower.  At \(q=3\), the count is 52, supplying a non-Fano control.

The flag variety is projective \(G/B\); it is not the open Coxeter
Deligne--Lusztig variety.  The campaign fills the count/cohomology,
Weyl/Betti, and finite-Hecke faces of the comparison square.  A sheaf-level
intertwining functor remains the open face.

## 5. Affine Hecke, depth, phases, and packet interfaces

The affine \(A_1\) Hecke algebra is constructed on alternating words in the
infinite-dihedral generators.  At \(q=2,3\), 729 bounded associativity
triples and both quadratic laws pass.  No finite braid relation is imposed.

Two coefficient walls are separated:

\[
 \ell=p
 \quad\text{(the elementary \(\ell\)-adic coefficient wall)},
\]

and

\[
 \ell\mid q+1
 \quad\text{(collision of the Hecke roots \(q\) and \(-1\))}.
\]

Either can occur without the other.

The integral congruence tower satisfies

\[
 |SL_2(\mathbb Z/p^r)|=p^{3r-2}(p^2-1),
\]

so every positive-depth successive ratio is \(p^3\).  This is a
hyperspecial integer-depth shadow, not the full rational Moy--Prasad
filtration.  Quadratic Gauss sums add an orthogonal phase receiver satisfying
\(|\sum_x e^{2\pi i x^2/p}|^2=p\); divided-power incidence counts do not
contain that phase.

Formal degree is typed as Plancherel atom mass for a square-integrable
representation after fixing Haar measure.  The constructed spherical
principal-series measure is continuous and supplies no such atom.

The Harris--Kaletha--Weinstein interface is retained in its conditional
form: Mantovan cohomology has a packet-multiplicity expression plus a virtual
error whose character vanishes on the elliptic locus, after the stated
forgetting and under refined local Langlands Conjecture G.  Equality on
elliptic trace forms is equality in a quotient, not equality of global
Grothendieck classes.  A finite \(S_3\) character control exhibits a
two-dimensional kernel of elliptic evaluation.

No native Weil-group action, refined packet constructor, or local-shtuka
cohomology receiver is claimed.

## 6. Atlas and search consequence

Theory201 publishes fourteen typed coordinates and ten coordinate morphisms.
The six common-driver searches cover Bass/Bruhat, tube/K7/Jones,
\(A_1/A_2\) Frobenius, spherical/affine Hecke, Frobenius/packet, and a
three-way trace--Hecke--Frobenius chart.  The last returns 64 strict and 55
multi-input proposals.  Twenty candidates are manually adjudicated; none is
promoted by search itself.

The append-only atlas records four exact transition faces:

1. vertex/edge positive cellular spectrum;
2. rooted tree trace/spherical Plancherel;
3. extension-field counts/Frobenius traces;
4. the connected \(K_7/TL_6\) relation spine.

It also retains three central open horns:

1. analytic tube completion;
2. affine-Hecke sheaf realization;
3. Weil-group and packet construction.

Theory201 therefore substantially strengthens the discrete-Lie,
\(L^2\)-invariant, planar/Jones, and finite Langlands-precursor lines without
claiming higher-rank superrigidity, subfactor tube spectra, or local
Langlands.

> **Freeze evidence, not ontology.**
