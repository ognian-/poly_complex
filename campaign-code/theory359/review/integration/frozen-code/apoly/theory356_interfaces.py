"""Explicit literal ports retaining inherited forcing guards."""
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory345_interfaces import install_inherited_forcing_guard
import theory356_geometry as geometry_module
import theory356_computation as computation_module
from theory356_services import geometry, computation, DEPENDENCY_PATH, DEPENDENCY_SHA

SPECS = (
    ('named-geometric-producer', geometry_module.INPUT_SORT, geometry_module.OUTPUT_SORT, geometry),
    ('finite-computation-component', computation_module.INPUT_SORT, computation_module.OUTPUT_SORT, computation),
)
RULES, INTERFACES, RAW_TYPES = declarations(356, SPECS)

def pins(): return extra_pins(356, DEPENDENCY_PATH, DEPENDENCY_SHA)

def engine(given, *, include_new=True):
    return install_inherited_forcing_guard(extended_engine(356, given, pins, include_new))
