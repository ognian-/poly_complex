# Work 188 — directed subdivision and integral Stokes on the overlap triangle

Status: complete.

Date: 2026-08-28.

Eighth work of the Semantic State / Directed Comparison Geometry campaign.

## 1. Outcome

Work 188 turns Work 187's selected native cell into a fully oriented local
geometric carrier.  It retains the unequal routes

\[
e_{27}e_{45}\quad\text{and}\quad e_{29},
\tag{188.1}
\]

subdivides the filled triangle using one interior carrier token, constructs
the supported internal dual, and proves the integral identity

\[
\boxed{\partial S(F_{23})=S(\partial F_{23})
=e_{27}+e_{45}-e_{29}.}
\tag{188.2}
\]

All radial terms cancel with signs.  No boundary token, route token, or source
role is erased.

## 2. Directed route data

The positive boundary route is

```text
v11 --e27:add-zero@0.0[0]--> v20
    --e45:mul-zero@0[0]----> v10
```

and the negatively oriented comparison route is

```text
v11 --e29:mul-zero@0[1]----> v10.
```

Each edge is a literal Work-44 occurrence token.  Both paths are forward
composable, but they are not identified: their lengths, occurrence addresses,
and path words remain part of the cell boundary.

Every state on either route evaluates exactly to \(x\).  This gives a
semantically constant comparison boundary without making it a Boolean or
proof-relevant boundary.

## 3. Oriented cone subdivision

Let the native oriented vertices be

\[
(v_{11},v_{20},v_{10})
\]

and introduce the interior carrier token \(b_{23}\).  The oriented top
simplices are

\[
[v_{11},v_{20},b_{23}],\qquad
[v_{20},v_{10},b_{23}],\qquad
[v_{10},v_{11},b_{23}].
\tag{188.3}
\]

With radial edges oriented from boundary vertices toward \(b_{23}\), their
boundaries are

\[
\begin{aligned}
\partial t_{27}&=e_{27}+r_{20}-r_{11},\\
\partial t_{45}&=e_{45}+r_{10}-r_{20},\\
\partial t_{29}&=-e_{29}+r_{11}-r_{10}.
\end{aligned}
\tag{188.4}
\]

Adding (188.4) proves (188.2) literally.  The boundary multiplicities are
\((1,1,-1)\), while the three radial multiplicities are \((0,0,0)\).

The native and subdivided chain ranks are respectively

\[
(3,3,1)\qquad\text{and}\qquad(4,6,3).
\tag{188.5}
\]

The explicit subdivision matrices commute with both boundary maps over
\(\mathbb Z\).  Both exact Smith certificates give disk homology
\((\mathbb Z,0,0)\) and no torsion.

## 4. Carrier tokens are not source computations

The center \(b_{23}\) is a subdivision carrier token, not a fourth native
rewrite state.  Likewise, \(r_{11},r_{20},r_{10}\) are subdivision edges, not
new rewrite events.  This distinction lets the geometry refine a computation
without falsifying its source graph.

Because the original three boundary vertices all have semantic value \(x\),
the subdivision has an exact constant semantic extension:

\[
b_{23}\longmapsto x,
\qquad r_i\longmapsto\operatorname{id}_x,
\qquad t_i\longmapsto\operatorname{id}_x.
\tag{188.6}
\]

Equation (188.6) is a semantic image of carrier data.  It does not reclassify
the center or radial edges as native computation.

## 5. The internal dual

The three top triangles become dual vertices.  Each radial edge has opposite
incidence signs in its two adjacent triangles, so it determines one oriented
dual edge.  These three edges form a dual triangle around \(b_{23}\), filled by
the dual cell \(b_{23}^*\).

The dual ranks are \((3,3,1)\), its integral boundary squares to zero, and its
homology is again \((\mathbb Z,0,0)\).  Crucially, the dual filler is licensed
by the supplied primal cell and its explicit subdivision.  A closed dual cycle
alone would not license a filler; the missing-filler controls from Works 144
and 186 remain intact.

This is a combinatorial incidence dual.  No orthogonal, circumcentric, or
metric dual is claimed.

## 6. Local discrete Stokes identity

For a general integral 1-cochain in the ordered basis

\[
(\alpha,\beta,\gamma,\rho_{11},\rho_{20},\rho_{10}),
\]

pairing with (188.2) gives

\[
\boxed{
\langle\omega,\partial S(F_{23})\rangle
=\alpha+\beta-\gamma
=\langle i^*\omega,\partial F_{23}\rangle.}
\tag{188.7}
\]

The radial coefficients disappear because they are internal.  The gate checks
the matrix identity and eight spanning/adversarial cochains exactly over
\(\mathbb Z\); this is the local chain/cochain form of Stokes, not a numerical
approximation.

## 7. Consequence for the unified direction

The complex now carries more than an evolution sequence:

* directed source paths remain observable;
* an integral orientation distinguishes the two routes;
* refinement adds geometric carrier structure without inventing computation;
* dual incidence records how local comparisons meet; and
* semantic evaluation extends across the refinement while preserving source
  provenance.

Thus the same small cell simultaneously supports rewrite, semantic,
topological, dual, and integral readings.  Their compatibility is explicit,
while their types remain distinct.

## 8. Retained boundaries

Work 188 does not assert:

* that the interior carrier token is a native rewrite state;
* that radial subdivision edges are rewrite events;
* that semantic degeneration erases either route;
* a proof role for the native comparison cell;
* a dual filler without a supplied primal filler;
* a filler from a merely closed dual cycle;
* a canonical Euclidean metric, angle, curvature, or Hodge weight; or
* a subdivision theorem for arbitrary nonregular cells.

## 9. Verification

The release gate independently reconstructs the routes, both exact integral
chain complexes, the subdivision maps, the supported dual, the semantic image,
and the local Stokes identity.  It rejects eleven focused mutations plus a
corrupt seal without replaying predecessor gates.

The report identifier is

```text
Coh_poly/work188-nonboolean-triangle-geometry/v1
```

with digest

```text
f804a5f2a6221d7e75ee19cd5537d01b2e8dc5ae83b93967e5669496025491a1
```

Work 189 will place this cell back in a native carrier and measure its integral
topology, links, Hodge data, and the consequences of alternative declared
metrics without turning any such metric into an invariant of the source.
