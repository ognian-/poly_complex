"""Explicit literal ports retaining inherited forcing guards."""
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory345_interfaces import install_inherited_forcing_guard
import theory353_geometry as geometry_module
import theory353_levy as levy_module
from theory353_services import geometry, levy, DEPENDENCY_PATH, DEPENDENCY_SHA

SPECS = (
    ('quadric-global-form-comparison', geometry_module.INPUT_SORT, geometry_module.OUTPUT_SORT, geometry),
    ('diffuse-thorin-levy-law', levy_module.INPUT_SORT, levy_module.OUTPUT_SORT, levy),
)
RULES, INTERFACES, RAW_TYPES = declarations(353, SPECS)

def pins(): return extra_pins(353, DEPENDENCY_PATH, DEPENDENCY_SHA)

def engine(given, *, include_new=True):
    return install_inherited_forcing_guard(extended_engine(353, given, pins, include_new))
