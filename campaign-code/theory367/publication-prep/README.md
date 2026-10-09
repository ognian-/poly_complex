# Advisory Theory367 publication preparation

This directory is an engineering aid for root review. It does not publish the
atlas, grammar, coordinates, work records, ledgers, defaults or search state.
The frozen mathematical review is unchanged. `automatic_promotions = 0`.

The quickest adoption input is `scientific-components-proposal-v1.json`: 32
scientific proposals with actual proof/evidence paths and pins, literal receiver
guards, authority witnesses, falsifiers, remaining debt and original parents.
Its root integration pin records the document available when this proposal was
built; root must bind the final integration separately at adoption.

`publication-inventory-v1.json` assembles those 32 proposals, all 63 original
question components, 32 written schemas, 18 guarded coordinates, 21 crosslinks
and 25 coherent recovery groups. Suggested work numbers are 41841–41865; the
next unreserved number after that proposal is 41866. No work record was written.

`question-context-proposal-v1.json` keeps the complete original question,
assignment/facet history and final owner pass through pinned JSON references.
It avoids duplicating the large context. It can be replaced by root's final
complete-context artifact while retaining all63 commitment identifiers and
their original completion tests. Local results do not close the full parents.

`mechanism-contracts-proposal-v1.json` contains the 32 written contracts.
Every contract has `semantic_executable=false` and
`native_input_inferred=false`. The matching schemas have `executor=null`.
The separately reviewed runtime ports are not inferred from these schemas.

`publication-spec-fragment-v1.json` follows the useful fields of the Theory366
publication serializer. It intentionally has `main_review=null` and null
component adjudication, so an authoritative serializer should reject it until
root reviews/adopts the entries and binds the final integration. Root must
also adapt the serializer's campaign number and preserve the full question
references in the published nodes/residuals. This helper never executes that
serializer.

`inventory-shape-receipt-v1.json` verifies counts, existing pinned paths,
coordinate shapes, crosslink endpoints and recovery-group coverage. These are
engineering checks. It runs zero native mathematical tests and promotes zero
claims. Mathematical authority belongs to the cited proofs and reviews, with
their explicit qualifications; the proposal itself remains advisory.

Rebuild only this directory with:

```sh
campaign-code/theory361/run-python.sh /home/ogi-agent/github/poly_complex/campaign-code/theory367/publication-prep/prepare_inventory_v1.py
```

The builder writes only its own directory. It keeps all original question
contexts as references and never rewrites the frozen review or external source
mirrors.
