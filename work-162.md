# Work 162 — fiber transport squares

Status: complete.

Date: 2026-08-27.

Sixth work of the Faithful Core / Typed Defect Fiber campaign.

## 1. Outcome

Work 162 constructs six commuting squares and asks the stronger question:
does the top map induce an equivalence on every corresponding fiber?

```text
commuting squares                         6
Cartesian/fiberwise-equivalence squares  5
commuting non-Cartesian squares           1
supplied comparison cells                 0
```

The five positive squares are factor translation, two coefficient shears,
and the upper/lower root overlap transitions.  The negative square is the
fine-to-coarse colored (P_4) map over the common neutral complex.

The central distinction is now executable:

\[
\boxed{
\text{commuting square}
\Longrightarrow
\text{fiber map},
\qquad
\text{commuting square}
\not\Longrightarrow
\text{fiber equivalence}.}
\tag{162.1}
\]

## 2. Five Cartesian finite squares

All five squares have identity base maps.  The complete census is:

| lane | total points | base points | fiber size | fiber maps |
|---|---:|---:|---:|---:|
| factor translation | 81 | 27 | 3 | 27 bijections |
| Work2 coefficient shear | 16 | 2 | 8 | 2 bijections |
| current coefficient shear | 8 | 2 | 4 | 2 bijections |
| upper root overlap | 2 | 1 | 2 | 1 bijection |
| lower root overlap | 2 | 1 | 2 | 1 bijection |

Every top map is a total bijection, every square commutes on every source
point, and every induced fiber map is a bijection.

### Factor

In Work-159 coordinates,

\[
T_1(s,\delta)=(s,\delta+1).
\]

The corrected named trace is fixed while the occurrence defect translates
in its (\mathbb F_3)-torsor.

### Coefficients

For a chosen nonzero tail (t),

\[
H_t(b,k)=(b,k+bt).
\]

This is an additive, quotient-preserving involution in each binary
coefficient type.  The Work2 and current tail kernels remain differently
typed.

### Roots

The upper transition transports

\[
s\longmapsto s,
\]

while the lower transition transports

\[
s\longmapsto s+1.
\]

Both are fiber equivalences locally.  Their composition around the graph
cycle is the nontrivial deck action found in Work 161.  Thus local Cartesian
squares can coexist with a global descent obstruction.

## 3. The commuting non-Cartesian P4 square

Consider

\[
\begin{array}{ccc}
C_{\rm fine}&\xrightarrow{A}&C_{\rm coarse}\\
\downarrow F&&\downarrow G\\
C_{\rm neutral}&\xrightarrow{\mathrm{id}}&C_{\rm neutral}.
\end{array}
\tag{162.2}
\]

Every chain square and every composition equation (G A=F) holds.  The map
therefore induces maps between all neutral fibers.  On their kernel
coordinates the exact degree data are:

| degree | (K_{fine}) | (K_{coarse}) | map rank | relative kernel | Cartesian? |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | yes |
| 1 | 39 | 29 | 29 | 10 | no |
| 2 | 51 | 30 | 30 | 21 | no |
| 3 | 8 | 0 | 0 | 8 | no |

The fiber maps are surjective in every degree but noninjective in positive
degrees.  Their kernel is exactly the relative duplicate-lineage complex
from Works 149/160:

\[
J_\bullet=(0,10,21,8).
\]

Hence the square commutes but is not Cartesian.  This is the sharp control
that prevents “naturality” from being read as “no information loss.”

## 4. Transport composition

Neighboring transport laws were checked in their native coefficient types:

```text
factor F3 translation group law       729 checks, 0 failures
Work2 kernel-shear group law          1024 checks, 0 failures
current kernel-shear group law         128 checks, 0 failures
root one-cycle deck transport            2 checks, 0 failures
P4 induced-kernel boundary squares        3 checks, 0 failures
```

Two root cycles close on both sheets.  The P4 induced kernel transport is a
surjective chain map even though it is not a chain equivalence.

## 5. Generic theorem

For a commuting square

\[
r f=g q,
\]

there is always an induced map

\[
q^{-1}(s)\longrightarrow r^{-1}(g(s)).
\tag{162.3}
\]

`env-lean/EnvLean/FiberTransportSquares.lean` proves without proof escapes:

- construction of (162.3);
- injectivity when the top map is injective;
- surjectivity from a supplied fiber-lifting condition;
- a fiber equivalence from a supplied unique-lift condition; and
- compatibility of fiber transport with composition of squares.

The theorem deliberately requires unique lifting for equivalence.  A
commuting equation supplies only the map.

## 6. Independent reconstruction

The reviewer reconstructs all five finite squares and their fibers, the
factor and shear composition laws, and the exact P4 induced-kernel ranks from
the frozen source reports without importing Work-162 production.

```text
clean     c29f1102ec24418598bdd1a5e9dee752db412986283972336c7a073f242c45bb
public    2af507dec92987e1cedf52fb7d2c66f1de82c3eabe1c8138121ded85dfb50a90
combined  72cf4f9846a86cb6ab697cdf94cb95fdd93cc4939d12e68815519f36f8e42bac
```

Frozen sources:

```text
production  f3c30321df501b3313c82d25b1f28e9fce31d79ed900c5aa8373ff244b6bd3d5
review      a84e96e45e12dc7629a2b833781eb40733950a34e949682fb2cfadca55746798
Lean        7ad4c83ba1caa0a6ceabdf1747ce263f9bd0469d2c968d3247e186f3f4c7f486
release     535287751e3ac793011b18ed55f91141ac0bfbd4516446591a85d110918184ab
```

The production identifier and digest are:

```text
Coh_poly/work162-fiber-transport-squares/v1
98bf3296f999260784939659ea17c2de17e2e197652f49c0893bafda1c1b9215
```

The release gate passes:

```text
150 passed, 0 failed; 16 attacks rejected
```

## 7. Consequence for the unified direction

“Defect transport” now has a precise ladder:

```text
commuting equation       -> a map between typed fibers
unique lift              -> a fiber equivalence / Cartesian finite square
nontrivial relative fiber -> measured loss under transport
```

The factor, coefficient, root, and chain sectors instantiate the same
generic map theorem without identifying their defect objects.  This is a
substantial common structure and still respects the campaign rule.

## 8. Retained nonclaims

Work 162 does not claim:

- that every commuting square is Cartesian;
- an identification of occurrence, coefficient, sheet, and chain-kernel
  defects;
- that an equation supplies a comparison 2-cell;
- a pullback theorem for the P4 square in an unspecified model category;
- an arbitrary-square classification;
- a global fibration or defect ontology; or
- that local root fiber equivalences remove the global holonomy obstruction.

Work 163 next constructs actual comparison cells and checks their boundaries,
rather than continuing to count commuting equations as cells.
