# Theory374 inventory engineering advisory

This is a math-free, pre-execution inventory draft. Its frozen opening input is
the complete `planning/after-theory373/scope-v1.json`: 90,199,575 bytes, SHA256
`d1e3d3e5ec7fa1b4c56e86047fd6264d1ead7cdd56b7c7feb44020abad15076d`.
The input spec deliberately omits `execution_scope`; the generated bundle sets
it to null. This draft does not open a campaign, set its baseline, execute a
question, consume the corpus, or promote research authority.

The builder and recursive reader are byte-identical copies of the verified
Theory373 scripts. Generated artifacts preserve full data through byte-pinned
documents and canonical RFC6901 content references, without copying the
90 MB scope into every assignment. The adapter pins the actual generated
bundle directly; it does not discover a latest or current bundle.

The inventory carries 63 original parents, 464 operative facets, 1,838
operative bindings, 4,771 full context occurrences, and 46 original literal
source actions. Its 1,848 historical bindings include ten completed local
inputs. Those ten remain available and receive no operative assignment.
Primary ownership partitions all 63 parents, 1,838 operative bindings, and
46 source actions exactly once. The 527 prospective requests are addresses;
no request has been executed.

| Lane | Parents | Operative bindings | Facets | Operative contexts | Completed inputs | Literal actions |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| analytic | 17 | 645 | 205 | 1,599 | 3 | 12 |
| geometry | 16 | 517 | 172 | 1,340 | 7 | 12 |
| integral-history | 30 | 676 | 233 | 1,822 | 0 | 22 |

Facet counts overlap between lanes. All-history context counts include ten
completed-input contexts in addition to the 4,761 operative contexts.

Run the default reader for compact counts:

```sh
python campaign-code/theory374/continuity-prep/read_inventory_v1.py
python campaign-code/theory374/continuity-prep/read_inventory_v1.py analytic
```

The adapter can also be loaded by path without changing Python's module path:

```python
import runpy
api = runpy.run_path("campaign-code/theory374/continuity-prep/read_inventory_v1.py")
counts = api["counts"]("analytic")
actions = api["source_action_payload"]("analytic")
```

`source_action_payload(lane)` returns only that lane's original literal
actions and full action references, with zero-based global `inventory_ordinal`
values. `SOURCE_ACTION_LANE_ORDINALS` records the exact frozen partition.
It does not read any physical source. `parent_payload(commitment_id)` returns
the literal question, completion test, and next action, plus a full-record
reference. `parent_payload(..., full_record=True)` explicitly materializes
the complete original parent record.

`binding_payload(commitment_id, facet_id)` returns the original operative row,
first registered context, latest current context, all pinned context references,
and the full original-row reconstruction chain. Original literal guards are
in `original_operative_row["guards"]`. Historical contexts retain their
original, heterogeneous guard field names; their full context records preserve
every guard field. Current context guard fields are available directly in
`current_context`. Never substitute current interpretations for original
registered guards. `all_contexts=True` explicitly materializes every context
for that binding.

`compact_lane_payload(lane)` exposes those compact parent/binding payloads and
the lane's literal actions. It does not embed full parent scopes or repeat all
historical context payloads. The compatibility `lane_payload(lane)` calls the
unchanged reviewed reader and explicitly returns the larger complete payload.
Every public adapter operation verifies all loaded document bytes before
returning. An `Adapter` instance supports multiple local reads with one cache;
call its `verify()` after the operation.

The structural receipt verifies every parent field, every recursive
question/test/action reference, every complete context reference, every
literal source action, and an independent reconstruction of every original
operative row. Namespace chain lengths are one hop for 104 rows, two for 135,
and three for 1,609. Input byte pins include all documents actually loaded by
the checks, source/destination scripts, and the input spec. Read-only API
checks additionally verify path imports, lane counts, literal source-action
ordinals, and compact payload shape.

An execution opening is a distinct root decision. Supplying a later execution
scope changes the frozen documents and therefore requires a new input spec,
output directory, bundle pin, and adapter version; the existing draft artifacts
must not be rewritten. This engineering receipt confers no mathematical
authority. `automatic_promotions = 0` remains invariant.
