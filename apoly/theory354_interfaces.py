"""Explicit literal ports retaining inherited forcing guards."""
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory345_interfaces import install_inherited_forcing_guard
import theory354_geometry_v2 as geometry_module
import theory354_clock as clock_module
from theory354_services import geometry_v2, clock, DEPENDENCY_PATH, DEPENDENCY_SHA

SPECS = (
    ('fixed-quadric-filtered-cycle-period', geometry_module.INPUT_SORT, geometry_module.OUTPUT_SORT, geometry_v2),
    ('gamma-clock-finite-carrier', clock_module.INPUT_SORT, clock_module.OUTPUT_SORT, clock),
)
RULES, INTERFACES, RAW_TYPES = declarations(354, SPECS)

def pins(): return extra_pins(354, DEPENDENCY_PATH, DEPENDENCY_SHA)

def engine(given, *, include_new=True):
    return install_inherited_forcing_guard(extended_engine(354, given, pins, include_new))
