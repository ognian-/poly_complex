# Theory437 current publication and checker-binding instructions

This version records the actual frozen binding procedure. Keep `README.md` and
the historical v1 binding/validation programs as earlier evidence. Current source
bindings are `service-bindings-v1.json`, the sealed
`services/specifications-v1.json`, and `candidate-services-v1.json`.

The binding and author-validation commands are:

```sh
python3 -B campaign-code/theory437/publication/bind_services_v2.py \
  --bindings campaign-code/theory437/publication/service-bindings-v1.json
python3 -B campaign-code/theory437/publication/validate_services_v2.py
```

The bindings are already frozen. Repeating these commands accepts byte-identical
artifacts; a changed child, specification, contract, or validation result requires
versioned evidence. The commands create advisory contracts and author execution
receipts. They do not admit mathematics, install outputs, or activate aliases.

The child response contracts are deliberately different. K3 and curved children
return `accepted: true`, `status: PASS`, exit 0, or `accepted: false`,
`status: REJECT`, exit 2. The octic child returns `accepted: true` with **no
status field**, exit 0; rejection uses `accepted: false`, `status: rejected`,
exit 2. The v2 binder freezes these exact alternatives. The wrapper checks the
child schema, exact accepted boolean, status presence/value, exit code, and
integer-zero `automatic_promotions`. Its public envelope uses `checked` or
`guard-rejected` and retains the child payload verbatim. It does not rewrite an
unknown child status into success.

The public wrapper rejects duplicate JSON keys recursively, explicit nonfinite
JSON constants, unknown request fields, and wrong schemas; child checkers enforce
their exact scalar and receiver guards. The request limit is 64 KiB, with any
stricter child limit retained. Output is bounded by 8 MB. Child dependencies are
verified before and after execution. The curved binding includes both the
imported marking checker and the Theory418 seed's nested exact-parameter data,
using canonical repository-relative pins even though the frozen seed retains a
historical absolute reference.

Root publication still uses the prepared staging builder:

```sh
python3 -B campaign-code/theory437/publication/publish_admitted_v1.py \
  --admission campaign-code/theory437/root/publication-admission-v1.json --version 1
```

This command requires a completed, explicitly root-adjudicated admission with
actual selected records/services, evidence, independent reviews, runtime review,
source and effort records, qualifications, and coordinates. Selected services
require explicit admission at both document and row level. The implementation
dependencies must contain the final wrapper and specification pins. The supplied
unadmitted template is rejected.

Root preparation and staging documents are **trusted, pinned JSON inputs**.
These builders use ordinary JSON decoding and do not provide the public wrapper's
hostile-input parsing guarantee. Root must supply unambiguous JSON with the
required integer-zero authority fields. Content pins and explicit root admission
are the staging authority boundary; a review receipt is not itself admission.

The exact baseline is `theory436-search-current-v1.json`: 4,341 written records
and 432 checked services. All inherited service contracts, including the repaired
Theory421 service inherited through the Theory435 v2 configuration, remain
verbatim. The unchanged config-driven Theory435 frontends are reused, and native
routing retains 436 rules and 443 interfaces. New records, compact qualification
overlays, atlas/grammar/coordinate deltas, and checked contracts are appended.

The builder writes immutable staging outputs beneath `outputs-vN` and a staging
manifest. It does not install ledger files or change current aliases. Root must
inspect the final staged configuration and exact outputs, then obtain independent
configured public-route checks, including actual generated manual commands and
changed service inputs, before alias activation. A failed staging run may leave
partial staging files; only a completed, checked staging manifest authorizes
root's subsequent installation procedure. Campaign closure is separate.

See `service-binding-notes-v2.md` for the author-binding receipt and
`../review-runtime/` for the independent bounded prepublication review. Final
configured route review is a separate follow-up after root supplies staging.
