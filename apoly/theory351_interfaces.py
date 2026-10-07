"""Explicit literal ports retaining inherited forcing guards."""
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory345_interfaces import install_inherited_forcing_guard
import theory351_period as period_module
import theory351_geometry as geometry_module
from theory351_services import period, geometry, DEPENDENCY_PATH, DEPENDENCY_SHA

SPECS = (
    ('four-flux-latin-period-lift', period_module.INPUT_SORT, period_module.OUTPUT_SORT, period),
    ('higher-quadric-composition-filler', geometry_module.INPUT_SORT, geometry_module.OUTPUT_SORT, geometry),
)
RULES, INTERFACES, RAW_TYPES = declarations(351, SPECS)

def pins(): return extra_pins(351, DEPENDENCY_PATH, DEPENDENCY_SHA)

def engine(given, *, include_new=True):
    return install_inherited_forcing_guard(extended_engine(351, given, pins, include_new))
