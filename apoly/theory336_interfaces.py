"""Actual comparison gauges, finite-factor producers and Abel spectral domains."""
from autonomous_runtime import declarations,extra_pins,extended_engine
from theory336_services import overlap,pole,uniform,DEPENDENCY_PATH,DEPENDENCY_SHA
SPECS=(
 ('coherent-torus-gauge','NativeCoherentTorusGaugeInput','NativeCoherentTorusGauge',overlap),
 ('abel-spectral-realization','AbelSpectralRealizationInput','NativeAbelSpectralRealization',pole),
 ('finite-factor-producer','FiniteFactorProducerInput','NativeFiniteFactorProducer',uniform),
)
RULES,INTERFACES,RAW_TYPES=declarations(336,SPECS)
def pins():return extra_pins(336,DEPENDENCY_PATH,DEPENDENCY_SHA)
def engine(given,*,include_new=True):return extended_engine(336,given,pins,include_new)
