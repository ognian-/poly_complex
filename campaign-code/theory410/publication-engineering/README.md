Theory410 preparation is confined to this directory and `../publication-prep/`.
It creates no root authority, atlas entry, ledger event, current alias, commit,
push or goal mutation. The exact predecessor is commit
`e75655eaac64d1431cc09ae1f9b03b33b9396e29`.

`predecessor-input-pins-v1.json` and `verify_predecessor_v1.py` pin the actual
Theory409 selection v2, decisions v2, continuity advisory v2 and mixed runtime
role map. They preserve 241 services, 2575 reviewed records, 26 receiver
qualifications, 89 tests, 2299 pending bindings, 131 completed inputs, 562
pending facets, 63 parents and all 5353 historical contexts. Root roles are
resolved through the exact existing role map; no filename-version guessing is
allowed.

Read-only initial verification:

```sh
python3 -B campaign-code/theory410/publication-engineering/verify_predecessor_v1.py
```

The four-campaign goal covers Theory410–413. Every campaign requires its own
validation, clean observation, push and complete successor. A Theory410 closure
does not establish completion of the enclosing goal; only the separately
validated four-campaign aggregate can authorize that conclusion after413.

The commitment ledger is initially 92,733,126 bytes, leaving 7,266,874 bytes
under the strict decimal100MB bound. Opening needs no migration. Before every
append, estimate the exact serialized suffix and reject a total at or above
100,000,000 bytes. If later campaigns exhaust this space, retain this file
byte-for-byte as an immutable segment and add a new append-only segment with a
versioned reader/manifest and hostile prefix/ordering checks. Never truncate,
rewrite or silently substitute the historical ledger. Such a schema migration
requires separate review and is not performed by this preparation.

The candidate publication helpers require root-approved exact
selection, publication decisions, sealed continuity inputs, support adoption,
fresh runtime/publication reviews and actual public tests. Preparation alone
does not pre-adjudicate any mathematical output.

`implementation-manifest-v1.json` records 24 direct helpers, every exact final409
source pin, campaign-token edit and explicit migration. It also pins the prior
34-case closure-schema review; fresh410 review of actual final inputs remains
required. Nine bounded engineering tests passed:

```sh
python3 -B campaign-code/theory410/publication-engineering/test_preparation_v1.py
```

The baseline proposal is `baseline-proposal-v1.json`; root adopts only its
`baseline` field. After root freezes `root/execution-scope-v1.json`,
`root/opening-validation-v1.json` and `root/opening-qualification-v1.json`, build
the confined support proposals:

```sh
python3 -B campaign-code/theory410/publication-engineering/prepare_support_advisory_v1.py --scope campaign-code/theory410/root/execution-scope-v1.json
```

Root adopts `publication-support-proposal-v1.json` at
`campaign-code/theory410/root/publication-support-v1.json` by setting
`root_adjudicated=true`, `adjudicated_by="root"` and
`root_adoption_required=false`. The exact proposed capture stays unchanged.
The baseline, capture and opening scope must each retain
`authorized_campaigns=[410,411,412,413]`, `requested_campaign_count=4` and
`campaign_index=1`; `campaign_authorization_v1.py` rejects wrong or Boolean
indices/counts. The unopened successor records index2 without opening411.

Later root commands, after selecting and reviewing mathematical inputs:

```sh
python3 -B campaign-code/theory410/publication-engineering/assemble_authorized_inputs_v3.py --help
python3 -B campaign-code/theory410/publication-engineering/prepare_blind_namespace_v2.py
python3 -B campaign-code/theory410/publication-prep/run_publication_v4.py all
python3 -B campaign-code/theory410/publication-engineering/finish_campaign_v4.py missing
```

Pass explicit positive-version `--selection`, `--decisions` and
`--continuity-inputs` paths to the assembler. Evidence adoption resolves each
runtime/trajectory role through an exact root-selected pin; the publication
preflight now uses that selected runtime review instead of requiring v1 by
name. Default commands preview; only root invokes `--apply` after approval.
The finalizer retains the reviewed exact partition and public-check guards,
sets `last_published_campaign=410` on closure, requires clean tree and actual
remote equality, and never modifies the goal. No live publication or ledger
append has run in this preparation.
