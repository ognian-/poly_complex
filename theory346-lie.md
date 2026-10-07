# Theory346 — actual compact-Lie metric and flux construction

Advisory constructor packet for root adjudication. Baseline
`bab8ff5cca61a4e6adb5b93c0da5b8c359c43a07`; native campaign scope is
`theory346-metric-scope.md`. The fresh blind halo was frozen before this
constructor inspected the source. The construction below is an independent
fixed-frame reconstruction; its finite rational certificates are computational
evidence and its displayed finite-dimensional arguments give the stated local
mathematical scope. No formal kernel or automatic promotion is supplied.

The source is the read-only mirror
`../poly-assist/sources/arxiv/2610.03795/source/AIM_Manuscript.tex`, SHA-256
`c5b2000d4383d3a1425b84341ed2261c8bd9058486ac343dfbff12c2295a713e`.
The mirrored archive has SHA-256
`379e0b5400a3835ef46a859eb7cafb8a1f0c1ccd7b73585038578b5780498add`.
The mirror metadata gives arXiv identity `2610.03795` without an independently
supplied version suffix. Source anchors are `eq:grf`,
`eq:norm-conventions`, `eq:invariant-adjoint`,
`eq:exact-form-operator`, `eq:parameter-metric`,
`eq:product-bracket-normalization`, `eq:product-flow` and `thm:flow`.
The source's global existence/convergence theorem remains source-scoped.

## Fixed actual complex and nonzero exact sector

Let the actual compact group be SU(2)×SU(2). Choose left-invariant vector
generators A1,A2,A3,B1,B2,B3 with

\[
[A_i,A_j]=\epsilon_{ijk}A_k,\quad
[B_i,B_j]=\epsilon_{ijk}B_k,\quad [A_i,B_j]=0.
\]

Their ordered dual basis is a1,a2,a3,b1,b2,b3 and fixes the orientation.
The CE differential is the degree-one derivation determined by

\[
da_1=-a_2a_3,\quad da_2=a_1a_3,\quad da_3=-a_1a_2,
\]

with the same equations for b. Juxtaposition means wedge product. The module
constructs every signed matrix in increasing exterior multi-index order.
This gives dimensions (1,6,15,20,15,6,1), differential ranks
(0,6,9,9,6,0), and d²=0 over Q.

One SU(2) factor has a three-dimensional isomorphism d:Λ¹→Λ² and zero
differential in its other degrees. Tensoring the two complexes gives Betti
vector (1,0,0,2,0,0,1). This is also the group's ordinary real de Rham Betti
vector: invariant averaging commutes with d and connected-group translations
act trivially on de Rham cohomology; averaging an exact invariant form gives
an invariant primitive. Thus harmonic dimensions are not numerical
eigenvalue-threshold decisions.

In particular,

\[
E=d(\Lambda^2\mathfrak g^*)\subset\Lambda^3\mathfrak g^*,\qquad \dim E=9.
\]

A fixed basis B for E consists of the nine columns d(ai bj), i,j=1,2,3.
The (2,1)-bidegree part of this map is already injective, so these columns
are independent. The six pure-factor two-forms lie in ker d; there are no
other kernel directions. This proves rank9 directly. The code never replaces
this space by the single reduced symmetric flux direction.

The Killing form in this rational vector frame is −2I on each factor.
Consequently q=−B=2I, Q=q⊕q=2I6, and the source's Cartan form and potential are

\[
\rho=2(a_1a_2a_3+b_1b_2b_3),\quad
\beta=-2\sum_i a_i b_i,\quad d\beta\ne0.
\]

For example dβ(Ai,Aj,Bk)=2εijk and
dβ(Ai,Bj,Bk)=−2εijk. These signs follow from the displayed CE differential,
and agree with the source's potential convention. Exactness here means
membership in the actual image of d2.

## Varying metric, adjoint and genuine coupling

The supplied family consists of actual left-invariant metrics and closed
three-forms

\[
g=2(P\otimes I_3),\quad P=\begin{pmatrix}x&z\\z&y\end{pmatrix},\quad
x>0,\ y>0,\ D=xy-z^2>0,\quad H_r=\rho+r\,d\beta.
\]

For any positive six-dimensional metric g, the exterior Gram matrix is

\[
G_p[I,J]=\det((g^{-1})_{I,J}).
\]

This is the compound matrix of g−1, hence is positive definite and analytic
on the positive metric cone. Every invariant L² inner product has the same
factor Vol(g); it cancels in the adjoint identity. Therefore

\[
\delta_{p+1,g}=G_p^{-1}d_p^T G_{p+1},\qquad
L_{p,g}=d_{p-1}\delta_{p,g}+\delta_{p+1,g}d_p.
\]

These are the restrictions of the geometric adjoint and Hodge Laplacian:
left translations are isometries, so δ and L preserve invariant forms.
The differential stays fixed. All operators on this finite space are bounded
with the full space as domain; this statement creates no infinite-dimensional
operator-domain comparison. Harmonic projection is metric dependent, while
its rank equals the fixed Betti number.

An actual native evolving metric is constructed by the local generalized-Ricci
ODE below. At the exact initial data

\[
(x,y,z,r)=(2,1,\tfrac12,\tfrac13),
\]

the reconstructed field gives

\[
\dot P=\begin{pmatrix}-221/441&-919/882\\-919/882&65/147\end{pmatrix},
\qquad \dot r=-136/147.
\]

Thus both factor scales vary, the nonzero cross-factor coupling varies,
and the nonzero exact flux varies. The Gram matrices and adjoints are
evaluated at these actual metrics. Their time derivatives use
(g−1)dot=−g−1 gdot g−1 and the exact derivative of each compound minor;
δ3dot is nonzero at this point. They are not a declared family of unrelated
positive weights.

For an explicit harmonic transport witness, set
ρa=2a1a2a3 and ρb=2b1b2b3. At this coupled metric their unique harmonic
representatives are

\[
\mathcal H_g(\rho_a)=\rho_a+(3/47)d\beta,\qquad
\mathcal H_g(\rho_b)=\rho_b-(10/47)d\beta.
\]

Hence the harmonic representative of [ρ] is ρ−(7/47)dβ.
The certificate checks both d-closure and δg-coclosure exactly.

## Full range inverse and parameter metric

Let W=BᵀG3B. Define the coordinate operator and orthogonal range projection

\[
A_E=W^{-1}B^TG_3d_2\delta_{3,g}B,\qquad
\Pi_E=B W^{-1}B^TG_3.
\]

This is the restriction A=dδg|E in the fixed nine-dimensional image basis.
For η,ζ∈E,

\[
\langle A\eta,\zeta\rangle_g
=\langle\delta_g\eta,\delta_g\zeta\rangle_g.
\]

If the quadratic form vanishes, η=dγ and δgη=0, so
|η|²=⟨dγ,η⟩=⟨γ,δgη⟩=0. Thus A is positive definite on E for every positive
metric. This is a proof over all such real metrics, with rational examples
checked independently. It does not invert dδg on the whole twenty-dimensional
three-form space.

The range-restricted inverse, extended by zero on E⊥, is

\[
R_E=B A_E^{-1}W^{-1}B^TG_3,
\qquad d\delta_gR_E=R_Ed\delta_g=\Pi_E.
\]

Its rank is9. For any closed form ω, its harmonic representative is
ω−RE dδgω: the difference is exact, and its image under dδg vanishes.
On a closed form, vanishing dδg implies coclosure by the same norm identity.

The analytic metric on the parameter space
Sym²+(g*)×(ρ+E) is

\[
\mathbf h((v,\eta),(w,\zeta))
=\tfrac12\operatorname{tr}(g^{-1}vg^{-1}w)
+\langle A^{-1}\eta,\zeta\rangle_{\mathrm{ext},g}.
\]

Its exact form-coordinate Gram matrix is WA_E−1, which is symmetric positive
definite since A_EᵀW=WA_E. At the coupled point it includes off-diagonal
entries 1/63 between the coordinates d(a1b2) and d(a2b1), and similarly for
the other swapped index pairs. The diagonal entries are1/7 for i=j and
8/63 for i≠j. At Q the same Gram matrix is I9/4. The inverse metric genuinely
varies. Analyticity follows from the fixed d matrices, positive compound
Grams and inversion on the positive exact range.

## Exact ordinary invariant spectrum and gaps

Under diagonal SO(3), mixed two-form coordinates are matrices M∈Mat3.
Expanding the preceding Gram formula gives

\[
A_E(M)=aM+b(\operatorname{tr}(M)I-M^T),
\quad
a=\frac{x^2y+xy^2+2z^3}{2D^2},\quad
b=\frac{z(2xy+xz+yz)}{2D^2}.
\]

The three exact-range eigenvalues are λtr=a+2b on the scalar direction,
λsk=a+b on skew matrices, and λst=a−b on symmetric traceless matrices,
with multiplicities1,3,5. Positivity is guaranteed by the range argument
above; in particular λst=(x+y−2z)/(2D) and
λsk=(xy+z²)(x+y+2z)/(2D²) are visibly positive on P>0.

Degree1 has the factor-index operator

\[
K=\tfrac12P(P^{-1}\circ P^{-1}),
\]

where ∘ means entrywise multiplication. Its trace is a and its determinant
is k=(xy+z²)/(4D²). Thus
λ±=(a±√(a²−4k))/2, each of multiplicity3 in degree1.
Self-adjointness gives real eigenvalues and positivity gives λ±>0.
Hodge decomposition and the intertwining by d give degree2 the degree1
eigenvalues plus the nine exact-range eigenvalues. The Hodge star gives
degree5/4 their degree1/2 spectra and gives degree3 two harmonic modes and
two copies of the exact-range spectrum. Hence the actual ordinary graded
invariant heat trace is

\[
Z_g(\tau)=4+12e^{-\tau\lambda_-}+12e^{-\tau\lambda_+}
+4e^{-\tau\lambda_{tr}}+12e^{-\tau\lambda_{sk}}
+20e^{-\tau\lambda_{st}},\qquad \tau>0.
\]

The full invariant gap is the minimum of these five positive numbers; the
degree3 gap is min(λtr,λsk,λst). The trace has Zg(0)=64 and limit4 as τ→∞.
It is neither a supertrace nor a tracial/L² invariant. At Q,
ZQ(τ)=4+24e−τ/2+36e−τ and the gap is1/2. At the coupled point,

\[
\lambda_\pm=(25\pm2\sqrt{46})/49,\quad
(\lambda_{tr},\lambda_{sk},\lambda_{st})=(94/49,72/49,4/7).
\]

Its full invariant gap is (25−2√46)/49 and its degree3 gap is4/7. All seven
degree characteristic polynomials are preserved in the rational certificate.
The root's independently written `apoly/theory346_symbolic_check.py` and
`theory346-symbolic-validation.json` also reconstruct all81 exact-range
entries and all36 degree1 entries as rational-function identities, using the
constant CE complex and compound matrices. This is one mathematical family,
not83 independent discoveries. The constructor certificate preserves its
own complete rational-function cancellation check as well.
The invariant subspace is a proper finite part of the manifold's form space.
Its Betti dimensions agree with de Rham cohomology, but its positive gap and
heat trace make no claim about the full manifold spectrum.

A useful uniform bound also follows without solving this family. If
ℓI≤P≤uI, then u−p Gp(Q)≤Gp(g)≤ℓ−p Gp(Q). For any fixed d_p, its positive
squared singular values are bounded below by
ℓ^p/u^(p+1) times those at Q: compare the output norm and the quotient norm
on the source modulo ker d_p. The analogous upper bound is
u^p/ℓ^(p+1). At Q the positive squared singular values of d1,d4 are1/2,
and those of d2,d3 are1. In particular

\[
\lambda_{\min}(A|E)\ge\ell^2/u^3,\qquad
\lambda_{\max}(A|E)\le u^2/\ell^3,
\]

and the full positive invariant Hodge gap is at least
min(ℓ/(2u²),ℓ²/u³,ℓ³/u⁴,ℓ⁴/(2u⁵)). The inverse metric on E is therefore
bounded between (ℓ³/u²)W and (u³/ℓ²)W. A compact positive metric box yields
a uniform finite gap. No uniform gap over the whole noncompact metric cone
is claimed.

## Native local generalized-Ricci evolution and normalization

The source's actual signs are

\[
\dot g=-2\operatorname{Ric}(g)+\tfrac12H_g^2,\qquad
\dot H=-d\delta_gH.
\]

Here H_g² uses both ordered contracted indices, and the full tensor norm is
|H|²full=6|H|²ext. The adjoint uses exterior inner products. Confusing these
conventions changes the metric equation and scalar variation.

The module constructs Ricci independently by the Koszul connection

\[
2g(\nabla_UV,W)=g([U,V],W)-g([V,W],U)+g([W,U],V)
\]

and then contracts R(Z,U)V over Z in the fixed frame. It computes H_g² by
the full ordered tensor contraction. Separately, it reconstructs the source's
product contraction equations and compares both tensors and all four flow
components at the three certified rational points. Thus agreement is with
two genuinely different calculation paths, not two copies of one source
formula.

The full vector field is rational, hence analytic on positive metrics and
the affine flux class. It is tangent to that class because Hdot is exact.
The product family is preserved: diagonal adjoint symmetry forces invariant
symmetric tensors to have P⊗q form, and invariant alternating two-forms in
this family are multiples of β. δg commutes with these symmetries, so the
flux equation stays on ρ+R dβ. The analytic ODE theorem consequently gives
a unique native local solution germ for every supplied P>0 and r. Positivity
persists on some open time interval. The exact nonzero initial jet proves
that the coupled example's actual solution metric varies. The constructor
does not assert an evaluated positive-time solution value from a Taylor jet.

For S=scal(g)−|H|²full/12, differentiating the contraction and cancelling
the invariant divergence in scalar variation gives

\[
dS(v,\eta)=-\langle \operatorname{Ric}-H_g^2/4,v\rangle_g
-\langle H,\eta\rangle_{\mathrm{ext},g}.
\]

Self-adjointness of A and η∈E give
⟨A−1dδgH,η⟩ext=⟨H,η⟩ext. Therefore the native vector field is
grad_h S and

\[
\dot S=2|\operatorname{Ric}-H_g^2/4|_g^2
+|\delta_gH|_{\mathrm{ext},g}^2\ge0.
\]

At the coupled point S=295/1029 and Sdot=14939677/3176523>0. At the
standard pair (P=I,r=0), both derivatives vanish and S=1. At the nonstandard
pair (P=[[3,−1],[−1,1]],r=1), both derivatives again vanish and S=3/4.
These stationary checks reconstruct the source's two distinct pairs; they
give no theorem about which basin contains the coupled initial data.

Global existence, compactness and convergence in the pinned source use
additional proper-energy and Łojasiewicz arguments. They were not
independently established by this bounded constructor. Conditional use of
that source theorem must retain compact connected semisimple G, invariant
g,H, closed H and the same nonzero-sign Cartan class. In particular, neither
our finite positive gap nor local scalar monotonicity proves that theorem.

## Callable boundary, checks and residuals

`apoly/theory346_lie.py` supplies
`Theory346CompactLieMetricFluxInput-v1` →
`NativeCompactLieMetricFluxEvolution`, with `fixture()` and
`receive_packet(packet)`. The literal accepts bounded exact rational x,y,z,r,
the fixed actual CE realization, the prescribed positive Cartan class, and
ordinary finite invariant trace. It evaluates the supplied variable inputs.
Unknown fields, wrong sorts/trace/class, nonpositive metrics, floating values
and expression strings are rejected. String coefficients are parsed by a
bounded integer/fraction grammar and Fraction, without eval/sympify.
The callable flux family is one-dimensional; its computed exact operator
and inverse metric still cover the whole nine-dimensional E. The lower
mathematical functions support arbitrary supplied positive rational6×6
metrics and closed forms in ρ+E, with the local general-flow theorem as above.
No arbitrary full-metric public packet is advertised.

Validation command:

```bash
/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python /home/ogi-agent/github/poly_complex/apoly/theory346_lie.py
```

The runner uses Python/SymPy1.14.0 from the existing Sage environment; host
Python lacks SymPy. `theory346-lie-validation.json` stores exact rational
matrices, all adjoint and Laplacian identities, full E rank/inversion,
harmonic representatives, characteristic polynomials, flow signs and scalar
normalization. Hostile cases include singular/indefinite/negative metrics,
floating and expression coefficients, nonclosed flux and flux outside the
prescribed Cartan class. The latter are scope rejections, not impossibility
claims for other generalized-Ricci equations.

Residuals and reopening conditions are: a full-manifold spectral comparison
requires its own operator and analytic checker; independent global
convergence requires properness/compactness and the analytic-gradient
convergence argument; basin membership requires actual trajectory control;
native return of positive-time values requires controlled ODE integration or
an explicit solution; a broader public metric/flux input requires a separate
bounded actual-data adapter. There is no algebraic-cycle, categorical,
building/L², condensed or perfectoid realization supplied by this compact
finite client. Benchmark and trajectory integration belong to root; all
constructor results remain advisory until receiver-local adjudication.
