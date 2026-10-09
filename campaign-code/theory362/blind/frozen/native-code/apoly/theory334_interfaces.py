"""Theory334 native geometric arithmetic, compact escape and metric admission."""
from autonomous_runtime import declarations,extra_pins,extended_engine
from theory334_services import overlap,pole,uniform,DEPENDENCY_PATH,DEPENDENCY_SHA
SPECS=(
 ('geometric-torus-cup','GeometricTorusCupInput','NativeGeometricTorusCup',overlap),
 ('polar-sobolev-admission','PolarSobolevInput','NativePolarSobolev',pole),
 ('compact-product-support-escape','CompactProductEscapeInput','NativeCompactProductNonimage',uniform),
)
RULES,INTERFACES,RAW_TYPES=declarations(334,SPECS)
def pins():return extra_pins(334,DEPENDENCY_PATH,DEPENDENCY_SHA)
def engine(given,*,include_new=True):return extended_engine(334,given,pins,include_new)
