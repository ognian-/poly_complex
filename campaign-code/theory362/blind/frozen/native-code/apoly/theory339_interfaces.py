"""Graded cover homotopy, ordinary shear and all-order Mellin receivers."""
from autonomous_runtime import declarations,extra_pins,extended_engine
from theory339_services import overlap,pole,uniform,DEPENDENCY_PATH,DEPENDENCY_SHA
SPECS=(
 ('graded-cover-homotopy','NativeGradedCoverInput','NativeGradedCoverHomotopy',overlap),
 ('all-orders-Abel-Mellin','AbelAllOrdersMellinInput','NativeAbelAllOrdersMellin',pole),
 ('comparison-shear','OrdinaryComparisonShearInput','NativeOrdinaryComparisonShear',uniform),
)
RULES,INTERFACES,RAW_TYPES=declarations(339,SPECS)
def pins():return extra_pins(339,DEPENDENCY_PATH,DEPENDENCY_SHA)
def engine(given,*,include_new=True):return extended_engine(339,given,pins,include_new)
