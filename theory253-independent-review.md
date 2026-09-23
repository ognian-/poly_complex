# Theory 253 independent skeptical review

Status: advisory review, `automatic_promotions=0`. I inspected the Theory 253
plan, formal and exact receivers, source-pinned pilots and handoff, global
index/preprobe, manual Mellin probe, search follow-up, policy packet, and both
halo packets against the Theory 252 baseline. This is not an atlas or grammar
promotion. The review was conducted while the integrator was making concurrent
follow-up edits; findings explicitly marked **corrected during review** must
still be included in final validation and provenance regeneration.

## Verdict and authority boundary

The main bounded mathematical conclusions withstand this review. The Lean
module proves one-grade gain for the concrete rational-jet frozen-derivative
return on a chosen simple-root branch, finite roots, compatibility for one
fixed formal polynomial, and branch-local uniqueness in `Q[[t]]`. It does not
establish analytic convergence or a general Hensel theorem. The coupled
two-term transfer has the stated Schur complement: direct multiplication gives
`det(U)=1+t-t^3` and `B adj(U) C=t^2+t^4-t^5`; its chain identities are valid
by the displayed block maps. Its square-zero claim is correctly limited to
the two-term typing. The ETP grade is explicitly post-enumeration and is not
misrepresented as ambient polynomial gain. The finite Mellin example has
moments `3,7,17,43`, and for its strictly positive total mass the Gamma poles
at nonpositive integers are simple; repeated eigenvalue occurrence is not
pole order. The source papers' local TeX anchors match the guarded readings,
and neither pilot transports a source theorem to ETP or a BV claim.

Validation I ran: `./lean-env.sh build EnvLean.FilteredSPC253` succeeded;
the HPL/ETP (8), corpus-pilot (2), source-handoff (1), Mellin (3 after the
edge-case fix), global-index (5 after the circular-input fix), and
search-follow-up (6) targeted tests all passed. The policy audit's nine
checks also passed. These tests do not by themselves certify the
additional claims identified below. The independently checked [NIST Gamma
law](https://dlmf.nist.gov/5.2) supports the analytic residue formula used
in the named finite Mellin example; the Python code checks coefficients,
not contour deformation.

## Final findings and corrections

No material mathematical or authority blocker remains in the inspected
receivers and packets, subject to publication regenerating all content hashes
after the concurrent edits. The following corrections are retained as a
replayable skeptical audit, not as unresolved objections.

1. **Corrected during review: policy export baseline pins.** A four-family
   [`theory253-trajectories.jsonl`](theory253-trajectories.jsonl) export now
   includes the manual Q253-B construction with search attribution correctly
   denied. [`theory253_policy_postfeedback.py`](apoly/theory253_policy_postfeedback.py)
   initially checked only mutual agreement among baseline fields, so four
   consistently wrong digests could pass. It now compares every row's
   commit, atlas and grammar digest with the prospective freeze and its
   benchmark digest with the pinned v30 manifest. Its post-feedback audit
   passes. The policy packet explicitly labels the rows compact family
   summaries, not training-ready step trajectories; no model gain or new
   holdout result is inferred.

2. **Corrected during review: higher-cell recall wording.** In
   [`addressed_fibre`](apoly/theory253_hpl_etp.py), both traversal orders read
   the same archived `higher_cells[0]`, assert its archived `boundary_closed`
   flag, and return that payload. The code independently verifies the local
   whiskered polynomial-difference identity and the two route sets, which is
   valuable. But `1/1 higher comparison recall` does not independently
   rebuild the full higher-cell payload; it is archive matching plus an exact
   local boundary identity. Both the filtered synthesis and HPL/ETP advisory
   now say this explicitly. The full cell would still require an independent
   constructor if a future claim needs it.

3. **Corrected during review: preprobe freeze and cap accounting.** The first
   follow-up checked the freeze, runner hash, and indexed-library pins, but
   did not compare the complete preprobe bytes with a known digest; its
   `negative_preprobe_preserved` output was a constant `True`. It now checks
   the frozen preprobe SHA-256 before use. The preprobe initially pinned only
   `theory253_search.py`, not its imported global-index implementation. The
   follow-up now records the original Git blob and SHA-256 of the index and
   explicitly identifies the later circular-input fix. I independently
   reran the four frozen questions in memory under the fixed index: each
   still has one generic card and zero typed two-hop paths. This is a
   changed-dependency regression, not a rewritten preprobe. The first
   `elaborate_goals` cap counter counted capped contracts rather than lost
   bindings; it now computes the unexamined binding count.

4. **Corrected during review: policy disposition and five input/authority
   issues.** The post-feedback policy packet now explicitly says the four
   rows are compact family summaries, not training-ready step trajectories;
   it keeps the model and readiness gate unchanged and limits the `0/4`
   coverage result to the frozen initial questions. The original
   Mellin API returned pole order one for an
   empty or all-zero positive measure, even though its Mellin transform is
   zero. The integrator changed this to zero order for zero moments and added
   a hostile test. The original two-hop index initialized the first step's
   known inputs with its own future intermediate: for
   `BoundaryInclusion -> ResponseMinor`, path `P52,P55` hid the required
   initial `Response` input to `P52`. The integrator changed input accounting
   to add an output only after its production and added that exact regression.
   The first search-follow-up version registered Theory 218 calibration after
   checking only packet IDs, while its exact reconstruction helper was unused
   in the real run. The integrator has since pinned the source JSON and
   constructor digests, checked the source seal, and invoked that helper
   before registration. The first Q253-B event also created a Fox-sum sort
   from only folded atoms and coefficient checks; it now instantiates the
   pinned Theory 218 finite-sector constructor, checks its coefficients and
   branch/macrocell fields, and labels the inherited sector identity as
   source-scoped. This supports an exact *named finite symbolic* sector
   candidate, not contour deformation or a general Fox-H theorem. The event
   and bound guard certificates now also carry both Theory 218 source and
   constructor digests. The follow-up prose has refreshed its Mellin-checker
   SHA-256 after the edge-case edit. The first
   source-pilot version hardcoded the proper radical truncation and `E1=E2`
   ranks. The integrator now computes radical/truncation dimensions for each
   displayed `F2` arrow pair and exact rational ranks for the bicomplex's
   first two pages. These are still named finite examples, not proofs of the
   source papers or an ETP/BV transport.

## Boundaries that should remain unchanged

No standing benchmark hard obligation is discharged: the conditioned
`15 -> 15` count is consistent with the receiver types. The HPL chain
client, ETP path-search overlay, source-scoped page-two example, and Mellin
coefficient probe are not native outputs for Hodge, Kähler, Discrete-Lie, or
condensed-perfectoid clients. No-path statements are bounded by the frozen
visible slice, two-hop/alias/card caps, and zero-checker preprobe; the new
manual Q253-B construction receives first-origin credit, not search. The
strongest next mathematical frontier remains a native pre-enumeration ETP
history return with positive difference gain and higher-cell retention, or
a longer-chain transfer where `D²=0` is genuinely nontrivial.
