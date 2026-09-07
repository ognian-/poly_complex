# Generated overlaps in the global rule complex

Status: exhaustive ground-grammar overlap enumeration. Date: 2026-09-07.

Two productions form a convergence shell when they produce the same declared
sort.  Nineteen sorts have multiple producers, giving 42 unordered rule
pairs.  Instantiating those alternatives at every compatible consumer slot
produces 122 critical overlaps involving 37 distinct competing pairs.

The 42 shells split into:

| kind | count | meaning |
|---|---:|---|
| parallel interface | 2 | identical input tuple and output sort |
| shared receipt | 2 | different interfaces cite one evidence artifact |
| output only | 38 | only the output type currently coincides |

Even the first two classes do not receive automatic fillers.  Identical
interfaces do not prove identical maps, and a shared source receipt may prove
two different consequences.  Every shell therefore begins as

\[
 P\Rightarrow Z\Leftarrow Q
 \quad+\quad(\Gamma_P\cup\Gamma_Q,
              \text{native equality obligation}).         \tag{ROC.1}
\]

A consumer-slot occurrence adds the context in which the alternatives
compete.  Joint guard satisfiability and semantic equality must then be
checked in that context.  This is the rule-level analogue of retaining two
factorizations over the same shadow.

The enumeration is produced directly from the 607-rule normalization; no
overlap is hand-listed.  It turns isolated proof choices into visible
higher-cell boundaries while preserving both derivations.  Ten exhaustive
checks freeze the counts and ensure that overlap discovery grants zero
theorem authority.

> **Freeze evidence, not ontology.**
