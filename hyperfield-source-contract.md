# Hyperring and hyperfield source contract

Status: source boundary frozen at Work 1776. Date: 2026-09-07.

## 1. Terminology that must remain separated

A canonical hypergroup has a set-valued commutative addition, a zero, unique
additive inverses, associativity after union extension, and reversibility.  A
hyperring adds a single-valued multiplicative monoid with zero and
distributivity.  A hyperfield has a multiplicative group away from zero.

There are two related uses of *Krasner* in the literature:

1. Krasner's general quotient construction `R/G`, where `G` is a suitable
   normal multiplicative subgroup; and
2. the two-element hyperfield `K={0,1}`, obtained as `F/F*` when the source
   field has enough elements.

This campaign uses `Krasner quotient` for the first and `Krasner K` for the
second.

## 2. Imported results and exact guards

| source | admitted import | guard or nonclaim |
|---|---|---|
| Krasner 1983 | `R/G` is a hyperring; it is a hyperfield for field `R` | arbitrary set quotients are excluded |
| Viro 2010 | tropical, sign/phase-adjacent and dequantization hyperfields | no global analytic branch theorem is imported |
| Baker--Bowler 2016/2026 | weak and strong matroids over hyperfields, circuit/Grassmann--Pluecker/dual-pair cryptomorphisms | weak equals strong only under additional hypotheses such as perfectness/double distributivity |
| Baker--Lorscheid 2018 | hyperfield root multiplicity, Descartes and Newton rules | a general ordinary associative polynomial ring is explicitly unavailable |
| Jun 2017 | topological `H`-points recover underlying, real, or Berkovich spaces for named `H` under stated scheme/valuation hypotheses | this is not a statement about every hyperfield-valued point set |
| Lee 2018 | sufficiently deep valued hyperfields compare with truncated DVRs and lift maps of guarded complete DVRs | no perfectoid or condensed equivalence follows formally |
| Smith 2024 | tropical extensions `F[Gamma]` retain initial `F`-matroids; `T=K[R]` and signed tropical `T_+-=S[R]` | tracts are not identified with hyperfields |
| Akian--Gaubert--Rowen 2022 | hyperrings embed in a semiring-system framework | matrices and polynomials over a hypersystem need not be hypersystems |

Primary sources:

- Marc Krasner, [*A class of hyperrings and hyperfields*](https://doi.org/10.1155/S0161171283000265).
- Oleg Viro, [*Hyperfields for Tropical Geometry I*](https://arxiv.org/abs/1006.3034).
- Matthew Baker and Nathan Bowler, [*Matroids over hyperfields*](https://arxiv.org/abs/1601.01204).
- Matthew Baker and Oliver Lorscheid, [*Descartes' rule of signs, Newton polygons, and polynomials over hyperfields*](https://arxiv.org/abs/1811.04966).
- Jaiung Jun, [*Geometry of hyperfields*](https://arxiv.org/abs/1707.09348).
- Junguk Lee, [*Hyperfields, truncated DVRs, and valued fields*](https://arxiv.org/abs/1809.02483).
- Ben Smith, [*Matroids over tropical extensions of tracts*](https://arxiv.org/abs/2406.03167).
- Marianne Akian, Stephane Gaubert, and Louis Rowen,
  [*Semiring systems arising from hyperrings*](https://arxiv.org/abs/2207.06739).

## 3. Morphism convention

A map of hyperfields is treated as a colax preservation law

\[
 f(x\boxplus y)\subseteq f(x)\boxplus f(y),              \tag{HS.1}
\]

together with exact zero, one, multiplication, and negation laws.  Equality
in (HS.1) is a stronger property and must be named.  Polynomial root
multiplicity transport is imported only in the source's stated convention.

## 4. Atlas interpretation

Hyperaddition is a total relation

\[
 H\times H\relto H
\]

or equivalently a function `H x H -> P_nonempty(H)`.  Its graph, its output
set, and its witness space are separate atlas objects.  Equality of output
sets does not identify witnesses or histories.

No topological quotient is called shrinkable merely because its induced
hyperoperation is exact in `Rel`.  No sign, valuation, or Krasner shadow is
allowed to promote equality in a richer coefficient theory.

