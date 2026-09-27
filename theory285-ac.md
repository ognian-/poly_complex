# Theory285 — cyclic-overlap descent supplies a new bounded certificate

The frozen16-source panel has5 inherited successes and6 overlap successes;
all five inherited successes are retained. Paid native calls total338 versus
504. No overall speedup is claimed. Sources are fresh signed-unimodular word
pairs, not assumed trivial and not the published hard challenge instances.

## Actual mechanism and termination

For each row u, inversion and repeatedly conjugating by the inverse first
letter produce addressed signed cyclic forms. Each conjugation/inversion has
its literal move ID. Enumerate pairs of these forms and the four permitted
signed right multiplications; retain only moves whose final total relator
length strictly decreases. Choose lexicographically by final length, number
of moves, move sequence and endpoint. Repeating terminates after at most the
initial total length minus2 successful rounds, for these unimodular pairs.
Intermediate conjugations remain paid and may violate the actual cap even
when the final symbolic word is shorter. Those failures are retained.

The terminal target is then passed to the SAME inherited depth2 all-helper
compiler. Full paths concatenate the exact descent prefix with the tail.
The cyclic identity a^-1(a v)a=v a and literal signed row multiplication prove
each symbolic candidate's realization. Execution independently verifies it.
This is a terminating reduction HEURISTIC, not a complete AC decision method:
an irreducible pair may admit a non-length-decreasing successful path.

## Accounting and limits

Both arms use4096 calls/source and limits(path96,peak96,work8192), stopping
at the first successful tail. Thus this experiment does not rerun or compare
the earlier full Pareto archives. Descent acquisition is executed and replayed;
the eventual full-source certificate executes and replays its prefix again.
Dead-end acquisitions and violated-prefix replays remain in the bill.
Symbolic candidate pairs, free-reduction calls and scanned letters are also
reported, not silently described as costless computation.

One new source succeeds because overlapping cyclic row presentations expose
a useful terminal that the bounded ambient-coordinate helper did not see.
This is a new receiver mechanism and source-local certificate, not a theorem
that its ordering is optimal. All observed prefixes were reconstructed by a
separate literal implementation; the execution receipt retains every state,
move and resource vector. A skeptical independent review remains required
before main admission. No unbounded conjecture, hard-suite solve, or general
search-ranking improvement is inferred.
