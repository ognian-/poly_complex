# Relative-completion obstruction calculus

Status: finite common mechanism established at Work 2049.

A candidate relative horn is stored as

\[
H=(s,t,p,q,v_p,v_q,c_p,c_q;\omega),
\]

where `p,q` are occurrence-addressed paths with the same declared endpoints,
`v` is a semantic vector, `c` is descent data, and `omega` is an optional
native filler whose boundary signature is checked literally.  Its ordered
obstruction packet is

\[
R(H)=
\bigl(r_{\rm inc},r_{\rm sem},r_{\rm desc},r_{\rm real}\bigr).
\]

- `r_inc` is the literal addressed-path mismatch;
- `r_sem=v_p-v_q` retains the full semantic vector;
- `r_desc=c_p-c_q` is the transition-class discrepancy; and
- `r_real` records absence or boundary mismatch of an explicit witness.

Every native filler passes all four gates.  The converse is deliberately
split: vanishing of the first three coordinates makes a horn *admissible*,
not natively realized.  A free-completion constructor may adjoin a formal
filler to an admissible horn, but that formal cell has `free` authority and
cannot be reported as a theorem of the source laboratory.

Six exact fixtures separate the coordinates.  They include one native
filler, one failure at each of the first three gates, a horn with all three
compatibility residuals zero but no native witness, and a semantic mismatch
hidden by scalar summation.  Right address context preserves and reflects
literal mismatch; a common change of local trivialization preserves the
descent residual.  A noninjective semantic observer may erase a residual, so
observer-level equality is only a shadow.

This is the shared API for the remaining campaign.  Each native lane must
define its own semantic vector, transition class, and witness species rather
than inheriting them by analogy.

Evidence: [finite obstruction packet](evidence/Relative-completion-obstruction-calculus-v1.json).
