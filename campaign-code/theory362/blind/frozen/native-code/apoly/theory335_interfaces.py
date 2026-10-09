"""Supplied geometric transport, compact approximation and actual Abel metric."""
from autonomous_runtime import declarations,extra_pins,extended_engine
from theory335_services import overlap,pole,uniform,DEPENDENCY_PATH,DEPENDENCY_SHA
SPECS=(
 ('native-integral-torus-map','NativeIntegralTorusMapInput','NativeIntegralTorusMap',overlap),
 ('variable-polar-metric','VariablePolarMetricInput','NativeVariablePolarMetric',pole),
 ('support-approximation-lift','SupportApproximationInput','NativeSupportApproximation',uniform),
)
RULES,INTERFACES,RAW_TYPES=declarations(335,SPECS)
def pins():return extra_pins(335,DEPENDENCY_PATH,DEPENDENCY_SHA)
def engine(given,*,include_new=True):return extended_engine(335,given,pins,include_new)
