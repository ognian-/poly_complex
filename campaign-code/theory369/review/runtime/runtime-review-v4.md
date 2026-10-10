# Theory369 corrected installed runtime review

This is an advisory, bounded runtime review. Root alone changes the
authoritative implementation and adjudicates mathematics. The inspected
repository HEAD was `d84516df40dfc213ae69cc7c6d472b2882ec6d74`. The current
configuration equals `theory369-search-current-v3.json`, digest
`db5b5ba60fc3819549a923e40cc157aa789e32e4431deb80efcfe5d25c8e5992`.
The reviewed service digest is
`4ee78e28a3bf505d799e300f2342407b704a9143daddff7b0409447f8ec4f0a4`;
the current wrapper digest is
`e0d7e10eec0b95357cf673d91395f63cf9dc95e17670e5e8166bd6a577c80d41`.
The receipts pin all three configured operator files and the exact test scripts.

## Observed defect and root correction

The fresh review found that `info()` returned the owner's mutable manifest
reference directly. In the contained v3 fixture, changing the returned digest
changed owner policy and permanently rejected the otherwise unchanged owner.
[The v3 prototype](detached_return_probe_v3.py) and
[its failed receipt](detached-return-receipt-v3.json) preserve that observation
against the exact prior service hash. They are not successful validation.

Root corrected the return through a canonical JSON copy and appended v3
configuration/manual snapshots with the new operator digest. The old v1/v2
scripts, receipts and configuration pins were left intact. The corrected
`info()` manifest and ID list are detached; altering them no longer changes
the owner. Query records, nested evidence and result-order lists are also
detached in the tested fixture.

## Corrected boundary checks

[The self-contained v4 program](hostile_probe_v4.py) and
[its receipt](hostile-receipt-v4.json) pass. All mutation controls use exact
temporary copies of the three installed operator files, isolated module
instances, one synthetic admitted record, and contained evidence. No live
operator or evidence file was mutated.

Eleven controls reject permanently after restoration: each configured operator
dependency separately; query constants changed while bytecode instructions
stay equal; query defaults; record authority; proof evidence; manifest bytes;
owner configuration policy; owner pin policy; and query method replacement
before an independently retained verification boundary. The unchanged owner
passes four successive query/info pairs. This specifically confirms that the
retained immutable code-object seal avoids the earlier marshal instability.
Six invalid query/limit inputs reject without poisoning that unchanged owner.
Empty results stay bounded to the declared library/query/cap, closed owners
reject access, and both written-arm receiver-scope flags are explicitly false.

Eight copied publication-route controls cover unchanged and replaced query/info
methods for standalone `main()` and current-wrapper `main()`. Each replacement
happens after owner construction and its initial callable seals. The outer
verification prevents stdout publication, poisons the owner, and closes it in
all four replaced-method cases. The standalone route raises its declared
verification error; the wrapper returns exit code 2 with a rejection envelope.
For wrapper info, a clearly recorded fixture dispatch return avoids loading
the Source backend; reviewed-only query uses the actual bypass branch. These
tests establish the outer publication boundary, not the Source dispatch's
mathematical or indexing behavior.

The default-configuration control mutates a copied configured wrapper file
before invoking reviewed-only retrieval without `--config`. The owner rejects
the dependency mismatch before frozen dispatch. The installed active and
immutable v3 configurations match, all three configured dependency pins match,
and the historical `apoly/atlas_search.py` equals its address-qualification
restoration commit byte for byte. Nine previous review files, including the
v3 failure evidence, retain their exact hashes across the v4 run.

## Actual cheap installed routes

[The installed-route program](installed_validation_v4.py) and
[its receipt](installed-validation-receipt-v4.json) pass four subprocess checks
against the actual new entrypoint/service and default configuration. Reviewed-only
query retrieves the exact selected record from the 45-record library;
standalone info reports 45 records and no native execution. The wrapper rejects
an invalid display cap and rejects combining reviewed-only retrieval with an
implicit receiver scope. The returned query reports no Source instances,
native checker calls, inferred input or receiver-scope binding, with zero
automatic promotions. No combined Source query was replayed.

## Conclusion and retained limits

No blocking issue remains in this tested written-retrieval and publication
boundary at the pinned implementation/configuration. The service checks exact
root-admitted record bytes, their contained evidence, operator dependencies,
callable/record policy and permanent rejection before publishing results.
Written records preserve `semantic_executable=false`, zero native ports and
unclosed broader parents; this review adds no mathematical authority.

The frozen Source operator retains responsibility for Source owners, data
pairing and separately authorized native inputs. Its heavyweight Source owner
and mathematical checkers were deliberately not rerun. Operator file pins are
observed at public verification boundaries: a transient change fully restored
between checks is not an observed event. The admitted configuration and root
records remain explicit trust inputs. No arbitrary-process sandbox or
whole-interpreter integrity claim follows.

Appending a reviewed library requires new root admission, manifest and
configuration pins; these receipts do not validate future records automatically.
All tests report `Source_instances=0`, `native_checker_calls=0`,
`live_mutations=0`, and `automatic_promotions=0`. The reviewer wrote only new
artifacts in this runtime review directory and made no authoritative code edits
or commits.
