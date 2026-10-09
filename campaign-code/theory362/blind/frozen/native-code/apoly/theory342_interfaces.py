"""Actual 3D cover, intrinsic module and isometric forcing constructions."""
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory342_services import overlap, pole, uniform, DEPENDENCY_PATH, DEPENDENCY_SHA
SPECS = (
    ('three-dimensional-cover-comparison', 'NativeThreeDimensionalCoverInput', 'NativeThreeDimensionalCoverComparison', overlap),
    ('forcing-covariance', 'AbelForcingCovarianceInput', 'NativeAbelForcingCovariance', pole),
    ('principal-part-module-invariants', 'PrincipalPartInvariantInput', 'NativePrincipalPartInvariant', uniform),
)
RULES, INTERFACES, RAW_TYPES = declarations(342, SPECS)
def pins(): return extra_pins(342, DEPENDENCY_PATH, DEPENDENCY_SHA)
def engine(given, *, include_new=True): return extended_engine(342, given, pins, include_new)
