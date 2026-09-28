# Theory314 — execution time versus question origin

Every one of the26 native execution episodes was produced AFTER the manual
mathematical constructions. None is a pre-proof execution or a learned
temporal holdout. The stored `post_proof` Boolean in the inherited trajectory
schema tracks whether the QUESTION has a prospective pin, not when execution
occurred. Consequently `t314-positive-8` has `post_proof=false`, although its
execution is post-proof: its semantic question predates the proof, while its
required display-label repair postdates the proof and predates the service.

The episode already retains that chronology explicitly. This note clarifies
the legacy Boolean without rewriting frozen trajectories. Future schemas
should separate `question_origin_time` and `execution_time`. No episode,
origin count, authority, benchmark state or training-readiness decision
changes. All rules were manually supplied and automatic_promotions=0.
