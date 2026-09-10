# Theory 114 -- Relative Excision and Derived Excess

Status: scoped theorem synthesis; independent capstone pending. Date:
2026-09-10. Works 2863--2910.

## 1. Governing result

Theory 113 found that a useful mathematical passage carries a typed relative
receiver. Theory 114 asks whether such receivers compose across singularity
categories, stable excision, and a nonminimal derived presentation. On the
frozen laboratories the answer is

\[
 \boxed{\text{a guarded observer span, not one universal residual
 coefficient object.}}                                      \tag{114.1}
\]

The span already makes one residual visible in several native languages.
For

\[
 A=\mathbb Q[t,x,y],\qquad B=A/(x^2,xy-t y^2,y^3),
\]

the power \(t^2\) controls an elimination denominator, a syzygy coefficient,
a marked Fitting divisor, and normalization of a generic exterior excess
generator. These are proved adapters on this family, not a universal
identification of their constructions.

## 2. The source-native singularity cospan

The columns of

\[
 H=\begin{pmatrix}0&-y\\y^2&x+t y\\t y-x&t^2\end{pmatrix}
\]

have cross product \((x^2,xy-t y^2,y^3)\). Hilbert--Burch gives

\[
 0\to A^2\xrightarrow H A^3\to A\to B\to0,             \tag{114.2}
\]

and \(B\) is free of rank four over \(\mathbb Q[t]\), with basis
\((1,x,y,y^2)\). Perfectness and finite-flat-dimension hypotheses are thus
proved before invoking the relative-singularity theorem.

Both the special square at \(t=0\) and the generic localization square are
derived Cartesian. Regular ambient rings identify the relative and absolute
singularity categories, producing the legal cospan

\[
 \mathcal D_{sg}(B_0)\longleftarrow\mathcal D_{sg}(B)
 \longrightarrow\mathcal D_{sg}(B_\eta).                \tag{114.3}
\]

There is no compatible map \(\mathbb Q(t)\to\mathbb Q\) sending \(t\) to
zero, hence no generic-to-special base-change functor is invented. The
global module \(M=B/(x,y)\cong\mathbb Q[t]\) nevertheless supplies a
comparison object. Its derived fibres are the two residue modules, whose
Betti rows are \(n+1\) generically and \(2^n\) specially. A global marked
object replaces an illegal variance reversal.

## 3. Excision has three distinct levels

For \(\mathcal V=\operatorname{Perf}(k)\), the finite panel

\[
 \mathcal A=\mathcal V^2,\quad \mathcal B=\mathcal V^2,
 \quad\mathcal C=\mathcal V,
\]

with \(p(a_1,a_2)=a_1\oplus a_2\) and \(q(b_1,b_2)=b_1\) realizes Tamme's
lax pullback. It has both a split exact sequence and a different excisive
sequence. On nonconnective K-theory the latter is

\[
 K(k)^3\xrightarrow{
 \left(\begin{smallmatrix}1&0&0\\0&1&0\\1&1&0\\0&0&1\end{smallmatrix}\right)}
 K(k)^4\xrightarrow{(-1,-1,1,0)}K(k).                  \tag{114.4}
\]

A unimodular basis proves exactness on every homotopy group. Deleting the
private \(b_2\) coordinate preserves commutativity but destroys exactness.
Thus lax additivity and excision cannot be identified from their shared
middle term.

The nodal Milnor square for \(R=k[x,y]/(xy)\) gives a complementary failure
mode:

\[
 \operatorname{Tor}^R_0(k[y],k[x])=k,\qquad
 \operatorname{Tor}^R_{2j}=k\ (j\ge1),\qquad
 \operatorname{Tor}^R_{2j+1}=0.                        \tag{114.5}
\]

Its Land--Tamme repair retains positive even homotopy although periodic
cyclic homology over \(\mathbb Q\), a truncating invariant, sees only the
ordinary pullback corner. Algebraic K-theory is not truncating, so the actual
K-defect remains an explicit open computation. Tor is evidence for the
repair, not a fabricated K-class.

## 4. The intrinsic marked excess

Let \(K_3=K(A;x^2,xy-t y^2,y^3)\). Pippi's multi-potential category and the
Arinkin--Gaitsgory singular-support theory read this same quasi-smooth
derived zero locus. The two global syzygies are

\[
 s_1=(0,y^2,t y-x),\qquad s_2=(-y,x+t y,t^2),           \tag{114.6}
\]

and the first Koszul homology has presentation

\[
 H_1(K_3)=\operatorname{coker}
 \begin{pmatrix}t^2&-(x+t y)&-y\\x-t y&y^2&0\end{pmatrix}. \tag{114.7}
\]

Its maximal minors recover the defining ideal, while its entry ideal is
\((x,y,t^2)\). On the marked section \(S=A/(x,y)=\mathbb Q[t]\),

\[
 H_1(K_3)\otimes_A S\cong S\oplus S/(t^2).             \tag{114.8}
\]

The torsion therefore has Fitting divisor \(2[0]\). This is underived
restriction of the already formed homology sheaf; it is deliberately not
confused with base-changing the Koszul complex, whose differential vanishes
on the section.

For \(J=(x^2,xy-t y^2)\), exact reduction gives

\[
 (J:y^3)\cap\mathbb Q[t]=(t^2).                        \tag{114.9}
\]

After inverting \(t\), the first two equations are a regular sequence and

\[
 K_3[t^{-1}]\cong K_2[t^{-1}]\otimes\Lambda(\zeta),
 \quad \zeta=\epsilon_3-\frac y{t^2}\epsilon_1
       +\frac{x+t y}{t^2}\epsilon_2.                  \tag{114.10}
\]

The nonminimal generator does not contract away. It becomes a closed
exterior excess direction, and the minimal coefficient needed to normalize
that direction is exactly the divisor in (114.8)--(114.9).

Along the reduced section, the three-equation Jacobian is zero for every
\(t\), so the crude fibre rank of \(H^1(T)\) is constantly three. This
hostile control refutes only that rank observer. It says nothing negative
about the full Arinkin--Gaitsgory singular scheme or support theory.

## 5. The guarded unification theorem

The following adapters are now native and explicit:

- Pippi and Arinkin--Gaitsgory share the derived carrier
  \(\operatorname{Spec}K_3\);
- Efimov--Positselski meets it through \(K_3\to B\) and the one marked module
  \(M\), not through a proved category equivalence;
- fold retains either \((B,H_1|_S,\operatorname{Fitt}_1|_S)\) or, generically,
  \((K_2,\Lambda\zeta)\);
- factorization reads maximal minors, the entry ideal, and
  \(t^2=t\cdot t\);
- ETP stores three output operations, two relation cells, and their Koszul
  higher relations, so it is no longer restricted to one magma operation;
- object-per-relative-dimension places values, maps, residuals, homotopies,
  presentation comparisons, and observer coherences at ranks zero through
  five while keeping chain degree separate;
- Work2 retains the two incidence histories through the lax pullback and the
  missing private coordinate;
- EML remains a lawful lazy scalar compiler, but supplies no singularity,
  Tor, or excision theorem here.

The fibre Tor jump, marked Fitting divisor, reduced AG rank, and two based
Hodge moments form a jointly informative packet. Both Hodge differences
vanish to order two, matching \(2[0]\) on this panel. Because those moments
depend on a chosen basis and inner product, the match is an adapter theorem,
not an intrinsic equality of observers.

### Theorem 114

On the four frozen laboratories, relative singularity, stable excision, and
derived excess assemble into a typed complex of passages, first losses, and
guarded comparison cells. The common \(t^2\) residual makes the family
computably coherent across poly, Koszul, Fitting, fold, factorization, ETP,
and finite Hodge readings. Three source/type gates and two hostile controls
prove that this coherence does not collapse the distinct singularity,
support, and localizing categories.

## 6. Reflective discovery and assurance

The answer-blind search used the 1,683-rule parent grammar plus 47 stripped
schemas. It retained 95 routes over all sixteen prospective questions,
including five multi-input joins. Only afterward did native work assign ten
scoped proofs, three type blocks, two controlled refutations, and one open
frontier. Canonicalization attaches those evidence paths and erases every
visibility score.

Lean proves the finite syzygy, minor, denominator, homotopy, excision-matrix,
Hodge-order, Tor, and variance spine. A separate standard-library program
reconstructs it without importing Theory 114 computational modules. The
recursive atlas has 1,730 grammar productions and preserves successful,
failed, and open routes.

## 7. Boundary and next theorem

Theory 114 does not construct a functorial equivalence between Pippi's
derived category and the classical Efimov--Positselski category, compute a
nontruncating invariant of the nodal repair, globalize \(2[0]\) to an
intrinsic excess divisor on arbitrary families, compute the full AG singular
support, or produce a universal residual coefficient object.

The highest-value successor is a **categorical excess-localization** test:
determine whether the augmentation \(K_3\to B\) induces an exact comparison
after the correct quotient, identify the generic exterior direction and
wall torsion as its kernel or fibre if it does, and simultaneously test that
claim with AG support and a nontruncating excision observer. Failure at any
functor gate is itself the typed theorem needed by the atlas.

> **Freeze evidence, not ontology.**
