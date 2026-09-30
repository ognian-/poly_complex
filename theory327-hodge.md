# Theory327 — the fixed cut cannot bound locally; the regular-data producer must be global

Baseline `178580730367ed6e159134840d6da87153a1aced`; blind packet frozen
first at SHA256
`534ff12b2f7685c0fecebf27d8dea72221b485bf6075da83cf1545dbf613be93`.
Fresh mirrored-primary-source reading occurred only after that freeze and
was read-only. This is advisory receiver-local mathematics; the main agent
alone adjudicates. `automatic_promotions=0`.

## 1. Actual producer attempted and outcome

For the **fixed** paired Kummer function-cycle we attempt the native KLM
membrane producer inside the actual common two-fibre domain. It fails by a
new topological obstruction: its oriented logarithmic cut is a primitive
nonzero class of `H1(W_a,Z)`. For multiplicity m its class is m times that
generator. Therefore no membrane for this cut exists **inside W_a** when
m is nonzero, although an integral membrane exists in the ambient K3.
This is not a numerical evaluation of regular normal-function data. It
identifies a global relative-chain input that a local integral recipe was
missing, instead of replacing that input with a fitted analytic germ.

Retain the smooth resolved family
`S_a=Km(E_a x E_a)`, `E_a:w^2=x(x-1)(x-a)`, `epsilon=a+1`, and

`f_a:S_a -> P1`, `y^2=t(x-1)(x-t)(x-a)(ax-t)`,
`Omega_a=dx wedge dt/y`.

The actual cycle is
`xi_(a,m)=m(D_a,(u-i)/(u+i))+m(Eold_a,(v-1)/(v+1))`,
closed in `CH^2(S_a,1)`, with attachments
`u=i <-> v=-1` and `u=-i <-> v=1`.
Use `arg in (-pi,pi)` and orient the negative-axis cut from `-infinity`
to 0. Its two arcs are exactly `u=i*s` and `v=s`, `-1<=s<=1`, since
both functions equal `(s-1)/(s+1)` there. D runs Pminus to Pplus; Eold
runs Pplus to Pminus. Their sum is the closed integral one-cycle gamma.

The parameterized D cut, in resolved projective charts, has

`x=(a*s^2+1)/(s^2+a)`,
`z=-i*s*(a^2-1)/(s^2+a)`, `r=x+1=epsilon*(1+s^2)/(s^2+a)`.

Affine poles do not remove the projective curve, but to make the limiting
cut unambiguous we first approach the center along real `epsilon<0`, where
`s^2+a` is never zero on this interval. The resulting homology assertion
then transports on any sufficiently small chosen punctured parameter sector
with the fixed functions/cuts and actual smooth marking. No undeclared
single-valued cut extension through the center is claimed.

## 2. Identifying the actual cut on the I4 graph

Theory323 resolved the conic surface's ordinary double point at
`(x,z,epsilon)=(-1,0,0)`. Its equation in r is
`z^2+r^2-epsilon^2-epsilon*r^2+epsilon^2*r=0`.
The blowup exceptional curve Enew is
`zbar^2+rbar^2-epsilonbar^2=0`.
For the actual cut, its blowup coordinates are

`[z:r:epsilon]=[-i*s*(a-1):1+s^2:s^2+a]`,

whose central limit is `[2*i*s:1+s^2:s^2-1]`. The conic equation holds
identically, not only numerically. At s=-1 this is `[-i:1:0]`, the
Enew/Cminus attachment; at s=1 it is `[i:1:0]`, the Enew/Cplus attachment.
For -1<s<1 it traverses a single Enew arc between them.

The apparent collapse of the whole open u arc onto Enew does not erase
the two adjacent components. Resolve the endpoint boundary layers:

`s=-1+epsilon*lambda` gives
`x -> (1+2lambda)/(1-2lambda)`, `z -> -i(x+1)`;
with lambda going 0 to `-infinity`, this runs from x=1 to x=-1 on Cminus.

`s=1+epsilon*lambda` gives
`x -> (1-2lambda)/(1+2lambda)`, `z -> i(x+1)`;
with lambda going `+infinity` to 0, this runs from x=-1 to x=1 on Cplus.

These ranges follow from increasing s and negative epsilon. Thus the D
cut limits, with each arc traversed once, to

`Eold attachment -> Cminus -> Enew -> Cplus -> Eold attachment`.

The unchanged Eold cut v=-1 to 1 closes the loop from the Cplus attachment
to the Cminus attachment. This identifies the **actual functions' cut**,
including its orientation and multiplicity; it is not an assumed loop with
the desired rank.

The resolved central conic is the reduced chain Cminus--Enew--Cplus;
Eold closes it into the I4 cycle. Its two new internal nodes smooth to the
generic D component, whereas the two Eold attachments remain the generic
I2 nodes. At a new crossing use the r-blowup chart `z=r*Z`, `epsilon=r*E`.
The strict surface equation is
`Z^2+1-E^2-r*E+r*E^2=0`. At `(r,E,Z)=(0,0,+/-i)`, its Z derivative
is `+/-2*i`, nonzero, so `(r,E)` are local coordinates and the parameter
is **exactly** `epsilon=r*E`. This derives the ordinary nodal smoothing
and multiplicity one directly from the actual conic, not from a graph
analogy. Collapsing the
two smoothed internal graph edges maps the central I4 graph onto the
generic I2 graph; it induces an isomorphism on integral H1.

Choose graph vertices **in cut order** `(Eold,Cminus,Enew,Cplus)` and
edges from each vertex to the next cyclically. This order is separate
from the inherited H2 basis `(Eold,Cplus,Enew,Cminus)` and from
`beta=Cplus-Cminus`. The oriented cut has edge coordinates `(1,1,1,1)`.
The generic graph has vertices `(Eold,D)` and cut coordinates `(1,1)`.
The contraction sends `(x0,x1,x2,x3)` to `(x0,x3)` on edges and merges
the last three vertices on zero-chains. Its incidence square commutes.
The kernel of the central incidence differential consists exactly of
constant edge vectors, with no graph two-boundaries. Thus the displayed
cut is primitive; the contraction preserves its positive winding one.

## 3. From the fibre graph to the actual two-fibre domain

The inherited domain is `W_a=f_a^-1(|t-1|<=1/2)`, `|epsilon|<=1/8`.
At the center there is only the isolated I4 fibre in this disk; the other
critical values stay outside. A small central Kodaira neighborhood retracts
onto its reduced fibre. Enlarging to t-radius 1/2 adds a regular annular
fibration and therefore a collar, not a new handle or a graph relation.
The actual total smooth K3 family with its smooth boundary gives the
manifold-with-boundary transport already constructed in Theory325.
Consequently `H1(W_a,Z)=Z`, identified at zero with the I4 graph generator.

The preceding local nodal-smoothing retraction of the actual t=1 curve is
compatible with that domain transport: away from the two smoothing nodes
it is the fixed component transport; inside each local `xy=epsilon*unit`
plumbing it collapses the neck onto the contracted edge. The actual cut's
endpoint-layer and exceptional charts identify precisely the path through
those necks. Hence inclusion sends `[gamma_a]` to the transported primitive
I4 generator. For the literal multiplicity m, `[m gamma_a]=m`, and

`m!=0 => there is no integral or rational 2-chain Gamma in W_a
         with boundary m gamma_a`.

This is a homology obstruction, independent of symplectic exactness or a
phase choice. Killing a real two-form period by a phase does not kill it.
It is not an obstruction to a membrane in a different/global domain.

Since `H1(S_a,Z)=0`, an integral ambient membrane does exist. More sharply,
the homology exact sequence for the actual pair contains

`H2(W_a,Z) -> H2(S_a,Z) -> H2(S_a,W_a;Z)
             --partial--> H1(W_a,Z) -> 0`.

Every ambient membrane with this boundary has a relative class whose
boundary is the nonzero m generator. It therefore cannot be represented
by a chain supported in W_a. The set of such relative classes is an affine
coset of `image H2(S_a,Z)` in relative homology. With the actual one-chain
boundary fixed, two ambient membranes differ by an integral closed
two-cycle (up to boundaries), giving the usual discrete period ambiguity.
Neither its relative class nor its integral is selected by the local loop
and closed matching period alone.

## 4. What a genuine regularized Gauss–Manin producer must supply

The pinned KLM n=1 formula gives the curve-log integrals minus the membrane
integral with its branch/Tate convention. Both curve pullbacks of Omega
vanish, so for this **raw KLM holomorphic test** it reduces to
`AJ(xi_(a,m))(Omega_a)=-m integral_(Gamma_a) Omega_a`, modulo its periods.
No Gamma inside W_a can implement it. A global construction must provide
an actual ambient membrane and a family transport/gauge matched to the
fixed cut, not an arbitrary closed cycle or entered scalar regular germ.

There is a concrete Gauss–Manin continuation route, but its missing inputs
are now explicit. On a sector choose an ambient smooth isotopy carrying
Gamma and its boundary, with velocity V. For a closed form, differentiation
of the transported chain gives

`d/da integral_Gamma Omega
 = integral_Gamma partial_a Omega + integral_gamma contraction_V Omega`.

Equivalently use the transported form derivative `D_a=partial_a+L_V`.
For the native symmetric-square operator L, its closed-period identity
means `L(D_a)Omega=d eta` in an ambient de Rham model. **If the actual
globally patched eta and transport are constructed**, Stokes yields
`L integral_Gamma Omega=integral_gamma eta`. This identifies an actual
boundary-integral forcing, not a free inhomogeneous ODE input. It also
explains why deleting the moving-chain or boundary terms is invalid.
We have not constructed eta or evaluated this integral. A local primitive
alone is insufficient without its global patching and the exterior chain.

To recover Theory326's Asakura-normalized F and its regular h from this
raw KLM route one must additionally prove the matching membrane/curve-log
Tate and sign normalization, choose the integral-period representative,
and subtract the fixed `m Z log(epsilon)/(2*pi*i)` term in that convention.
Asakura km12 permits an F2 adjustment but supplies no explicit u'_i.
An effective regulator bound further needs an analytic continuation domain
and norm/remainder bounds for this actual regularized integral. No numerical
rho, M, regular forcing coefficient, or fixed-parameter nonvanishing is
produced here. The previously proved poles remain inherited information,
not relabeled as new regular data.

## 5. Primary-source pins, validation, and non-claims

Read in place after blind freeze:

| Source/version and exact passages | Raw TeX SHA256 | Archive SHA256 |
|---|---|---|
| Asakura `1402.0074v2`, main.tex 570–780: km12–km14 and e-km1–e-km4 | `eeb7e95f6cdaa0230c909eab867eb89027e01a94a67bf7652cd6277412c8be4a` | `9108f11a99e615ce45f09c6d1f0d96f56cb079b51afbcf673578682d4f66274e` |
| KLM `math/0409116v1`, AJKLM.tex 790–850 and 1040–1156: n=1 formula, branch sign, current complex | `b1abf974da5472e55c0b83549280e93d03730b4e1c31c03e1e771ee74cc8634e` | `00e2648e24e7752d4d15ea8db7e49895f56c3c0c9b24e054b76ceafb2a41cbd6` |
| Lekili `2609.23884v2`, kodaira.tex 150–285 and 2828–2877: isolated-fibre setup, retraction and H1 | `06e5c99b6623361254e5c5e68589a6b19ef635ddce5c0efc77a7afa2627fea59` | `c0e3875c5616ea5b02352f71977a7144dea174cf8734068e7a446c4edd58c842` |

The mirror was not rewritten, redownloaded or managed; no fresh official
version-page verification is claimed. Asakura admissibility and KLM's
regulator comparison retain source-scoped authority. The cut graph and
local charts are independently derived here. Only the central isolated I4
retraction/topology is used from the Kodaira source, not a two-fibre
Weinstein/Fukaya equivalence.

Exact tests check the actual prelimit conic equation and exceptional cut,
attachments, every graph incidence/contraction sign, primitive cycle and
literal multiplicities including zero and reversal. Reversing one edge
breaks closure; replacing the membrane scope by a local evaluated integral,
injecting a fitted regular germ or a numeric regulator bound rejects.
The code does not turn topological labels into an integration algorithm.

All three classical-Hodge standing gates remain open. Reopening is now
specific: supply a native ambient relative-chain representative with the
required boundary and normalized regulator transport, or a constructed
global Gauss–Manin boundary primitive and actual initial membrane data,
then bound their regularized integrals on a certified domain. Enlarging the
domain or changing a cycle is allowed research, but requires new input and
is not a completion of this fixed local attempt.
