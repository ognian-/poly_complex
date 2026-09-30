"""Theory332 native literal interfaces; all predecessor constructions retained."""
from autonomous_runtime import declarations,extra_pins,extended_engine
from theory332_services import overlap,pole,uniform,DEPENDENCY_PATH,DEPENDENCY_SHA
SPECS=(
 ('native-overlap-prism-descent','OverlapPrismInput','NativeOverlapPrism',overlap),
 ('native-nonexact-pole-counterterm','NonexactPoleInput','NativeNonexactPole',pole),
 ('uniform-fracture-comparison','UniformFractureInput','NativeUniformFracture',uniform),
)
RULES,INTERFACES,RAW_TYPES=declarations(332,SPECS)
def pins():return extra_pins(332,DEPENDENCY_PATH,DEPENDENCY_SHA)
def engine(given,*,include_new=True):return extended_engine(332,given,pins,include_new)
