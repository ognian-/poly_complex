"""Actual geometry and integral-period ports, retaining inherited guards."""
from autonomous_runtime import declarations, extra_pins, extended_engine
from theory345_interfaces import install_inherited_forcing_guard
import theory349_integral as integral_module
import theory349_geometry as geometry_module
import theory349_hermitian as hermitian_module
import theory349_ricci as ricci_module
from theory349_services import integral, geometry, hermitian, ricci, DEPENDENCY_PATH, DEPENDENCY_SHA

SPECS = (
    ('retained-top-period-norm-lift', integral_module.INPUT_SORT, integral_module.OUTPUT_SORT, integral),
    ('actual-quadric-geometric-chain', geometry_module.INPUT_SORT, geometry_module.OUTPUT_SORT, geometry),
    ('hermitian-generator-and-principal-relation', hermitian_module.INPUT_SORT, hermitian_module.OUTPUT_SORT, hermitian),
    ('collapsing-product-period-and-heat', ricci_module.INPUT_SORT, ricci_module.OUTPUT_SORT, ricci),
)
RULES, INTERFACES, RAW_TYPES = declarations(349, SPECS)


def pins(): return extra_pins(349, DEPENDENCY_PATH, DEPENDENCY_SHA)


def engine(given, *, include_new=True):
    return install_inherited_forcing_guard(extended_engine(349, given, pins, include_new))
