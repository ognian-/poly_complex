# Moser–Fold Adapter Atlas

Status: Theory 26 companion atlas. Date: 2026-08-30.

This atlas records which arrows are literal, homotopy-commutative,
theorem-backed, conditional, or open.  Sharing a semantic germ is not enough
to identify carrier types.

## 1. Central semantic anchor

```text
f_t=x^3+y^4+t*x^2*y^2
f_0 o Psi_t=f_t
Psi_t=(x+t*y^2/3, y*S^(1/4))
S=1-t^2*x/3-t^3*y^2/27
```

Scope: the guarded local branch with `S^(1/4)=1`, `U!=0`, and `S!=0`.

## 2. Carrier map

| Source | Target | Arrow | Evidence | Status |
|---|---|---|---|---|
| current polynomial DAG | diagonal polynomial DAG over `z^4=S` | coordinate substitution | quotient residual zero | literal |
| algebraic root relation | analytic coordinate germ | branch `z(0)=1` | output Jacobian `4z^3` | literal local section |
| safe-real EML macro | root constraint | `z=exp((1/4)log S)` | `S>=6839/6912` | literal guarded |
| complex EML | continued root cover | `LogLift` chart | compiler absent | open |
| diagonal twisted de Rham | current twisted de Rham | `Psi_t^*` | commutes with `d`, `df wedge`, `D_u` | literal |
| twisted representative | minimal carrier | corrected HPL fold | SDR identity | literal |
| coordinate pullback | Gauss–Manin gauge | `p_t Psi_t^* i_0=G` | coefficient and differential equations | literal minimal |
| representative square | folded square | corrected `h_t` | nonzero chain homotopy | homotopy-commutative |
| current flat metric | diagonal flat metric | pullback | zero curvature, determinant square | literal |
| current residue metric | diagonal residue metric | `G`-transport | horizontality | literal formal |
| current local Milnor tube | diagonal local Milnor tube | `Psi_t` | analytic biholomorphism | literal local |
| `K_(3,4)` join | diagonal Milnor fiber | Sebastiani–Thom | classical theorem | theorem-backed |
| diagonal product rays | current local sectors | `Phi_t` | twelve sector germs | literal local |
| complete diagonal rays | complete current thimbles | global continuation | not supplied | open |
| Work-389 MF | pulled diagonal MF | exterior change plus shear | intertwiner, determinant `z^2` | literal localized |
| MF periodic cyclic | twisted de Rham | curved HKR | correction absent | open |
| witnessed occurrence fold | homological fold | acyclic-kernel chain adapter | occurrence map absent | conditional |

## 3. Coordinate–fold square

```text
C_0  --Psi_t^*-->  C_t
 |                  |
 p_0                p_t
 |                  |
 v                  v
H_0  ------G----->  H_t
```

The bottom arrow is strict.  The inclusion square has filler

```text
Psi_t^* i_0-i_t G=D_t h_t Psi_t^* i_0.
```

For composable coordinate arrows,

```text
Fold(F_bc) Fold(F_ab)=Fold(F_ac).
```

Evidence type: literal bounded matrices plus all-order SDR proof.

## 4. Constraint–polynomial–EML cospan

```text
                         safe-real EML macro
                                 |
                                 v
current inputs --> fourth-root constraint --> analytic coordinate germ
                                 |
                                 v
                         polynomial quotient
```

The root relation has four algebraic sheets.  EML selects the positive real
sheet only on its guarded chart.  The analytic branch selects the sheet based
at `z=1`.  Neither selection is the relation itself.

## 5. Matrix-factorization facet

Let

```text
M=[[1,t*y/3],[0,z]],
c=-t*x*y/3+t^2*y^3/9.
```

The intertwiner is

```text
Q=Lambda(M)(1+c*iota_0*iota_1),
Q delta_t=delta_pull Q,
det(Q)=z^2.
```

The facet exists over the localized fourth-root extension.  Its boundary
does not descend merely because both factorizations square to `f_t`.

## 6. Metric and divisor facet

```text
coordinate metric:  g=(D Psi)^T D Psi
residue metric:     G(u)^T K_t G(-u)=K_0
ramification:       R=div(U)
branching:          B=div(S)
```

These four decorations share the coordinate arrow but have different carrier
types.  `R` and `B` do not meet the guarded chart and are not globally empty.

## 7. Topological facet

```text
K_(3,4) --Sebastiani--Thom--> fiber(f_0)
                                  ^
                                  | Psi_t
                             fiber(f_t)
```

The right leg is now literal.  The upper leg remains theorem-backed.  The
`C3 x C4` phase torsor survives.  Twelve base rapid-decay rays give 72
Gamma/character period entries and rank six, but only their local germs are
transported by the current coordinate chart.

## 8. Symbolic family lane

| Hypotheses | Unit in `U q=A f_x+B f_y` | Consequence |
|---|---|---|
| `r=a-1`, `2s>=b` | `1-((a-1)s/(ab))t^2x^(a-2)y^(2s-b)` | local analytic flow |
| `r=a-1`, `a>=3`, `b=2s+1` | `1+((a-1)^2s/(a^2b))t^3x^(a-3)y^(3s-b)` | local analytic flow |
| `r<a-1`, `s<b-1` | tangent may survive in `Jac(f_0)` | first-order obstruction |

The first two rows are sufficient lanes, not an exhaustive classification.

## 9. Coherence status

```text
attached literal/homotopy cells   6
theorem-backed horn               join/base/current
conditional horn                  occurrence/homological fold
open horns                        MF periodic HKR, complex EML
```

Dimension roles in this atlas:

```text
0  carriers
1  adapters
2  equations and homotopies
3  composition coherence
```

No old facet is filled merely because its labels resemble one of these
cells.  Exact interface and orientation matching remain mandatory.

## 10. Active reopening data

| Frontier | Decisive next datum |
|---|---|
| global rapid-decay transport | continuation along complete sectors avoiding or resolving `U=0`, `S=0` |
| Laplace comparison | explicit map between rapid-decay and finite Milnor chains |
| periodic MF/HKR | curved bar and Connes-corrected chain representatives |
| complex EML | coherent `LogLift`/cover semantics |
| occurrence fold | literal occurrence coproduct chain map and kernel contraction |
| old higher facets | exact oriented boundary match |
| wild/nonisolated | replacement carrier rather than rational reuse |

The atlas is additive.  It does not modify the older join, derived-vanishing,
EML, ETP, Work2, or HDAG atlases.
