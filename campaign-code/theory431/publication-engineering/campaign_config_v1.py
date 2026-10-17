"""Theory431 addresses calibrated against frozen candidate packets; admission remains separate."""
CAMPAIGN=431
PREDECESSOR=430
SUCCESSOR=432
AUTHORIZED_BATCH=[428,429,430,431,432,433]
OPENING='campaign-code/theory431/opening-engineering/scope-v1.json'
PROJECTION='campaign-code/theory431/opening-engineering/projection-v1/'
PREVIOUS_SOURCE_IDENTITIES='campaign-code/theory430/publication-engineering/source-inputs-v3/source-identity-adjudication.json'
PREVIOUS_TEST_DECISIONS='campaign-code/theory430/publication-engineering/root-inputs-v4/current-test-decisions.json'
HISTORICAL_SUPPORT='campaign-code/theory427/geometry/historical-support-receiver-qualification-v1.json.gz'
CABLE_QUALIFICATION='campaign-code/theory426/integral-history/cable-qualification-v1.json'
PREVIOUS_SERVICE_QUALIFICATIONS='campaign-code/theory430/root/checked-service-receiver-qualifications-v2.json'
BASELINE_CONFIGURATION='theory430-search-current-v2.json'
EXPECTED=dict(records=39,tests=89,completed_operands=184,qualifications=988,pending_bindings=2272,pending_parents=63,literal_variants=601,contexts=5353)
EXPECTED_NEW_SERVICES=14
FILES={
 'root':{'records':'root/proposed-records-v1.json','per_test':'root/per-test-results-v1.json','literal':'root/literal-results-v1.json','source':'root/source-consumer-results-v1.json','discovery':'root/discovery-consumer-results-v1.json','discussion':'root/discussion-consumer-results-v1.json','coverage':'root/coverage-v1.json'},
 'analytic':{'records':'analytic/proposed-records-v2.json','per_test':'analytic/per-test-results-v2.json','literal':'analytic/literal-results-v2.json.gz','source':'analytic/source-consumer-results-v2.json.gz','discovery':'analytic/discovery-consumer-results-v2.json.gz','discussion':'analytic/discussion-consumer-results-v2.json','coverage':'analytic/coverage-v2.json','seal':'analytic/seal-v1.json'},
 'geometry':{'records':'geometry/proposed-records-v1.json','per_test':'geometry/per-test-passes-v1.json.gz','literal':'geometry/literal-binding-passes-v1.json.gz','source':'geometry/source-consumer-passes-v1.json.gz','discovery':'geometry/discovery-consumer-passes-v1.json.gz','discussion':'geometry/discussion-consumer-passes-v1.json.gz','coverage':'geometry/continuity-coverage-v1.json','seal':'geometry/sealed-manifest-v1.json'},
 'integral-history':{'records':'integral-history/mathematical-family-records-v1.json','per_test':'integral-history/per-test-results-v1.json','literal':'integral-history/literal-bindings-v1.json.gz','source':'integral-history/source-consumer-passes-v1.json.gz','discovery':'integral-history/discovery-consumer-passes-v1.json.gz','discussion':'integral-history/discussion-consumer-passes-v1.json.gz','seal':'integral-history/artifact-integrity-v1.json'}}
DISCOVERIES=['root/new-discovery-questions-v1.json','analytic/new-discovery-questions-v2.json','integral-history/new-discoveries-v1.json','geometry/new-persistent-questions-v1.json','publication-engineering/runtime-pending-questions-v1.json']
SOURCES=['root/source-execution-v1.json','analytic/source-read-receipts-v2.json','integral-history/source-to-execution-v1.json','geometry/source-execution-manifest-v1.json']
SOURCE_MANIFEST_ROLES={p:p.split('/')[0]for p in SOURCES}
WORK_TITLES={'root':'Explicit DGR maps, full section ring, geometric quaternion cover and integral plane pairing','analytic':'Original CM3 to Prym periods, singular entropy and finite analytic continuation','geometry':'Canonical theta descent, octic cycles and same-object local residues','integral-history':'All-arity marked comparison, Work2 transition and geometric group action'}
WORK_GROUP_START=43195
CALIBRATION_COMPLETE=True

def require_calibrated():
 if CALIBRATION_COMPLETE is not True:
  raise ValueError('Theory431 preparation scaffold: actual opening, frozen role packets, counts and reviewed calibration are still required; no staging/publication is enabled.')
 if type(EXPECTED['records'])is not int or EXPECTED['records']<=0 or type(EXPECTED_NEW_SERVICES)is not int or EXPECTED_NEW_SERVICES<0:
  raise ValueError('Actual distinct431 record and service counts must be explicitly calibrated.')
 if type(FILES)is not dict or set(FILES)!={'root','analytic','geometry','integral-history'} or type(DISCOVERIES)is not list or len(DISCOVERIES)!=5 or type(SOURCES)is not list or not SOURCES or type(SOURCE_MANIFEST_ROLES)is not dict:
  raise ValueError('Actual frozen role, five-question-lane and source manifests must be explicitly calibrated.')
 if type(WORK_TITLES)is not dict or set(WORK_TITLES)!=set(FILES)or type(WORK_GROUP_START)is not int:
  raise ValueError('Actual work-group titles and unused work numbering must be explicitly calibrated.')
