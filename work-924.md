# Work 924 — actual comparisons have classifying-space residuals

Status: complete. Date: 2026-09-03.

The finite normalized-nerve implementation is
[apoly/realized_comparison_homology.py](apoly/realized_comparison_homology.py),
with evidence in
[evidence/realized-comparison-homology-v1.json](evidence/realized-comparison-homology-v1.json).

## Discovery

Replacing formal kernel-pair arrows by an actual comparison category refines
the old two-term ambiguity into a fibrewise homotopy profile.  For a target
fibre with actual comparison category `G_t`, the augmented normalized chains
of `N(G_t)` detect:

- an empty fibre in degree `-1`;
- excess connected components in reduced degree zero;
- alternative-arrow cycles and automorphisms in degree one; and
- relations and higher classifying-space topology in higher degrees.

The canonical functor from `G_t` to the chaotic category sends every actual
arrow to its same-target formal address.  It is a chain map, but it can erase
semantic information.  A one-object `C2` comparison groupoid is already
connected while retaining mod-two homology in every tested positive degree;
the formal one-object nerve is contractible.  Two parallel directed arrows
also produce a degree-one cycle, showing that invertibility is not required.

Eight exact categories over three coefficient fields separate empty,
disconnected, directed-contractible, parallel-arrow, chaotic, isotropy, and
idempotent behaviours.  The coefficient dependence of finite isotropy is
visible: `C2` has positive mod-two homology while its tested positive homology
vanishes in characteristics three and five.

This is finite normalized-nerve evidence, not yet a stable or Segal theorem.

> **Freeze evidence, not ontology.**
