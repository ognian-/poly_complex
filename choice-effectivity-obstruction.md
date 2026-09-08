# Choice effectivity is controlled by fixed points

Status: general torsor lemma with explicit analytic and finite-hyperfield
instances at Work 2062.

The common obstruction is now sharp.  A section choosing one representative
from a quotient point, equivariantly under its kernel `K`, would have to
select a `K`-fixed object.  A nontrivial free `K`-torsor has no such object.

For logarithm sheets, the kernel is `Z` and one turn translates every sheet;
there is no fixed branch.  The nested EML macro makes the obstruction even
visible after evaluation: its monodromy is neither zero nor a constant outer
logarithm deck shift, and its gradient monodromy is nonzero.  For the 24
regular `F7/{+/-1}` hyperaddition fibres, the free `C2` action likewise rules
out a canonical equivariant representative.  The zero fibre is the revealing
exception: its unique pair is fixed and its representative does descend.

Both systems remain fully effective as action groupoids (and the hyperfield
as an orbit relation).  The obstruction applies only to the stronger demand
for a single scalar branch or canonical representative.  This distinguishes
failed scalar descent from failed semantics.

Evidence: [effectivity certificate](evidence/choice-effectivity-obstruction-v1.json).
