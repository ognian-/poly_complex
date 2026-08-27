# Work 189 — the overlap triangle inside its full native carrier

Status: complete.

Date: 2026-08-28.

Ninth work of the Semantic State / Directed Comparison Geometry campaign.

## 1. Outcome

Work 189 reinserts Work 188's subdivided overlap triangle into the complete
finite Work-44 path-pair carrier.  It establishes three simultaneous facts:

\[
\boxed{
\begin{array}{l}
\text{the integral topology is preserved for this explicit subdivision},\\
\text{the local link and metric carry genuinely new geometric information},\\
\text{neither local regularity nor a declared metric globalizes automatically.}
\end{array}}
\tag{189.1}
\]

The result is a concrete example of the campaign's governing rule: retain the
evidence supplied by each reading of the complex without collapsing those
readings into one ontology.

## 2. Full carrier assembly

The original carrier has chain ranks

\[
(50,111,83).
\tag{189.2}
\]

Cell 23, with boundary

\[
e_{27}+e_{45}-e_{29},
\tag{189.3}
\]

is replaced by the three oriented faces \(t_{27},t_{45},t_{29}\).  One carrier
vertex and three radial edges are added, giving ranks

\[
(51,114,85).
\tag{189.4}
\]

All 50 native state tokens, all 111 native rewrite-edge tokens, and the other
82 native 2-cells survive literally.  The replacement boundary is again
(189.3), so assembly into the ambient carrier is exact rather than an
endpoint-only match.

## 3. Integral topology

The native and subdivided boundary ranks are

\[
(49,62)\qquad\text{and}\qquad(50,64).
\tag{189.5}
\]

Both exact Smith computations give

\[
H_*\cong(\mathbb Z,0,\mathbb Z^{21})
\tag{189.6}
\]

with no torsion.  More strongly, the explicit subdivision chain map has ranks

\[
(50,111,83),
\tag{189.7}
\]

and commutes with both boundaries.  On the integral \(H_2\) lattices, its
coordinate Smith diagonal consists of 21 ones and its determinant is one.
Thus it induces an integral homology isomorphism, not merely an equality of
rational Betti numbers.

This is a theorem about this literal regular triangle replacement.  It is not
promoted to an arbitrary-cell subdivision theorem.

## 4. Local links

The link of the new interior carrier vertex \(b_{23}\) has f-vector

\[
(3,3),
\tag{189.8}
\]

three degree-two vertices, girth three, and homology

\[
H_*\cong(\mathbb Z,\mathbb Z).
\tag{189.9}
\]

It is the expected combinatorial circle.  Each of the three boundary-vertex
links is an interval with f-vector \((3,2)\) and homology \((\mathbb Z,0)\).
The selected subdivision is therefore locally regular.

This does not make the full native carrier an ordinary simplicial or regular
cube complex.  Thirty-three bigons remain.  Work 141's square-corner audit
still has duplicate-incidence excess 33 in 26 groups and 12 missing link
triangles.  Its global regular-cube and CAT-link tests remain inapplicable.

## 5. Unit-chain Hodge comparison

With the declared convention that cellular bases are orthonormal, the native
Laplacian ranks, nullities, and traces are

\[
\begin{aligned}
\operatorname{rank}\Delta&=(49,111,62),\\
\operatorname{null}\Delta&=(1,0,21),\\
\operatorname{tr}\Delta&=(222,479,257).
\end{aligned}
\tag{189.10}
\]

After subdivision they are

\[
\begin{aligned}
\operatorname{rank}\Delta'&=(50,114,64),\\
\operatorname{null}\Delta'&=(1,0,21),\\
\operatorname{tr}\Delta'&=(228,491,263).
\end{aligned}
\tag{189.11}
\]

The nullities correctly retain the Betti numbers, while the traces—and hence
the spectra—change.  Algebraically, \(S^TS\) is the identity on all vertex and
edge generators and on 82 face generators, but has value three on the
subdivided face generator.  The top subdivision map is not an isometry for
unit chain weights.

No weighted discrete-exterior-calculus star or canonical Hodge structure is
introduced.  This prevents topological invariance of homology from being
misreported as metric invariance of the Laplacian.

## 6. Two honest metric declarations

The same combinatorial subdivision and the same unit boundary edges support
at least two exact piecewise-Euclidean metrics.

| declaration | radial length squared | center angle per face | total angle | curvature |
|---|---:|---:|---:|---:|
| barycentric flat | \(1/3\) | \(2\pi/3\) | \(2\pi\) | \(0\) |
| unit radial cone | \(1\) | \(\pi/3\) | \(\pi\) | \(\pi\) |

For the first, the cosine of the center angle is \(-1/2\); for the second it
is \(1/2\).  Both satisfy the triangle inequalities exactly.  The flat metric
has a CAT(1) center link and is locally CAT(0) at the center.  The unit-radial
cone has link length \(\pi<2\pi\), positive curvature, and fails that local
test.

Nothing in the source rewrite complex chooses between them.  They have the
same semantics and integral chains.  Thus angle, curvature, and local CAT
behavior are additional declared structure, not recovered automatically from
unit operation-edge length.

## 7. Filler and torsion discipline

The carrier has no declared 3-cells.  Its 21 free \(H_2\) classes remain
cycles, not invitations to invent fillers.  The local dual filler from Work
188 remains legitimate because it is backed by the supplied primal cell;
Work 144's joint colored filler and the two Work-186 higher fillers remain
absent.

The exact carrier happens to be integrally torsion-free before and after this
subdivision.  That is recorded as finite evidence only.  It is not a
torsion-freeness theorem for typed complexes, other carriers, or future
lineages.

## 8. Consequence for the unified direction

One arranged operation complex now carries compatible but independent layers:

\[
\begin{array}{c|c}
\text{layer}&\text{what survives or varies}\\
\hline
\text{source rewrite}&\text{all original state and edge tokens survive}\\
\text{semantic}&\text{the overlap comparison remains the equality at }x\\
\text{integral topology}&H_*\text{ is preserved unimodularly}\\
\text{local link}&S^1\text{ appears around the carrier center}\\
\text{unit Hodge}&\text{nullity survives, traces change}\\
\text{piecewise metric}&\text{curvature and local CAT behavior vary}
\end{array}
\tag{189.12}
\]

This is a meaningful step toward a global theory: it identifies a precise
interface through which computation, topology, and geometry coexist, and it
shows exactly which data is invariant under refinement and which data requires
an explicit declaration.

## 9. Retained boundaries

Work 189 does not assert:

* an ordinary simplicial or regular-cube structure on the full carrier;
* that one locally regular subdivision repairs global corner defects;
* a global CAT conclusion from either local metric;
* subdivision invariance of unit-chain Hodge spectra;
* a global torsion-freeness theorem;
* 3-cell fillers for the 21 nonzero \(H_2\) classes;
* fillers for the Work-144 or Work-186 controls; or
* a canonical choice among declared metrics.

## 10. Verification

The release gate reconstructs both full integral complexes, the sparse
subdivision map, the unimodular \(H_2\) comparison, both link certificates,
the Hodge matrices, and both exact metric declarations.  It rejects twelve
focused mutations plus a corrupt seal and does not replay predecessor gates.

The report identifier is

```text
Coh_poly/work189-nonboolean-native-carrier/v1
```

with digest

```text
646966e8dc2b848a132a16bf48329a6171fe8c86813a7de8d0aec91bf4447549
```

Work 190 will lift only the surviving semantic and integral laws to symbolic
`Map_N` families, with finite observation, legal schedules, guards, and lazy
materialization kept explicit.
