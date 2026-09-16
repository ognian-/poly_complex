# Partial trace action and HDA constructor

Claim 167.20.  The named addition subsystem carries a canonical partial
trace-monoid action and higher-dimensional automaton.  Distinct add events
are independent; equal events are not.  A (d)-cell is a pair

\[
 (S,J),\qquad S\cap J=\varnothing,quad |J|=d,
\]

where (S) is the source subset and the events in (J) may be executed in
any order.  Its lower and upper (j)-faces are

\[
 (S,J\setminus\{j\}),\qquad
 (S\cup\{j\},J\setminus\{j\}).
\]

There are

\[
 {k\choose d}2^{k-d}
\]

such cells: choose the event set and then choose any source on the remaining
coordinates.  Every permutation of (J) is a defined execution with the
same endpoint.  In particular the unique top cell has (k!) maximal
schedules.

This is a partial HDA: attempts to add an occurrence already in (S) remain
undefined.  Adding a sink would change its language and is unnecessary for
its squares and cubes.  The construction supplies a concurrency reading of
the Boolean carrier; it does not replace ETP contextual addresses or Work2
event parentage.

> **Freeze evidence, not ontology.**
