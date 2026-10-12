# Sequential opening support

`prepare_opening_v1.py` renders advisory lane assignments, a routing adjudication
and an opening request for Theory392–394. Root installs reviewed output bytes.
The existing `transition_v6.py` remains responsible for the actual predecessor
capture, activation preview and all final baseline/search/manual checks.
This helper never captures, activates, closes, promotes, commits or pushes.

The root-reviewed routing names the exact current portfolio, source followups,
coverage and role-map pins, plus every lane's test ordinals, literal source
ordinals, supplemental source IDs and `(commitment_id, facet_id)` binding pairs.
Ownership must partition each current universe exactly once. New row indices are
resolved from those identities in the captured coverage. Full tests are copied
verbatim, with all inherited references and guards. Complete captured input pins
are retained without recursively embedding the scope. Source13 is owned once;
other lanes' uses appear only as cross-lane consumers.

The unadopted `routing-candidate392-v1.json` preserves Theory391 ownership, adds
test70 and `qprocess-2609.22499v1` to analytic, and retains the additional geometry
scope verbatim. Its historical row numbers were resolved against the historical
assignments' pinned Theory390 coverage before comparison with Theory391 coverage.
It does not grant root adoption. Root must review and save an adopted routing
copy with `root_adjudicated: true` and `root_adoption_required: false`.

After the actual clean pushed predecessor has been captured by transition_v6,
install this helper under its proposed repository directory. Supply the reviewed
routing and actual opening evidence; all six paths below are root inputs:

```sh
python -B campaign-code/theory390-394/engineering/opening-support/prepare_opening_v1.py \
  --campaign 392 \
  --routing campaign-code/theory392/root/reviewed-routing-input-v1.json \
  --goal campaign-code/theory392/root/active-goal-receipt-v1.json \
  --blind-seal campaign-code/theory392/blind/manifest-v1.json \
  --blind-adjudication campaign-code/theory392/root/blind-adjudication-v1.json \
  --mathematical-scope campaign-code/theory392/root/mathematical-scope-v1.md \
  --baseline-observation campaign-code/theory392/root/baseline-observation-v1.json
```

Previews and their installation manifest appear only under
`campaign-code/theory390-394/engineering/opening-support/previews/theory392/`.
The manifest maps each preview pin to its proposed destination pin. Root reviews
and installs those exact bytes, then runs the existing activation preview:

```sh
python -B campaign-code/theory390-394/engineering/transition_v6.py preview \
  --campaign 392 --request campaign-code/theory392/root/opening-request-v1.json
```

The helper rejects a changed HEAD/current predecessor, stale complete input pins,
unreviewed routing, different goal, or mismatched baseline observation before
writing. It reuses transition_v6's captured clean/pushed state gate; it does not
rerun the predecessor verifier or reproduce activation's complete alias checks.
Existing differing preview files are rejected rather than overwritten.

The six unit-test groups cover missing ownership, duplicates within/across lanes,
stale current routing pins, changed capture counts, duplicated universes, unchanged
full tests/inputs, source13 counted once and reordered binding rows. Run:

```sh
python -B campaign-code/theory390-394/engineering/opening-support/test_prepare_opening_v1.py
```

`routing-candidate392-check-v1.json` records an in-memory render against the actual
current Theory391 portfolio. That check supplied synthetic capture counts only;
it is not a baseline capture, actual opening or root adoption. Theory393/394
routing must be prepared after their own frontiers exist, then reviewed by root.
