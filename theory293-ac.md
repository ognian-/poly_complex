# Fresh paid AC policy test with representation fixed

The frozen design uses four fresh signed-orbit-disjoint unimodular
presentations and retains ten inherited unresolved presentations. Fresh
instances are not assumed trivial. Sources and policy choices were frozen
before execution; offline population construction is common to both arms
and separately disclosed, not charged as online search.

Both arms use the SAME canonical prefix DAG, fourteen ordinary moves,
state deduplication, native limits, input+4 peak window and full terminal
expansion followed by uncached native execution/replay. The only policy
change is priority: (total length,total length) versus (sum of cyclically
reduced relator lengths,total length). The latter must pay for every
word read and cyclic endpoint comparison. A lower cyclic length is an
observer, never a quotient state or a free conjugation certificate.

At budgets2048/8192/32768 the length arm solves0/1/2 fresh cases and the
cyclic arm solves0/1/1. Neither solves any of the ten inherited unresolved
cases. Each emitted certificate passes an independent word replayer.
Thus this paid escape-oriented priority has no gain and is worse on this
small panel at the largest budget. It is not made default. The result is
bounded, not an AC nonreachability statement or evidence against all
macro policies.

Costs are declared event tariffs including preparation, policy evaluation,
queue actions, word-DAG operations and certificate expansion/replay. They
are not measured primitive RAM operations or a CPU-speed claim. Heap/hash
implementation internals remain outside the tariff. Future policies should
propose actual native macro expansions and measure their preparation cost,
not treat endpoint or cyclic observers as free proof moves.
