# Exact cotangent Floer source contract

Status: frozen before mathematical transfer. Date: 2026-09-05.

The campaign uses four primary sources in different roles.

1. Floer's *Morse theory for Lagrangian intersections* supplies the original
   exact/weakly exact Lagrangian-intersection Floer framework. Its use requires
   transverse intersections, regularity, compactness, orientations or a stated
   coefficient convention, and the relevant area hypotheses.
2. Fukaya and Oh's *Zero-loop open strings in the cotangent bundle and Morse
   homotopy* supplies the small-cotangent-scaling comparison between generic
   Morse gradient-tree moduli and pseudoholomorphic polygon moduli bounded by
   graphs of (arepsilon df_i). The campaign records this as a sourced
   oriented-moduli transfer, not a native PDE proof.
3. Abbondandolo and Schwarz's *On the Floer homology of cotangent bundles*
   supplies the rigorous cotangent compactness/estimate and Floer--Morse
   comparison context for Hamiltonians with controlled growth. It is not used
   to claim that every graph-family continuation automatically satisfies its
   hypotheses.
4. Cohen's *The Floer homotopy type of the cotangent bundle* is a frontier
   target. Its framed-manifold-with-corners and gluing requirements are stored
   as open obligations; no spectrum construction is imported.

The stable references are:

- A. Floer, DOI
  [10.4310/jdg/1214442477](https://doi.org/10.4310/jdg/1214442477).
- K. Fukaya and Y.-G. Oh, DOI
  [10.4310/AJM.1997.v1.n1.a5](https://doi.org/10.4310/AJM.1997.v1.n1.a5).
- A. Abbondandolo and M. Schwarz,
  [arXiv:math/0408280](https://arxiv.org/abs/math/0408280).
- R. Cohen,
  [arXiv:math/0702852](https://arxiv.org/abs/math/0702852).

## Transfer rule

A source-backed cell records

\[
(	ext{source ID},	ext{statement species},	ext{native datum},
 	ext{discharged hypotheses},	ext{unresolved hypotheses},
 	ext{scope},	ext{authority}).
\]

The transfer is admitted only when the unresolved list is empty and the
statement species matches. In particular, a strip theorem does not prove a
polygon theorem, an un-oriented comparison does not supply integral signs,
and exactness eliminates positive-area sphere/disk bubbles without by itself
supplying a noncompact (C^0) estimate or transversality.

The finite project will directly prove graph exactness, intersection
transversality, primitive/action formulas, and combinatorial boundary
identities. It will invoke the cited analytic comparison only through this
contract.

> **Freeze evidence, not ontology.**
