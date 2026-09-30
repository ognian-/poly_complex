# Theory328 — projective reconstruction, central inertia and geometric Green data

Conditioned orthogonal geometric lane. Baseline
`be948d40a09af157bb23d0d8cbea1f9b420e8962`, inherited atlas/grammar Theory327.
The blind manual seed is frozen separately in theory328-orthogonal-seed.md,
SHA256 `a2e66beb101f79fd783ead7c60514e4c179ab4b963616faf2d0addacd1b743a4`.
Root confirmed the combined blind freeze before this source reading and
implementation. This packet is advisory; `automatic_promotions=0`.

## Scope and authority

Three receiver-local constructions are made: the missing projective-root
chart of the literal quartic compiler; actual coarse descent after central
character cancellation on a weighted plane; and an explicit smooth Hermitian
metric on the marked Kummer resolution, giving actual geometric norms and a
special-family scalar Green inverse. They are three mathematical families,
not the number of generated examples, tests, or companion leaves.

The first idea originated manually during the blind orthogonal pass. Subsequent
source reading found the general infinity mechanism already present in the
pinned source. Preserve both chronology and source attribution: the blind
calculation was independent reconstruction, not a new source discovery.
The central twist and metric construction are new local derivations from
inherited actual objects. All general source classifications remain distinct.

No constant-Jacobian/global-normalization source claim is re-audited here;
no building map, global Lie extension, perfectoid realization, algebraic Hodge
cycle, Kähler/Ricci-flat metric or GH statement is produced. In particular
an actual scalar Green solution for the displayed forcing family is not an
unrestricted Green-operator estimate on an arbitrary geometric metric.

## 1. Both marked projective charts, with multiplicities retained

Retain the literal compiler and coefficient order:

```text
p=1+xy,
Phi(T)=(1-yT)^3(pT-x)
       +(pT-x)^2[4y(yT+1/2)+z3(pT+x/2)+z4 T^2],
P(T)=qT^4+rT^3+cT^2+T-b.
```

Work over characteristic zero; the executable companion uses exact Q.
The source root `[x:p]` is always defined: x=0 forces p=1.
The U!=0 chart has `P(t)=0,a^2=P'(t)`, `t=x/p,a=1/p`.
The T!=0 chart has

```text
z=1/t=p/x, A=z*a=1/x,
F(z)=q+rz+cz^2+z^3-bz^4=0, A^2=-F'(z).
```

Indeed `P(t)=t^4F(1/t)` gives `P'(t)=-t^2 F'(1/t)` on the root locus.
The minus sign and A=z*a are compulsory gluing data, not aliases.

For a supplied projective marking with A!=0 define

```text
x=1/A, y=z-A,
z3=6A^2-4Az-2bA^3,
z4=A^2c+3A^3-A^2z+Az^2-3bA^2z^2.
```

The two equations solve
`r=-A^2-2cz-3z^2+4bz^3`, `q=-rz-cz^2-z^3+bz^4`.
Full compiler expansion then gives P. Alternate proof: low coefficients
b,c and linear coefficient1 agree; the remaining residual is dq+dr*z,
whose value/derivative matrix `[[1,z],[0,1]]` has determinant1.
On z!=0 this agrees exactly with Theory327's finite inverse after
`t=1/z,a=A/z`. The finite checker is extended to q=0 as well: the
reconstruction proof only requires its marking/root identities and ta!=0,
not an artificial leading-coefficient restriction.

At simple infinity, z=0 means `q=0,A^2=-r`, so r!=0 and the two C-markings
each reconstruct a finite source with p=0. For example
`P=-4T^3+3T^2+T-5` gives

```text
A= 2: (x,y,z3,z4)=( 1/2,-2,-56, 36),
A=-2: (x,y,z3,z4)=(-1/2, 2,104,-12).
```

The projective fibre Jacobian for equations `(F,A^2+F')` is
`[[F',0],[F'',2A]]`, determinant `-2A^3` on the marked root. It is
-16 and16 at those two infinity points. The finite-chart determinant
remains `2a^3`; the sign changes with the displayed chart convention.
These are fibre-variable Jacobians, not smoothness Jacobians in coefficients.

At p=0 direct expansion gives `q=0,r=-1/x^2!=0`. Thus q=r=0 has no
finite source mapping to infinity in this unchanged affine source class.
For `P=T^2+T`, F=z^2+z^3 has a double infinity root with A=0.
For `P=T`, F=z^3 has a triple infinity root with A=0. Both remain omitted.
This is an exact source-class obstruction, not a no-path search result.

The checker reports multiplicity in the fixed degree-four homogenization,
not merely the affine degree. If a root has multiplicity m>=2, its local
root algebra has length m; adjoining A with a monic quadratic equation
makes a free rank-two algebra, with sole marking A=0. Its marked local
scheme length is therefore 2m (4 and6 in the examples), not a reduced count
of one or two. At a simple root either marking has local length1.

Old boundaries remain: finite a=0 is critical and omitted; t=0,a=-1 is
unramified but omitted, with y-pole numerator2 and determinant-2; t=0,a=1
is retained with source `(0,-c,r-7c^2,q-c^3)`. No unmarked full-fibre
enumerator is asserted. Reopen multiple-root infinity only with a different
native source/compactification and a comparison to this retained compiler.

## 2. A central twist descends, while the tangent bundle does not

Let `X_k=P(1,1,k)` over C, k=2 or3, with coarse map pi:X_k->Y_k.
Use exactly Theory327's tangent transitions and frames. At its sole stacky
point `[0:0:1]`, mu_k acts on T by zeta*I. The full action is nontrivial;
T cannot be pi-pullback. At k=2 its determinant action is nevertheless
trivial. No determinant-only criterion is used.

The w atlas has `(s,t)=(u/w^(1/k),v/w^(1/k))`, with mu_k multiplying
both coordinates. A component of O(-1) obeys

```text
l_v=a*l_u, l_u=s*l_w, l_v=t*l_w, a=t/s.
```

Its fibre character is zeta^-1, cancelling T's zeta. Thus E=T tensor O(-1)
has trivial full inertia. The actual E transitions, not abstract characters,
are

```text
K_uv=a J_uv=[[-a^-1,0],[-k b a^-k,a^(1-k)]],
K_wu=s J_wu=[[-t/s,1],[-k s^-k,0]],
K_wv=t J_wv=[[1,-s/t],[0,-k t^-k]].
```

The inverses exist on their exact overlaps; determinants are respectively
`-a^-k,k s^-k,-k t^-k`. Substitution proves
`K_uv(t/s,s^-k) K_wu=K_wv` identically. Every Laurent monomial in the
last two matrices has total degree divisible by k, so these matrices are
mu_k-invariant and descend to the actual coarse overlap rings.
On the coarse w chart E is the free rank-two module over `C[s,t]^mu_k`.
On u,v charts it is the ordinary rank-two module, glued by the displayed
invariant matrices. This explicitly constructs a coarse bundle E_Y with
pi^*E_Y=E; no merely numerical inertia check supplies the cocycle.

The source criterion agrees precisely: [Alper, *Good moduli spaces for Artin
stacks*, Theorem10.3, pp.2386–2387](https://www.numdam.org/article/AIF_2013__63_6_2349_0.pdf)
identifies coarse bundles with bundles having trivial fibre stabilizers on a
locally noetherian good moduli stack. Here characteristic zero makes finite
mu_k linearly reductive; each affine quotient chart is a good moduli chart
by his Example8.3/Thm13.2 (and tame coarse maps by Example8.1). All hypotheses
hold. This criterion is for vector bundles, not arbitrary coherent sheaves;
the explicit local gluing above independently proves this instance.

End(T) has matrix-unit characters w_i-w_j, all zero for the scalar tangent
action. Its transitions are the genuine conjugations Ad(J), in ordered basis
(E11,E12,E21,E22), invariant on w overlaps and satisfying the exact triple
cocycle. Since Ad(sJ)=Ad(J), End(T)=End(E) descends as End(E_Y), including
its multiplication and unit. It is a **split Azumaya algebra** in the sense
End of a bundle, not necessarily a globally trivial matrix algebra. E_Y is
still nonsplit as a sum of line bundles: otherwise pulling back and twisting
by O(1) would split the inherited nonsplit tangent bundle. A Brauer obstruction
would be a false conclusion in this actual example.

For a nonscalar hostile `diag(zeta,zeta^-1)` at mu_3, determinant inertia
is again trivial but End characters are `(0,2,1,0)`, nontrivial. Thus neither
trivial determinant nor formal use of the End operation guarantees descent.

### Chern coefficients and degrees are different receivers

Write h=c1(O(1)). The inherited Euler sequence gives
`c1(T)=(k+2)h`, `c2(T)=(2k+1)h^2`. Twisting by O(-1) gives
`c1(E)=kh`, `c2(E)=kh^2`. For a rank-two bundle with Chern roots alpha,beta,
End roots are `(0,0,alpha-beta,beta-alpha)`. Consequently

```text
c1(End T)=0,
c2(End T)=4c2(T)-c1(T)^2=k(4-k)h^2.
```

The coefficients are4 for k=2 and3 for k=3. They are not integration
degrees. The representable map `P^2->X_k`, `[U:V:W]->[U:V:W^k]`, has
generic degree k and pulls h back to the ordinary hyperplane. Hence
`integral_Xk h^2=1/k`. Coarse bundle degrees are therefore

```text
degree c1(E_Y)^2=k, degree c2(E_Y)=1,
degree c2(End E_Y)=4-k, namely2 or1.
```

The coarse map is generically degree1, so its rational pushforward preserves
these degrees. This also checks expected integrality for the locally free
coarse bundles. No singular tangent sheaf or unweighted coarse hyperplane
is substituted for either bundle. Original T nonsplitting discriminants
-4 and-3 remain unchanged. No Tits-building classification is executed.

## 3. An actual metric and a special-family geometric Green inverse

Use the same irrational torus A=C^2/BZ^4, theta=sqrt(2), and its Kummer
resolution X. The old smooth bumps h_w, widths1/8,1/16,1/32, their positive
defining normalization I0, and all-order derivative recurrence are retained.
For k=h_w1-h_w2, H(y)=integral_0^y k, the inherited scalar kernel gives
`Phi=-G*k`, `Phi''=k`, `Phi'=H`, with `|Phi|<=1/6,|H|<=1`.
Both currents and all derivatives of Phi vanish near y1 in (1/2)Z, while
Phi itself extends by its corresponding local constants. Irrational periods
and semipositivity are unchanged; positive does not mean Kähler.

Here is a specified global metric, not an assumed missing Ricci-flat input.
The shortest nonzero lattice vector has length at least1: nonzero n2 or a
y-integer has length at least1, and otherwise the x1-integer does. Distinct
two-torsion points consequently have flat distance at least1/2. Choose
16 disjoint quotient balls of radius `0<R<=1/16` around these points.
Throughout them, distance(y1,(1/2)Z)<1/8; hence k,H and all nonconstant
derivatives of Phi are identically zero.

Each A1 resolution is the incidence surface in C^3 times P^1 resolving
`XY=Z^2`. In one chart `(u,v)` its map is
`(X,Y,Z,[xi:eta])=(u,u v^2,u v,[1:v])`; the other is
`u'=u v^2,v'=1/v`. Pull back the ambient Euclidean plus Fubini–Study metric:

```text
g_A1=|du|^2+|v^2du+2uvdv|^2+|vdu+udv|^2
     +|dv|^2/(1+|v|^2)^2.
```

This is smooth and positive, including the exceptional divisor. Its Hermitian
determinant is

```text
|u|^2(1+4|v|^2+|v|^4)
 +(1+|v|^2+|v|^4)/(1+|v|^2)^2 >0.
```

The formula agrees on the other chart because it is pulled back from one
actual ambient metric. Positivity is a global sum-of-squares/determinant
argument, not testing only a rational point of the exceptional divisor.

Let rho be the centered torus Euclidean radius away from the exceptional
divisor, and let chi smoothly equal0 for rho<=R/2 and1 for rho>=R. One
literal choice is `chi=eta(t)/(eta(t)+eta(1-t))`,
`t=(rho^2-R^2/4)/(3R^2/4)`, with eta(t)=exp(-1/t) for t>0 and0 otherwise.
The cutoff is constant near the exceptional locus, where radius need not
extend smoothly. For exact positive rational s define, inside each ball,

```text
g=chi*s^2*g_flat+(1-chi)*g_A1,
g_flat=dx1^2+dx2^2+dy1^2+dy2^2.
```

Outside the balls set g=s^2*g_flat. Convex positivity and collar agreement
give a global smooth positive Hermitian metric on X. It is not asserted
Kähler: cutoff gluing need not preserve closure. All changed-metric regions
have k=H=0 and Phi constant, so their geometry creates no derivative error.

With real orthonormal-wedge norms and d^c=-d composed with J, this gives
actual global identities and bounds:

```text
dd^c Phi=T_w1-T_w2=k dx1 wedge dy1,
Delta_g Phi=-s^-2 k,        Delta_g=d_g^*d >=0,
|d Phi|_g<=s^-1,
|dd^c Phi|_g,|Hess_g Phi|_g <=s^-2*(2/w1+2/w2),
|T_w|_g<=2/(w*s^2).
```

The displayed forcing is extended by0 inside the exceptional balls. Set
`Phi_g=Phi-(Vol_g X)^-1 integral_X Phi dV_g`. Then Phi_g is the actual
mean-zero geometric Green solution for this forcing: it solves the global
scalar equation, and uniqueness follows because a harmonic function on a
compact connected Riemannian manifold is constant. The mean is geometric,
not circle Haar. Since subtracting a mean costs at most the oscillation,
`||Phi_g||_infinity<=1/3`. No circle eigenvalue4pi^2 is imported as the first
eigenvalue of the modified geometric metric.

The derivative/current supports lie where g is flat, and the quotient has
volume factor1/2. The lattice determinant is1. Thus the actual geometric
energy and two-form norms satisfy

```text
integral_X |d Phi|_g^2 dV_g=(s^2/2)*integral_0^1 H^2 <=s^2/2,
||T_w1-T_w2||_L2(g)^2=(1/2)*integral_0^1 k^2 <=2/w1+2/w2,
||T_w||_L2(g)^2<=(1/w).
```

These are explicit geometric quantities; middle-dimensional form L2 norms
are scale-invariant, unlike the pointwise norms and Dirichlet energy.

For completeness an explicit global volume bound yields a genuine geometric
potential L2 bound too. On the shell rho in [R/2,R], the invariant embedding
and projective projection imply
`g_A1 <=(5R^2+4/R^2)g_flat`; the Euclidean derivative part is at most
5rho^2*g_flat and FS part at most rho^-2*g_flat. Put
`M=max(s^2,5R^2+4/R^2)`. A resolved ball of radius a has exact induced volume
`pi^2[(2/3)a^8+(5/6)a^4]`: integrate the determinant in radial variables
e=|u|^2,r=|v|^2 with e<a^4/(1+r)^2. The two elementary integrals are4/3
and5/6. Bounding pi^2<10, shell volume by M^2 times flat quotient volume,
and the outside volume by s^4/2 gives

```text
Vol_g X <= V(s,R)=s^4/2+40 M^2 R^4
                   +160[(2/3)(R/2)^8+(5/6)(R/2)^4],
||Phi_g||_L2(g)^2 <=V(s,R)/9.
```

This deliberately generous bound is for the actual specified metric. It is
not an unrestricted Green norm, spectral-gap theorem, Ricci-flat estimate,
diameter-collapse conclusion or rationalization of the underlying class.

## Source correspondence, guards and implementation

Read-only mirrored v1 files were inspected only after the blind freeze:

| Paper/file | SHA256 and selected anchors |
|---|---|
|2609.33491 `sections/marked-root.tex`|`f1a9dcc45e2bf6650a9240a6a6b5f727e9d363e149f1203b31c30cab2bcc8b58`; eq:compiler, eq:root-derivative, the full finite/zero/infinity fibre proof|
|2609.33491 `sections/normalization.tex`|`f15243d458b0ae0f19637304eb6b11bb1b68a0ebb7f4293cbeed4bba4ab8b3e6`; eq:gluing, eq:infinity-chart, eq:uv-reconstruction, eq:boundary, multiplicity argument|
|2609.33488 `main.tex`|`646a63409463aec1247a1702a0ef83acb72ac56144e3b1ed072a16ecbac2d8d3`; Cox quotient/framing, building correspondence1554–1580, strict low-rank gate1850–1870|
|2609.33632 `rigidity_gh_k3_draft.tex`|`98cce251be87af03b3107f7a1fb0db6948d2f1d0f6b09e141abdd3fabc98e334`; smooth Kummer construction1775–1841 and adjacent derivative/energy argument1845–1895|

Alper's published 2013 theorem was additionally source-verified at the linked
primary journal PDF, Examples8.1/8.3, Theorem10.3 and proof pp.2386–2387,
and Theorem13.2. This supplemental classical criterion is not a mirror
mutation or a substitution for the explicit coarse overlap construction.

`apoly/theory328_geometric.py` has strict `fixture(mode)`, `receive_packet`,
and `audit` for `projective-marked-chart`, `coarse-tangent-end`, and
`geometric-kummer-green`. The companion keeps chart/sign/multiplicity,
full inertia/frame convention, coefficient-versus-degree normalization,
real metric scale, geometric mean, irrational periods and exceptional guards.
Unknown fields, changed coefficients/receivers, unmarked branches, boolean/
float integer slots, unsupported weights/orders, circle-mean substitution,
arbitrary metric substitution and enlarged exceptional radius are rejected.
Inputs/results are copied. Finite caps do not restrict the written proofs.

Residuals: algebraic full-fibre enumeration beyond a supplied exact Q-marking;
new native producers for critical/multiple-root boundaries; the actual
building map of the nonsplit coarse bundle; Kähler or Ricci-flat metric
construction; arbitrary-forcing geometric Green bounds; and all broad
benchmark gates. These are named reopening tasks, not global impossibilities.
No atlas, grammar, runtime, benchmark registry or roadmap is edited here.

Validation: all18 focused tests pass with
`PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python apoly/test_theory328_geometric.py -v`.
Separate Sage10.9 arithmetic imported none of the new module: its generic
projective reconstruction residual was zero; it independently differentiated
the chart maps, formed the twisted and End conjugation transitions, and
obtained zero triple-cocycle matrices for both k. It independently recovered
the metric determinant identity and differentiated the two radial rational
antiderivatives, giving exact integrals4/3 and5/6. These are algebraic checks;
the written quotient/descent, local length, metric patching and compact Green
uniqueness arguments are retained above rather than replaced by test counts.
