# Relative and strong shrinking

Status: definition-level extension of the Bing interface. Date: 2026-09-07.

Ordinary shrinking controls two things simultaneously: images of all
decomposition elements become small, and the ambient homeomorphism moves each
point only within a prescribed saturated cover.  Two further controls answer
different questions.

For a declared closed or protected set (A\subset X), **relative shrinking**
adds

\[
 h|_A=\operatorname{id}_A.                                 \tag{RSS.1}
\]

For every open set (W) containing all nondegenerate decomposition elements,
**strong shrinking** asks that the shrink be chosen with

\[
 \operatorname{supp}(h)\subset W.                          \tag{RSS.2}
\]

The latter is the standard strong-support formulation used in decomposition
theory.  The former is the campaign's explicit relative refinement.  They are
not synonyms: (RSS.1) protects an interface, while (RSS.2) localizes all
motion.  If (A\cap W=\varnothing), a (W)-supported shrink automatically
fixes (A); without that separation, no implication is inserted.

The typed packet is therefore

\[
 (\mathcal U,\mathcal V,A,W,h;
   \operatorname{Small},\operatorname{QuotientClose},
   \operatorname{Fix}_A,\operatorname{Supp}_W).             \tag{RSS.3}
\]

An executable six-row table proves that small-image control and quotient
control are jointly necessary for even the ordinary predicate and that the
relative and support fields are independent.  This prevents a later local
construction from being advertised as strong merely because it fixes one
boundary, or as relative merely because its support happens to be small.

For the unified theory, (RSS.1) is the natural condition for attachment-aware
folds and (RSS.2) is the natural condition for composing independent local
shrinks.  Their conjunction will be the compositional currency of the next
phase.

> **Freeze evidence, not ontology.**
