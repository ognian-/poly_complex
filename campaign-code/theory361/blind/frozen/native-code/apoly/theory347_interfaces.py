"""Explicit six-lead inputs, with the inherited forcing-chart rejection."""
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory345_interfaces import install_inherited_forcing_guard
import theory347_primary as primary_module
import theory347_hodge as hodge_module
import theory347_actions as actions_module
import theory347_specialization as specialization_module
from theory347_services import primary, hodge, actions, specialization, DEPENDENCY_PATH, DEPENDENCY_SHA

SPECS = (
    ('integral-exterior-chosen-projectors', primary_module.INPUT_SORT, primary_module.OUTPUT_SORT, primary),
    ('rational-cm-surface-switch', hodge_module.INPUT_SORT, hodge_module.OUTPUT_SORT, hodge),
    ('moment-and-twisted-lattice-correspondence', actions_module.INPUT_SORT, actions_module.OUTPUT_SORT, actions),
    ('finite-thickened-divisor-specialization', specialization_module.INPUT_SORT, specialization_module.OUTPUT_SORT, specialization),
)
RULES, INTERFACES, RAW_TYPES = declarations(347, SPECS)


def pins(): return extra_pins(347, DEPENDENCY_PATH, DEPENDENCY_SHA)


def engine(given, *, include_new=True):
    return install_inherited_forcing_guard(extended_engine(347, given, pins, include_new))
