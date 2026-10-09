"""Actual covering transfers, filtration gauges and current heat normalization."""
from autonomous_runtime import declarations,extra_pins,extended_engine
from theory337_services import overlap,pole,uniform,DEPENDENCY_PATH,DEPENDENCY_SHA
SPECS=(
 ('rectangular-torus-transfer','NativeRectangularTorusTransferInput','NativeRectangularTorusTransfer',overlap),
 ('actual-Abel-heat-normalization','ActualAbelHeatNormalizationInput','NativeActualAbelHeatNormalization',pole),
 ('filtration-gauge','FiltrationGaugeInput','NativeFiltrationGauge',uniform),
)
RULES,INTERFACES,RAW_TYPES=declarations(337,SPECS)
def pins():return extra_pins(337,DEPENDENCY_PATH,DEPENDENCY_SHA)
def engine(given,*,include_new=True):return extended_engine(337,given,pins,include_new)
