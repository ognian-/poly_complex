# Theory261 object-addressed search: pre-implementation contract

Baseline: `0892c7c5d55f4c2e04677e3a7822fe7ebecee14d`. This new layer
does not alter Theory260's frozen planner, evaluation, or mathematical receivers.
This design and the initial test cases were written before the implementation.

## Scope and identity boundary

An object registry contains detached, explicitly supplied raw payloads, occurrence
IDs, exact sorts, optional names, and content digests. Two occurrences with equal
payloads remain two occurrences. Names never create payloads or certify their laws.

A goal is an output sort **and a nonempty ordered list of exact target constructor
expressions**, whose leaves name registered occurrences. For example,
`representability(coend-composition(P,Q))` is not satisfied by
`representability(P)`, even when P and the composite have the same sort or answer.
Argument order, repeated occurrences, and the actual composite are retained.
Multiple target expressions are explicit reviewed alternative derivations; no
unproved semantic equivalence between them is inferred. This is a conservative
interface/program search, not synthesis of arbitrary mathematics from prose.

Reviewed interfaces turn named, typed inputs into those goal expressions. The
question translator accepts a small anchored phrase grammar or a structured
`{interface, inputs}` request. Missing names, ambiguous aliases, incompatible
types, and unrecognized prose cause typed abstention. It does not parse numbers,
polynomials, categories, or geometric assertions out of prose.

## Execution and extensions

`ObjectRegistry`, `GoalBinding`, `Rule`, `InterfaceSpec`, and `SearchEngine` are
the public boundary. Expression helpers are `ref(id)`, `step(rule, *arguments)`,
and `slot(index)` (interface templates only). Extra raw sorts, rules, interfaces,
and source pins allow new torus-lattice and geometric-obstruction receivers.
A rule gets detached actual payloads and returns the parent adapter envelope
`{status, value, ...witnesses}`. Only a constructed value can feed another step.
Malformed inputs are rejected; checker bugs must not be reclassified as proofs.

Planning freezes the complete requested alternatives and bounded available DAGs,
registry/rule/source digests, budget residuals, and no-promotion authority. Execution
reconstructs the plan against the live detached registry and a separately supplied
expected goal. A self-consistent packet hash is not goal authorization. Each new
primitive invocation consumes one checker unit, including guard failure. Shared
identical expression prefixes are checked once; equal payloads under distinct
expressions are not merged. All receiver envelopes, guards, input hashes, failed
branches, unexecuted alternatives, and partial constructed values remain visible.
Execution stops at the first acceptable target certificate, which can include an
explicitly allowed target-local obstruction. Intermediate obstructions do not
answer downstream questions. No-path/stop conclusions are bounded by the frozen
registry, interfaces, rules, source pins, and displayed budgets.

## Frozen initial controls

1. P is representable but the requested composite P,Q is not: no answer about P.
2. Swapping P,Q changes the requested expression even if both have the same sort.
3. A supplied stale digest is rejected; registry payloads/names are detached.
4. A rehashed packet with an altered payload, plan, or wrong-object goal fails.
5. An unresolved named input and an ambiguous alias both abstain without checks.
6. A prose-supplied polynomial cannot become an input object.
7. Differentiating a registered polynomial uses jet then derivative; one checker
   unit returns only the partial jet and a bounded stop, not a derivative answer.
8. Adequate first certificate stops execution and preserves untried alternatives.
9. A rejected first route permits a second reviewed route within the same total
   checker budget; exact shared prefixes are memoized without hiding derivations.
10. Extensions cannot shadow parent rules, supply intermediate certificates as
    raw data accidentally, bypass target sorts, or mutate registered inputs.

Non-claims: no atlas-record-to-payload inference, arbitrary natural-language
mathematics, independent equivalence proofs for interface alternatives, native
geometry from a lattice payload, performance generalization, or automatic atlas
promotion. Source retrieval remains a separate parent channel.
