# The grammar has a computed incidence geometry

Status: exhaustive over all 559 ground productions. Date: 2026-09-07.

Join a production (P) to an input slot (i) of (Q) whenever

\[
 \operatorname{out}(P)=\operatorname{in}_i(Q).             \tag{RIC.1}
\]

This produces 617 slot-level incidences among 559 rule vertices, representing
612 ordered rule pairs.  Five are typed feedback incidences.  No text
similarity is used.

The underlying undirected graph has 128 components: one component contains
251 rules, 90 productions are isolated at this resolution, and the remaining
components are smaller islands.  Directed strongly connected analysis finds
one nontrivial 20-rule component; all other SCCs are singletons.  These facts
give reflection an actual geometry rather than a flat rule list.

The meta-relative ranks are

\[
 \begin{array}{c|l}
 0&\text{declared semantic sorts},\\
 1&\text{production spans},\\
 2&\text{output-to-input-slot incidences},\\
 3&\text{overlaps, parallel derivations, and fillers}.
 \end{array}                                                \tag{RIC.2}
\]

This is an object-per-dimension realization over the *theory's own rule
system*.  Rank is relative: a production that acted on a mathematical object
at one level becomes a cell in the reflective complex at the next.

The large component is a plausible discovery substrate; the isolated rules
are equally valuable as low-connectedness targets.  Incidence means only
that types compose.  It does not prove that the composite is meaningful,
that guards are jointly satisfiable, or that two paths agree.  Those become
overlap and checker obligations.

The complete incidence list and all components are executable artifacts.
Eleven counts and type checks pass.

> **Freeze evidence, not ontology.**
