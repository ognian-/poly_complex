# Work 483 — finite twisted choice-transfer theorem

Status: complete. Date: 2026-08-31.

## The theorem

Let \(G\) be a finite graph.  Give every oriented edge \(e:u\to v\) an
invertible transport \(g_e\) in a group \(\Gamma\), with
\(g_{\bar e}=g_e^{-1}\).  Let \(T\) be a spanning forest and choose one root
in every connected component.

For a vertex \(v\), let \(b_v\) be transport along the unique tree path from
its root to \(v\).  Changing to these tree frames sends

\[
g_e\longmapsto h_e=b_v^{-1}g_e b_u.
\]

Then:

1. \(h_e=1\) on every tree edge.
2. Every chord value is the holonomy of its based fundamental cycle.
3. The number of chords is
   \(\beta_1=|E|-|V|+\pi_0(G)\).
4. The local system is gauge-trivial exactly when all chord holonomies are
   identity, equivalently when its representation of every component's
   fundamental group is trivial.
5. For a \(\Gamma\)-module or \(\Gamma\)-set \(M\), parallel sections on a
   connected component are naturally

   \[
   M^{\operatorname{Hol}(G)}.
   \]

   Thus one root value determines a section precisely when it is fixed by
   every cycle holonomy.  Every root value extends precisely when the
   holonomy action is trivial.

For a disconnected graph, all statements hold componentwise and require one
independent root/release value per component.  No canonical collapse to one
global scalar is supplied.

## Twisted weighted descent

For a transported vertex weight \(w_v\), define

\[
(d_gw)(e)=w_v-g_ew_u.
\]

Twisted descent is the condition \(d_gw=0\).  After the spanning-tree gauge,
the weights are ordinary constants on tree fibers and the chord equations
are exactly holonomy invariance.  The earlier stable-choice criterion
"constant on every connected fiber" is recovered when every \(g_e=1\).

There is an additive version.  For edge actions \(a_e\), tree potentials
kill tree actions and leave fundamental-cycle sums on chords.  Hence

\[
a=\delta\phi
\quad\Longleftrightarrow\quad
\oint_\gamma a=0\ \text{ for every cycle }\gamma.
\]

This is the precise relation between action coboundaries and multiplicative
local-system transport; it does not identify their coefficient groups.

## Exact panels

A rational-unit tree with transports \(2,3\) gauge-trivializes completely
and transports root value \(5\) to \(5,10,30\).

On a triangle with the same two tree transports:

- chord transport \(6\) has holonomy \(1\) and every root value extends;
- chord transport \(5\) has holonomy \(6/5\), so no nonzero rational root
  value extends.

Changing the root replaces \(6/5\) by its inverse \(5/6\), while preserving
trivial versus nontrivial holonomy.  An arbitrary rational gauge change
preserves the scalar holonomy exactly.  A disconnected two-edge forest
requires and accepts two independent root values.

The additive triangle with actions \(2,3,5\) is exact; changing the last
action to \(4\) leaves a nonzero cycle action.

## Necessary boundaries

- A zero section exists even under nontrivial holonomy.  Existence of one
  section does not prove trivial transport.
- Nonunit edge maps are not local systems and are outside this theorem.
- A graph forest has no chord obstruction, but higher-dimensional local
  flatness need not kill global fundamental-group holonomy.  That issue is
  tested next.
- In a graph, connected rational acyclicity does force a tree.  This does
  not extend to arbitrary cell complexes.

~~~text
report  Coh_poly/work483-twisted-choice-transfer/v1
digest  bc976039e6dd67c00027760e28a55f96c9bb39a18ec73b43b680ae55001f172d
~~~

> **Freeze evidence, not ontology.**
