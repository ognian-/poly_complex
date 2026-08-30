# E6 Typed-Intersection Adapter Atlas

Status: Theory 27 companion atlas. Date: 2026-08-30.

This atlas records the earned carrier maps, pairing changes, cellular
fillers, and open facets of the E6 intersection.  A common rank-six label is
only a port; arrow type and missing data remain part of every claim.

## 1. Central semantic module

```text
f_0=x^3+y^4
H_E6=<1,y,y^2,x,xy,xy^2>
A_E6=H_E6 tensor R_chart
```

`R_chart` is the augmented contractible resolution

```text
Z^6 -> Z^36 -> Z^36 -> Z,
```

replicated over the six semantic basis classes.  Thus `A_E6` has cellular
ranks

```text
C2 -> C1 -> C0 -> H_E6
 6     36    36      6.
```

The augmentation forgets chart history.  It does not identify the charts.

## 2. Carrier and adapter map

| Source | Target | Adapter | Evidence | Status |
|---|---|---|---|---|
| polynomial occurrences | shared variables `t,x,y` | face-occurrence quotient | `Z^9 -> Z^12 -> Z^3` SDR | literal |
| selected coordinate presentation | `Jac(f_0)` | first tangent class | `x^2y^2=0` | literal first order |
| fourth-root constraint | selected analytic germ | section `z(0)=1` | `z^4=S` through the declared jet | literal local |
| safe-real EML macro | fourth-root section | `exp(log(S)/4)` | identical `t^3` jet | literal guarded |
| complex EML | logarithm/root cover | `LogLift` continuation | no compiler/cover object | open |
| Jacobian basis | folded Brieskorn carrier | HPL quotient/inclusion | exact basis matrices | literal |
| Jacobian basis | Fourier join basis | character port | exact six-mode transform | literal over `Q(zeta_12)` |
| Fourier rectangles | integral E6 roots | unimodular basis change | determinant `+1` congruence | literal integral |
| local period modes | Fourier characters | nonzero Gamma factors | symbolic character table | literal local |
| complete rapid-decay chains | finite vanishing cycles | Laplace/thimble comparison | not constructed | open |
| Koszul MF even class | Jacobian socle | unary boundary--bulk | `theta_x theta_y -> -12xy^2` | literal rank one |
| categorical MF Hochschild | six Jacobian modes | curved HKR/Morita | bar contraction and source absent | open |
| proof occurrences `P` | `H_E6` | adapter-tree augmentation | explicit integral SDR | literal |
| analytic twisted source `C` | `H_E6` | HPL fold | Theory 26 SDR | literal |
| proof source `P` | analytic source `C` | direct chain comparison | no map yet | open |

## 3. Rank-six ports

| Port | Six labels retained | Additional structure | Boundary |
|---|---|---|---|
| Jacobian | `1,y,y^2,x,xy,xy^2` | product and residue | special fibre |
| Brieskorn | `e_(i,j)` | HPL section/projection, Gauss--Manin | family correction typed |
| ordinary HKR | six antisymmetrizers | form-degree port | not curved cycles |
| Fourier join | six reciprocal characters | Coxeter action | scalar extension for diagonal chart |
| vanishing lattice | six rectangles | integral Seifert/intersection forms | analytic fiber leg theorem-backed |
| local periods | six character rows | Gamma powers and phase torsor | not global thimbles |
| presentation | six replicated chart components | jets and occurrence addresses | not a semantic basis by itself |

## 4. Pairing atlas

| Pairing | Carrier | Determinant | Comparison |
|---|---|---:|---|
| Grothendieck residue | Jacobian/Brieskorn | `-1/2985984` | agrees with scaled character-dot port |
| edge-dot Gram `G_dot` | rectangle/Fourier chart | `432` | source metric for `D` |
| E6 intersection `C_E6` | integral rectangles | `3` | `C_E6=G_dot D` |
| tensor Seifert `L` | oriented rectangles | `1` | `L=C_E6(I-M)^(-1)` |
| special-fibre higher residue | Brieskorn `[[u]]` | ordinary residue determinant | all positive-`u` terms vanish |
| unary MF trace | one even MF class | rank one | residue against unit is `-1` |

The polarization is

```text
D=((M+M^(-1))^2-2(M+M^(-1))+3I)/12,
det(D)=1/144.
```

It is invertible, `G_dot`-self-adjoint, and commutes with Coxeter monodromy.
It is an adapter between forms, not permission to call them identical.

## 5. Cellular resolution

For each semantic basis label, the chart graph contains a rooted five-edge
adapter tree and one additional direct presentation-to-Brieskorn macro.  The
extra edge creates one cycle.  Its comparison cell has oriented boundary

```text
direct macro
 - (Brieskorn -> Jacobian)
 - (Jacobian -> presentation).
```

Across six labels:

```text
rank(d2)=6,
rank(d1)=30,
H_0=Z^6,
H_1=H_2=0.
```

The quotient `q`, section `s`, and homotopies `h0,h1` satisfy

```text
q s=I,
d1 h0+s q=I,
h0 d1+d2 h1=I,
h1 d2=I.
```

This is the exact meaning of `R_chart` being contractible.  Deleting a term
from a 2-cell boundary recreates a nonzero `H1` class.

## 6. Transport and the earned three-cell

Over `Q(zeta_12)`, the six Coxeter eigenvalues are

```text
zeta_12^(-1), zeta_12^(-4), zeta_12^(-7),
zeta_12^(-5), zeta_12^(-8), zeta_12^(-11),
```

up to the fixed ordering of rectangle characters.  Monodromy `M` and
polarization `D` lift by tensoring with the identity of `R_chart`.  They
commute with `d1,d2,q,s,h0,h1` and with each other.

The checked naturality prism is

```text
comparison triangle x Coxeter interval.
```

Its top and bottom are comparison 2-cells; its side faces are transport of
their three boundary arrows.  The cellular equation is

```text
Lift(M) d2 = d2 Lift(M).
```

This one prism earns a dimension-three coherence claim.  It does not fill
unrelated MF, EML, or thimble horns.

## 7. Presentation-jet cospan

```text
                         safe-real EML
                               |
                               v
polynomial substitution <- root constraint -> selected analytic section
          |                                      |
          +-------------> Jacobian port <--------+
```

Through `t^3`,

```text
S=1-(x/3)t^2-(y^2/27)t^3,
z=1-(x/12)t^2-(y^2/108)t^3,
X=x+(y^2/3)t,
Y=yz.
```

The scalar tangent dies in `Jac(f_0)`, while three higher presentation
coefficients survive.  The resolution therefore retains a real distinction
between presentation data and semantic quotient data.

## 8. Matrix-factorization facet

The earned object-level route is

```text
theta_x theta_y
  -> -12xy^2
  -> -12e_(1,2).
```

At `u=0` it commutes with Moser/HPL transport.  In the family, the horizontal
minimal correction is uniquely fixed by the Gauss--Manin initial-value
problem.  The naïve periodic representative first fails at `t^3*u`.

The ordinary six HKR words have 36 curvature-insertion residuals whose small
form images vanish.  Accordingly:

```text
one-object unary trace       literal rank-one port,
full MF negative-cyclic map  open,
MF/E6 categorical bridge     theorem-backed only.
```

## 9. Relation to the unified lineages

| Lineage | What enters the module | What remains distinct |
|---|---|---|
| main poly complex | monomial faces, addressed occurrences, cellular boundaries | scalar state sum is not the whole semantics |
| ETP / occurrence geometry | witnesses, quotient/section/contraction, comparison cycles | no universal ETP ontology selected |
| EML | lazy root macro and presentation jet | complex cover and branch continuation |
| factorization | localized coordinate intertwiner and socle trace | categorical Hochschild source |
| fold / HDAG | contractible-kernel augmentation and retained witness history | proof and analytic source contractions differ |
| Work2 topology | join cycles, E6 lattice, Seifert form, Coxeter transport | complete analytic thimble comparison |
| analytic line | Moser/Gauss--Manin/HPL carrier | no direct map from proof resolution yet |

The intersection is a module of typed adapters.  It is neither a list of
analogies nor a collapse of all carriers into `H_E6`.

## 10. Open-facet registry

| Frontier | Present witness | Decisive missing datum |
|---|---|---|
| MF negative-cyclic HKR | 36 exact residuals in HKR kernel | normalized bar contraction, Connes/Getzler correction, Morita source |
| periodic Moser naturality | four exact mixed residual coefficients | chain representative producing their negatives |
| global thimbles | twelve local sectors and rank-six periods | continuation plus Laplace comparison |
| complex EML | guarded safe-real jet | logarithm cover, branch transport, coherence |
| proof/analytic source map | common retract `P -> H_E6 <- C` | direct chain map and homotopy comparison |
| categorical MF/E6 | integral E6 lattice and rank-one MF port | compatible functor or bimodule |
| beyond Fermat E6 | exact monodromy polynomial `D` and chart resolution | a non-Fermat test family |

The atlas is additive.  It leaves Theory 26 and every prior topology,
factorization, EML, ETP, fold, and poly-complex atlas unchanged.
