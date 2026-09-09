# Strategy period as a Witt--Hensel precision address

Status: guarded adapter at Work 2384. Date: 2026-09-09.

An integral period `kQ` first appears modulo `2^n` at
`n=1+v_2(k)`.  A Hensel lift also adds one addressed correction bit at each
precision rank.  Thus the period can request the first coefficient rank at
which a receiver must inspect a lift.

Five exact unit-derivative towers for `x^2+x+c`, with
`c=2,4,6,8,10`, show the boundary of the analogy: their correction words all
differ, even when the same strategy period selects the same rank.  Rank is a
common address; obstruction value and Hensel correction remain independently
computed data.

Evidence: [certificate](evidence/Strategy-Witt-Hensel-receiver-v1.json).
