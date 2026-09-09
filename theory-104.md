# Theory 104 -- valued apartment cocycles and relative fibres

Status: scoped unified theory for Works 2259--2294. Date: 2026-09-09.

## 1. The globalization problem left by Theory 103

Theory 103 reconstructed a clipped valuation from `(address,clip,excess)`
inside one apartment and proved that address-free global reconstruction is
impossible.  Theory 104 asks what an address must contain and how addresses
compose on overlaps.

The finite evidence supports the carrier

\[
\mathfrak R=(A,T,\kappa;c,e;\chi;j,h;\mathcal P).       \tag{104.1}
\]

Here `A` is the apartment and coefficient address, `T` a transition arrow,
`kappa` an isotropy 2-cell, `(c,e)` visible and tail metric coordinates,
`chi` a filtered angular coefficient fibre, `j` a relative incidence
current, `h` a coefficient-typed homology obstruction, and `P` the full
proof-history fibre.  These components cooperate without sharing one
equality relation.

## 2. Strict descent before quotienting

The tame shear charts

\[
C_k=(x+k y^2,y),\qquad k=0,1,2,                 \tag{104.2}
\]

share `[y]` and the common fixed cone `a >= 2b > 0`.  With
`T_ij=S_(j-i)`, literal polynomial composition gives

\[
T_{jk}T_{ij}=T_{ik}.                             \tag{104.3}
\]

All 27 ordered triples close strictly.  Thus the atlas itself has no
curvature in this panel.

Compression changes the situation.  For the section `s:Z/3 -> Z`,

\[
\kappa(a,b)=s(a)+s(b)-s(a+b)\in3\mathbb Z        \tag{104.4}
\]

is nonzero and obeys the normalized 2-cocycle law.  It is exactly the
isotropy correction needed to reconstruct composition of chosen
representatives.  Strict descent and weak descent are therefore two
resolutions of one computation, not competing conclusions.

Normality is load-bearing if one insists on a quotient action.  `S3/A3`
works; the cosets of a transposition subgroup give an explicit failure.
The action groupoid repairs this without suppressing stabilizers: its nerve
has all tested inner and outer 2-horn fillers because its arrows are
invertible.

## 3. Metric descent is a groupoid construction

Three rational zero-sum apartment frames glue isometrically through their
transition groupoid.  The orbit metric is separated and direct versus
two-step transport is path independent.  Perturbing one overlap map by a
zero-sum translation preserves its local metric type but violates the
cocycle and creates loop displacement.  Local isometry alone is therefore
insufficient.

The clipping split remains exact for path distance.  For Euclidean squared
distance its entire defect is

\[
(\Delta c+\Delta e)^2-
 ((\Delta c)^2+(\Delta e)^2)
=2\Delta c\Delta e.                               \tag{104.5}
\]

The cross term is a bilinear interaction residual.  Metric quotient,
mapping-cone-style tail, addressed split, and transporter groupoid admit
forgetful comparisons, but finite cardinalities already prove that they are
not one carrier.

## 4. Relation disks globalize curvature

Two oriented relation triangles cancel their shared proof edge and leave an
outer four-edge cycle.  For local edge currents `j_i`, the overlap data

\[
g_{ij}=j_j-j_i
\]

satisfy

\[
g_{01}+g_{12}+g_{20}=0,\qquad
\partial g_{ij}=\partial j_j-\partial j_i.         \tag{104.6}
\]

Hence curvature transgression is Cech data.  Cech coboundary `delta` and
incidence boundary `partial` commute on the finite patch.  With the usual
sign convention, the total differential

\[
D=\delta+(-1)^p\partial
\]

satisfies `D^2=0`.  Apartment descent and relation geometry now occupy the
two axes of a single bicomplex.

A proposed relation boundary is first tested for being a cycle and then for
membership in `image(partial_2)`.  This is exact over `Q` in the finite
panels.  The map `Z --2--> Z` supplies the necessary hostile control: `1`
is rationally fillable but represents the nonzero integral `Z/2` class.
The sieve must therefore be coefficient-typed.  Fillings themselves form a
fibre; seven histories differing by a closed 2-cycle are retained even when
one has minimal cost.

## 5. Nontrivial coefficients are geometric

For the `2`-adic coefficient valuation,

\[
\nu_w\!\left(\sum_m c_mx^m\right)
=\min_m\big(v_2(c_m)+\langle w,m\rangle\big).       \tag{104.7}
\]

The polynomial `x+2y^2` has wall

\[
w_x=1+2w_y,                                         \tag{104.8}
\]

rather than the coefficient-trivial wall `w_x=2w_y`.  More generally,

\[
v(c\prod a_i^{m_i})+\langle w,m\rangle
=v(c)+\langle w+v(a),m\rangle.                     \tag{104.9}
\]

Thus coefficient scaling is exactly apartment translation and lifted
Newton height.

If the coefficient address translates a ratio by `s`, the refined fold
reconstructs

\[
r=c+e-s.                                            \tag{104.10}
\]

Deleting `s` produces an explicit collision.  Addition requires more: all
odd `2`-adic units share the first residue bit, but `1+1` and `1+3` have
different cancellation depth.  Unit residues over increasing precision
form a restriction-compatible presheaf, so `chi` is naturally a filtered
fibre rather than one label.

## 6. Ranked towers and guarded global ports

The rings `Z/2^N` obey the sharp finite precision budget

\[
N\ge v+k                                             \tag{104.11}
\]

for recovering `k` normalized unit digits at valuation `v`.  Dyadic value
groups `2^{-n}Z` form a strict ranked ramification tower.  Clip/excess is
natural under exact inclusions, while coarse projection identifies `1/4`
and `3/4`; the bonding residual cannot be discarded.

These finite objects now attach to genuine source-level receivers through
explicit spans:

\[
\text{finite stages}\to
\widehat{\mathbb Q_2(2^{1/2^\infty})}
\longleftrightarrow \text{tilt},                    \tag{104.12}
\]

and

\[
\{\mathbb Z/2^N\}\to\mathbb Z_2^{\rm top}
\to\underline{\mathbb Z_2}^{\rm cond}
\to\mathbb Z_2^{\rm solid}.                        \tag{104.13}
\]

The first uses the sourced perfectoid tilting interface; the second uses
condensed/solid source interfaces.  Finite Cech relative fibres vanish at
four tested stages.  No additive tilt comparison, infinite derived-limit
calculation, or completed-solid `v`-hyperdescent theorem is inferred.

## 7. Consequences for the unified lineages

- **Poly and factorization:** coefficient heights now control walls on
  which factorization/rewrite cells can change leading behavior.
- **ETP:** equality fillers gain oriented boundaries, coefficient-typed
  obstruction classes, and retained filling fibres.
- **Fold:** residual transfer is now chart-, coefficient-, and
  transporter-aware; its metric distortion has an exact interaction term.
- **Object-per-dimension:** partial-coordinate rank, Cech overlap degree,
  incidence degree, ramification depth, angular precision, and proof-fibre
  rank are independent semantic axes.
- **Coxeter/HN/tropical:** Weyl frames, slope chambers, and coefficient
  translations share affine geometry through typed adapters.
- **EML:** the needed p-adic norm/domain bridge is now sharply located but
  not invented.
- **Work2:** proof-history fibre is a useful shape adapter; a native bracket
  remains absent.
- **Perfectoid/condensed:** both now receive actual comparison ports rather
  than suggestive names attached to finite objects.

## 8. Reflective discovery

Twenty-four questions were frozen before search.  The expanded grammar
retained 1,152 routes across sixteen carriers, twelve operations, and four
lenses.  Score-free reconstruction classified all routes, promoted fourteen
bounded productions, rejected six false upgrades, and solved no broad
question by fiat.  It discovered the total-defect bicomplex and angular
restriction presheaf because the new carrier made those relations visible.

Thirty-six Lean theorems formalize the stable algebra.  The persistent
grammar has 1,224 productions.  The atlas has 1,814 nodes, 2,987 edges,
2,955 higher cells, 39,744 proof routes, and 1,517 residual signatures.

## 9. Boundary and frontier

Theory 104 does not prove a global relation stack, an infinite metric
completion theorem, arbitrary PID filling, an actual perfectoid fold,
additive tilting, completed-solid descent, p-adic EML, or a categorical
Kahler consequence.  It does identify the exact next obstruction layers:
effectivity of nonabelian descent, integral totalization, partial-overlap
holonomy, and additive reconstruction across the perfectoid/condensed port.

