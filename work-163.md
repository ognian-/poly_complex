# Work 163 — kernel-pair Čech comparison cells

Status: complete.

Date: 2026-08-27.

Seventh work of the Faithful Core / Typed Defect Fiber campaign.

## 1. Outcome

Work 162 deliberately stopped with zero supplied comparison cells.  Work 163
adds higher data rather than relabelling equations as cells: for each of five
finite release maps it constructs the kernel-pair Čech nerve through degree
two.

```text
finite release panels          5
source points                131
quotient points               49
kernel-pair 1-simplices      451
supplied comparison 2-cells 1997
checked boundary incidences 5991
compatible horn fillers     5991
failures                       0
```

A same-fiber triple `(a0,a1,a2)` is now a literal supplied cell.  Its two-edge
path

\[
(a_0,a_1),(a_1,a_2)
\]

is compared with the direct edge `(a0,a2)`.  Thus the campaign has crossed a
real threshold:

\[
\boxed{\text{transport equations}\quad\longrightarrow\quad
       \text{supplied comparison cells in a declared complex}.}
\tag{163.1}
\]

## 2. Kernel-pair Čech construction

For a finite release map

\[
q:A\longrightarrow S,
\]

the comparison edges are

\[
A\times_S A=\{(a_0,a_1):q(a_0)=q(a_1)\}.
\]

The supplied comparison 2-cells are

\[
A\times_S A\times_S A.
\]

For `(a0,a1,a2)`, the three faces are

\[
d_0=(a_1,a_2),\qquad
d_1=(a_0,a_2),\qquad
d_2=(a_0,a_1),
\tag{163.2}
\]

with oriented boundary `d0 - d1 + d2`.  The implementation reconstructs the
endpoints of all three edges and checks that `d2,d0` is composable and has the
same endpoints as `d1`.

This construction needs only the typed map `q`.  It does not require a chosen
product coordinate or a canonical section of `q`.

## 3. Exact five-panel census

| release lane | source | quotient | fiber profile | edges | 2-cells |
|---|---:|---:|---|---:|---:|
| finite root erasure | 18 | 14 | 10 × 1, 4 × 2 | 26 | 42 |
| path to sink | 8 | 4 | 2 × 1, 1 × 2, 1 × 4 | 22 | 74 |
| corrected factor release | 81 | 27 | 27 × 3 | 243 | 729 |
| Work2 coefficient release | 16 | 2 | 2 × 8 | 128 | 1024 |
| current coefficient release | 8 | 2 | 2 × 4 | 32 | 128 |

The counts are the fiberwise sums

\[
|A\times_S A|=\sum_{s\in S}|A_s|^2,
\qquad
|A\times_S A\times_S A|=\sum_{s\in S}|A_s|^3.
\tag{163.3}
\]

The connected components of every kernel pair recover exactly the declared
quotient set: 49 components over all five panels.

## 4. Supplied cells and their boundaries

Every one of the 1,997 same-fiber triples is stored as a distinct
`Comparison2Cell`, not inferred from a commuting equation.  Each cell records:

- its three vertices and common release target;
- all three boundary edge identifiers;
- the composite and direct paths;
- the oriented boundary formula;
- the endpoint and same-fiber checks; and
- the assertion that this is a supplied cell of the new comparison complex.

All 5,991 boundary incidences exist and all composite endpoints match their
direct edge.

## 5. Horn fillers and controls

For each 2-cell, each of its three faces is deleted in turn.  The remaining
two compatible faces form a horn key.  Reconstructing the complete horn tables
gives:

```text
missing d0 horns  1997, each with exactly one filler
missing d1 horns  1997, each with exactly one filler
missing d2 horns  1997, each with exactly one filler
```

Five cross-fiber controls share a syntactic middle vertex but not a release
target.  They are rejected as incompatible horns and receive no filler.  This
prevents an arbitrary pair of arrows from being promoted merely because it
looks composable.

There are also two distinct root constructions in the campaign:

- this finite kernel-pair nerve has root records as vertices; and
- Work 161's chart-cover nerve has connected slit domains as vertices.

They have different vertex types, edge types, and section problems.  Work 163
does not identify them.

## 6. Generic theorem

[CechComparisonCells.lean](env-lean/EnvLean/CechComparisonCells.lean) proves,
without proof escapes, that two kernel-pair edges sharing their middle vertex
supply a Čech 2-simplex.  Its short faces are exactly the input edges, and it
is the unique filler with those faces.

The formal declarations are:

```text
KernelPair
Cech2
directEdge
fillInnerHorn
fillInnerHorn_faces
innerHorn_unique
```

The theorem is intentionally generic in the release map and intentionally
local in dimension.  It does not assert a global Kan complex or higher
groupoid ontology.

## 7. Independent reconstruction

The clean reviewer reconstructs the five maps from Works 158/159 and the two
coefficient types, then independently regenerates all fiber profiles, pairs,
triples, boundary paths, horn keys, and uniqueness counts.  It imports Work
163 only after that reconstruction to compare the public artifacts.

```text
clean     a944da1b0d20092c131d7438d444f8a8cfd026ab51865f776c163b4790ecfee5
public    1996d2cc0c1025cadcfc00e4db93f2cd9e1cb3206925c25d3b4a2b5e029c7605
combined  3749879992ecbed2abde9f80e7bec901eb10c800d603bdfc0b9297df81961b4d
```

Frozen artifacts:

```text
production  0498d2fa58e0eff2510f5bba8bae3824fd4dc4564b7e631b7163b6faa7fb91b0
review      c350953dee1577490bef1cb497294fd645544e5a15ae3538a6e971f860993c8f
Lean        5dcf1ac03748b64c328728713a35263e826d6561775d41bc6ca185d13edb283a
release     d1b850ae8499cab91f5985b0e5a8542c1e7c408d797676a91066fd4fc0b41871
```

The production identifier and digest are:

```text
Coh_poly/work163-cech-comparison-cells/v1
0a6572bd624de2995beb522930268bd728160f74091a1c3fb2fcce517fa10bd5
```

The release gate passes:

```text
127 passed, 0 failed; 15 attacks rejected
```

## 8. Consequence

The release fibers now carry an intrinsic comparison geometry:

```text
points in one fiber       alternative retained realizations
kernel-pair edges         direct identifications over one release
Čech 2-cells              coherence of direct and composite identification
quotient components       released semantic records
```

This is a concrete fragment of the hoped-for higher structure.  Crucially,
it appears in occurrence, path, factor, and both coefficient sectors without
identifying their defect objects.  Work 164 can therefore ask which metrics
on the source induce meaningful lengths or distortions on these comparison
fibers.

## 9. Retained nonclaims

Work 163 does not claim:

- that these cells were present in the original arithmetic, root, path, or
  coefficient complexes;
- that the finite root-erasure nerve is the analytic two-chart root nerve;
- that cross-fiber pairs have fillers;
- a finite Čech model for the P4 chain-complex release;
- arbitrary-dimensional horn filling;
- a global higher groupoid, stack, or ontology; or
- that all typed defects should be identified.
