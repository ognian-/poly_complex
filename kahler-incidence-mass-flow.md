# Incidence mass and coupled metric flow

Status: active notebook. Date: 2026-09-07.

Fix \(z=x+iy\) with \(y>0\). For an oriented incidence matrix \(B\),
positive edge weights \(\beta\), and vertex curvature \(r=B\beta\), put

\[
 \Omega_v=z+r_v,\qquad
 \theta_v=\arg\Omega_v\in(0,\pi),\qquad
 \gamma_v=\frac{x+r_v}{|\Omega_v|}=\cos\theta_v,
\tag{ILF.1}
\]

\[
 m(\beta)=\sum_v|\Omega_v|,\qquad
 (\log\beta)'=B^T\theta.
\tag{ILF.2}
\]

For \(A_3\),

\[
 B=\begin{pmatrix}-1&0\\1&-1\\0&1\end{pmatrix},
\quad
 r=(-\beta_1,\beta_1-\beta_2,\beta_2).
\tag{ILF.3}
\]

## 1. A global mass law survives both coordinate sign walls

### Theorem 1 (incidence Dirichlet dissipation)

Along every positive solution of (ILF.2),

\[
 \boxed{\quad
 \frac{dm}{dt}
 =\sum_e\beta_e
 (\gamma_{h(e)}-\gamma_{t(e)})
 (\theta_{h(e)}-\theta_{t(e)})
 \le0.
 \quad}
\tag{ILF.4}
\]

Proof. Since \(d|z+r|/dr=(x+r)/|z+r|=\gamma\),

\[
 \nabla_\beta m=B^T\gamma,\qquad
 \beta'=\operatorname{diag}(\beta)B^T\theta.
\]

Their pairing gives the equality in (ILF.4). On the upper half-plane,
\(\gamma=\cos\theta\), and cosine is strictly decreasing on \((0,\pi)\).
Every edge summand is therefore nonpositive and is zero exactly when its
weight vanishes or its endpoint phases agree. \(\square\)

For the \(A_3\) chain, the two coordinate logarithmic rates satisfy

\[
 \begin{aligned}
 (\log\beta_1)'&=\theta_2-\theta_1
 \begin{cases}>0&\beta_2>2\beta_1,\\=0&\beta_2=2\beta_1,\\<0&\beta_2<2\beta_1,\end{cases}\\
 (\log\beta_2)'&=\theta_3-\theta_2
 \begin{cases}>0&\beta_1>2\beta_2,\\=0&\beta_1=2\beta_2,\\<0&\beta_1<2\beta_2.\end{cases}
\end{aligned}
\tag{ILF.5}
\]

Thus either coordinate can grow, and both sign walls are genuine. Yet
(ILF.4) remains strict at every nonzero point of the closed positive
quadrant. Indeed equality on all active edges forces all incident
\(\theta_v\), hence all \(r_v\), to agree. Since \(\sum r_v=0\) and the
path incidence has trivial kernel, this forces \(\beta=0\).

The Lyapunov function is therefore the full vertex mass, not either
coordinate and not their sum. This is the first exact mechanism in the
campaign that controls growth across both coordinate sign changes.

## 2. Positive \(A_3\) flow is global and converges

### Theorem 2 (global convergence to the split metric)

Every initial condition \(\beta(0)\in[0,\infty)^2\) has a unique forward
solution for all \(t\ge0\), and

\[
 \lim_{t\to\infty}\beta(t)=0.
\tag{ILF.6}
\]

If a coordinate is initially positive it stays positive at every finite
time; a zero coordinate remains zero.

Proof. Each phase lies in \((0,\pi)\), so every logarithmic rate is bounded
in absolute value by \(\pi\). Positivity is therefore preserved and no
positive coordinate reaches zero in finite time. The mass is coercive on
the closed quadrant:

\[
 m(\beta)\ge \|B\beta\|_1-3|x|
 =\beta_1+\beta_2+|\beta_1-\beta_2|-3|x|
 \ge\beta_1+\beta_2-3|x|.
\tag{ILF.7}
\]

The decreasing mass confines the trajectory to a compact sublevel set, on
which the smooth vector field extends across the coordinate axes. Hence
the solution is global.

By Theorem 1, the zero set of \(m'\) in the closed quadrant is only the
origin. LaSalle's invariance principle puts every nonempty compact
omega-limit set in that zero set. Consequently the omega-limit set is
\(\{0\}\), which proves (ILF.6). \(\square\)

This is stronger than coordinate monotonicity: trajectories may cross a
sign wall while remaining in one compact mass sublevel. The split metric
is a global attractor for the source's \(A_3\) model, not merely a locally
stable fixed point.

## 3. The coupled interior self-balances at a sharp rate

Write \(L=|z|=\sqrt{x^2+y^2}\) and
\(\kappa=y/L^2\). Taylor expansion at \(r=0\) gives

\[
 \theta(z+r)=\theta(z)-\kappa r+O(r^2).
\tag{ILF.8}
\]

Hence, with \(u=\beta_1+\beta_2\) and \(d=\beta_1-\beta_2\),

\[
 \begin{aligned}
 u'&=-\frac{\kappa}{2}(u^2+3d^2)+O(u^3),\\
 d'&=-2\kappa u d+O(u^3).
 \end{aligned}
\tag{ILF.9}
\]

### Theorem 3 (interior balancing and mass asymptotics)

For every interior initial condition \(\beta_1(0),\beta_2(0)>0\),

\[
 \frac{\beta_1}{\beta_2}\longrightarrow1,\qquad
 t\beta_1(t),t\beta_2(t)\longrightarrow\frac{L^2}{y},
\tag{ILF.10}
\]

and

\[
 t^2\bigl(m(\beta(t))-3L\bigr)\longrightarrow L.
\tag{ILF.11}
\]

Proof. Theorem 2 makes \(u\to0\). Uniformly for \(|d|\le u\), (ILF.9)
implies \(u'\asymp-u^2\), so \(u\asymp t^{-1}\) and
\(\int^\infty u\,dt=\infty\). For \(\delta=d/u\),

\[
 \delta'=-\frac{3\kappa}{2}u\delta(1-\delta^2)+O(u^2).
\tag{ILF.12}
\]

Interior positivity gives \(|\delta|<1\); the divergent damping and
integrable \(O(u^2)\) perturbation force \(\delta\to0\). Substitution into
the first line of (ILF.9) yields
\((1/u)'\to\kappa/2\), proving (ILF.10).

Finally,

\[
 |z+r|=L+\frac{x}{L}r+\frac{y^2}{2L^3}r^2+O(r^3).
\tag{ILF.13}
\]

The linear terms cancel because \(\sum_v r_v=0\), while (ILF.10) gives
\(tr\to(-L^2/y,0,L^2/y)\). Equation (ILF.11) follows. \(\square\)

The invariant axes form a separate asymptotic stratum. There
\(t\beta\to L^2/(2y)\) and
\(t^2(m-3L)\to L/4\). Thus the interior constant is genuinely coupled and
cannot be inferred from the one-arrow sector.

## 4. The proof is incidence-native on every directed path

For the equioriented \(A_n\) path, let \(B_n\) be its
\(n\times(n-1)\) incidence matrix and let
\(T=\sum_{e=1}^{n-1}a_eE_{e,e+1}\). With the diagonal metric weights
\(\beta_e>0\),

\[
 [T^*,T]=\operatorname{diag}(B_n\beta).
\tag{ILF.14}
\]

### Theorem 4 (finite directed-path convergence)

For every \(n\ge2\), the path flow

\[
 (\log\beta)'=B_n^T\arg(z+B_n\beta)
\tag{ILF.15}
\]

has the same mass identity (ILF.4), is strict away from zero on the closed
positive orthant, and every nonnegative solution is global with
\(\beta(t)\to0\).

Proof. The weighted shift has at most one nonzero entry in every row and
column, so its commutator is diagonal and gives (ILF.14). The chain-rule
proof of Theorem 1 uses only incidence and therefore applies verbatim.
On each connected component of active edges, equality makes \(r=B_n\beta\)
constant because \(r\mapsto\arg(z+r)\) is injective. Its sum on that
component is zero, so the constant is zero; the endpoint recurrence then
forces every active weight to vanish.

Finally \(B_n\) is injective, with

\[
 \beta_e=-\sum_{v\le e}r_v.
\tag{ILF.16}
\]

Consequently

\[
 \|\beta\|_1\le(n-1)\|B_n\beta\|_1
 \le(n-1)\bigl(m+n|x|\bigr),
\tag{ILF.17}
\]

which supplies compact mass sublevels. The global-existence and LaSalle
argument of Theorem 2 completes the proof. \(\square\)

This is a genuine arbitrary-length theorem, but its hypothesis is sparse:
the weighted adjacency must remain a partial shift. Branching is not
silently included.

## 5. A directed cycle retains its \(H_1\) circulation

For a directed \(n\)-cycle, the cyclic weighted shift still has diagonal
commutator \(r=B_{C_n}\beta\), but now

\[
 \ker B_{C_n}=\mathbb R\mathbf1\cong H_1(C_n;\mathbb R).
\tag{ILF.18}
\]

### Theorem 5 (positive-cycle convergence to harmonic circulation)

Every strictly positive cycle solution is global and converges to

\[
 \beta(t)\longrightarrow
 \left(\prod_{e=1}^n\beta_e(0)\right)^{1/n}\mathbf1.
\tag{ILF.19}
\]

The whole nonnegative ray \(c\mathbf1\), \(c\ge0\), is stationary.

Proof. The incidence derivation again gives (ILF.4). With every edge active,
equality makes all vertex phases, hence all curvatures, equal. Their sum is
zero, so \(B\beta=0\), which is precisely the ray in (ILF.18).
Moreover

\[
 \frac d{dt}\log\prod_e\beta_e
 =\mathbf1^TB^T\theta=(B\mathbf1)^T\theta=0.
\tag{ILF.20}
\]

Mass sublevels bound \(B\beta\), hence all cyclic differences of the edge
weights. The fixed positive product then bounds their common component both
above and away from zero. Thus trajectories lie in a compact positive set.
LaSalle puts the omega-limit set on the stationary ray, and (ILF.20)
selects its unique point (ILF.19). \(\square\)

At every stationary circulation, \(r=0\) and \(m=n|z|\), so scalar mass is
blind to its magnitude. The conserved geometric mean is the missing
harmonic observer. Closing one path endpoint has therefore changed the
attractor from a point to an \(H_1\)-parameterized cone.

## 6. The maximal sparse class is a path--cycle forest

Call a loop-free weighted adjacency a partial shift when every row and
every column contains at most one nonzero entry. Its directed support is a
disjoint union of isolated vertices, directed paths, and directed cycles.

### Theorem 6 (path--cycle component theorem)

On every finite partial shift, the source flow decomposes by connected
components and is global. Each path component converges to zero. Each cycle
component with all edge weights initially positive converges to its constant
geometric-mean circulation; if at least one cycle edge is initially zero,
its positive support breaks into paths and the whole component converges to
zero.

Consequently the stationary cone and residual are

\[
 \ker B\cap\mathbb R_{\ge0}^{E}
 \cong\mathbb R_{\ge0}^{\,b_1},
\qquad
 b_1=\#\{\text{cycle components}\}.
\tag{ILF.21}
\]

Proof. The partial-shift condition makes \(T^*T\) and \(TT^*\) diagonal.
After permuting vertices, both \(B\) and the flow are block diagonal. Apply
Theorems 4 and 5 to each positive-support component. Zero edges remain zero,
so deleting them turns a non-full cycle into path components. The incidence
kernel is freely generated by the constant circulation on each full cycle,
which proves (ILF.21). \(\square\)

This is maximal as a support theorem under the row/column sparsity guard.
It does not assert that every matrix with diagonal commutator is a partial
shift, nor that accidental cancellations persist under perturbation.

## 7. A branching star breaks incidence reduction

Take the fork

\[
 T=aE_{12}+bE_{13}.
\tag{ILF.22}
\]

Writing \(p=|a|^2\), \(q=|b|^2\), direct multiplication gives

\[
 [T^*,T]=
 \begin{pmatrix}
 -(p+q)&0&0\\
 0&p&\bar a b\\
 0&\bar b a&q
 \end{pmatrix}.
\tag{ILF.23}
\]

Its diagonal is the star incidence vector
\((-(p+q),p,q)\), but the full curvature contains a phase-sensitive
off-diagonal entry.

### Proposition 7 (sharp branching obstruction)

If \(ab\ne0\), the full curvature is not determined by \(B\beta\). Its
spectrum is

\[
 \{-(p+q),0,p+q\},
\tag{ILF.24}
\]

whereas the diagonal incidence shadow has spectrum
\(\{-(p+q),p,q\}\). Thus even scalar functional calculus of the full
curvature is generally not the path/cycle mass evaluated on its diagonal
shadow.

Proof. The lower \(2\times2\) block in (ILF.23) is the rank-one matrix
\((\bar a,\bar b)^T(a,b)\), with eigenvalues \(0,p+q\). Changing the
relative phase of \(a,b\) while fixing \(p,q\) changes its off-diagonal
entries but leaves the incidence shadow fixed. On either coordinate axis
the cross term vanishes and the two spectra agree, proving that branching
with two live arms is the first obstruction. \(\square\)

The result blocks an unguarded graph generalization of Theorems 4--6. It
does not prove that no matrix-valued Lyapunov function exists on branching
graphs; the full noncommutative functional calculus remains a deliberately
open lane.

## 8. Source-facing flow verdict

For a partial shift with diagonal metric, the source metric equation
\(h_v^{-1}\dot h_v=-\theta_v\) gives

\[
 \frac d{dt}\log\beta_e
 =\frac d{dt}(\log h_{t(e)}-\log h_{h(e)})
 =\theta_{h(e)}-\theta_{t(e)}
 =(B^T\theta)_e.
\tag{ILF.25}
\]

Thus (ILF.2) is the actual restriction of the source flow, not an auxiliary
gradient model.

### Theorem 8 (bounded Question 5.18 closure)

All five frozen Question 5.18 obligations close for every finite loop-free
partial shift with diagonal positive metric and one upper-half-plane
central parameter:

1. the genuine source curvature is
   \(\Omega=\operatorname{diag}(z+B\beta)\);
2. \(y>0\) puts every argument on the common branch \((0,\pi)\);
3. the source metric flow is (ILF.25), global on every support face;
4. its source mass derivative is exactly (ILF.4);
5. the sign is nonpositive, with equality precisely on the cycle
   \(H_1\)-circulation cone.

Paths converge to zero; positive cycles converge to their conserved
geometric-mean circulation; arbitrary partial shifts split componentwise.
For the coupled \(A_3\) interior, the sharper constants
(ILF.10)--(ILF.11) hold.

Question 5.18 remains open in its ambient scope. A live branching fork
already leaves diagonal incidence curvature, and the present proof does not
cover general quivers, arbitrary metrics, mixed differentials, or
noncommuting spectral branch evolution. The result closes a broad native
sector and identifies its first exact boundary; it does not rename the
source question as a theorem.

> **Freeze evidence, not ontology.**
