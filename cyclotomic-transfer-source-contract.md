# Cyclotomic transfer source contract

Status: guarded source contract. Date: 2026-09-07.

Primary source: Kush Singhal,
[*Coleman Isomorphisms in Syntomic Cohomology and THH*](https://arxiv.org/abs/2609.05252),
arXiv:2609.05252 (2026).

## 1. Imported theorem package

Throughout the paper the prime `p` is odd.  The following clauses are kept
separate.

| clause | source statement used here | status in this project |
|---|---|---|
| Coleman | norm-compatible cyclotomic units are identified with invertible power series fixed by the Coleman norm | cited classical theorem |
| filtered `THH` limit | for the paper's proper regular cyclotomic base-change tower, the inverse limit over transfers is identified with relative motivically filtered `THH` tensored with the Iwasawa synthetic spectrum, including action, shift, twist, and completion data | cited main theorem |
| normalized trace | on `pi_0`, `tau(q^i)` is zero unless `p` divides `i`, and is `q^(i/p)` otherwise | cited formula; finite shadows tested natively |
| Iwasawa object | `M_Iw` is an inverse limit over `tau` and is also described using continuous maps out of `A_inf` of the cyclotomic perfectoid ring | cited comparison |
| prismatic | the transfer limit has the stated Nygaard-filtered, Frobenius-twisted relative-prismatic description | cited corollary |
| syntomic | integral syntomic cohomology is expressed as a fibre of `can - phi`, and its cyclotomic trace limit has the stated relative-prismatic description | cited corollary |
| de Rham | the Hodge-completed derived de Rham trace limit has the stated filtered relative description | cited corollary |
| explicit transfer | the filtered `THH` transfer is described by a diagram of fibre sequences containing projection and an Adams-operation orbit sum | cited theorem |
| free-loop transfer | the spherical group-ring transfer kills nondivisible winding components and sums over lifts on divisible components | cited input theorem |

None of these clauses is reproved by campaign evidence.

## 2. Transfer theorem boundary

For a finite locally free regular map of the named quasi-syntomic `p`-adic
formal schemes, the paper states a trace on perfect prismatic `F`-gauges with:

- base-change functoriality;
- composition only up to possibly noncanonical homotopy;
- unit followed by trace equal to multiplication by the degree;
- the projection formula;
- étale and finite-étale comparisons; and
- agreement with the ordinary algebraic trace on `A_inf` for the stated
  finite locally free extension of integral perfectoid rings.

The paper explicitly says this general `F`-gauge trace theorem is conditional
on forthcoming work.  It separately says that its main cyclotomic filtered
`THH` limit theorem and corollaries are not conditional on that forthcoming
work.  This distinction is a mandatory guard on every imported edge.

The paper also reports reliance on an updated, not-yet-public version of a
Gysin-map source at one point in the transfer construction.  We record that
provenance rather than silently treating the whole transfer package as
unconditional.

## 3. The exact defect used by the campaign

The projection map `rho_n` in the explicit transfer diagram does not commute
with cyclotomic Frobenius.  The paper repairs the tower-level comparison by
factoring Frobenius through the next cyclotomic level and using a shift map
with refined Frobenius.  Therefore this campaign may test the typed pattern

\[
 \text{noncommuting square}
 +\text{specific tower shift}
 \longrightarrow
 \text{repaired higher comparison},
\]

but it may not promote the unguarded rule that arbitrary failed covariance
is repaired by a shift.

## 4. Native versus imported work

The campaign may prove finite statements about Laurent polynomials, group
actions, finite-free algebras, quotient relations, chain complexes, and
packed grammar charts.  It may construct guarded adapters whose targets are
the source objects above.  It may not infer:

- the paper's spectral theorem from finite monomial checks;
- arbitrary perfectoid-tower or valued-hyperfield effectivity;
- a condensed or solid descent theorem;
- canonical coherence from a noncanonical homotopy; or
- equality between formal `p`-adic logarithms and the complex logarithm used
  in EML.

## 5. Prospective material

The paper's discussion of integral Perrin--Riou regulators, `p`-adic
`L`-functions, `K(1)`-local phenomena, Lubin--Tate towers, and more general
perfectoid towers is retained as prospective source material.  It is not an
established consequence of either the paper or this campaign.

