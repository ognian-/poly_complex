# Theory356 seven-probe exact-source / atlas-adapter advisory

Authority: source-pinned advisory, with independent receiver-local algebra and
finite exact chain calculations. `automatic_promotions = 0`. The frozen blind
packet is `theory356-blind-halo.json`, SHA256
`758945f61d15dc847881f255802ef1fad96170814146efb4a18e2a723f6a3c63`.
OpenAI math HEAD is `adc7f1241b42e322a6451854ab7e4b4c146bf78a`.
The source requires Lean4.34.1. SETUP.md and `./lean-env.sh status` identify
local Lean4.33.0 / Lake5.0.0. No fresh Problem376 build or comparator was run.
The separate LocalKernel.lean is an independent 4.33 reconstruction, not an
import or build of the source formalization. Exact anchor hashes are in
`source-pins.json`.

## Common producer and encoding contract

Write `r=1/B`, `e(w)=sum_j d(w_j)B^(-j)`,
`prefix(w,z)=e(w)+B^(-|w|)z`, `I(w)=e(w)+[0,B^(-|w|)]`.
The source branch on relative coordinates is

`F_j(x)=e(v_j)+B^(|u_j|-|v_j|)*(x_j-e(u_j))`.

PrefixCoding.lean149–239 and 261–280 prove replacement of every independent
tail, mapping each full interval onto its target interval, positivity and
determinant one under `sum |u_j|=sum |v_j|`. Origins must be added back:
`F_global(x)=o_target+F_relative(x-o_source)`. Branch admission still requires
the source control and source prefixes; extension of the formula to all R3
does not make all R3 the symbolic rule domain.

For the balanced recorder, the alphabet is `Letter Q Gamma`, including work,
marked, boundary and all tagged records. It is not merely the work alphabet.
BoxCoding.lean347–363 fixes `B=2*card(Letter Q Gamma)+1` and odd digits via
`Fintype.equivFin`. If `q=card Q,g=card Gamma`, independent constructor counting
gives `card Letter=2g+1+2qg+2qg^2`. Thus a two-control, one-work-letter recorder
has B23. A small B7/B9 fixture can check the generic coding port, but does not
instantiate the actual compiled recorder until its enlarged alphabet and
enumerator are supplied. An explicit alternative bijective odd-digit
enumerator is a guarded re-encoding, not necessarily Lean's literal digit table.

There is an additional top-level encoding boundary: MainResult.lean36–47
passes all user machine/input codes through one fixed universal simulator N
and translated input delta. Its repeated template is chosen independently
even of M at line64. Direct recorder component examples do not identify N's
alphabet, base, transition table or translated input without that mapping.

The source's gapped finite branch families have positive margins; infinite
histories sharing n initial digits lie in a cylinder of width B^(-n).
Consequently these data supply no uniform positive precision margin for
distinguishing all histories. Effectivity means arbitrary requested rational
error and computed derivative bounds, not machine-size-independent work,
uniform numerical stability, finite-time nonhalting or noise tolerance.

## 1. EML affine jets

Source anchors: PrefixCoding149–239, balanced.tex97–132;
NumericPrograms43–119; NumericDifferentiation9–41; NumericJets33–51,130–141;
FlatBounds9–44. Receiver anchor: theory306-eml.md.

Admissible first probe: a rational affine branch with positive diagonal
`D_j=B^(|u_j|-|v_j|)`, retained origins and prefix guards. Its values are F,
Jacobian `diag D`, Hessian zero, determinant `product D`, and inverse is the
reverse prefix replacement on every admitted tail. Compile rational constants,
addition, negation and multiplication through the actual Theory306 E gate DAG
and retain every positive log-right-input obligation. Compare against these
independent identities; successful sample values alone do not certify branch
admission or the global identity. `LocalKernel.lean` checks the scalar identity
and inverse for every real tail/point when r is nonzero.

Mismatch controls: erase prefix/origin; invert the length difference; erase a
positive-denominator proof; use nonpositive base; infer determinant one without
the total-length equality. The source NumericOp is a nine-operation register
language, not literally the receiver's E primitive. Source tag8 logs a positive
rational constant and returns zero for a nonpositive constant; it is not a
general variable logarithm. Source inverse has a supplied positive lower bound, and
out-of-range register/coordinate behaviors are explicit in that language.

The decisive global-flow obstruction is rho: rhoJet0 is zero for x<=0 and
exp(-1/x)>0 for x>0; all rho jets vanish at zero. Every finite exp/log DAG on
an open strictly guarded real domain is analytic. The identity theorem therefore
precludes equality with this flat cutoff on an open neighborhood of zero.
An all-zero finite jet does not establish function identity. Smooth-cutoff
compilation needs a distinct primitive/port and its own effectivity contract.

## 2. RDIC carrier and skew / dissipative forms

Source anchors: Model67–168; Definitions71–88; geometry.tex26–60;
introduction.tex90–135. Receiver: theory348-diffuse.md11–32.

Declare a new flat unit T3 carrier with normalized Lebesgue measure, coefficient
field C, and named smooth periodic core. If matrix-valued, declare
`tau(f)=integral Tr_2(f)/2`; the source velocity acts componentwise. For real
divergence-free U and `T=U dot grad`, integration by parts proves
`<Tf,g>=-<f,Tg>` and `Re<Tf,f>=0`. With ν>=0,
`<ν Delta f,f>=-ν ||grad f||_2^2`. These are form identities on the declared
core at each fixed time. A time-dependent family is not one autonomous
generator. Neither identity is operator closure, a closed skew-adjoint domain,
a quantum Markov/CP producer, an entropy contraction estimate or a Gamma bridge.

The balanced velocity is natively on R3. A flatT3 carrier requires an actual
periodic fixture or a compact-support chart embedding/periodization at the
velocity level, with its measure normalization and physical-viscosity residual
recomputed. It is a receiver change, not an identification of the balanced
whole-space theorem's L2 domain with normalized torus L2.

Hostile: on the natural three-dimensional extension of the old weighted
carrier, `mu=e^(-x1) dx1 dx2 dx3` on `(0,infinity) x T2`,
`div(mu U)=-mu U1` even if `div U=0`. For U=(1,0,0) and real f with compact
support away from the ends, `<Tf,f>_mu=(1/2)||f||_mu^2`, which is positive.
The formal adjoint is `T*=-T+U1`. A density-preserving weighted port would need
`div(mu U)=0`, a compensating half-density correction, or an actual transport
of carrier/trace/domain. None is automatic. Original M2 L-infinity((0,infinity),
e^(-x)dx) is additionally one-dimensional and has a different affiliated
multiplication operator, so the extension is a hostile model, not an identified
receiver. Residual forcing `U_t+(U dot grad)U-ν Delta U` is generally not
solenoidal; divergence-free velocity must not be relabelled divergence-free
forcing or detailed balance.

## 3. Original-poly oriented box map

Source anchors: PrefixCoding209–239; BoxCoding28–51;
Definitions33–40,85–88. Receiver coefficient ring for the combinatorial chain
map should be Z, with rational box coordinates stored separately.

Create the oriented cubical cell complex of the whole source and target box,
including all faces, with ordered axes. The positive diagonal F sends each
face to its corresponding target face with the same parameter orientation.
For `partial C=sum_i (-1)^(i-1)(C_i^+ - C_i^-)`, define F# on every degree and
check `partial F#=F# partial`, not only the top cube. For prefix endpoints
z_j=0/1 and arbitrary z_j in [0,1], the symbolic affine identity is exact.
Tail codes form a strict subset of the full intervals; every filled point is
covered by the geometric port.

Hostiles: swapping axes without permutation signs, using negative diagonal
scales under a positive-scale source claim, checking only the chosen orbit,
or forgetting either endpoint face. This standalone cubical map is not the
original 81/324/486/324 complex or its rank84 top homology. Its top cube has a
boundary. No insertion of a new C4, identification of original periods, or
algebraic-cover comparison follows from its commutation identity.

## 4. Object-per-dimension transition metadata

Source anchors: Model15–18; RecorderRules8–54,91–157;
CompiledGeometry99–151. Preserve actual transition objects with control/state,
alphabet/enumerator/base, three source/target prefixes, row validity, scales,
origins, branch ports, tail maps, retained records, coefficients and chain
degree. Separate geometric dimension3, three stack coordinates, prefix arity,
chain degree and symbolic law.

A concrete pair is the enter row, lengths `(0,1,0)->(1,0,0)` and diagonal
`(B^-1,B,1)`, versus a final stay row, lengths `(0,1,1)->(0,1,1)` and identity
diagonal. Both have geometric dimension3 and determinant one, but different
controls, prefix domains, record behavior and scale law. If a receiver
classifies them using dimension alone it loses required structure. Balance
does not classify arbitrary object laws, and a retained record field without
its decoder/inverse does not certify reversibility.

## 5. Full-tail history fold

Source anchors: RecorderRules63–94,129–157,207–263,272–298;
balanced.tex32–95; introduction.tex29–47,55–63.

For every valid row r and independent tails `(L,R,J)`, source and target append
their retained prefixes to the same tails. Reverse by `targetRow` and
`targetTails`, then rebuild `Instruction.source`. The inverse is required on
the whole union of admitted target cylinders; it need not extend to arbitrary
invalid configurations. Source and target separation recover both row and all
tails, not only the chosen initialized run.

Literal collision: choose one nonhalt q, letters a,b, blank b, and let both
transitions `(q,a)` and `(q,b)` write b, enter halt h, and stay. Final stay rows
have identical target control, left and right streams for common arbitrary
tails. Their histories differ by `record(stay q a)` and `record(stay q b)`.
Deleting history makes the outputs collide. Retention determines which source
letter to reconstruct and preserves arbitrary J; inverse recovery cannot
assume blank J, finite J, or a reachable checkpoint. This two-control/two-letter
component has enlarged alphabet29 and B59 under the source base formula.

This is an injective partial map, not free history erasure, complexity-saving
compression or resolution of Theory355's parallel-choice obstruction. A bounded
list-tail test is useful implementation evidence but its universal tail claim
needs the algebraic prefix/drop proof or an abstract tail parameter, as here.

## 6. Geometric compiler whole-box port

Source anchors: Definitions33–40,58–88; Routing172–182;
geometry.tex254–323; balanced.tex115–151; CompiledGeometry178–196.

Input a finite family of rational centers and positive rational half-widths,
separately disjoint source boxes and separately disjoint target boxes, and
`product_j k_ij/h_ij=1`. Source-target overlap is allowed. The source theorem
gives a smooth compactly supported divergence-free U, zero outside
[1/4,3/4], a unique global flow Phi, and for every box an open O containing
that entire closed box with `Phi_1(x)=b+diag(k/h)(x-a)` for every x in O.
Expansion, shape change, evacuation before delivery, obstacle detours and flat
time collars supply positive support margins. Degenerate half-widths are
excluded from this solid-box theorem despite being allowed in a separate
moving-box extension lemma.

An endpoint BoxAffineCorrespondence or rational corner check is a usable
receiver port, but does not instantiate U/Phi or effective cutoff code. If
the receiver proves affine action on arbitrary cube parameters it certifies
the whole affine endpoint map, not independently its equality with an
unimplemented flow. Keep source-scoped existence separate from executed
construction. For detection, nonhalt endpoints outside the observer are
insufficient: source guarded motion excludes intermediate visits as well.

Hostiles: within-family overlap; zero width; det different from one; mistaken
all-family disjointness requirement; replacing effective margin data by an
unknown positive real; chart-rescaling ν incorrectly. Spatial rescaling x=o+ay
scales time/convection coefficients by a and Laplacian by a^-1; recompute the
residual at physical ν. Smooth volume preservation is not a scheme morphism,
holomorphic correspondence, algebraic cycle or Hodge producer span.

## 7. Work2 literal prism, norm and period

The selected source box construction supplies the smooth isotopy and endpoint
map. I identified no prism chain, chain norm, Stokes or cohomology theorem in
the box preprint's build sources. This line is an independent receiver-local
construction, not an additional source theorem.

Choose a declared singular simplicial/cubical chain receiver and orientation.
Triangulate the cube as six ordered tetrahedra with permutation signs. On a
n-simplex, define `P=sum_i(-1)^i [v0^0,...,vi^0,vi^1,...,vn^1]` and realize
it by the product-domain homotopy H. Exactly
`partial P(C)+P(partial C)=F#C-C`. Internal tetrahedral faces and all six
external square faces must be present. The exact independent formal-vertex
checker gives 6 cube tetrahedra, 12 boundary triangles, 24 four-simplex prism
terms, 36 side-prism terms, and zero chain identity residual. These are a
finite coefficient-l1 accounting, not the original Work2 phase/radius norm.

If using the source geometric motion, use its smooth affine H on each stage
with positive diagonal determinant-one D(t) and flat joins. A linear vertex
homotopy is a distinct endpoint comparison: for source-shaped D=(1/23,23,1),
`det((I+D)/2)=144/23`, despite detD=1. Do not identify it with incompressible
intermediate transport. Nonlinear H can push forward product-domain simplices;
its image is not generally the straight simplex hull of endpoint vertices.

P(C) has chain degree4. It is a new singular 4-chain in R3, not the original
complex's C4 (which stays zero); its geometric 4-mass vanishes because the
target has dimension3, while its formal coefficient norm can be24. For a form
omega, Stokes yields
`integral(F#C-C) omega = integral P(C) d omega + integral P(partial C) omega`.
Closedness alone removes the first term, not the side term for this cube.
Period equality needs an actual cycle, zero side integral, or an independently
proved invariant form. For volume omega=dx1 wedge dx2 wedge dx3,
`F*omega=(det D)omega=omega` gives exact endpoint volume equality separately.
No equality of arbitrary closed-form periods or receiver norm/radius follows.

## Orthogonal surprise / historical reopening

Reopen the distinction between formal chain size and geometric mass in the
original Work2 family using this degenerate prism. A literal singular4 prism
in R3 has zero geometric4 mass but positive formal coefficient-l1 size; its
side prisms have nonzero degree3 size. Quotienting degenerate chains, projecting
to a cellular receiver with C4=0, and transferring a coefficient norm are three
different operations. Question: is there an actual orientation-compatible
receiver map which sends this endpoint homotopy to the retained original
complex, preserves the required period pairing and controls the side-chain
norm? Falsifiers are erased side faces, an asserted degree4 producer in original
C4=0, or identification of coefficient and geometric mass. Success would be a
new guarded chain/norm comparison, not a geometric-volume argument for the
original universal norm interval or nonuniform phase/radius benchmark.

This lead is bounded and receiver-local. It does not recast the source's
smooth flows as algebraic producers, alter the frozen original census, or
promote a source-scoped theorem into any of the seven native receivers.
