# Additive correction propagation for Theory395

Use `assemble_authorized_inputs_v2.py` for current admission preparation. Version1
and its successful previews remain historical engineering evidence. The v2
adapter does not replay research or infer a revision from filename ordering.

The three explicit inputs are the root's corrected selected records, the root's
current publication decisions, and the final continuity advisory packet. The
advisory packet is an exact logical-role-to-pin map. Parent-pass revisions may
differ from the packet revision: the current packetv3 names parentpassesv4.
Each role is confined to its expected filename stem, its exact bytes are
verified, and the packet's selected-record pin must match the supplied selection.
Root admission outputs remainv1 because none has yet been installed. The
`selected_records` role in the generated root version map names selectedv2.

```sh
python3 -B campaign-code/theory395/publication-engineering/assemble_authorized_inputs_v2.py all \
  --selection campaign-code/theory395/root/selected-records-input-v2.json \
  --decisions campaign-code/theory395/root/publication-decisions-v2.json \
  --continuity-inputs campaign-code/theory395/continuity-review/advisory-packet-v3.json
```

This is read-only. Root reviews the complete preview before optionally adding
`--apply --root-adjudicated`. The adapter does not publish the atlas, activate
search, run campaign closure, commit, push or complete the goal. Source guards,
whole-binding and hard-gate boundaries retain the established restrictions.
The root decision's revised effort denominator is serialized exactly; no unit
or protected-effort credit is manufactured by this adapter.

```sh
python3 -B campaign-code/theory395/publication-engineering/test_authorized_inputs_v2.py
```

The26 controls include the previous18 serializer guards and eight explicit
revision/pin controls. Actual `all` readiness is recorded separately only after
the final root and continuity inputs exist and the complete dry run passes.
