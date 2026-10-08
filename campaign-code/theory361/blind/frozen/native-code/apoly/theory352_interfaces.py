"""Explicit literal ports retaining inherited forcing guards."""
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory345_interfaces import install_inherited_forcing_guard
import theory352_geometry as geometry_module
import theory352_gamma as gamma_module
from theory352_services import geometry, gamma, DEPENDENCY_PATH, DEPENDENCY_SHA

SPECS = (
    ('whole-quadric-integral-transport', geometry_module.INPUT_SORT, geometry_module.OUTPUT_SORT, geometry),
    ('diffuse-principal-gamma-determinant', gamma_module.INPUT_SORT, gamma_module.OUTPUT_SORT, gamma),
)
RULES, INTERFACES, RAW_TYPES = declarations(352, SPECS)

def pins(): return extra_pins(352, DEPENDENCY_PATH, DEPENDENCY_SHA)

def engine(given, *, include_new=True):
    return install_inherited_forcing_guard(extended_engine(352, given, pins, include_new))
