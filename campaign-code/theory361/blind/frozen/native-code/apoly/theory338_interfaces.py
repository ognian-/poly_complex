"""Actual cover tower, ordinary split certificate and de Rham heat receivers."""
from autonomous_runtime import declarations,extra_pins,extended_engine
from theory338_services import overlap,pole,uniform,DEPENDENCY_PATH,DEPENDENCY_SHA
SPECS=(
 ('torus-cover-tower','NativeTorusCoverTowerInput','NativeTorusCoverTower',overlap),
 ('de-rham-Abel-heat','AbelDeRhamHeatInput','NativeAbelDeRhamHeat',pole),
 ('ordinary-comparison-divisibility','OrdinaryComparisonDivisibilityInput','NativeOrdinaryAbstractComparisonSplit',uniform),
)
RULES,INTERFACES,RAW_TYPES=declarations(338,SPECS)
def pins():return extra_pins(338,DEPENDENCY_PATH,DEPENDENCY_SHA)
def engine(given,*,include_new=True):return extended_engine(338,given,pins,include_new)
