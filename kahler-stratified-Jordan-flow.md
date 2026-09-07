# Stratified Jordan and product flow

Status: active notebook. Date: 2026-09-07.

## 1. The positive Jordan coordinate converges globally

Retain the Work 1576 one-loop model

\[
 T=rE_{12},\qquad \beta=r^2h_1/h_2>0,
 \qquad z=x+iy,\quad y>0.
\]

Its exact scalar source-flow equation is

\[
 \beta'=\beta\bigl(\arg(z+\beta)-\arg(z-\beta)\bigr).
\tag{SJF.1}
\]

### Theorem 1 (global convergence on the Jordan ray)

For every \(\beta(0)>0\), equation (SJF.1) has a unique solution for all
\(t\ge0\), remains positive at every finite time, is strictly decreasing,
and satisfies

\[
 \lim_{t\to\infty}\beta(t)=0,
 \qquad
 \lim_{t\to\infty}m(\beta(t))=2|z|.
\tag{SJF.2}
\]

Proof. Since

\[
 \arg(z+\beta)-\arg(z-\beta)
 =-\int_{x-\beta}^{x+\beta}\frac{y}{u^2+y^2}\,du<0,
\tag{SJF.3}
\]

the solution decreases and remains in the compact interval
\([0,\beta(0)]\). The bracket in (SJF.1) lies in \((-\pi,0)\), so
\(\beta(t)\ge\beta(0)e^{-\pi t}\); zero cannot be reached in finite time.
Smoothness on the compact interval gives forward completeness.

The decreasing positive function has a limit \(L\ge0\). If \(L>0\), the
right side of (SJF.1) is bounded above by a fixed negative number near
\(L\), contradicting convergence. Hence \(L=0\). The mass limit follows
from \(m(\beta)=|z-\beta|+|z+\beta|\). \(\square\)

This proves global convergence of the metric visibility coordinate, not
algebraic disappearance of \(T\). Since \(r\) is fixed,
\(h_1/h_2=\beta/r^2\to0\): the metric approaches a boundary ray in its
compactification while the loop remains nonzero.

## 2. The boundary approach has a universal polynomial rate

Put \(R=x^2+y^2=|z|^2\). Taylor expansion of the argument difference at
\(\beta=0\) gives

\[
 \arg(z+\beta)-\arg(z-\beta)
 =-\frac{2y}{R}\beta+O(\beta^3),
\tag{SJF.4}
\]

and hence

\[
 \beta'=-c\beta^2+O(\beta^4),
 \qquad c=\frac{2y}{R}>0.
\tag{SJF.5}
\]

### Theorem 2 (sharp Jordan and mass asymptotics)

Every positive solution of (SJF.1) satisfies

\[
 \boxed{\lim_{t\to\infty}t\beta(t)=\frac{R}{2y}.}
\tag{SJF.6}
\]

Moreover,

\[
 m(\beta)-2|z|
 =\frac{y^2}{R^{3/2}}\beta^2+O(\beta^4),
\]

so the mass defect has the especially simple limit

\[
 \boxed{\lim_{t\to\infty}t^2\bigl(m(\beta(t))-2|z|\bigr)
 =\frac{|z|}{4}.}
\tag{SJF.7}
\]

Proof. For \(w=1/\beta\), (SJF.5) gives
\(w'=c+O(\beta^2)\to c\). Hence \(w(t)/t\to c\), proving (SJF.6).
The even Taylor expansion of
\(\sqrt{(x-\beta)^2+y^2}+\sqrt{(x+\beta)^2+y^2}\) has quadratic coefficient
\(y^2/R^{3/2}\). Combining it with (SJF.6) gives (SJF.7). \(\square\)

Consequently \(h_1/h_2\sim R/(2yr^2t)\), the curvature eigenvalues decay as
\(t^{-1}\), and the mass residual decays as \(t^{-2}\). The three response
orders should not be collapsed into one convergence flag.

## 3. Orthogonal products form a stratified Lyapunov cone

Take a finite orthogonal direct sum of Jordan blocks with parameters
\((r_i,z_i=x_i+iy_i)\), \(y_i>0\), and block-diagonal metric. Its invariant
coordinates form the closed orthant

\[
 \mathcal C_n=[0,\infty)^n,
 \qquad \boldsymbol\beta=(\beta_1,\ldots,\beta_n).
\tag{SJF.8}
\]

### Theorem 3 (product-block Lyapunov stratification)

The source flow preserves every coordinate face of \(\mathcal C_n\) and
decouples into the scalar equations (SJF.1). Every solution is globally
defined and converges coordinatewise to the origin. The total mass

\[
 \mathcal M(\boldsymbol\beta)
 =\sum_i\bigl(|z_i-\beta_i|+|z_i+\beta_i|\bigr)
\tag{SJF.9}
\]

is strictly decreasing on every nonzero face and stationary only at the
origin.

If \(A=\{i:\beta_i(0)>0\}\) is the active stratum, then

\[
 t\beta_i(t)\longrightarrow\frac{|z_i|^2}{2y_i}quad(i\in A),
 \qquad
 t^2\bigl(\mathcal M(t)-\mathcal M(\mathbf0)\bigr)
 \longrightarrow\sum_{i\in A}\frac{|z_i|}{4}.
\tag{SJF.10}
\]

Proof. Block diagonality makes the curvature, argument, metric equation, and
mass additive. Apply Theorems 1--2 coordinatewise. A zero coordinate remains
zero, while a positive coordinate remains positive at finite time, so each
open face is invariant. Summing finitely many strict mass inequalities and
asymptotic limits proves the claims. \(\square\)

The face poset is the Boolean lattice of active block subsets. It is a native
object-per-dimension carrier: codimension counts metric directions already
at their limiting stratum, while each active coordinate retains its own
order-one visibility and order-two mass residual.

## 4. Metric compactification and `Core` share a visibility character

For an extension coefficient \(u\), define its relative logarithmic
visibility in an ordered coefficient group by

\[
 \rho(u;s)=\operatorname{ord}(u)-s.
\tag{SJF.11}
\]

In the valued model this is \(v(u)-s\). In the Hermitian model use
\(\operatorname{ord}_\infty(u)=-\log|u|\) and let \(s\) encode the relative
log metric; for the Jordan block this is equivalently

\[
 \rho_\infty=-\tfrac12\log\beta.
\tag{SJF.12}
\]

Both coordinates are invariant when coefficient and scale are shifted by
the same relative frame character.

### Theorem 4 (ordered visibility cospan with lossless residual)

Metric compactification and valued `Core` factor through the typed packet

\[
 (u,[u],s,\rho,\text{ordered group},\text{observer}).
\tag{SJF.13}
\]

On the Archimedean side, \(\rho_\infty\to+\infty\) and the metric observer
loses the non-normal arrow at its ideal boundary. On the valued side,
\(\rho_v>0\) makes `Core` split, while \(\rho_v=0\) retains the initial Ext
class. These are exact instances of the same affine visibility character,
but not the same topology, coefficient group, threshold, or observer.

In both cases the fold is lossless only if it retains the original
coefficient and extension class as a relative residual. In particular, for
fixed sewing data

\[
 u=\lambda q\ne0,
\tag{SJF.14}
\]

the Jordan metric flow changes \(h_1/h_2\) and \(\rho_\infty\), not
\(u,\lambda,q\), or \([u]\in\operatorname{Ext}^1\). Metric invisibility is
therefore distinct from an algebraic nodal limit \(q\to0\).

The cospan compares ordered scale geometry. It does not identify real
logarithms with a valuation group or an ideal metric endpoint with a residue
representation.

## 5. A shared vertex is the first coupling obstruction

The orthogonal-product proof ceases to apply already for the three-dimensional
chain

\[
 T=aE_{12}+bE_{23},
 \qquad
 \beta_1=|a|^2h_1/h_2,
 \quad \beta_2=|b|^2h_2/h_3.
\tag{SJF.15}
\]

Its curvature and flow are

\[
 [T^{*h},T]=
 \operatorname{diag}(-\beta_1,\beta_1-\beta_2,\beta_2),
\tag{SJF.16}
\]

\[
 \frac{\beta_1'}{\beta_1}
 =\arg(z+\beta_1-\beta_2)-\arg(z-\beta_1),
\qquad
 \frac{\beta_2'}{\beta_2}
 =\arg(z+\beta_2)-\arg(z+\beta_1-\beta_2).
\tag{SJF.17}
\]

### Proposition 5 (minimal coupled sign wall)

Because the argument is strictly decreasing in its real coordinate,

\[
 \operatorname{sign}(\beta_1')=-\operatorname{sign}(2\beta_1-\beta_2),
 \qquad
 \operatorname{sign}(\beta_2')=-\operatorname{sign}(2\beta_2-\beta_1).
\tag{SJF.18}
\]

Both coordinates decrease only in the cone
\(\beta_1/2<\beta_2<2\beta_1\). Outside it, the smaller coordinate can grow;
on either wall it is instantaneously stationary. Thus coordinatewise
Jordan monotonicity and the sum of independent block masses do not extend
through a shared vertex.

This is not a counterexample to global source-mass monotonicity. The correct
chain mass uses the three coupled curvature eigenvalues in (SJF.16), and may
have a different Lyapunov mechanism. What fails is exactly the product proof
and its separable Lyapunov function. Arbitrary coupling remains open.

> **Freeze evidence, not ontology.**
