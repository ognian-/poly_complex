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

> **Freeze evidence, not ontology.**
