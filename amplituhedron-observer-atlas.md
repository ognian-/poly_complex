# Amplituhedron positive-fold observer atlas

Status: Theory 49 companion atlas through Work 720.

This atlas is a compact lookup table for the exact adapters and boundaries
of the reflection-augmented amplituhedron campaign.  It does not identify
observers merely because they occupy the same carrier.

## 1. Core packet

| field | object | retained meaning | principal gate |
|---|---|---|---|
| source | positive simplex or positive Grassmannian chart | admissible presentations | positivity |
| map | \(Z\) | source-to-target semantic fold | rank and target equality |
| residual | positive lift fiber | alternative source lifts | relative incidence |
| proof chain | simplex/tetrahedron/4-simplex | why decompositions agree | oriented boundary |
| canonical | top differential form \(\Omega\) | physical poles and residues | canonical-form equality |
| coefficient | source or wall Hodge circuit | relation among presentations | typed kernel |
| metric | Gram form, projector, distortion | lost length/angle/volume data | metric transport |
| branch/domain | currently trivial in poly sector | analytic validity | required before EML |

## 2. Exact finite fixtures

| fixture | effective object | residual object | decisive relation |
|---|---|---|---|
| cyclic \(k=1,m=1\) | interval | barycentric fiber | oriented endpoint form |
| cyclic \(k=1,m=2,n=4..7\) | convex polygon | simplex lifts | triangulation-independent canonical form |
| cyclic \(k=1,m=3\) | cyclic 3-polytope | simplex lifts | exact face/source image atlas |
| minimal \(n=m+2\) | cyclic \(m\)-polytope | one circuit interval | even-minus-odd triangulations = simplex boundary |
| \(\mathcal A_{5,2,2}\) | fixed target two-plane | positive quadrilateral in \((a,b)\) | rank-one lift makes all Plückers affine |

## 3. The two typed circuits in \(\mathcal A_{5,2,2}\)

| circuit | arity | kernel | geometric role | must not be identified with |
|---|---:|---|---|---|
| \(c_Z=(1,-4,6,-4,1)\) | 5 | \(Z^{\mathsf T}\) | two-row lift direction and metric projector | active wall relation |
| \(c_W=(2,1,-1,-2)\) | 4 | \(W^{\mathsf T}\) | canonical split and certificate-fiber direction | ambient source circuit |
| raw \(150c_W\) | 4 | same | canonical residue normalization | primitive direction alone |

The common mechanism is maximal-minor Hodge duality; the objects and
attachment points remain different.

## 4. \(\mathcal A_{5,2,2}\) residual quadrilateral

| feature | exact value |
|---|---|
| lift | \(C(a,b)=C+(a,b)^{\mathsf T}c_Z\) |
| total lift-fiber dimension | 2 |
| vertices | \((-1/6,-1/3),(1/24,-1/24),(1/9,2/9),(1/24,5/24)\) |
| active walls | \(01,12,23,34\) |
| inactive Plücker functions | \(02,03,04,13,14,24\) |
| primitive wall relation | \(2h_{01}+h_{12}=h_{23}+2h_{34}\) |
| area | \(5/144\) |
| Frobenius split | \(35+70(a^2+b^2)\) |

## 5. Canonical boundary packet

\[
\Omega=
\frac{450(1-4a)\,da\wedge db}
{h_{01}h_{12}h_{23}h_{34}}.
\]

| probe | result |
|---|---:|
| triangulations | 2, exact equality |
| internal diagonals | 2, both cancel |
| physical wall pairs | 4, signed-unit residues |
| nonincident wall pairs | 2, zero residues |
| inactive source functions becoming poles | 0 of 6 |
| residue order | antisymmetric after orientation line |

## 6. Generic quadrilateral wall-circuit theorem

For the affine normal form

\[
(0,0),(1,0),(u,v),(0,1),
\quad u,v>0,\ u+v>1,
\]

the inward-wall Hodge circuit and adjoint are

\[
c=(u(u+v-1),-u,v,-v(u+v-1)),
\]

\[
N=v^2x+u^2y+uv-vx-uy.
\]

| identity | status |
|---|---|
| \(W^{\mathsf T}c=0\) | symbolic generic |
| \(c_0h_0+c_2h_2=N\) | symbolic generic |
| \(-c_1h_1-c_3h_3=N\) | symbolic generic |
| \(\Omega_Q=N\,dx\wedge dy/\prod h_i\) | symbolic generic |
| both circuit partial fractions equal \(\Omega_Q\) | symbolic generic |
| extension by one linear circuit to pentagons | rejected by degree 2 control |

## 7. Positive certificate fibers

| inactive function | positive coefficient fiber | vertices |
|---|---:|---:|
| \(02\) | point | 1 |
| \(03\) | interval | 2 |
| \(04\) | interval | 2 |
| \(13\) | interval | 2 |
| \(14\) | interval | 2 |
| \(24\) | point | 1 |

Every affine solution line has direction \((2,1,-1,-2)\).  Positivity cuts
that line to the displayed point or interval.  Removing positivity preserves
the affine identity but destroys the positive proof type.

## 8. Higher coherence

| carrier cell | source-chain image | semantic image | retained object |
|---|---|---|---|
| flip edge | boundary of \([abcd]\) | equal local canonical forms | tetrahedron |
| commuting square | paired tetrahedra cancel | zero holonomy | zero next shell |
| overlap pentagon | \(\pm\partial[abcde]\) | zero holonomy | source 4-simplex |
| coefficient deletion square | commuting deletions | equal coefficient | unsigned square |
| oriented residue square | anticommuting deletions | \(d^2=0\) | determinant line |

## 9. Geometry gates

| level | preserved data | may lose |
|---|---|---|
| combinatorial | incidence and cyclic order | coordinates |
| canonical/projective | chirotope, brackets, top form | affine ratios |
| affine | linear incidence relations | lengths and angles |
| metric | Gram pairings | orientation unless retained separately |
| proof | explicit boundary filler | absent unless attached |

For a square Jacobian,

\[
\det(J^{\mathsf T}GJ)=\det(G)(\det J)^2.
\]

Thus metric volume is the absolute-value shadow of the oriented canonical
Jacobian.

## 10. Bounded dimension panel

| fixture | map corank | wall-relation rank | numerator degree | total lift dimension |
|---|---:|---:|---:|---:|
| cyclic polygon \(n=4\) | 1 | 1 | 1 | 1 |
| cyclic polygon \(n=5\) | 2 | 2 | 2 | 2 |
| cyclic polygon \(n=6\) | 3 | 3 | 3 | 3 |
| cyclic polygon \(n=7\) | 4 | 4 | 4 | 4 |
| \(\mathcal A_{5,2,2}\) | 1 | 1 | 1 | 2 |

Only the first three columns form the promoted five-fixture bridge.  The last
column is a deliberate counterexample to conflation.

## 11. Lineage effects

| lineage | strengthened relation | exact boundary |
|---|---|---|
| poly | canonical form plus source-chain proof of equal expansions | source zeros are not all poles |
| fold | target equality with lift and certificate fibers | fibers remain proof relevant |
| factorization | wall relation gives two canonical and many positive certificate decompositions | raw scale, primitive direction, and signs differ |
| object per dimension | positive geometry occupies relative degrees 0–3 | no fixed named operation per absolute dimension |
| Work2 topology | tetrahedral and 4-simplex witnesses for flip coherence | semantic equality does not attach fillers |
| metric | Hodge projector and canonical/metric determinant adapter | orientation is a residual |
| EML | strong negative associahedral control | no raw reassociation adapter |
| ETP | exterior/Hodge route becomes concrete | native interpretation still missing |

## 12. Reflection verdict

| stage | count/outcome |
|---|---:|
| frozen query shapes | 9 |
| candidate-blind typed entities | 23 |
| surfaced candidates | 8 |
| independently promoted | 4 |
| rejected | 3 |
| deferred | 1 |
| adversarial mutations caught | 14 of 14 |
| legal metamorphic controls survived | 5 of 5 |
| Lean theorems in formal spine | 12 |

The search score is not a theorem field.  Final ingestion comes only after
independent reconstruction and scoped attack.

## 13. Reopening map

| priority | open question | cheapest decisive probe |
|---:|---|---|
| 1 | How does an \(r\)-dimensional wall-relation space build a degree-\(r\) adjoint? | symbolic pentagon/hexagon exterior-compound calculation |
| 2 | Are certificate fibers faces of a secondary positive object? | enumerate their incidence and compare with triangulation flips |
| 3 | Is there a typed source-circuit to wall-circuit adapter? | one explicit chain map preserving kernels and positivity |
| 4 | Do higher oriented residues match the source-simplex boundary tower? | codimension-three deletion/residue cube |
| 5 | Can projective and metric residuals form one relative fold packet? | compose two nonaffine charts with orientation retained |
| 6 | Can ETP ingest the Hodge/simplex witnesses natively? | supply and typecheck one interpretation and proof constructor |
| 7 | Can an EML macro use the same carrier legitimately? | guarded derived arithmetic macro with value, branch, and jet equality |

Failed routes remain reopenable when their missing map is supplied.

> **Freeze evidence, not ontology.**
