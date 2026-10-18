"""Disabled Theory433 calibration; actual packets and root decisions still required."""
CAMPAIGN=433
PREDECESSOR=432
SUCCESSOR=434
AUTHORIZED_BATCH=[428,429,430,431,432,433]
OPENING='campaign-code/theory433/opening-engineering/scope-v1.json'
PROJECTION='campaign-code/theory433/opening-engineering/projection-v1/'
PREVIOUS_SOURCE_IDENTITIES='campaign-code/theory432/publication-engineering/source-inputs-v2/source-identity-adjudication.json'
PREVIOUS_TEST_DECISIONS='campaign-code/theory432/publication-engineering/root-inputs-v2/current-test-decisions.json'
HISTORICAL_SUPPORT='campaign-code/theory427/geometry/historical-support-receiver-qualification-v1.json.gz'
CABLE_QUALIFICATION='campaign-code/theory426/integral-history/cable-qualification-v1.json'
PREVIOUS_SERVICE_QUALIFICATIONS='campaign-code/theory432/root/checked-service-receiver-qualifications-v1.json'
BASELINE_CONFIGURATION='theory432-search-current-v1.json'
EXPECTED=dict(records=None,tests=89,completed_operands=260,qualifications=1064,pending_bindings=2272,pending_parents=63,literal_variants=601,contexts=5353)
EXPECTED_NEW_SERVICES=None
FILES=None
DISCOVERIES=None
SOURCES=None
SOURCE_MANIFEST_ROLES=None
WORK_TITLES=None
WORK_GROUP_START=None
LANE_ADVISORIES=None
CALIBRATION_COMPLETE=False

def require_calibrated():
 if CALIBRATION_COMPLETE is not True:
  raise ValueError('Theory433 preparation scaffold: actual opening, frozen role packets, counts and reviewed calibration are still required; no staging/publication is enabled.')
 if type(EXPECTED['records'])is not int or EXPECTED['records']<=0 or type(EXPECTED_NEW_SERVICES)is not int or EXPECTED_NEW_SERVICES<0:
  raise ValueError('Actual distinct433 record and service counts must be explicitly calibrated.')
 if type(FILES)is not dict or set(FILES)!={'root','analytic','geometry','integral-history'} or type(DISCOVERIES)is not list or len(DISCOVERIES)!=5 or type(SOURCES)is not list or not SOURCES or type(SOURCE_MANIFEST_ROLES)is not dict:
  raise ValueError('Actual frozen role, five-question-lane and source manifests must be explicitly calibrated.')
 if type(WORK_TITLES)is not dict or set(WORK_TITLES)!=set(FILES)or type(WORK_GROUP_START)is not int or type(LANE_ADVISORIES)is not list or len(LANE_ADVISORIES)!=3:
  raise ValueError('Actual work groups and three exact lane advisories must be explicitly calibrated.')
