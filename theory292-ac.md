# Theory292 — paid canonical word-DAG experiment

Reduced free-group words are represented by hash-consed prefix nodes
(previous-node,letter,length). Appending an inverse endpoint removes the
last node; otherwise a charged interner lookup returns or constructs the
unique extended word. Induction on the input letters proves exact free
reduction and uniqueness of the word ID. The fourteen ordinary AC moves
then act on pairs of IDs, with explicit paid traversal for multiplication,
inversion and conjugation. This is sharing, not a quotient of AC states.

The search retains persistent parent histories. Source encoding, target
encoding, node probes, allocations, every letter traversal, scratch-list
reversal, queue/path work, state lookup, history expansion and terminal
uncached ordinary replay are charged. A certificate is reported only after
expanding to the original receiver and completing both native replays.
An external independent verifier checks every produced certificate.

The comparison reuses the outcome-known fourteen-source Theory291 panel:
ten inherited unresolved sources and four former fresh controls. It is a
changed-representation test, not a new blind benchmark. Both arms use the
same ordinary moves, queue priority, length/depth/path-work bounds and total
budgets2048/8192/32768. The DAG also performs its cheap ID seen-test before
allocating history/queue data. Thus this is a representation-plus-scheduling
comparison, not a single-factor interning ablation. Costs are an explicit
event-weighted model, not a measured CPU speed or universal complexity claim.
Heap comparisons/sifts and Python hash internals are not individually metered:
their calls have declared event tariffs. The frozen design/receipt's phrase
"fully charged declared word-RAM" must be read under this narrower correction,
not as payment for every primitive RAM instruction. Endpoint traversals and
full certificate reconstruction are explicitly charged as described above.

Both arms solve0/1/1 cases. At the largest budget the DAG expands673 states
against647 for flat words, and records63189 interner hits, but earns no new
certificate. At smaller budgets it expands fewer states. All ten inherited
cases remain unresolved under the frozen bounds. The196 exact move checks
and uncached certificate reconstructions validate the representation, not
the Andrews–Curtis conjecture or any nonreachability statement.

The negative result narrows the frontier: a more compact word substrate
alone does not choose a more productive escape path. A next experiment
should isolate search policy from representation, with paid histories and
unchanged source replay, rather than treating intern-hit count as success.
