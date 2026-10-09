"""Theory333 native literal interfaces; inherited routes remain available."""
from autonomous_runtime import declarations,extra_pins,extended_engine
from theory333_services import overlap,pole,uniform,DEPENDENCY_PATH,DEPENDENCY_SHA
SPECS=(
 ('facewise-union-prism-descent','FacewiseUnionInput','NativeFacewiseDescent',overlap),
 ('signed-polar-current-cone','PolarCurrentConeInput','NativePolarCurrentCone',pole),
 ('uniform-weak-kernel-splitting','UniformWeakKernelInput','NativeUniformWeakKernel',uniform),
)
RULES,INTERFACES,RAW_TYPES=declarations(333,SPECS)
def pins():return extra_pins(333,DEPENDENCY_PATH,DEPENDENCY_SHA)
def engine(given,*,include_new=True):return extended_engine(333,given,pins,include_new)
