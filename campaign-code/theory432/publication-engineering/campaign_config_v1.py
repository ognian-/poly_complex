"""Theory432 addresses calibrated against frozen candidate packets; admission remains separate."""
CAMPAIGN=432
PREDECESSOR=431
SUCCESSOR=433
AUTHORIZED_BATCH=[428,429,430,431,432,433]
OPENING='campaign-code/theory432/opening-engineering/scope-v1.json'
PROJECTION='campaign-code/theory432/opening-engineering/projection-v1/'
PREVIOUS_SOURCE_IDENTITIES='campaign-code/theory431/publication-engineering/source-inputs-v2/source-identity-adjudication.json'
PREVIOUS_TEST_DECISIONS='campaign-code/theory431/publication-engineering/root-inputs-v2/current-test-decisions.json'
HISTORICAL_SUPPORT='campaign-code/theory427/geometry/historical-support-receiver-qualification-v1.json.gz'
CABLE_QUALIFICATION='campaign-code/theory426/integral-history/cable-qualification-v1.json'
PREVIOUS_SERVICE_QUALIFICATIONS='campaign-code/theory431/root/checked-service-receiver-qualifications-v2.json'
BASELINE_CONFIGURATION='theory431-search-current-v1.json'
EXPECTED=dict(records=37,tests=89,completed_operands=223,qualifications=1027,pending_bindings=2272,pending_parents=63,literal_variants=601,contexts=5353)
EXPECTED_NEW_SERVICES=12
FILES={
 'root':{'records':'root/proposed-records-v1.json','per_test':'root/per-test-results-v1.json','literal':'root/literal-results-v1.json','source':'root/source-consumer-results-v1.json','discovery':'root/discovery-consumer-results-v1.json','discussion':'root/discussion-consumer-results-v1.json','coverage':'root/coverage-v1.json','seal':'root/research-seal-v1.json'},
 'analytic':{'records':'analytic/proposed-records-v2.json','per_test':'analytic/per-test-results-v2.json','literal':'analytic/literal-results-v2.json.gz','source':'analytic/source-consumer-results-v2.json.gz','discovery':'analytic/discovery-consumer-results-v2.json.gz','discussion':'analytic/discussion-consumer-results-v2.json','coverage':'analytic/coverage-v2.json','seal':'analytic/seal-v1.json'},
 'geometry':{'records':'geometry/proposed-records-v1.json','per_test':'geometry/per-test-passes-v1.json.gz','literal':'geometry/literal-binding-passes-v1.json.gz','source':'geometry/source-consumer-passes-v1.json.gz','discovery':'geometry/discovery-consumer-passes-v1.json.gz','discussion':'geometry/discussion-consumer-passes-v1.json.gz','coverage':'geometry/continuity-coverage-v1.json','seal':'geometry/sealed-manifest-v1.json'},
 'integral-history':{'records':'integral-history/mathematical-family-records-v1.json','per_test':'integral-history/per-test-results-v1.json','literal':'integral-history/literal-bindings-v1.json.gz','source':'integral-history/source-consumer-passes-v1.json.gz','discovery':'integral-history/discovery-consumer-passes-v1.json.gz','discussion':'integral-history/discussion-consumer-passes-v1.json.gz','seal':'integral-history/artifact-integrity-v1.json'}}
DISCOVERIES=['root/new-discovery-questions-v1.json','analytic/new-discovery-questions-v2.json','integral-history/new-discoveries-v1.json','geometry/new-persistent-questions-v1.json','publication-engineering/runtime-pending-questions-v1.json']
SOURCES=['root/source-execution-v1.json','analytic/source-read-receipts-v2.json','integral-history/source-to-execution-v1.json','geometry/source-execution-manifest-v1.json']
SOURCE_MANIFEST_ROLES={p:p.split('/')[0]for p in SOURCES}
LANE_ADVISORIES=['analytic/advisory-v2.md','geometry/advisory-packet-v1.json','integral-history/advisory-packet-v1.json']
WORK_TITLES={'root':'Marked integral Pham cycles, literal Q8 deck actions and explicit CM15 donor graph','analytic':'DGR divisor geometry, selected Gamma scores and guarded analytic continuations','geometry':'Theta descent, explicit cycle supports and local geometric obstructions','integral-history':'Integral Gysin and Prym comparisons, all-arity operations and carried interfaces'}
WORK_GROUP_START=43199
CALIBRATION_COMPLETE=True

def require_calibrated():
 if CALIBRATION_COMPLETE is not True:
  raise ValueError('Theory432 preparation scaffold: actual opening, frozen role packets, counts and reviewed calibration are still required; no staging/publication is enabled.')
 if type(EXPECTED['records'])is not int or EXPECTED['records']<=0 or type(EXPECTED_NEW_SERVICES)is not int or EXPECTED_NEW_SERVICES<0:
  raise ValueError('Actual distinct432 record and service counts must be explicitly calibrated.')
 if type(FILES)is not dict or set(FILES)!={'root','analytic','geometry','integral-history'} or type(DISCOVERIES)is not list or len(DISCOVERIES)!=5 or type(SOURCES)is not list or not SOURCES or type(SOURCE_MANIFEST_ROLES)is not dict:
  raise ValueError('Actual frozen role, five-question-lane and source manifests must be explicitly calibrated.')
 if type(WORK_TITLES)is not dict or set(WORK_TITLES)!=set(FILES)or type(WORK_GROUP_START)is not int or type(LANE_ADVISORIES)is not list or len(LANE_ADVISORIES)!=3:
  raise ValueError('Actual work-group titles and unused work numbering must be explicitly calibrated.')
