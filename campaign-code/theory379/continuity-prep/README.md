# Theory379 advisory continuity inventory

This directory is mechanical preparation only. No new research pass, campaign
opening, source consumption, claim promotion, ledger write or atlas change is
asserted. Root adoption remains required.

`opening-scope-draft-v1.json` is the single complete opening draft. Its 63
question records are literally equal to
`planning/after-theory378/scope-v2.json`; historical operational metadata is
retained separately. The draft sets no paper allocation beyond the required
minimum: root must predeclare the current campaign's actual work units.

Load the reader without copying large scope files:

```python
import runpy
api = runpy.run_path('campaign-code/theory379/continuity-prep/read_inventory_v1.py')
a = api['Adapter']()
print(a.counts())
print(a.counts('integral-history'))
row = a.binding_payload(commitment_id, facet_id)
parent = a.parent_payload(commitment_id)
lane = a.compact_lane_payload('geometry')
full_lane = a.full_lane_payload('analytic')  # Opt-in full questions and contexts.
a.verify()                                 # Final document byte verification.
```

The three primary lane names are `integral-history`, `analytic`, and `geometry`.
Ownership is unchanged from Theory378: 753/953/592 operative bindings,
30/17/16 primary parents, and 22/12/12 source actions respectively. Facet counts
260/258/200 overlap across lanes; this overlap is not independent evidence.

Every binding payload keeps its original registered receiver, every historical
context reference, the latest context, and its original guard reconstruction
chain. The `latest_theory378_receiver` field additionally supplies the exact
latest root coverage row, its primary binding and facet payloads, all applicable
precise residual decisions, and completed partial clauses as inputs. This
separation preserves old evidence while putting the current remaining operand
in front of the next researcher. All 2,298 operative bindings receive coverage;
138 bindings additionally carry exact Theory378 residual overlays.

Other APIs:

- `assignment(lane)` returns stable inventory indices and exact pinned refs.
- `completed_local_input_payload(lane=None, all_contexts=False)` returns all
  86 completed whole-binding inputs, or the lane's 19/17/50 inputs. No replay is
  required solely because a new campaign begins.
- `completed_scoped_clause_payload(lane=None)` returns all 30 newly completed
  Theory378 clauses, or the lane's 12/9/9 clauses. Clauses are assigned once by
  mathematical family for bookkeeping; applicable bindings in every lane also
  retain them. These do not close their broader bindings or parents.
- `parent_payload(cid, full_record=True)`, `parent_field_payload(cid,key)`,
  `context_payload(index)` and `guard_alias_payload(cid,fid)` resolve literal
  full historical material without heuristic projection.
- `source_action_payload(lane)` preserves all 46 literal actions exactly once.
- `successor_front_payload()` returns pinned literal latest handoff fields.

Generated JSON indices use repository-relative file byte/digest pins and
RFC6901 pointers with canonical-content byte/digest pins. Inherited compact
records are followed using each inventory's own document namespace. The full
history is recoverable without duplicating the complete scope per lane.

Run `python campaign-code/theory379/continuity-prep/check_inventory_v1.py` for
the mechanical conservation check. It resolves all 2,384 historical bindings
and 5,307 context occurrences, validates the official scope, checks every
latest operative coverage row, partitions all source actions and completed
inputs, and verifies the 30 clauses against the published Theory378 catalog.
The receipt is `structural-checks-v1.json`; it confers no research authority.
