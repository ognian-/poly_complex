# Structured guards replace optimistic string matching

The executable guard language initially supports equality, nonzero,
upper-bound, membership, and authority constraints.  A valid context passes
all five; a hostile context independently violates all five.  Guard
conjunction is monotone: adding a condition cannot rescue a failure.

The inherited grammar contains 1,835 guard clauses drawn from 695 textual
forms.  They remain useful for search and classification, but text is not
executed optimistically.  Every natural-language or unknown guard becomes
an explicit obligation until a typed schema discharges it.

This turns finer typing into additional discovery resolution rather than
bureaucracy.  A failed composition now says whether denominator, rank,
flatness, type, or authority separated the candidate, and can propose the
corresponding adapter.  The solver itself has no theorem-promotion authority.

