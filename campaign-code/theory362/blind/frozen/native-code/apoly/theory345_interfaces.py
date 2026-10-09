"""Six supplied native345 ports; the inherited344 chart rejection stays active."""
from dataclasses import replace
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory295_native import wrap
from theory344_inherited_guard import forcing
import theory345_overlap as overlap_module
import theory345_normalization as normalization_module
import theory345_uniform as uniform_module
import theory345_pole as pole_module
import theory345_geometric as geometric_module
import theory345_cross as cross_module
from theory345_services import (overlap, normalization, uniform, pole, geometric, cross,
                                DEPENDENCY_PATH, DEPENDENCY_SHA)

FAMILIES = ('overlap', 'normalization', 'uniform', 'pole', 'geometric', 'cross')
SPECS = (
    ('integral-three-skeleton', overlap_module.SCHEMA, overlap_module.OUTPUT_INTERFACE, overlap),
    ('coefficient-normalization', normalization_module.INPUT_SORT, normalization_module.OUTPUT_SORT, normalization),
    ('lossless-hierarchy-reentry', uniform_module.INPUT_SORT, uniform_module.OUTPUT_SORT, uniform),
    ('nonconstant-metric-jet', pole_module.INPUT_SORT, pole_module.OUTPUT_SORT, pole),
    ('named-geometric-construction', geometric_module.INPUT_SORT, geometric_module.OUTPUT_SORT, geometric),
    ('marked-fan-duality', cross_module.INPUT_SORT, cross_module.OUTPUT_SORT, cross),
)
RULES, INTERFACES, RAW_TYPES = declarations(345, SPECS)


def pins():
    return extra_pins(345, DEPENDENCY_PATH, DEPENDENCY_SHA)


def install_inherited_forcing_guard(result):
    """extended_engine collects rules; it does NOT inherit344's engine override."""
    name = 'forcing-covariance'
    if name not in result._rules:
        raise ValueError('required inherited forcing interface missing')
    result._rules[name] = replace(result._rules[name], fn=wrap(forcing),
                                 contract_id='T344-inherited4D-chart-boundary-v1')
    result._rules_digest = result._contract_digest()
    result._verify()
    return result


def engine(given, *, include_new=True):
    # The correction is mandatory even when only the345 ports are omitted.
    return install_inherited_forcing_guard(extended_engine(345, given, pins, include_new))
