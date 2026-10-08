"""Actual supplied native constructors; no atlas-record automatic casts."""
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory343_services import overlap, uniform, pole, cross, DEPENDENCY_PATH, DEPENDENCY_SHA
SPECS = (
    ('four-dimensional-cover-comparison', 'NativeFourDimensionalCoverInput', 'NativeFourDimensionalCoverComparison', overlap),
    ('principal-part-module-transport', 'PrincipalPartTransportInput', 'NativePrincipalPartTransport', uniform),
    ('joint-Schur-Mellin-wall', 'JointSchurWallInput', 'NativeJointSchurWall', pole),
    ('cross-lineage-exact-probe', 'CrossLineageProbeInput', 'NativeCrossLineageProbe', cross),
)
RULES, INTERFACES, RAW_TYPES = declarations(343, SPECS)
def pins(): return extra_pins(343, DEPENDENCY_PATH, DEPENDENCY_SHA)
def engine(given, *, include_new=True): return extended_engine(343, given, pins, include_new)
