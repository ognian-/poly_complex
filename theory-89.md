# Theory 89 — reflected matrix--tropical incidence geometry

Status: proved for the simple scalar \(A_3\) matrix/reflection model, source
mass on finite loop-free scalar quivers, global source flow on scalar
forests, and the finite valued-polynomial and tropical controls stated below.
No higher-rank matrix-flow theorem, autonomous flattened flow, complete
derived reflection action, perfectoid/condensed realization, or ambient
Kähler conjecture is claimed. Date: 2026-09-07.

## 1. Source curvature and flattened curvature form a split observer pair

Let \(Q\) be a simple loop-free scalar quiver, let
\(R_e=x_eE_{t(e),h(e)}\), put \(\beta_e=|x_e|^2\), and let \(B_Q\) be oriented
incidence. The source construction keeps arrows separate:

\[
 K_{\rm src}=\sum_e[R_e^*,R_e]
             =\operatorname{diag}(B_Q\beta).                \tag{89.1}
\]

Adjacency flattening first forms \(T=\sum_eR_e\) and therefore gives

\[
 K_{\rm flat}=[T^*,T]
 =K_{\rm src}+R_{\rm cross},\qquad
 R_{\rm cross}=\sum_{e\ne f}(R_e^*R_f-R_eR_f^*).           \tag{89.2}
\]

Distinct arrows contribute to the first cross term precisely when they
share a tail and to the second precisely when they share a head. Hence
chains have \(R_{\rm cross}=0\), while a live two-arm source fork has endpoint
block

\[
 \begin{pmatrix}0&u\\\bar u&0\end{pmatrix},\qquad
 u=\bar a b,\qquad |u|^2=pq,\quad p=|a|^2,\ q=|b|^2.        \tag{89.3}
\]

It has rank two and eigenvalues \(\pm\sqrt{pq}\). At a sink the corresponding
block has the opposite sign. If \(P_V(X)=\sum_v e_vXe_v\) is vertex
idempotent pinching, then on every simple scalar \(A_3\) orientation

\[
 P_V(K_{\rm flat})=K_{\rm src},\qquad
 (1-P_V)(K_{\rm flat})=R_{\rm cross}.                      \tag{89.4}
\]

Thus \((K_{\rm src},R_{\rm cross})\) is a lossless Pierce split. Source
curvature is not an approximation to flattened curvature; the two are
different observers with a canonical comparison in this sector.

### Theorem 1 (strict spectral observer tower)

For a live fork, with \(s=p+q\),

\[
 \chi_{\rm flat}(\lambda)=\lambda(\lambda-s)(\lambda+s),   \tag{89.5}
\]

whereas for the source fork

\[
 \chi_{\rm src}(\lambda)
   =(\lambda-p)(\lambda+s)(\lambda-q).                     \tag{89.6}
\]

The sink version reverses all three source eigenvalues. Source diagonal,
flattened spectrum, spectral projectors, and framed phase form a strict
tower. Forks with the same \(p,q\), source diagonal, spectrum, and entry
valuations can have different \(u\) and different endpoint projectors.
Relative phase is gauge-removable on the unframed tree but remains genuine
in a declared vertex frame.

Parallel arrows and higher vertex ranks require arrow-level idempotents;
(89.4) is not promoted beyond its stated simple scalar model.

## 2. Reflection is a three-level structure, not one action

The four orientations of the \(A_3\) graph form a reversible chamber graph
with five undirected sink/source edges and cycle rank two. BGP reflection,
derived reflection, and root reflection live at different levels.

### Theorem 2 (guarded BGP/root/derived atlas)

For dimension vector \((1,1,1)\), only reflection at the middle of a sink or
source fork preserves the dimension vector. Endpoint reflection produces
\((0,1,1)\) or \((1,1,0)\). Away from the zero incoming map, middle reflection
has kernel line

\[
 (a,b)\longmapsto\ker(a\ b)=\langle(-b,a)\rangle.           \tag{89.7}
\]

If \(A\) is the normalized incoming row and \(B\) the normalized kernel
inclusion, then

\[
 A^*A+BB^*=I.                                               \tag{89.8}
\]

This is the finite Hermitian complementary-projection seam behind the
source Kähler comparison. At an endpoint, the vanished underived dimension
is replaced by the two-term object

\[
 [\,k\xrightarrow{\,b\,}k\,].                              \tag{89.9}
\]

Its \(K_0\)-class is zero for every \(b\), but at \(b=0\) both kernel and
cokernel have dimension one; for \(b\ne0\) it is acyclic. The integral root
matrices reproduce the dimension changes and satisfy the \(A_3\) Coxeter
relations. Those relations close root-level higher cells but do not erase
intermediate hearts, rank divisors, or pure-braid histories.

The earned reflection tower is

\[
 \text{BGP kernel/cokernel with rank guard}
 \longrightarrow \text{derived two-term carrier}
 \longrightarrow \text{root/Euler shadow}.                 \tag{89.10}
\]

## 3. Source mass has a graph-wide scalar Lyapunov law

Fix \(z=x+iy\), \(y>0\), put \(r=B_Q\beta\), and set

\[
 \theta_v=\arg(z+r_v),\qquad
 \gamma_v=\cos\theta_v,\qquad
 m(\beta)=\sum_v|z+r_v|.                                   \tag{89.11}
\]

The source metric flow reduces in scalar coordinates to

\[
 (\log\beta)'=B_Q^{\mathsf T}\theta.                       \tag{89.12}
\]

### Theorem 3 (scalar-quiver dissipation and forest convergence)

For every finite loop-free scalar quiver,

\[
 \boxed{
 m'=\sum_e\beta_e
 (B_Q^{\mathsf T}\gamma)_e(B_Q^{\mathsf T}\theta)_e\le0.}
                                                                    \tag{89.13}
\]

The result is edgewise: cosine is strictly decreasing on \((0,\pi)\), so
the two endpoint differences have opposite signs. Equality is exactly

\[
 B_Q\beta=0,\qquad
 \operatorname{Stat}=\ker B_Q\cap\mathbb R_{\ge0}^{Q_1}.   \tag{89.14}
\]

Every trajectory on a finite oriented forest is forward complete and
converges to zero. This removes the partial-shift restriction from
monotonicity and the path restriction from convergence. It does not prove
general cyclic convergence or higher-rank flow.

On all four scalar \(A_3\) orientations, the auxiliary flattened spectral
mass

\[
 m_{\rm flat}=\operatorname{tr}|zI+K_{\rm flat}|           \tag{89.15}
\]

also decreases strictly along the source flow. For a fork this follows from
the spectrum \(\{-s,0,s\}\), strict decrease of \(s=p+q\), and monotonicity of
the resulting scalar spectral expression. This does not produce an
autonomous flattened flow: matrix argument evolution leaves the diagonal
metric locus at first order on every live fork.

Middle sink/source fork flows are conjugate by arm interchange when \(z\) is
purely imaginary. For the same \(z\) with nonzero real part, the analytic
formulas obstruct conjugacy. Static BGP symmetry therefore becomes dynamic
symmetry only with a central-parameter guard.

## 4. The valued tropical layer remembers coefficients and ideals

A valued term is represented by

\[
 (\alpha,c,\nu(c),\bar c),                                  \tag{89.16}
\]

and equal exponents are collected before valuation or residue is trusted.
Zero, content, and common monomial factors are normalized separately. This
is a new versioned layer; the historical trivial-valuation implementation is
left unchanged.

For

\[
 f=c-t^\kappa ab,                                           \tag{89.17}
\]

the wall is

\[
 w_c=\kappa+w_a+w_b.                                       \tag{89.18}
\]

At a tie, residues decide whether the leading binomial survives or cancels.
Support and weights alone are insufficient.

### Theorem 4 (fork ideal, Gröbner chambers, and tropical spectrum)

Introduce independent formal variables \(a,A,b,B\) and

\[
 p=aA,\quad q=bB,\quad u=Ab,\quad v=Ba.                    \tag{89.19}
\]

The graph ideal

\[
 J=(p-aA,q-bB,u-Ab,v-Ba)                                   \tag{89.20}
\]

is prime with quotient \(k[a,A,b,B]\), and it implies

\[
 uv-pq=0.                                                    \tag{89.21}
\]

Only after analytic specialization \(A=\bar a,B=\bar b\) do Hermitian
positivity and phase enter.

Ideal-level initials contain more than initials of a displayed generating
set. For

\[
 I=(x+y,x+z),                                                \tag{89.22}
\]

the universal circuits are \(x+y,x+z,z-y\). Six strict \(A_2\) braid
chambers map to three monomial initial ideals; in the two chambers with \(x\)
smallest, the third circuit supplies the generator missed by the displayed
pair.

The characteristic polynomials (89.5)--(89.6) have distinct Newton
supports: the flattened hull has three vertices and the source hull five.
Under the no-leading-cancellation guard, if

\[
 P=\nu(p),\quad Q=\nu(q),\quad S=\nu(p+q)=\min(P,Q),         \tag{89.23}
\]

then the flattened and source eigenvalue valuations are respectively

\[
 (S,S,+\infty),\qquad(S,P,Q).                              \tag{89.24}
\]

Tropical spectral data still sees the source/full mismatch, but not phase or
eigenprojectors.

Primitive balancing is verified for the tropical line and the determinant
hyperplane \(w_u+w_v=w_p+w_q\). The graphic matroid of the \(A_3\) tree has
no circuit condition; adding the triangle edge gives one circuit, a
one-dimensional incidence kernel, and three Bergman rays balanced modulo
diagonal lineality. Orientation and directed circulation remain separate
residuals. SageMath 10.9 independently reconstructed this exact spine.

## 5. Chain composition and fork interference meet through a typed adapter

For the chain composite \(ba\) and fork interference \(\bar a b\),

\[
 \deg_{\rm arm}=(1,1),\quad\deg_{\rm total}=2,\quad
 \chi=g_2g_0^{-1},\quad |ba|^2=|\bar a b|^2=pq.             \tag{89.25}
\]

But

\[
 \operatorname{bideg}(ba)=(2,0),\qquad
 \operatorname{bideg}(\bar a b)=(1,1),                    \tag{89.26}
\]

with phase laws \(\phi_a+\phi_b\) and \(\phi_b-\phi_a\). Reflection therefore
preserves a coarse grade and endpoint character while changing star
polarity. It supplies an adapter, not an equality.

Three local residuals are individually necessary on hostile pairs:

\[
 (\text{leading coefficient residue},\
   \text{star/Hodge polarity},\
   \text{framed phase or projector}).                       \tag{89.27}
\]

They decide two-term cancellation, typed chain/fork identity, and framed
fork interference respectively.

## 6. Tropical flow begins at the first response, not at the value

In logarithmic coordinates \(w=-\log\beta\), the exact source field is

\[
 \dot w=-B^{\mathsf T}\theta(Be^{-w}).                     \tag{89.28}
\]

Translate toward the zero representation by \(w\mapsto w+c\mathbf1\). With
\(\kappa=y/(x^2+y^2)\),

\[
 \lim_{c\to\infty}e^c\dot w(w+c\mathbf1)
 =\kappa B^{\mathsf T}B e^{-w}.                             \tag{89.29}
\]

The unrescaled field tends to zero. Its first response is a smooth
exponential field, not a piecewise-linear tropical flow. Hence valuation
support supplies only a skeleton; a response jet and the signed edge Gram
matrix carry the first dynamical information. On the equal-arm rays, the
already-proved convergence plus the scalar asymptotic lemma gives
\(t\beta\to1/\kappa\) for a chain and \(t\beta\to1/(3\kappa)\) for a source
fork.

This obstruction is constructive: it identifies the correct object for a
future HN/building comparison instead of freezing tropical dynamics as a
dead end.

## 7. Residual-complete folds assemble the common packet

The matrix split (89.4) and valued split

\[
 c(t)=t^\nu(r+t h(t))                                      \tag{89.30}
\]

give explicit inverses after choosing vertex idempotents and a valuation
trivialization. A coarse arm grade plus ordered star polarity similarly
recovers the typed word. Therefore the local matrix--tropical fold is
lossless in the precise relative sense

\[
 \text{object}\longmapsto(\text{declared shadow},
                            \text{typed kernel residual}).  \tag{89.31}
\]

There is no claim that one ontology-free residual repairs every fold.

The common finite object is a dependent six-layer packet:

\[
 \begin{array}{c|l}
 0&\text{oriented carrier and vertex idempotents}\\
 1&\text{arrow family and source curvature}\\
 2&\text{flattened curvature, spectrum, cross phase}\\
 3&\text{ideals, valuations, residues, Newton and Bergman data}\\
 4&\text{BGP/derived reflection and flow response}\\
 5&\text{relative fold, reconstruction, and guards}.
 \end{array}                                                \tag{89.32}
\]

Its dependency equations forbid mixing values from different orientations
or observer levels. The packet is a common carrier, not a universal moduli
object.

## 8. Consequences for the unified lineages

* **Poly complex** gains involutive graph ideals, source/flat incidence
  splitting, valued characteristic coefficients, and ideal-level initials.
* **Factorization** gains observer-indexed characteristic factorizations,
  the rank-one fork divisor, and distinct Newton supports.
* **ETP** gains BGP/root/derived proof cells with explicit rank and history
  obstruction outputs; it does not acquire analytic functional calculus.
* **EML** gains a guarded analytic norm/response port. Ordinary EML has no
  native star, Ext, BGP, or valuation authority.
* **Fold** gains two exact relative splittings and a template for retaining
  observer kernels rather than declaring them zero.
* **Object per dimension** gains independent Hodge bidegree, matrix rank,
  response order, Rees codimension, cycle rank, and derived amplitude.
* **Work2 topology** gains orientation chambers, Coxeter fillers, incidence
  homology, and unfilled braid/heart histories on one carrier.
* **Kähler source geometry** gains scalar-quiver monotonicity, forest
  convergence, and a compatible \(A_3\) spectral observer.
* **Associahedral geometry** gains an exact local \(A_2\) braid-arrangement,
  Gröbner, and Coxeter seam.
* **Perfectoid and condensed mathematics** receive explicit valued and
  dependent-descent ports, but no realization theorem yet.

The unification is a diagram of compatible observers and controlled kernels,
not a declaration that every lineage computes one invariant.

## 9. Reflection and the global relation complex

Ten prospectively frozen queries exposed 40 retained routes through all 22
allowed operations. Positive, obstructed, and type-correcting paths remain
available. Search promoted no theorem.

Forty-six native proof, residual, or obstruction productions grow the
persistent grammar from 561 to 607. The global relation complex grows from

\[
 (535,1092,306,253)\quad\text{to}\quad(585,1190,362,289)    \tag{89.33}
\]

in nodes, typed edges, higher cells, and residual signatures. Ten
zero-authority search charts and four low-connectedness frontier nodes are
retained with their types. An independent clean-room implementation rebuilt
783 finite panels and every promoted incidence without campaign helpers or
historical replay.

## 10. Source advance and exact frontier

All 46 frozen targets close. The direct source advance is substantial but
bounded: Question 5.18 now holds for source-mass monotonicity on every finite
loop-free scalar quiver and for global convergence on every finite scalar
forest. The previous scalar branching obstruction belonged to adjacency
flattening, not to the source sum of arrow commutators.

The other source interfaces gain machinery rather than ambient proofs:

1. reflected stability gains the BGP/root/derived rank atlas;
2. presentation/moment comparison gains the Hermitian and idempotent split;
3. valued degeneration gains the involutive Gröbner--Rees/Newton/Bergman
   laboratory; and
4. apartment/reflection comparison gains guarded \(A_3\) covariance and a
   central-parameter obstruction.

None of the five ambient Kähler conjectures is declared proved. The next
high-value intersection is a higher-rank idempotent--Rees response fibration:
seek a source-native matrix Lyapunov identity on the smallest non-scalar BGP
charts, tropicalize its spectral filtration only after retaining response
and residue data, and compare the resulting strata with HN/building,
derived-heart, perfectoid, and condensed realizations. A counterexample
should be retained as a new residual species, not used to freeze the whole
frontier.

> **Freeze evidence, not ontology.**
