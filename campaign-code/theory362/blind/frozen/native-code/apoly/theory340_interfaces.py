"""Secondary coherence, augmented splitting transport and full-force Ward."""
from autonomous_runtime import declarations,extra_pins,extended_engine
from theory340_services import overlap,pole,uniform,DEPENDENCY_PATH,DEPENDENCY_SHA
SPECS=(
 ('secondary-cover-coherence','NativeSecondaryCoverInput','NativeSecondaryCoverCoherence',overlap),
 ('full-force-Ward','AbelFullForceWardInput','NativeAbelFullForceWard',pole),
 ('augmented-splitting-transport','AugmentedSplittingTransportInput','NativeAugmentedSplittingTransport',uniform),
)
RULES,INTERFACES,RAW_TYPES=declarations(340,SPECS)
def pins():return extra_pins(340,DEPENDENCY_PATH,DEPENDENCY_SHA)
def engine(given,*,include_new=True):return extended_engine(340,given,pins,include_new)
