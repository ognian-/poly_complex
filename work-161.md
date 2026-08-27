# Work 161 — root transition descent

Status: complete.

Date: 2026-08-27.

Fifth work of the Faithful Core / Typed Defect Fiber campaign.

## 1. Outcome

The two Work-150 root charts each have two valid local sheet sections, but
none of the four pairs of chartwise choices descends across both overlap
components.

The exact obstruction is the graph cocycle

\[
g=(g_{\rm upper},g_{\rm lower})=(0,1)\in\mathbb F_2^2.
\tag{161.1}
\]

The graph has two chart vertices and two parallel overlap edges, so

\[
\dim H^1=2-2+1=1.
\]

Its coboundaries are ((0,0)) and ((1,1)).  Therefore ((0,1)) represents the
unique nonzero class and has holonomy one around the graph cycle.

This promotes an exact no-section theorem for the declared graph cover.  It
does not silently upgrade the finite Work-150 samples to a full analytic
sheaf or arbitrary-path theorem.

## 2. Local sections

For each slit chart and sheet (s\in\mathbb F_2), Work 161 uses

\[
x\longmapsto
(-1)^s\exp\!\left(\tfrac12\operatorname{Log}_U x\right).
\tag{161.2}
\]

The census is:

```text
charts                                  2
local sections per chart              2, 2
total local section records              4
root-relation checks                     18
root-relation failures                    0
```

The discriminant remains excluded.  A local sheet choice is constant on its
connected chart; this continuity guard is part of the section type.

## 3. Transition cocycle

Work 150 supplied identity transition on the upper overlap and deck swap on
the lower overlap.  On a graph there are no triple-overlap triangles, so the
1-cocycle condition is vacuous; the nontrivial information is whether the
edge word is a coboundary.

A vertex 0-cochain changes both parallel edge labels by the same bit.  Hence

```text
coboundary words      (0,0), (1,1)
actual word           (0,1)
cycle holonomy             1
H1 class                   1
```

Traversing the upper edge forward and the lower edge backward returns to the
starting chart with the sheet toggled.  This is the exact graph form of the
Work-150 loop pilot.

## 4. Complete descent census

Let (a_-) and (a_+) be the sheet labels on the two connected charts.  Descent
requires

\[
a_-=a_++g_{\rm upper},
\qquad
a_-=a_++g_{\rm lower}.
\tag{161.3}
\]

All four choices are checked:

| (a_-,a_+) | upper | lower | global |
|---|---:|---:|---:|
| (0,0) | yes | no | no |
| (0,1) | no | yes | no |
| (1,0) | no | yes | no |
| (1,1) | yes | no | no |

Each choice fails exactly one overlap component.  Simultaneously flipping
both chart labels preserves the two equation statuses in all four cases.

The generic classification is

\[
\boxed{
\text{a chartwise section exists}
\iff g_{\rm upper}=g_{\rm lower}
\iff [g]=0.}
\tag{161.4}
\]

## 5. Sharp controls

All four edge words are classified:

| transition word | holonomy | coboundary? | global sections |
|---|---:|---:|---:|
| (0,0) | 0 | yes | 2 |
| (0,1) | 1 | no | 0 |
| (1,0) | 1 | no | 0 |
| (1,1) | 0 | yes | 2 |

The final row matters: nonzero transitions on both edges do not obstruct
descent.  Only the cycle class does.

If chart labels are incorrectly allowed to vary independently on each
overlap incidence, four solutions appear.  All four violate constancy on at
least one connected chart, and none is promoted as a global section.  This
is a type change, not a clever repair of descent.

## 6. Finite sections versus descent sections

Work 158 enumerated 16 sections of the finite 18-to-14 chart-label erasure.
Work 161 finds zero sections of the graph-cover descent problem.  There is no
contradiction:

```text
finite set section       chooses one point independently in each finite fiber
chart descent section    chooses locally constant chart data satisfying both transitions
```

The finite sections were not supplied with connected-chart constancy,
overlap equations, or cycle holonomy.  Work 161 therefore does not inspect
them one by one and does not identify the two section notions.

## 7. Formal theorem

`env-lean/EnvLean/RootTransitionDescent.lean` proves without proof escapes:

- two chart labels satisfy both overlap equations exactly when the two
  transition labels agree;
- the two-edge word is a coboundary exactly under the same condition;
- holonomy vanishes exactly under that condition;
- the root word ((0,1)) over (\mathbb Z/2) has no compatible section; and
- equal transition labels admit two deck-related sections.

## 8. Independent reconstruction

The reviewer reads the frozen Work-150 transitions and Work-158 finite
section count, but imports no Work-161 production in the clean phase.  It
independently enumerates all chart choices, edge words, coboundaries,
componentwise discontinuous controls, and deck actions.

```text
clean     b0bc26c409893b05849f6a5999431f27dd2acb1dc968aab29138479990707478
public    84ba30b786d82fdb46c3ea489c0cf7b9bf242ac89bdc4016932c64ad8429767f
combined  c62364f6cbe915f602c5cab620c8c4d5d703731cf401727300118d18f31da69f
```

Frozen sources:

```text
production  1ee278266c9475ac1af60b24b47c048957f0aeba28ed873dce1c5f132c901f8b
review      55c17269a1552cacdc5481f39291dfc91dd00660cde1ee061ad9094eef42f82f
Lean        96d67e9e04704bfb912ff0fdd3719d3d2f8a3d9a02798150ac8708d86a210d01
release     bdb3a896ef5c7d485471a40dbf00bbcf1230244e4af893b6e000726d307d57f5
```

The production identifier and digest are:

```text
Coh_poly/work161-root-transition-descent/v1
3f7b67a38f0ec2e27589d2fe9fb8f3e154b22f7db601c7f43c4f323d1e24aac9
```

The release gate passes:

```text
102 passed, 0 failed; 17 attacks rejected
```

## 9. Retained nonclaims

Work 161 does not claim:

- a full analytic sheaf construction;
- an arbitrary-path analytic continuation theorem;
- a global analytic square-root no-section theorem beyond the declared
  graph-cover model;
- inclusion of the discriminant in the cover;
- that componentwise-varying labels are continuous chart sections;
- that every nonzero transition obstructs descent;
- that Work-158 finite sections are chart descent sections;
- a supplied comparison 2-cell; or
- a global root or descent ontology.

Work 162 next asks when defects transport through neighboring squares and
when a merely commuting square fails to be Cartesian.
