# Split higher-rank harmonic paths and endpoint folds

Status: developing. Date: 2026-09-06. Source sector: Example 7.12 of
[arXiv:2609.00978v1](https://arxiv.org/abs/2609.00978v1).

## 1. A framed rank-two source path

Take the one-vertex quiver with no arrows, \(E=K e_1\oplus K e_2\), central
charge \(z=i\), and the paper's area form

\[
 \omega=\frac{dx\wedge dt}{1+x^2+t^2},\qquad
 \lambda(x,t)=\int_0^x\frac{du}{1+u^2+t^2}.
\tag{KHP.1}
\]

Fix the displayed splitting. For \((x_j,C_j)\in\mathbb R^2\), put

\[
 \alpha_j(t)=C_j+\int_0^t\lambda(x_j,s)\,ds,
 \qquad
 c(t)\!\left(\sum_jv_je_j\right)
 =\max_j e^{\alpha_j(t)}|v_j|.
\tag{KHP.2}
\]

The velocity filtration has jumps \(\lambda(x_j,t)\), so its support is the
union of the vertical lines \(x=x_j\). Their direction is
\(-i=-\overline z\); their labels are copies of the semistable residue-field
object. Thus (KHP.2) is a harmonic path in the source's sense, not merely a
graph-harmonic adapter. With no quiver arrows, non-expansiveness is vacuous.

Fubini and \(\int_{-\infty}^{\infty}(A+t^2)^{-1}dt=\pi/\sqrt A\) give

\[
 s(x)=\int_{-\infty}^{\infty}\int_0^x
       \frac{du\,dt}{1+u^2+t^2}
     =\pi\operatorname{arsinh}(x).
\tag{KHP.3}
\]

Hence the two endpoint logarithmic weights on line \(j\) are

\[
 \lambda_{j,-}=C_j-\frac{s_j}{2},\qquad
 \lambda_{j,+}=C_j+\frac{s_j}{2},\qquad s_j=s(x_j).
\tag{KHP.4}
\]

### Theorem 17 (framed rank-two endpoint bijection)

On the fixed-splitting sector, (KHP.2) maps bijectively to pairs of endpoint
norms diagonal in \((e_1,e_2)\). Its inverse is coordinatewise

\[
 x_j=\sinh\!\left(\frac{\lambda_{j,+}-\lambda_{j,-}}{\pi}\right),
 \qquad
 C_j=\frac{\lambda_{j,+}+\lambda_{j,-}}2.
\tag{KHP.5}
\]

*Proof.* Each coordinate is the rank-one source calculation, whose
separation map has positive derivative
\(\pi/\sqrt{1+x^2}\) and limits \(\pm\infty\). Products of bijections are
bijections. Formula (KHP.2) reconstructs the unique path in this framed
sector. \(\square\)

This is higher rank: collisions, permutations, multiplicities, and changing
apartments do not exist in the scalar case. They are retained for the next
steps rather than assumed harmless.

## 2. Weyl quotient, collisions, and retained stabilizers

The transposition \(\tau\in S_2\) exchanges the two line parameters and the
two diagonal endpoint coordinates. The endpoint map \(F\) is equivariant:

\[
 F(\tau p)=\tau F(p).
\tag{KHP.6}
\]

### Theorem 18 (stacky rank-two descent)

The framed bijection descends to a bijection of simultaneous \(S_2\)-orbit
sets and, more precisely, to an equivalence of action groupoids. It remains
valid on the collision stratum. When the two full line parameters agree,
the path and its endpoints both carry the same \(S_2\) stabilizer.

*Proof.* An equivariant bijection with equivariant inverse induces an
equivalence of action groupoids and hence a bijection on components. Fixed
points and their stabilizer arrows map identically. \(\square\)

The distinction between full line parameter and visible support matters. If
\(x_1=x_2\), the support collapses to one vertical line labeled with
multiplicity two, but the centers \(C_1,C_2\) still affect the norm curve and
endpoints. Forgetting them creates genuine reconstruction ambiguity. The
relative fold therefore retains

\[
 (\text{support with multiplicity},\ \text{center multiset},\ S_2\text{-isotropy}).
\tag{KHP.7}
\]

This is the higher-rank analogue of Work 903's “forgotten center” defect:
the stacky coordinate repairs quotient symmetry, while the relative
coordinate repairs geometric collision loss.

## 3. Area, harmonic subquotients, and global existence

The source area hypotheses are explicit for (KHP.1). A vertical strip has

\[
 \operatorname{Area}_\omega([x_1,x_2]\times\mathbb R)
 =\pi\left|\operatorname{arsinh}(x_2)
              -\operatorname{arsinh}(x_1)\right|<\infty,
\tag{KHP.8}
\]

while a conical sector of angular width \(\Delta\vartheta>0\) has truncated
area \(\frac{\Delta\vartheta}{2}\log(1+R^2)+O(1)\), hence infinite area as
\(R\to\infty\).

For every fixed \(x\),

\[
 |\lambda(x,t)|\leq\frac{|x|}{1+t^2}.
\tag{KHP.9}
\]

Thus both tails of (KHP.2) converge absolutely; the path is defined for all
\(t\), lies in the complete apartment \(\mathbb R^2\), and extends to finite
endpoint norms at \(t=\pm\infty\).

### Theorem 19 (all analytic guards in the split rank-two sector)

The paths of Theorem 17 satisfy Definition 7.8, have finite-topology support,
produce the source asymptotic filtrations and norms, and have no finite-time
or endpoint escape. The filtrations have one phase step because every
residue-field summand has central charge on the ray \(i\mathbb R_{>0}\); they
are ascending-phase. Their sole subquotient has semistable associated graded,
so each endpoint norm is harmonic by Definition 7.3. At a collision the edge
label is the semistable object \(\mathbf k^2\), and the same conclusions hold.

*Proof.* Straight semistable support gives source harmonicity. Equations
(KHP.8)--(KHP.9) prove the area and limit assertions. In a one-vertex
no-arrow category all objects have the same phase and are semistable, proving
the filtration and harmonic-norm statements. \(\square\)

This proof uses neither spherical completeness nor Horn feasibility. Those
belong to different source interfaces.

## 4. Finite-rank split-apartment theorem and verdict

For \(E=\bigoplus_{j=1}^nKe_j\), let
\(\mathcal H_n^{\rm split}\) consist of the source paths obtained by the
coordinate construction (KHP.2), and let \(\mathcal E_n^{\rm split}\)
consist of pairs of endpoint norms diagonal in this splitting. Retain the
simultaneous monomial-frame action, in particular the Weyl group \(S_n\).

### Theorem 20 (finite-rank split Conjecture 7.10)

For every finite \(n\), the source endpoint map induces an equivalence

\[
 [\mathcal H_n^{\rm split}/S_n]
 \simeq
 [\mathcal E_n^{\rm split}/S_n].
\tag{KHP.10}
\]

It satisfies all seven Work 901 obligations: the harmonic path is
well-defined; asymptotic filtrations exist and are ascending-phase; endpoint
subquotient norms are harmonic; the coordinate formula proves surjectivity
and injectivity; and (KHP.8)--(KHP.9) give area and completeness control.

*Proof.* Take the finite product of the scalar bijection and its inverse.
Every support edge has the same semistable phase, with coincident edges
replaced by their semistable direct-sum label. Finite products preserve the
tail estimate and completeness. The construction is \(S_n\)-equivariant,
so the action-groupoid argument of Theorem 18 applies. \(\square\)

This is a genuine all-ranks sector, not the global conjecture. It retains a
declared splitting/apartment. The next unresolved source geometry begins
when labels of different phases interact or a path branches: already the
\(A_2\), \(E=B^2\) example can form a central polygon whose area records a
cross-ratio. Neither an apartment-change independence theorem nor that
interacting reconstruction is proved here.

> **Freeze evidence, not ontology.**
