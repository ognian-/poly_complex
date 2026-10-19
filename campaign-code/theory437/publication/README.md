# Theory437 publication staging

This narrow port requires the exact `theory436-search-current-v1.json` baseline:
4,341 written records, 432 checked services, and unchanged 436 native rules / 443
interfaces. It preserves the 429 historical contracts and three Theory436
contracts verbatim, including repaired421. The reviewed435 frontends remain
unchanged. The large qualification document is read for validation; a compact
root-admitted overlay is appended after the435 and436 overlays, without copying
the large document.

The builder accepts one to ten actual root-admitted records whose IDs belong to
`t437-k3-`, `t437-octic-`, or `t437-curved-`, and zero to three new checked services.
Absent record groups produce no invented work record. This publication bound does
not relax continuity's required substantive passes on all three active questions.
Atlas, written grammar, coordinates, work/evidence, source, configuration and
manual outputs remain staged under this directory until root installation.
Nothing here installs a ledger, updates current aliases, commits or pushes.

## Root integration

Copy `admission-template-v1.json` to the root directory, fill the actual selected
records/services, mathematical admission, independent and runtime reviews,
source/effort/recurring-lane evidence, and coordinates, then explicitly adjudicate
it. Unadmitted templates are rejected. Each written record retains exact receiver,
authority, guards, evidence, parents, remaining operand, next test and canonical
family; `semantic_executable` and `full_parent_closed` remain false, native ports
remain zero. Record parents are existing atlas commitment-question IDs.

The `ReviewedRecordQualificationOverlay-v1` input retains historical-record
hashes, current statement/guards/residual/next test and actual evidence. Explicit
`replaces_record_ids` must equal its intersection with all inherited qualification
IDs, including the435 and436 overlays. Do not rewrite old evidence.

For zero new services, supply an explicitly root-adjudicated selection document
with `services: []`; no new wrapper/specification dependencies are required. For
one to three services, first bind the actual source checker contracts as below,
then root-admit both the selection document and each selected service row. Add the
frozen wrapper and specification pins to `implementation_dependencies`; refresh
those pins after binding. Every written `callable_services` name must exist in the
inherited or newly admitted registry.

```sh
python3 -B campaign-code/theory437/publication/publish_admitted_v1.py \
  --admission campaign-code/theory437/root/publication-admission-v1.json --version 1
```

Root reviews the staging manifest and installs only its exact immutable outputs.
The actual public configuration must pass independent runtime checks before
current aliases are activated. Test the generated manual's real get and changed
service-input commands. Public frontends use explicit configuration arguments;
combined info/native calls use the repository Sage launcher.

## Actual checker binding, after source outputs exist

`service-bindings-template-v1.json` contains no checker claims. Populate a separate
`service-bindings-v1.json` with actual rows using the reviewed436 contract shape:
ID/name, child path and dependency paths, request/output schemas, exact required
and optional request keys, literal arguments with one `{input}` and optional
`{output}`, `output_file`, positive/changed/hostile request paths, evidence paths,
guards and authority. Source checkers must return integer-zero promotions and
`PASS` / `accepted: true` / exit0 or `REJECT` / `accepted: false` / exit2.

```sh
python3 -B campaign-code/theory437/publication/bind_services_v1.py \
  --bindings campaign-code/theory437/publication/service-bindings-v1.json
python3 -B campaign-code/theory437/publication/validate_services_v1.py
```

Binding pins child dependencies and seals the initially unbound wrapper against
the actual specification. It emits advisory contracts, not root admission.
Validation then executes original and changed valid inputs, source hostiles,
duplicate JSON and oversized input. This is author validation; independent review
and actual configured public calls remain required. No specifications, candidate
contracts or execution receipts exist until real checker inputs are supplied.
Preserve frozen evidence and version any subsequently changed child or contract.
