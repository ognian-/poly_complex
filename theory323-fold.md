# Theory323 — compact-support comparison and the exact shifted-filtration obstruction

Baseline `5fb4ad11d03a58980123717a485b7cb2e1de5e44`. Fresh conditioned
comparison/corpus role, begun after `theory323-blind-halo.json` was frozen
at SHA256 `2e09df88fdadffef205bd8cff4083c0fc74a7e90fa675c6444e9a058834c9d1f`.
Receiver-local written proofs and exact rational companions; root alone
adjudicates atlas authority. `automatic_promotions=0`.

## 1. Outcome: a real obstruction and a separately filtered positive model

The full-costar class cannot be compared by a filtered quasi-isomorphism
from Theory322's inherited depth-shifted filtration to the usual relative
Hodge complex of `(P1,{infinity})`. The nonzero flux class already belongs
to inherited `Ftilde2`, while the algebraic receiver has `F2 H2=0`.
For the threefold corner this discrepancy is `Ftilde6` versus `F4 H6=0`.
This is a mathematical obstruction, not a failure of bounded search.

There is nonetheless an explicit rational, orientation-normalized
**unfiltered** comparison on the actual relative topological source,
and an explicit **new Tate-refiltered** comparison on its selected
three-generator flux module. The algebraic target is genuinely the pair
`(P1_Q,{infinity})`, with compact-support de Rham complex and all its
Laurent Cech maps given below. These assertions are not equal-Betti-number
relabelings. The old filtration is neither renamed nor promoted to Hodge
status; arbitrary smooth forms do not acquire rational coefficients.

## 2. Verify the actual source before identifying its quotient

Use the exact complex vertices and oriented triangles in
`apoly/theory319_geometry.py`:

    z0=1+i, z1=-1+i, z2=-i, z3=2i/3, z4=0,
    P=[0,1,3]-[1,3,4]+[0,3,4]+[1,2,4]-[0,2,4].

The costar U is the filled triangle `[0,1,3]` together with edges
`[0,2]` and `[1,2]` and their faces. In particular U is not the outer
boundary of P. Let V be the closed star of vertex4, consisting of the
other four triangles. It is the star-shaped quadrilateral with cyclic
vertices `(0,3,1,2)`. Directly from the planar embedding and orientation,

    P=V union U,  V intersection U=L=boundary V,
    L=[0,3]-[1,3]+[1,2]-[0,2].

There are no crossed triangles: their signed determinants are all
positive and their shared radial edges give the displayed fan. The
quotient inclusion `V/L -> P/U` is a continuous bijection between compact
Hausdorff spaces and hence a homeomorphism. Since V is a disk,
`V/L` is its one-point compactification, a sphere. More explicitly,
write a nonzero interior point uniquely as `s*y`, `y in L`, `0<s<1`,
and send it to

    q(s*y) = s/(1-s) * y/|y| in C,  q(0)=0.

This radial/angular homeomorphism is orientation preserving. Extending
it by `q(U)=infinity` gives a continuous map of pairs
`q:(P,U)->(P1(C),{infinity})` inducing a homeomorphism on quotients.
It is not algebraic, holomorphic, or a homotopy equivalence on the two
individual spaces: P is contractible whereas P1 is not. It is an actual
relative-cohomology comparison through the quotient, not a claim that
the two pairs are homotopy equivalent componentwise.

The rational cone has differential `D(a,b)=(da,ra-db)`. Its closed
dual cone chain is `Gamma=(V,-L)`. Integration against Gamma defines a
literal chain map `pi_M:M_Q -> Q[-2]`; inclusion `i_M(1)=z`, where
`z` is the bulk cochain dual to `[1,2,4]`, is a section. The executable
matrices have dimensions `(5,13,10,1)` and ranks `(5,8,1)`, hence only
H2 survives. Since `pi_M(z)=1`, the displayed maps are quasi-isomorphisms.
This uses a constructed map, a constructed section and an exact kernel
calculation, not an inference of a comparison from Betti numbers alone.
On cohomology it agrees with `q*` because both send the positively
normalized sphere generator to the class pairing1 with Gamma.

For the selected module K use

    |e|=1, |z|=|r|=2,  de=z+r, dz=dr=0,
    e -> bulk [1,2]*, z -> bulk [1,2,4]*, r -> boundary [1,2]*.

This is an actual inclusion into the rational cone. Smoothly these are
`E=(eta,0)`, `Z=(T,0)`, `R=(0,eta|U)` from Theory322; the displayed
integrals give precisely the rational cochains. Gauge replacements
change E by the already retained cone boundaries and do not change
the period normalization. One has

    <Z,Gamma>=1, <R,Gamma>=-1, <DE,Gamma>=0.

Thus neither R nor Z is erased. The K inclusion is an unfiltered
quasi-isomorphism because it induces the same nonzero normalized class
and the remaining finite cone kernel is acyclic.

## 3. Explicit algebraic de Rham target and filtered contraction

For X=P1_Q and A={infinity}, the kernel of restriction of de Rham
complexes `Omega_X -> Omega_A` is

    C_dR = [O_X(-A) -> Omega_X^1]
         = Omega_X^bullet(log A)(-A)
         = [O(-1) -> O(-2)],                         (1)

in degrees0,1. This follows degreewise from the restriction exact
sequence; it is the relative pair complex, equivalently the compact
support model of A1. In particular ordinary logarithmic forms without
the twist `(-A)` would give a different complex and different cohomology.

Use the affine cover U0=Spec Q[z], Ui=Spec Q[w], w=1/z. Express everything
on the overlap in z. Degree0 chart sections are
`Q[z]` and `z^-1 Q[z^-1]`; degree1 chart sections are
`Q[z] dz` and `z^-2 Q[z^-1] dz`. The latter includes the sign in
`dw=-z^-2 dz` by allowing arbitrary coefficients. The Cech totalization is

    C0 = Q[z] direct-sum z^-1 Q[z^-1],
    C1 = Q[z,z^-1] direct-sum (Q[z] dz direct-sum z^-2 Q[z^-1] dz),
    C2 = Q[z,z^-1] dz,
    D(f0,fi)=(fi-f0,df0,dfi),
    D(g,a0,ai)=ai-a0-dg.                            (2)

The Cech degree sign on dg makes D squared zero. Filter (2) by ordinary
form degree: g and all functions have F-level0; a0,ai and b have
F-level1. This is the unshifted relative Hodge filtration.

Write f0[k],fi[k],g[k],a0[k],ai[k],b[k] for the monomial z^k in each
slot (with dz in form slots), in their allowed ranges. Define

    res(b[k])=1 if k=-1, else0; res=0 on C0,C1,
    j(u_dR)=b[-1]=dz/z in Cech degree1 and form degree1,
    h(g[k])=-f0[k] for k>=0, and fi[k] for k<=-1,
    h(b[k])=-a0[k] for k>=0, and ai[k] for k<=-2,
    h(b[-1])=h(a0[k])=h(ai[k])=h(f0[k])=h(fi[k])=0.    (3)

Then, over Q and for every Laurent monomial,

    res D=0, res j=id, Dh+hD=id-j res, h^2=0.         (4)

For example `Dg[k]=-k b[k-1]`. For k>0 the two terms in (4) are
`g[k]-k a0[k-1]` and `k a0[k-1]`; for k<0 they are
`g[k]+k ai[k-1]` and `-k ai[k-1]`; k=0 is immediate. The other slots
are exactly their Cech inverse images, except b[-1], which is the
retained residue. This proves (4) on every basis element and thus on
all finite Laurent sums. The executable checks a bounded window;
the written formula is not restricted to that window.

All maps in (3)-(4) preserve F. Consequently this is a genuine filtered
strong deformation retraction onto `Q*u_dR` in degree2 with
`F1=C*u_dR`, `F2=0`, not merely an unfiltered contraction. The associated
graded F0 complex is the acyclic Cech complex of O(-1); F1 has the
single class dz/z. This also proves strictness directly.

The Betti generator u_B is normalized by integration1 over the positively
oriented sphere. The de Rham generator has period

    integral_(|z|=1) dz/z = 2*pi*i,
    comp_B_to_dR(u_B)=(2*pi*i)^(-1)*u_dR.              (5)

The sign agrees with (2): a partition-of-unity lift of the overlap
one-form gives the sphere form `d rho_i wedge dz/z`, with rho_i increasing
from the finite chart to infinity, whose integral is +2*pi*i.
Equation(5), not an identity between the two Q-bases, is the rational
Betti/complex de Rham comparison. No transcendental factor is asserted
to be rational or estimated by the executable.

## 4. The exact obstruction and the honest replacement filtration

In the inherited smooth full-costar complex,

    Ftilde^p M^n = F^p Omega^n(P) direct-sum F^(p-1) Omega^(n-1)(U).

The actual eta is a (1,0)-form. Therefore `R=(0,eta|U)` belongs to
`Ftilde2`, is closed and is not exact, as its Gamma period is -1.
Its class equals `-[Z]`. Any filtration-preserving quasi-isomorphism
to the target in (1) would send this nonzero class into `F2 H2=0`,
contradicting injectivity on H2. More generally a zigzag of filtered
quasi-isomorphisms would induce an isomorphism of filtered cohomology
and is equally impossible. This argument already applies to the
three-generator subcomplex with `Ftilde1 K=K`, `Ftilde2 K=Q*r`.

For three factors, the class `R tensor R tensor R` has pairing -1 and
belongs to `Ftilde6`; the class of Z cubed is its negative. The algebraic
pair `((P1)^3,union coordinate-infinity divisors)` has compact-support
cohomology of A3, type(3,3), so F4=0. Hence corner tensoring amplifies
rather than repairs the mismatch. The same argument works for m factors.

The separately named replacement on K is

    F_Tate^p K_C = K_C for p<=1, zero for p>=2;
    W_complex,k K = 0 for k<0, K for k>=0.             (6)

It puts e,z,r at the same F-level1. Set H_B=Q*u_B[-2] with the same
complex-weight jump0 and F-level1. The explicit rational maps

    pi(e)=0, pi(z)=u_B, pi(r)=-u_B,
    i(u_B)=z, h_K(r)=e, h_K(e)=h_K(z)=0                (7)

satisfy `pi i=id`, `dh_K+h_Kd=id-i pi`, `h_K^2=0`. They preserve
both filtrations in (6); pi fails to preserve the old Ftilde precisely
on r. Combining (7), (5), and j in (3) supplies the explicit comparison

    (K_Q,F_Tate,W) -> H_B -> C_dR tensor C,
    z |-> (2*pi*i)^(-1) b[-1],
    r |-> -(2*pi*i)^(-1) b[-1], e |-> 0.             (8)

The first arrow is rational, the second is the stated complex period
comparison. The map is a bifiltered quasi-isomorphism after extension
to C. A rational de Rham skeleton H_dR with basis u_dR sits in (8)
via the rational inclusion j. Thus both rational structures and their
complex comparison are explicit.

The weight convention matters. In a Deligne mixed Hodge complex,
`H^n(Gr_k^W)` has weight k+n. Our complexes have **complex** W-jump0,
so their surviving H2 has **cohomological** weight2, i.e. Q(-1).
Putting complex W-jump2 here would incorrectly produce weight4.
F is strict by (4) and (7); the sole surviving cohomology has the
displayed rational structure and type(1,1). These facts directly verify
the mixed Hodge complex axioms for this new selected finite model and
its displayed algebraic target. They do not verify those axioms for
Theory322's whole smooth cone or its inherited filtration.

For m=1,2,3 the tensor comparison has degree2m, complex W-jump0,
cohomological weight2m, F-level m and period factor `(2*pi*i)^(-m)`.
It maps each all-z/r word to `(-1)^(number of r)` times u_B cubed (or
its m-fold counterpart) and any word containing e to0. An explicit
tensor homotopy is

    H_m=sum_j (i pi)^tensor j tensor h_K tensor id^tensor(m-1-j),

with the ordinary Koszul evaluation sign. Telescoping proves
`dH_m+H_md=id-i_m pi_m`; the checker verifies all 3^m words. For two
r factors, for example, `H_2(r,r)=(e,r)-(z,e)`. The old eight bulk
disk/link periods are unchanged: each e has link integral1 and each z
has disk integral1 on the literal source chains, so every ordered
product has period1. The checker reconstructs these finite evaluations;
the inherited smooth identification uses the already proved Fubini
formula. They are not renamed relative-cycle periods or claimed to
detect a new Hodge structure. They remain **source-side auxiliary data**:
(8) kills every word containing e and does not transport the mixed
bulk-period cube into the target's relative cohomology. The relative
Thom/flux class is transported, not all eight auxiliary period observers.

## 5. Source authority, guards and residual

The conditioned exact-source packet is `theory323-corpus-comparison.md/json`.
Lefevre, `1806.02688v1`, section on mixed Hodge complexes, distinguishes
filtered quasi-isomorphism, the shifted complex-weight convention and
the desuspended cone. Its cone uses **unshifted F** and **shifted W**.
This matches the diagnosed obstruction and does not license applying
its theorem to real costars lacking mixed Hodge data. Source scope is
kept separate from the independently written formulas (1)-(8).

`apoly/theory323_fold.py` uses only stdlib rational arithmetic; it exposes
`fixture()`, `receive_packet()` and `evidence()`. The packet accepts
only the named source, algebraic receiver, coefficient comparison,
orientation, retained flux, explicit new filtration, period label,
tensor powers1..3 and exponent windows1..64. Unknown fields, bool-as-int,
period1, erased flux, old-filtration labels and rational-only comparison
labels are rejected. There is no large or persistent cache.

Hostiles: U mistaken for a boundary circle, q mistaken for a componentwise
pair homotopy equivalence, omitted minus on boundary flux, ordinary log
complex mistaken for the compact-support twist, wrong Cech sign, infinity
functions allowed a nonzero constant, Laurent residue discarded, period
2*pi*i suppressed, complex weight confused with cohomology weight, old
Ftilde mistaken for F_Tate, or a chain SDR called a multiplicative DGA
comparison. Tests retain the nonnative and nonmultiplicative flags.

Remaining debt is exact: preserving the inherited filtration is impossible
for this normalized Tate receiver. A different algebraic receiver needs
its own filtered comparison and weight/period computation; alternatively
the client must explicitly permit the declared refiltration, whose
compatibility with its geometric/gauge requirements is not automatic.
No filtered real carrier/AW homotopy, strict multiplicativity, ordinary
DB faithfulness, or native categorical-Kahler arrow follows. A useful
successor is a filtered relative adapter whose boundary data carries the
correct native algebraic Hodge/weight structure, rather than a real-depth
shift, together with explicit treatment of its gauge homotopies.
