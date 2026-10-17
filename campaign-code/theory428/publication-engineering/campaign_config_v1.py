"""Explicit campaign constants. Future campaigns supply a reviewed new configuration.

No numeric text rewriting, ontology inference, authority, or alias activation.
The reusable normalization/continuity engines consume these exact addresses.
"""
CAMPAIGN=428
PREDECESSOR=427
SUCCESSOR=429
AUTHORIZED_BATCH=[428,429,430,431,432,433]
OPENING='campaign-code/theory428/opening-engineering/scope-v1.json'
PROJECTION='campaign-code/theory428/opening-engineering/projection-v2/'
PREVIOUS_SOURCE_IDENTITIES='campaign-code/theory427/publication-engineering/source-inputs-v2/source-identity-adjudication.json'
PREVIOUS_TEST_DECISIONS='campaign-code/theory427/publication-engineering/root-inputs-v3/current-test-decisions.json'
HISTORICAL_SUPPORT='campaign-code/theory427/geometry/historical-support-receiver-qualification-v1.json.gz'
CABLE_QUALIFICATION='campaign-code/theory426/integral-history/cable-qualification-v1.json'
EXPECTED=dict(records=35,tests=89,completed_operands=75,qualifications=879,pending_bindings=2272,pending_parents=63,literal_variants=601,contexts=5353)
FILES={
 'root':{'records':'root/proposed-records-v2.json','per_test':'root/per-test-results-v1.json','literal':'root/literal-results-v1.json','source':'root/source-consumer-results-v1.json','discovery':'root/discovery-consumer-results-v1.json','discussion':'root/discussion-consumer-results-v1.json','coverage':'root/coverage-v1.json'},
 'analytic':{'records':'analytic/proposed-records-v1.json','per_test':'analytic/per-test-results-v1.json','literal':'analytic/literal-results-v1.json.gz','source':'analytic/source-consumer-results-v1.json.gz','discovery':'analytic/discovery-consumer-results-v1.json.gz','discussion':'analytic/discussion-consumer-results-v1.json','coverage':'analytic/coverage-v1.json','seal':'analytic/seal-v1.json'},
 'geometry':{'records':'geometry/proposed-records-v1.json','per_test':'geometry/per-test-passes-v1.json.gz','literal':'geometry/literal-binding-passes-v1.json.gz','source':'geometry/source-consumer-passes-v1.json.gz','discovery':'geometry/discovery-consumer-passes-v1.json.gz','discussion':'geometry/discussion-consumer-passes-v1.json.gz','coverage':'geometry/continuity-coverage-v1.json','seal':'geometry/sealed-manifest-v1.json'},
 'integral-history':{'records':'integral-history/mathematical-family-records-v1.json','per_test':'integral-history/per-test-results-v1.json','literal':'integral-history/literal-bindings-v1.json.gz','source':'integral-history/source-consumer-passes-v1.json.gz','discovery':'integral-history/discovery-consumer-passes-v1.json.gz','discussion':'integral-history/discussion-consumer-passes-v1.json.gz','seal':'integral-history/artifact-integrity-v1.json'}}
DISCOVERIES=['root/new-discovery-questions-v1.json','analytic/new-discovery-questions-v1.json','integral-history/new-discoveries-v1.json','geometry/new-persistent-questions-v1.json','runtime/pending-questions-v1.json']
SOURCES=['root/source-execution-v1.json','analytic/source-read-receipts-v1.json','integral-history/source-to-execution-v1.json','geometry/source-execution-manifest-v1.json']
