"""Explicit literal ports retaining inherited forcing guards."""
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory345_interfaces import install_inherited_forcing_guard
import theory355_geometry as geometry_module
import theory355_entropy as entropy_module
from theory355_services import geometry, entropy, DEPENDENCY_PATH, DEPENDENCY_SHA

SPECS = (
    ('relative-quadric-cycle-family', geometry_module.INPUT_SORT, geometry_module.OUTPUT_SORT, geometry),
    ('fixed-algebra-relative-entropy', entropy_module.INPUT_SORT, entropy_module.OUTPUT_SORT, entropy),
)
RULES, INTERFACES, RAW_TYPES = declarations(355, SPECS)

def pins(): return extra_pins(355, DEPENDENCY_PATH, DEPENDENCY_SHA)

def engine(given, *, include_new=True):
    return install_inherited_forcing_guard(extended_engine(355, given, pins, include_new))
