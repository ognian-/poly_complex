# Theory 132 -- metric, motivic, measured, and discrete residual transport

Status: scoped campaign synthesis. Date: 2026-09-13. Claim 132.142.

## Theorem 132.A -- tangential wall metric and determinant shadow

For every matrix in both native wall laboratories, agreement of the
noncontracting columns gives the same restricted Gram form

\[
G_W=B^Tg_HB.
\]

In the trivalent fixture the signed determinant sum vanishes, but the
determinant-weighted full Gram sum does not.  In the nontrivalent fixture
$k_q\det A_q=2$ on both branches although the ambient Gram forms differ.
Thus tropical multiplicity transports a volume shadow and does not by itself
transport metric shape.

## Theorem 132.B -- relative Gram fold

After a canonical shear, each ambient form splits as

\[
Q_q\cong \langle s_q\rangle\oplus G_W,
\]

where $s_q$ is its normal Schur residual.  The two fixture values are $1/4$
and $1/9$: they are rationally isometric because their ratio is $(3/2)^2$,
but not integrally equivalent.  Rank-skipping transports meet on the actual
intersection lattice; loop transport can retain order-four holonomy; length,
angle, area, distortion, lattice discriminant, and a singular radical are
typed observables.  Exact global extension requires matching Schur data,
primitive-lattice legality, and trivial loop holonomy.

## Theorem 132.C -- axis higher-Chow boundaries and mixed obstruction

On each Fermat hyperplane carrier $Y_a$, the rational function

\[
f_b=\frac{x_1-\eta_bx_4}{x_1-\eta_bx_5}
\]

has divisor equal to seven positive $A$-planes minus seven negative
$B$-planes.  These are genuine degree-one Gersten/localization chains, and
their row/column Fourier image has rank $13$.  Its quotient inside the
$49$-dimensional matching-difference space has dimension $36$ and contains
the selected $(1,1)$ mode.  The latter has self/cross pairing difference
$-4/7$, obstructing the tested single common principal carrier.  This does
not obstruct all multi-carrier precycles.

## Theorem 132.D -- filtered period--nearby bridge

The rational pencil

\[
F_c=\sum_{i=0}^{5}x_i^7+c(x_0x_2^6+x_2x_0^6)
\]

joins the Fermat fibre to an isolated singularity of analytic type
$(3,7,7,7,7)$.  Thom--Sebastiani multiplies Milnor ranks $72$ and $36$ to a
$2,592$-dimensional filtered vanishing packet whose Hodge interval dimensions
are $(1,435,1720,435,1)$.  The full packet is rational; its two rank-$1,296$
halves are exchanged by Galois.  Along this same family the chosen coupling
is tangent at first order and exits at second order, and a filtered nearby
square exists for the whole VHS.  The selected rank-$36$ class and its limit
normal function are not yet transported.

## Theorem 132.E -- nonabelian completed-solid coefficient

For $G=\mathrm{SL}_2(\mathbb Z_2)$, the residue groups have orders

\[
6,48,384,3072
\]

and surjective reduction fibres of size eight.  The free-solid coefficient
and its derived $2$-completion give the degree-zero Mittag--Leffler limit

\[
\Lambda_G=\varprojlim_{m,n}(\mathbb Z/2^m)[\mathrm{SL}_2(\mathbb Z/2^n)],
\]

with genuinely noncommutative convolution.  Normalized Haar coefficients
have valuations $-(3n-2)$, so they do not define an integral element or a
bounded $\mathbb Q_2$ measure.  Real Haar and $L^2(G)$ are different typed
receivers.  The hostile module $\mathbb Q_2/\mathbb Z_2$ has zero classical
completion but derived $H_1=\mathbb Z_2$.

## Theorem 132.F -- congruence, Lie, and cylinder theorem

The principal $2$-congruence tower of $\mathrm{SL}_2(\mathbb Z)$ has
successive kernels identified additively with
$\mathfrak{sl}_2(\mathbb F_2)$; commutators induce its graded Lie bracket.
Its Cayley quotients form connected virtual covers with diameters
$(3,6,12,16)$.  For locally constant cylinder observables,

\[
\operatorname{End}_{G} C_{lc}(G,R)
  \cong \varprojlim_n R[G_n]^{op}.
\]

A quotient onto $C_3$ cannot factor through this $2$-adic tower, proving that
the relative congruence completion is not the full profinite completion.

## Theorem 132.G -- finite three-view theorem

The action $S_3\curvearrowright\mathbb P^1(\mathbb F_2)$ gives a uniform IRS
on three conjugate $C_2$ stabilizers.  The rooted, generator-labelled Schreier
graph reconstructs its embedded stabilizer; unrooting forgets it.  The action
groupoid has 18 arrows, isotropy $C_2$, and groupoid mass $1/2$, whereas its
orbital commutant is the two-dimensional Hecke algebra

\[
\mathbb Q[I,O]/(O^2-2I-O), \qquad \operatorname{spec}(O)=(2,-1,-1).
\]

These are exact related views with explicit losses, not interchangeable
encodings.  A biased-root path furnishes the mass-transport counterexample.

## Theorem 132.H -- deformation--Hecke naturality

For the stated noncommuting $F_2\to\mathrm{GL}_2(\mathbb Q)$ representation,
the gauge complex has dimensions $(4,8)$, differential rank three, and
cohomology dimensions $(1,5)$.  Five trace--determinant coordinates have
Jacobian rank five and kernel exactly equal to the gauge image.  At the
identity representation the gauge rank drops to zero and the character rank
to two, sharply delimiting reconstruction.  The finite Hecke span acts as a
chain map on every deformation degree; object-per-dimension here becomes
object-and-correspondence-per-cohomological-degree.

## Theorem 132.I -- Palm--IRS measured pilot

For Bernoulli subsets of $C_3$, all 40 basis Campbell identities hold.  Palm
reduction has four rooted objects and eight arrows and is pmp under inversion.
Its isotropy law is

\[
(1-p^2)\delta_1+p^2\delta_{C_3},
\]

whereas the ordinary stabilizer law differs by $(1-p)(1-2p)$ in its
$C_3$ coefficient.  The induced factor graph is not the IRS Schreier graph.
For a biased root law, the Radon--Nikodym cocycle exactly restores mass
balance.  This is a finite measured control, not yet an lcsc theorem.

## Theorem 132.J -- rank-one dynamics and trace fold

The cyclic subgroup generated by
$A=\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)$ is a concrete
$P_1$-Anosov subgroup with transverse boundary flags.  Conjugation changes
finite Cartan projection but preserves stable Jordan drift and translation
length, making flag/frame placement a retained residual.  A parabolic has
unbounded but sublinear Cartan drift and fails the boundary-pair condition.
Hyperbolic traces obey $t_n=3t_{n-1}-t_{n-2}$, and the trapped one-orbit
transfer determinant is $(1-q)^{-1}$.  Its pressure Hessian is zero, so a
mixing multi-orbit code is the next required carrier.

## Theorem 132.K -- guarded cross-line reflection

Eight comparison nerves and 66 rule schemas expose several genuine crossings.
The finite orbital and Hecke constructions share the same operator $O$, giving

\[
\exp\!\left(\sum_{n\ge1}\frac{\operatorname{tr}(O^n)}n z^n\right)
=\frac1{(1-2z)(1+z)^2}=\frac1{1-3z^2-2z^3}.
\]

The congruence cylinder and solid convolution meet in an exact commutant; the
Hecke correspondence acts degreewise on deformation; the metric normal fibre
and rank-one frame fibre exhibit a partial relative pattern.  Strict
cross-line retrieval returns zero candidates, while guarded relaxation exposes
39 pairs and 214 triples/quadruples.  Those scores remain visibility only.

## Theorem 132.L -- assured and stored closure

All 480 prospective masks preserve their hashes across 30 families.  A
standalone reconstruction passes 33 exact checks; 134 warning-free Lean
theorems and 40 hostile controls retain the decisive type separators.  The
append-only grammar has 3,116 productions.  The atlas reconstructs 3,873
nodes, 5,034 edges, 3,866 higher cells, 130,377 proof routes, and 1,875
residual signatures, with an identical disposable SQLite view.

Together these results make residual transport an operational pattern across
metrics, cycle boundaries, nearby filtrations, coefficients, actions,
deformations, measured roots, and dynamics.  They do not construct the mixed
higher-Chow precycle, selected nearby normal function, global semistable period
atlas, infinite Palm receiver, mixing pressure metric, arbitrary-cycle pass,
or universal quantifier.  These theorems do not prove the unrestricted Hodge
conjecture.

> **Freeze evidence, not ontology.**
