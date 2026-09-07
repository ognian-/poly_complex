# Relational ETP hyperoperation theorem

Status: promoted finite/general compositional theorem at Work 1781.

An ETP operation need not be a function `A x A -> A`.  A total relation

\[
 R\subseteq A\times A\times A
\]

evaluates a binary tree by relational composition.  Substitution remains
well typed, and an equational law means equality of the resulting endpoint
relations.

For `F_7/{+-1}`, the representative span is

\[
 H\times H\ \longleftarrow\ F_7\times F_7\
 \longrightarrow\ H,
 \qquad (a,b)\longmapsto q(a+b).                          \tag{RE.1}
\]

Its two projections recover every hyperaddition output and every source
witness.  All 64 triples satisfy relational associativity:

\[
 (a\boxplus b)\boxplus c=a\boxplus(b\boxplus c)           \tag{RE.2}
\]

as output sets.  In contrast, choosing the least indexed output at each node
fails associativity on exactly ten triples.  Hence turning a hyperoperation
into an arbitrary deterministic magma can destroy its equations.

The relative grade is consequently not fixed by binary arity:

\[
 (r_{\rm syntax},r_{\rm relation},r_{\rm witness},r_{\rm proof})
 =(2,1,2,2).
\]

This is the first ETP realization in the project whose primitive operation is
genuinely multivalued.  It strengthens ETP from one-operation magmas to
one-relation hyperoperations without claiming that every relation satisfies
hyperfield axioms.

