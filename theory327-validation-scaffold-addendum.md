# Theory327 validation scaffold addendum — parent/current pin namespaces

This bounded source review supplements, and does not replace or edit, the
frozen `theory327-validation-scaffold-review.md`, SHA-256
`af0f7d5416a2419d8c5631be44f5118adb6aab1d7125c2029ce623f3ef1ae891`.
The reviewer did not execute or import the validator, rerun any suite, alter
receipts, publish, activate, or modify any other file in this role.
`automatic_promotions = 0`.

## Later concrete guard failure

Root reported that a later integration run correctly reached the mandatory
prospective source-probe receipt but rejected its named manifest digests. Those
probes were run against the frozen parent326 data before native results. The
earlier four-label correction had unconditionally interpreted their labels as
current327 paths. Thus it tried to verify an honest parent digest against the
wrong generation. The first review checked the current query receipt's named
digests; it did not establish correctness of that same binding for parent
source probes. No mathematical statement or historical receipt needed revision.

## Exact corrected binding

Reviewed final validator SHA-256:
`ada9e81c8b0631eba54530cce12293544def1a4edbd35b6fa89e33e38cd908d7`.

`check(..., named_data=None)` now chooses `CURRENT` only when no namespace was
supplied, and passes the chosen namespace recursively through dictionaries and
lists. At the evidence traversal, the sole parent-namespace selection is for
`theory327-source-probes.json`; every other packet retains `CURRENT`. Before
this selection, the validator requires that source receipt's entire
`configuration` dictionary equal the explicitly selected `baseline['data']`.
The receipt cannot select its own namespace, and no loose path suffix,
alternative generation or multiple accepted digest is admitted.

The three generation-dependent named labels resolve to the selected atlas,
grammar and coordinate paths. The fourth reviewed-library label remains the
same fixed `theory257-techniques-v2.json` file in either namespace. Unknown
labels are not skipped: they retain literal path interpretation and must pass
the file-existence and exact SHA-256 check.

I independently compared the source receipt's configuration with the frozen
baseline and rehashed the following files. These digests equal the named values
in all ten prospective source-probe `global_coverage.pins` packets:

| Parent/fixed file | SHA-256 |
| --- | --- |
| `atlas-deltas/theory326/atlas/manifest.json` | `39fc01d4d2c66169dca01be3c056b37b1f43f79852fd64d21b74ef2d8f8cb9be` |
| `atlas-deltas/theory326/grammar-manifest.json` | `de823b9d1472e8ca030ae6daf4b3d793f6c6a382b4715b2cdd486bbe841d703f` |
| `theory326-coordinate-delta.json` | `72882d02404ff1c53031d907225c121970e5d0f795f2c492b7c69f72547b52f3` |
| `theory257-techniques-v2.json` | `955f7f18c803e56712bacfcbd3cad36ddfc3e9d6584fe897d65629eb596bc9fa` |

The unchanged source-probe receipt itself has SHA-256
`6a13af67b994c39e36a0e66e18a6a5f8f517160af35e1e103ccd052ea74de081`.
The parent manifest hashes also equal the baseline's explicit pins; this is a
frozen-parent check, not a reference to whichever configuration is live now.

## Retained boundaries and verdict

The separate historical spectral-code alias guard still defaults off and is
enabled only for the explicitly named spectral-v1 evidence. The exact six
current test-source assertion remains present. A parent data namespace is not
permission to accept historical code in current test or runtime receipts.
Current CLI envelopes still require current327 configuration and data. The
single Q6-to-Q8 provenance correction, five conservative origin families across
thirty episodes, unchanged fifteen benchmark ASTs, zero source casting and zero
automatic promotions are unchanged by this pin-representation repair.

The corrected source resolves the concrete parent/current mismatch without
digest skipping, receipt rewriting or mathematical promotion. No unresolved
issue was found in this bounded namespacing review. Main's subsequent execution
and authoritative receipt remain separate from this source-review verdict.
