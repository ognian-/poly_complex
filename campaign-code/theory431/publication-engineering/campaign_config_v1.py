"""Preparation-only431 addresses. Actual research outputs are deliberately unset."""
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
EXPECTED=dict(records=None,tests=89,completed_operands=184,qualifications=988,pending_bindings=2272,pending_parents=63,literal_variants=601,contexts=5353)
EXPECTED_NEW_SERVICES=None
FILES=None
DISCOVERIES=None
SOURCES=None
SOURCE_MANIFEST_ROLES=None
WORK_TITLES=None
WORK_GROUP_START=None
CALIBRATION_COMPLETE=False

def require_calibrated():
 if CALIBRATION_COMPLETE is not True:
  raise ValueError('Theory431 preparation scaffold: actual opening, frozen role packets, counts and reviewed calibration are still required; no staging/publication is enabled.')
 if type(EXPECTED['records'])is not int or EXPECTED['records']<=0 or type(EXPECTED_NEW_SERVICES)is not int or EXPECTED_NEW_SERVICES<0:
  raise ValueError('Actual distinct431 record and service counts must be explicitly calibrated.')
 if type(FILES)is not dict or set(FILES)!={'root','analytic','geometry','integral-history'} or type(DISCOVERIES)is not list or len(DISCOVERIES)!=5 or type(SOURCES)is not list or not SOURCES or type(SOURCE_MANIFEST_ROLES)is not dict:
  raise ValueError('Actual frozen role, five-question-lane and source manifests must be explicitly calibrated.')
 if type(WORK_TITLES)is not dict or set(WORK_TITLES)!=set(FILES)or type(WORK_GROUP_START)is not int:
  raise ValueError('Actual work-group titles and unused work numbering must be explicitly calibrated.')
