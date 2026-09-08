# Answer-blind Natural Correspondence search

Status: heuristic pass complete at Work 2112; no mathematical promotion is
made here.

The search joined the sixteen frozen queries to twenty proof-backed
capability packets from Works 2095--2110 and to nearby productions in the
961-rule persistent grammar.  It explored every admissible one- and two-packet
addressed-incidence route and retained the entire route bundle, rather than
only its cheapest member.

Scoring rewards coverage of the source and receiver interface.  It penalizes
unmet receiver phrases, collision with a forbidden shortcut, known carrier
losses, and gratuitous route length.  This is intentionally a visibility
metric: an attractive route can expose the exact missing datum just as well
as it can expose a theorem.

The search read neither a disposition table nor an independent
reconstruction.  Its ranking is therefore useful for ordering work, but has
zero promotion authority.  Work 2113 will rebuild every best proposal from
native definitions and will preserve failed routes as negative incidence.

Evidence: [complete route bundle](evidence/Natural-correspondence-answer-blind-search-v1.json).
