"""Explicit literal ports retaining inherited forcing guards."""
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory345_interfaces import install_inherited_forcing_guard
import theory350_period as period_module
import theory350_geometry as geometry_module
from theory350_services import period, geometry, DEPENDENCY_PATH, DEPENDENCY_SHA

SPECS = (
    ('coupled-latin-period-lift', period_module.INPUT_SORT, period_module.OUTPUT_SORT, period),
    ('quadric-power-cycle-composition', geometry_module.INPUT_SORT, geometry_module.OUTPUT_SORT, geometry),
)
RULES, INTERFACES, RAW_TYPES = declarations(350, SPECS)

def pins(): return extra_pins(350, DEPENDENCY_PATH, DEPENDENCY_SHA)

def engine(given, *, include_new=True):
    return install_inherited_forcing_guard(extended_engine(350, given, pins, include_new))
