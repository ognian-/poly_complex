"""Reviewed actual-carrier ports, with inherited forcing-chart rejection."""
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory345_interfaces import install_inherited_forcing_guard
import theory348_integral as integral_module
import theory348_metric as metric_module
import theory348_semantics as semantics_module
import theory348_diffuse as diffuse_module
from theory348_services import integral, metric, semantics, diffuse, DEPENDENCY_PATH, DEPENDENCY_SHA

SPECS = (
    ('primitive-integral-top-transfer', integral_module.INPUT_SORT, integral_module.OUTPUT_SORT, integral),
    ('actual-cell-metric-attachment', metric_module.INPUT_SORT, metric_module.OUTPUT_SORT, metric),
    ('polynomial-and-whole-diagram-choices', semantics_module.INPUT_SORT, semantics_module.OUTPUT_SORT, semantics),
    ('noncentral-diffuse-Gamma-response', diffuse_module.INPUT_SORT, diffuse_module.OUTPUT_SORT, diffuse),
)
RULES, INTERFACES, RAW_TYPES = declarations(348, SPECS)


def pins(): return extra_pins(348, DEPENDENCY_PATH, DEPENDENCY_SHA)


def engine(given, *, include_new=True):
    return install_inherited_forcing_guard(extended_engine(348, given, pins, include_new))
