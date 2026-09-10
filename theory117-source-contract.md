# Theory 117 source contract

Status: prospectively frozen before native computation.
Date: 2026-09-10.

## Pinned source families

The campaign uses version-pinned archives in the sibling read-only literature
store. Their source tarballs are byte-checked by the Work 3016 receipt.

| source | licensed use |
|---|---|
| Drinfeld, `math-0210114v7` | construction and universal property of DG quotients |
| Campbell--Lind--Malkiewich--Ponto--Zakharevich, `2005.04334v2` | generalized Dennis trace and its lift from twisted endomorphisms to coefficiented `THH` and `TR` |
| Barthel--Keller--Krause, `1805.10751v1` | Cauchy completion of perfect categories and the coherent/singularity boundary |
| Positselski, `2110.08237v12` | absolute, coderived, and contraderived categories of exact DG categories |
| Positselski--Stovicek, `2210.08237v3` | compact generation for coderived categories and coherent-scheme factorizations |
| Eisenbud--Peeva, `1306.2615v4` | higher matrix factorizations over an ordered regular sequence |
| Efimov, `1212.2859v2` | supported matrix-factorization localization and cyclic observers on the regular geometric chart |
| Kalck, `2108.03292v1` | hypersurface/dg-singularity recognition and obstruction boundary |
| Raksit, `2007.02576v3` | complete HKR/cyclic filtrations and their cotangent-complex graded pieces |
| Bhatt--Morrow--Scholze, `1802.03261v2` | p-complete filtered `THH` and cyclotomic variants under quasisyntomic hypotheses |
| Gaitsgory, `1105.4857v7` | `IndCoh`, support, and localization variance |
| Hennion--Porta--Vezzosi, `1607.04503v2` | formal gluing for almost-perfect and perfect complexes |
| Efimov--Positselski, `1102.0261v11` | relative singularity and coderived quotient/localization constructions |
| Land--Tamme, `2410.00647v1` | pullback repair and relative localizing invariants |

The source roles are deliberately asymmetric. Drinfeld constructs a quotient
but not its `THH`. Campbell et al. construct traces from a native
endomorphism input but do not prove conservativity. Positselski-style
categories permit nonregular coherent inputs but do not identify the chosen
attachment. Raksit and BMS provide filtrations with degrees different from
the `t`-adic filtration until comparison data are supplied.

## Source-to-project gates

Every imported statement is tagged as source fact, guarded application,
native calculation, candidate comparison, or rejection. No source title or
common terminology licenses a comparison functor.

## Non-claims

1. Campbell et al. do not state that coefficiented `TR` recovers Smith
   factors, Jordan block sizes, a lattice quotient, or an extension class.
2. A presentation matrix regarded as an endomorphism is not automatically
   invariant under independent left and right basis change.
3. Drinfeld's quotient construction does not identify the subcategory that
   this project ought to kill; that is native input.
4. Cauchy completion may retain a morphism before a later Verdier quotient
   kills its cone.
5. Compact generation of a coderived factorization category is not
   conservativity on a selected finite family.
6. A factorization on a coherent nonregular base is not automatically
   equivalent to the classical singularity category of its zero fibre.
7. Higher matrix factorizations do not cross a nonregular sequence without a
   new theorem.
8. The HKR filtration is not the `t`-adic/Rees filtration.
9. BMS's p-complete quasisyntomic results do not directly apply to
   `Q[t]_(t)`.
10. Formal gluing, localizing invariance, and pro-excision remain distinct
    statements with distinct input categories.

> **Freeze evidence, not ontology.**
